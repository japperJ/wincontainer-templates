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
NOTES = ROOT / "templates.notes.yaml"
TESTS = ROOT / "templates.tests.yaml"

UNKNOWN = "unknown"
LIST_SECTIONS = {"ports", "volumes", "devices", "cap_add", "security_opt"}
COMMON_WEB_PORTS = {80, 443, 4000, 5006, 8080, 8081, 8082, 8083, 8084, 8085, 8086, 8090, 8123, 8181, 8188, 1880, 3000, 3001, 3456, 4533, 5055, 5230, 5678, 6246, 6875, 7745, 8000, 8088, 8096, 8200, 8443, 8484, 8581, 8989, 9000, 9090, 9696, 19999, 2342, 2368, 25600, 32400}
GAME_PORTS = {25565, 25575, 19132, 19133, 2456, 2457, 2458, 8211, 27015, 27020, 34197, 7777, 16261, 16262, 26900, 26901, 26902, 26903, 28015, 28016, 47984, 47989, 47990}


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
        name = scalar(lines[0].strip())
        record = {"name": name}
        compose_at = next(i for i, line in enumerate(lines) if line == "  compose: |")
        for line in lines[:compose_at]:
            match = re.match(r"^  ([a-z_]+): (.*)$", line)
            if match:
                record[match.group(1)] = scalar(match.group(2))
        compose = lines[compose_at + 1 :]
        record["compose"] = "\n".join(compose)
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
            if section in LIST_SECTIONS:
                services[service].setdefault(section, [])
        elif service and section == "environment" and indent == 10 and ":" in content:
            key, value = content.split(":", 1)
            services[service]["environment"][key] = scalar(value)
        elif service and section in LIST_SECTIONS and indent == 10 and content.startswith("-"):
            services[service][section].append(scalar(content[1:].strip()))
        elif service and indent == 8 and ":" in content:
            key, value = content.split(":", 1)
            services[service][key] = scalar(value)
    return services


def access_for(services: dict[str, dict]) -> dict:
    ports = []
    urls = []
    connect = []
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
                    scheme = "https" if container in {443, 8443} else "http"
                    item["url"] = f"{scheme}://localhost:{host}"
                    urls.append(item["url"])
                ports.append(item)
                if protocol == "udp" or container in GAME_PORTS:
                    connect.append({
                        "service": service,
                        "protocol": protocol,
                        "host_port": host,
                        "container_port": container,
                        "address_hint": f"localhost:{host}",
                    })
            else:
                ports.append({"service": service, "mapping": value, "protocol": protocol})
    return {"urls": sorted(set(urls)), "ports": ports, "connect": connect}


def requirements_for(services: dict[str, dict]) -> dict:
    requirements = {}
    devices = []
    for service, config in services.items():
        if config.get("network_mode") == "host":
            requirements["host_network"] = True
        if config.get("privileged") in {True, "true"}:
            requirements["privileged"] = True
        if config["environment"].get("EULA"):
            requirements["eula"] = True
        for volume in config["volumes"]:
            if str(volume).startswith("/var/run/docker.sock"):
                requirements["docker_socket"] = True
        for device in config.get("devices", []):
            devices.append(str(device).split(":")[0])
    if devices:
        requirements["devices"] = sorted(set(devices))
        if any(device.startswith("/dev/dri") or "nvidia" in device for device in devices):
            requirements["gpu"] = True
    return requirements


def load_notes() -> dict[str, list[str]]:
    """Load curated setup notes keyed by exact template name."""
    if not NOTES.exists():
        return {}
    return json.loads(NOTES.read_text(encoding="utf-8"))


def load_runtime_tests() -> dict[str, dict]:
    """Load recorded WinContainers runtime tests keyed by exact template name."""
    if not TESTS.exists():
        return {}
    return json.loads(TESTS.read_text(encoding="utf-8"))


def missing_notes(templates: list[dict], notes: dict) -> list[str]:
    return sorted(template["name"] for template in templates if template["name"] not in notes)


