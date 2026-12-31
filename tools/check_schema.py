#!/usr/bin/env python3
"""Validate templates.yaml (structure) and templates.metadata.yaml against the JSON schema.

Requires pyyaml and jsonschema (installed by CI):

    python tools/check_schema.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates.yaml"
METADATA = ROOT / "templates.metadata.yaml"
SCHEMA = ROOT / "templates.metadata.schema.yaml"

SUMMARY_SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "required": ["name", "description", "category", "image", "container_name", "website", "compose"],
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "description": {"type": "string"},
            "category": {"type": "string", "minLength": 1},
            "image": {"type": "string", "minLength": 1},
            "container_name": {"type": "string", "minLength": 1},
            "website": {"type": "string", "minLength": 1},
            "compose": {"type": "string", "minLength": 1},
            "variant_of": {"type": "string", "minLength": 1},
        },
        "additionalProperties": False,
    },
}


def main() -> int:
    templates = yaml.safe_load(TEMPLATES.read_text(encoding="utf-8"))
    metadata = json.loads(METADATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))

    failures = []
    try:
        jsonschema.validate(templates, SUMMARY_SCHEMA)
        print("OK: templates.yaml satisfies the summary schema")
    except jsonschema.ValidationError as error:
        failures.append(f"templates.yaml: {error.message} at {list(error.absolute_path)}")
    try:
        jsonschema.validate(metadata, schema)
        print("OK: templates.metadata.yaml satisfies the metadata schema")
    except jsonschema.ValidationError as error:
        failures.append(f"templates.metadata.yaml: {error.message} at {list(error.absolute_path)}")

    for failure in failures:
        print(f"ERROR: {failure}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
