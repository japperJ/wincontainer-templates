#!/usr/bin/env python3
"""Generate and validate template metadata and its catalog documentation.

This intentionally uses only the Python standard library. The source catalog is
simple YAML, so the small parser below reads only the fields needed from its
embedded Compose documents and avoids introducing a runtime dependency.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates.yaml"
METADATA = ROOT / "templates.metadata.yaml"
DOCS = ROOT / "docs" / "templates.md"
SCHEMA = ROOT / "templates.metadata.schema.yaml"

UNKNOWN = "unknown"
COMMON_WEB_PORTS = {80, 443, 8080, 8081, 8082, 8083, 8084, 8085, 8086, 8123, 1880, 3000, 3001, 3456, 4533, 5055, 5230, 5678, 6875, 8000, 8088, 8096, 8200, 8443, 8581, 8989, 9000, 9090, 9696, 19999, 2342, 2368, 32400}


def scalar(value: str):
    value = value.strip()
    if not value:
        return ""
    if value.startswith("\"") and value.endswith("\""):
        return json.loads(value)
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    if value in {"true", "false"}:
        return value == "true"
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    return value


def parse_templates(text: str) -> list[dict]:
    records = []
    for block in re.split(r"(?m)^- name: ", text)[1:]:
        lines = block.splitlines()
        name = lines[0].strip()
        record = {"name": name}
        compose_at = next(i for i, line in enumerate(lines) if line == "  compose: |")
        for line in lines[:compose_at]:
            match = re.match(r"^  ([a-z_]+): (.*)$", line)
            if match:
                record[match.group(1)] = scalar(match.group(2))
        compose = lines[compose_at + 1 :]
        record["services"] = parse_compose(compose)
        records.append(record)
    return records


def parse_compose(lines: list[str]) -> dict:
    services: dict[str, dict] = {}
    service = None
    section = None
    for line in lines:
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        content = line.strip()
        if indent == 6 and content.endswith(":"):
            service = content[:-1]
            services[service] = {"ports": [], "environment": {}, "volumes": []}
            section = None
        elif service and indent == 8 and content.endswith(":"):
            section = content[:-1]
        elif service and section == "environment" and indent == 10 and ":" in content:
            key, value = content.split(":", 1)
            services[service]["environment"][key] = scalar(value)
        elif service and section in {"ports", "volumes"} and indent == 10 and content.startswith("-"):
            services[service][section].append(scalar(content[1:].strip()))
        elif service and indent == 8 and ":" in content:
            key, value = content.split(":", 1)
            services[service][key] = scalar(value)
    return services


def access_for(services: dict[str, dict]) -> dict:
    ports = []
    urls = []
    for service, config in services.items():
        for mapping in config["ports"]:
            value = str(mapping)
            protocol = "tcp"
            if "/" in value:
                value, protocol = value.rsplit("/", 1)
            pieces = value.split(":")
            if len(pieces) == 2 and pieces[0].isdigit() and pieces[1].isdigit():
                host, container = map(int, pieces)
                item = {"service": service, "host": host, "container": container, "protocol": protocol}
                if container in COMMON_WEB_PORTS:
                    item["url"] = f"http://localhost:{host}"
                    urls.append(item["url"])
                ports.append(item)
            else:
                ports.append({"service": service, "mapping": value, "protocol": protocol})
    return {"urls": sorted(set(urls)), "ports": ports}


def metadata_for(template: dict) -> dict:
    services = template["services"]
    credentials = []
    volumes = []
    env = []
    warnings = []
    for service, config in services.items():
        for key, value in config["environment"].items():
            env.append({"service": service, "name": key, "value": value})
            if re.search(r"(pass|secret|key|token|user(name)?)", key, re.I):
                credentials.append({"service": service, "name": key, "value": value, "provenance": "configured", "insecure_demo_default": value not in {UNKNOWN, ""}})
                if value not in {UNKNOWN, ""}:
                    warnings.append(f"{service}.{key} is a literal demo credential from templates.yaml; replace it before non-demo use.")
        for raw in config["volumes"]:
            parts = str(raw).split(":")
            if len(parts) >= 2:
                source, target = parts[0], parts[1]
                read_only = len(parts) > 2 and parts[2] == "ro"
                item = {"service": service, "source": source, "target": target, "read_only": read_only}
                volumes.append(item)
                if source.startswith("/") or source == ".":
                    warnings.append(f"{service} mounts a host path ({source}); review host-data and privilege exposure before use.")
            else:
                volumes.append({"service": service, "source": str(raw), "target": UNKNOWN, "read_only": False})
    if not credentials:
        credentials = [{"service": UNKNOWN, "name": UNKNOWN, "value": UNKNOWN, "provenance": "unknown", "insecure_demo_default": False}]
    if not warnings:
        warnings = ["No literal credential or host-path warning was derived from templates.yaml; runtime security is unverified."]
    return {
        "name": template["name"],
        "image": template["image"],
        "category": template["category"],
        "description": template["description"],
        "container_name": template["container_name"],
        "source": "templates.yaml",
        "access": access_for(services),
        "environment": env or [{"service": UNKNOWN, "name": UNKNOWN, "value": UNKNOWN}],
        "credentials": credentials,
        "volumes": volumes or [{"service": UNKNOWN, "source": UNKNOWN, "target": UNKNOWN, "read_only": False}],
        "setup_notes": [
            "Use in a disposable test environment; version1.md describes these tools as testing/development software.",
            "Run WinContainers as Administrator as advised by version1.md; exact runtime prerequisites are not verified here.",
            *warnings,
        ],
        "documentation_urls": [template["website"]],
        "verification": {"status": "partially_verified", "source": "templates.yaml and version1.md", "runtime_test": UNKNOWN},
    }


def yaml_scalar(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    return json.dumps(str(value), ensure_ascii=True)


def dump_yaml(value, indent=0) -> list[str]:
    pad = " " * indent
    lines = []
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(item, (dict, list)):
                lines.append(f"{pad}{key}:")
                lines.extend(dump_yaml(item, indent + 2))
            else:
                lines.append(f"{pad}{key}: {yaml_scalar(item)}")
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                first = next(iter(item))
                lines.append(f"{pad}- {first}: {yaml_scalar(item[first])}" if not isinstance(item[first], (dict, list)) else f"{pad}- {first}:")
                if isinstance(item[first], (dict, list)):
                    lines.extend(dump_yaml(item[first], indent + 4))
                for key, nested in list(item.items())[1:]:
                    if isinstance(nested, (dict, list)):
                        lines.append(f"{pad}  {key}:")
                        lines.extend(dump_yaml(nested, indent + 4))
                    else:
                        lines.append(f"{pad}  {key}: {yaml_scalar(nested)}")
            else:
                lines.append(f"{pad}- {yaml_scalar(item)}")
    return lines


def parse_generated_yaml(text: str):
    """Parse the JSON-shaped subset emitted by this script."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        raise SystemExit("metadata must be generated JSON-shaped YAML; run --generate")