def metadata_for(template: dict, notes: dict[str, list[str]], runtime_tests: dict[str, dict] | None = None) -> dict:
    runtime_tests = runtime_tests or {}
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
    curated = notes.get(template["name"], [])
    runtime = runtime_tests.get(template["name"], {"status": "not_run"})
    if isinstance(runtime, dict) and runtime.get("status") == "passed":
        status = "verified"
    elif template["name"] in {"Nextcloud", "PhotoPrism", "Zigbee2MQTT", "Headscale"}:
        status = "unknown"
    else:
        status = "partially_verified"
    data_paths = sorted({volume["target"] for volume in volumes if volume["target"] != UNKNOWN and not volume["source"].startswith(("/", ".", "~"))})
    metadata = {
        "name": template["name"],
        "image": template["image"],
        "category": template["category"],
        "description": template["description"],
        "container_name": template["container_name"],
        "source": "templates.yaml",
        "platform": "linux/amd64",
        "access": access_for(services),
        "environment": env or [{"service": UNKNOWN, "name": UNKNOWN, "value": UNKNOWN}],
        "credentials": credentials,
        "volumes": volumes or [{"service": UNKNOWN, "source": UNKNOWN, "target": UNKNOWN, "read_only": False}],
        "requirements": requirements_for(services),
        "data_paths": data_paths,
        "setup_notes": [*curated, *warnings],
        "documentation_urls": [template["website"]],
        "verification": {"status": status, "source": "templates.yaml and repository research table", "runtime_test": runtime_tests.get(template["name"], {"status": "not_run"})},
    }
    if template.get("variant_of"):
        metadata["variant_of"] = template["variant_of"]
    return metadata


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


def runtime_test_text(value) -> str:
    if isinstance(value, dict):
        detail = ", ".join(f"{key}={item}" for key, item in value.items() if key != "status")
        return str(value.get("status", UNKNOWN)) + (f" ({detail})" if detail else "")
    return str(value)


def connect_text(item: dict) -> str:
    entries = []
    for connect in item["access"].get("connect", []):
        address = connect.get("address_hint") or f"localhost:{connect['host_port']}"
        entries.append(f"{address} ({connect['protocol']}, {connect['container_port']})")
    return ", ".join(entries) or "none"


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
        connect_summary = connect_text(item)
        requirements_text = ", ".join(f"{key}" + (f"={value}" if value is not True else "") for key, value in item.get("requirements", {}).items()) or "none"
        lines += [f"### {item['name']}", "", f"{item['description']}", "", f"- Image: `{item['image']}`"]
        if item.get("variant_of"):
            lines.append(f"- Variant of: `{item['variant_of']}`")
        lines += [f"- Platform: `{item.get('platform', UNKNOWN)}`", f"- Container name: `{item['container_name']}`", f"- Documentation: {', '.join(item['documentation_urls'])}", f"- Verification: `{item['verification']['status']}`; runtime test: `{runtime_test_text(item['verification']['runtime_test'])}`", "- Ports: " + (", ".join(f"{p.get('host', p.get('mapping', '?'))}->{p.get('container', '?')}/{p['protocol']}" for p in item["access"]["ports"]) or "unknown"), f"- Connect: {connect_summary}", f"- Requirements: {requirements_text}", "- Environment: " + (", ".join(f"`{e['name']}={e['value']}` ({e['service']})" for e in item["environment"] if e["name"] != UNKNOWN) or "unknown"), "- Credentials: " + credential_text, "- Volumes: " + (", ".join(f"`{v['source']}->{v['target']}`" for v in item["volumes"] if v["source"] != UNKNOWN) or "unknown"), "- Setup notes:"]
        lines.extend(f"  - {note}" for note in item["setup_notes"])
        lines.append("")
    return "\n".join(lines)


def image_repository(image: str) -> str:
    """Return the image name without its tag or digest."""
    last = image.rsplit("/", 1)[-1]
    return image.rsplit(":", 1)[0] if ":" in last else image


def duplicate_values(values: list[str]) -> list[str]:
    seen = set()
    dupes = set()
    for value in values:
        if value in seen:
            dupes.add(value)
        seen.add(value)
    return sorted(dupes)


def variant_errors(templates: list[dict]) -> list[str]:
    errors = []
    by_name = {template["name"]: template for template in templates}
    images: dict[str, list[dict]] = {}
    for template in templates:
        repository = image_repository(template["image"])
        images.setdefault(repository, []).append(template)
        variant_of = template.get("variant_of")
        if variant_of is None:
            continue
        name = template["name"]
        if not isinstance(variant_of, str) or not variant_of or variant_of == name:
            errors.append(f"{name} has an invalid variant_of")
            continue
        base = by_name.get(variant_of)
        if base is None:
            errors.append(f"{name} variant_of '{variant_of}' is not a template")
            continue
        if base.get("variant_of"):
            errors.append(f"{name} variant_of '{variant_of}' must reference a canonical template")
        if image_repository(template["image"]) != image_repository(base["image"]):
            errors.append(f"{name} variant_of '{variant_of}' uses a different image repository")

    duplicate_repositories = []
    for repository, members in images.items():
        if len(members) < 2:
            continue
        bases = [template for template in members if not template.get("variant_of")]
        if len(bases) != 1 or not all(
            template is bases[0] or template.get("variant_of") == bases[0]["name"]
            for template in members
        ):
            duplicate_repositories.append(repository)
    if duplicate_repositories:
        errors.append(f"duplicate template image repository: {sorted(duplicate_repositories)}")
    return errors


