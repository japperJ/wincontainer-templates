#!/usr/bin/env python3
"""Report duplicate templates and host-port collisions.

Fails when:
- the metadata contract has errors (duplicates, join mismatch, ...), or
- a template introduces a host-port collision that is not in port-baseline.json.

Near-duplicate names are reported as warnings only.

    python tools/catalog_report.py [--update-baseline]
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "tools" / "port-baseline.json"
METADATA = ROOT / "templates.metadata.yaml"
SCHEMA = ROOT / "templates.metadata.schema.yaml"
TEMPLATES = ROOT / "templates.yaml"
VALIDATOR = ROOT / "tools" / "validate_templates_metadata.py"

spec = importlib.util.spec_from_file_location("validate_templates_metadata", VALIDATOR)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


def host_ports(templates: list[dict]) -> dict[int, set[str]]:
    ports: dict[int, set[str]] = {}
    for template in templates:
        for config in template["services"].values():
            for mapping in config["ports"]:
                match = re.match(r"^(\d+):", str(mapping))
                if match:
                    ports.setdefault(int(match.group(1)), set()).add(template["name"])
    return ports


def near_duplicates(templates: list[dict], threshold: float = 0.85) -> list[tuple[str, str, float]]:
    names = [t["name"] for t in templates]
    found = []
    for index, first in enumerate(names):
        for second in names[index + 1 :]:
            ratio = SequenceMatcher(None, first.lower(), second.lower()).ratio()
            if ratio >= threshold:
                found.append((first, second, round(ratio, 2)))
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--update-baseline", action="store_true", help="rewrite port-baseline.json from the current catalog")
    args = parser.parse_args()

    templates = validator.parse_templates(TEMPLATES.read_text(encoding="utf-8"))
    metadata = json.loads(METADATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))

    errors = validator.validate(metadata, templates, schema)
    ports = host_ports(templates)
    collisions = {str(port): sorted(names) for port, names in sorted(ports.items()) if len(names) > 1}

    if args.update_baseline:
        BASELINE.write_text(json.dumps(collisions, indent=2) + "\n", encoding="utf-8")
        print(f"OK: wrote {BASELINE.relative_to(ROOT)} with {len(collisions)} colliding ports")

    baseline = json.loads(BASELINE.read_text(encoding="utf-8")) if BASELINE.exists() else {}
    new_collisions = []
    for port, names in collisions.items():
        known = set(baseline.get(port, []))
        added = sorted(set(names) - known)
        if added:
            new_collisions.append(f"port {port}: {', '.join(added)} (already used by {', '.join(sorted(known)) or 'nothing'})")

    print(f"templates: {len(templates)}")
    print("duplicate/near-duplicate names:")
    near = near_duplicates(templates)
    for first, second, ratio in near:
        print(f"  warning: '{first}' ~ '{second}' ({ratio})")
    if not near:
        print("  none")

    print("host-port collisions:")
    if collisions:
        for port, names in collisions.items():
            print(f"  {port}: {len(names)} -> {', '.join(names)}")
    else:
        print("  none")

    stale = sorted(set(baseline) - set(collisions))
    if stale:
        print(f"note: baseline ports no longer colliding (run --update-baseline): {', '.join(stale)}")

    for error in errors:
        print(f"ERROR: {error}")
    for collision in new_collisions:
        print(f"ERROR: new host-port collision: {collision}")
    if errors or new_collisions:
        return 1
    print("OK: no duplicate templates and no new host-port collisions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