def render_docs(metadata: list[dict]) -> str:
    lines = ["# Container Templates", "", "Generated from `templates.metadata.yaml` by `tools/validate_templates_metadata.py`.", "", f"Catalog entries: **{len(metadata)}**", "", "Unknown values are explicit. `partially_verified` means the record was derived from the catalog and checked for structural consistency, but the container was not started in a runtime.", "", "Credentials shown here are local/demo values from the template. Change them before exposing a container beyond a trusted development machine.", ""]
    categories = {}
    for item in metadata:
        categories.setdefault(item["category"], []).append(item)
    for category in sorted(categories):
        lines += [f"## {category}", "", "| Template | Image | Access | Verification |", "| --- | --- | --- | --- |"]
        for item in categories[category]:
            access = ", ".join(item["access"]["urls"]) or ", ".join(f"{p.get('host', p.get('mapping', '?'))}->{p.get('container', '?')}/{p['protocol']}" for p in item["access"]["ports"]) or "unknown"
            lines.append(f"| {item['name']} | `{item['image']}` | {access} | {item['verification']['status']} |")
        lines.append("")
    lines += ["## Per-template notes", "", "Each entry below preserves configured environment, credentials, volumes, setup notes, and documentation links from metadata.", ""]
    for item in metadata:
        credential_text = ", ".join(f"`{c['name']}={c['value']}` ({c['provenance']}; insecure demo default)" for c in item["credentials"] if c["name"] != UNKNOWN) or "unknown"
        lines += [f"### {item['name']}", "", f"{item['description']}", "", f"- Image: `{item['image']}`", f"- Container name: `{item['container_name']}`", f"- Documentation: {', '.join(item['documentation_urls'])}", f"- Verification: `{item['verification']['status']}`; runtime test: `{item['verification']['runtime_test']}`", "- Ports: " + (", ".join(f"{p.get('host', p.get('mapping', '?'))}->{p.get('container', '?')}/{p['protocol']}" for p in item["access"]["ports"]) or "unknown"), "- Environment: " + (", ".join(f"`{e['name']}={e['value']}` ({e['service']})" for e in item["environment"] if e["name"] != UNKNOWN) or "unknown"), "- Credentials: " + credential_text, "- Volumes: " + (", ".join(f"`{v['source']}->{v['target']}`" for v in item["volumes"] if v["source"] != UNKNOWN) or "unknown"), "- Setup notes:"]
        lines.extend(f"  - {note}" for note in item["setup_notes"])
        lines.append("")
    return "\n".join(lines)