def validate(metadata: list[dict], templates: list[dict], schema: dict) -> list[str]:
    errors = []
    if len(metadata) != len(templates):
        errors.append(f"entry count mismatch: templates={len(templates)} metadata={len(metadata)}")
    for label, values in (
        ("name", [t["name"] for t in templates]),
        ("container_name", [t["container_name"] for t in templates]),
    ):
        dupes = duplicate_values(values)
        if dupes:
            errors.append(f"duplicate template {label}: {dupes}")
    errors.extend(variant_errors(templates))
    metadata_dupes = duplicate_values([m.get("name", "") for m in metadata])
    if metadata_dupes:
        errors.append(f"duplicate metadata name: {metadata_dupes}")
    expected = {(t["name"], t["image"]) for t in templates}
    actual = {(m.get("name"), m.get("image")) for m in metadata}
    if expected != actual:
        errors.append("name/image join mismatch")
    if schema.get("minItems") not in (None, len(templates)):
        errors.append(f"schema minItems={schema['minItems']} does not match templates.yaml ({len(templates)})")
    if schema.get("maxItems") not in (None, len(templates)):
        errors.append(f"schema maxItems={schema['maxItems']} does not match templates.yaml ({len(templates)})")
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
        runtime = item.get("verification", {}).get("runtime_test")
        if isinstance(runtime, dict):
            if runtime.get("status") not in {"passed", "failed", "not_run"}:
                errors.append(f"{item.get('name', UNKNOWN)} has invalid runtime_test status")
            if runtime.get("status") == "passed" and not (runtime.get("tested_at") and runtime.get("evidence_url")):
                errors.append(f"{item.get('name', UNKNOWN)} claims a passed runtime test without tested_at/evidence_url")
            if runtime.get("status") == "failed" and not runtime.get("reason"):
                errors.append(f"{item.get('name', UNKNOWN)} claims a failed runtime test without a reason")
        elif not isinstance(runtime, str):
            errors.append(f"{item.get('name', UNKNOWN)} has invalid runtime_test")
        for connect in item.get("access", {}).get("connect", []):
            if connect.get("protocol") not in {"tcp", "udp"}:
                errors.append(f"{item.get('name', UNKNOWN)} has invalid connect protocol")
            if not isinstance(connect.get("host_port"), int) or not isinstance(connect.get("container_port"), int):
                errors.append(f"{item.get('name', UNKNOWN)} has invalid connect ports")
        requirements = item.get("requirements", {})
        for key in ("eula", "host_network", "gpu", "privileged", "docker_socket"):
            if key in requirements and not isinstance(requirements[key], bool):
                errors.append(f"{item.get('name', UNKNOWN)} requirements.{key} must be boolean")
        if not isinstance(item.get("data_paths", []), list):
            errors.append(f"{item.get('name', UNKNOWN)} data_paths must be a list")
        if item.get("replacement") and item["replacement"] not in {t["name"] for t in templates}:
            errors.append(f"{item.get('name', UNKNOWN)} replacement '{item['replacement']}' is not a template")
        if "variant_of" in item and (not isinstance(item["variant_of"], str) or not item["variant_of"]):
            errors.append(f"{item.get('name', UNKNOWN)} has an invalid variant_of")
    expected_variants = {t["name"]: t.get("variant_of") for t in templates}
    actual_variants = {m.get("name"): m.get("variant_of") for m in metadata}
    if expected_variants != actual_variants:
        errors.append("variant_of metadata mismatch")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate", action="store_true", help="regenerate metadata and documentation")
    args = parser.parse_args()
    templates = parse_templates(TEMPLATES.read_text(encoding="utf-8"))
    notes = load_notes()
    runtime_tests = load_runtime_tests()
    missing = missing_notes(templates, notes)
    if missing:
        print("ERROR: missing setup notes for: " + ", ".join(missing))
        print(f"Add them to {NOTES.name} keyed by the exact template name.")
        return 1
    generated = [metadata_for(template, notes, runtime_tests) for template in templates]
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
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