def validate(metadata: list[dict], templates: list[dict], schema: dict) -> list[str]:
    errors = []
    if len(metadata) != len(templates):
        errors.append(f"entry count mismatch: templates={len(templates)} metadata={len(metadata)}")
    expected = {(t["name"], t["image"]) for t in templates}
    actual = {(m.get("name"), m.get("image")) for m in metadata}
    if expected != actual:
        errors.append("name/image join mismatch")
    required = set(schema["items"]["required"])
    allowed = set(schema["items"]["properties"])
    for item in metadata:
        missing = required - item.keys()
        if missing:
            errors.append(f"{item.get('name', UNKNOWN)} missing {sorted(missing)}")
        extra = set(item) - allowed
        if extra:
            errors.append(f"{item.get('name', UNKNOWN)} has schema-unknown fields {sorted(extra)}")
        if item.get("source") != "templates.yaml":
            errors.append(f"{item.get('name', UNKNOWN)} has an invalid source")
        if item.get("verification", {}).get("status") not in {"partially_verified", "verified", "unknown", "not_applicable"}:
            errors.append(f"{item.get('name', UNKNOWN)} has invalid verification status")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate", action="store_true", help="regenerate metadata and documentation")
    args = parser.parse_args()
    templates = parse_templates(TEMPLATES.read_text(encoding="utf-8"))
    generated = [metadata_for(template) for template in templates]
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    if schema.get("minItems") != 65 or schema.get("maxItems") != 65:
        print("ERROR: schema must require exactly 65 entries")
        return 1
    if args.generate:
        METADATA.write_text(json.dumps(generated, indent=2) + "\n", encoding="utf-8")
        DOCS.parent.mkdir(exist_ok=True)
        DOCS.write_text(render_docs(generated), encoding="utf-8")
        metadata = generated
    else:
        metadata = parse_generated_yaml(METADATA.read_text(encoding="utf-8"))
    errors = validate(metadata, templates, schema)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    if DOCS.read_text(encoding="utf-8") != render_docs(metadata):
        print("ERROR: generated docs are not deterministic")
        return 1
    print("OK: metadata satisfies the checked-in schema contract")
    print("OK: docs/templates.md matches deterministic metadata rendering")
    print(f"OK: {len(metadata)} metadata entries join to templates.yaml by name/image")
    print("OK: required metadata fields and verification statuses are valid")
    if args.generate:
        print("OK: docs/templates.md generated from metadata")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
