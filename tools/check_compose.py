#!/usr/bin/env python3
"""Validate every embedded Compose document in templates.yaml.

Requires the docker CLI (the daemon is not needed for `docker compose config`).

    python tools/check_compose.py
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates.yaml"


def iter_compose(text: str):
    """Yield (template name, dedented compose document) pairs."""
    for block in re.split(r"(?m)^- name: ", text)[1:]:
        lines = block.splitlines()
        name = lines[0].strip()
        try:
            compose_at = next(i for i, line in enumerate(lines) if line == "  compose: |")
        except StopIteration:
            yield name, None
            continue
        body = [line[4:] if line.startswith("    ") else line for line in lines[compose_at + 1 :]]
        yield name, "\n".join(body).rstrip() + "\n"


def main() -> int:
    if not shutil.which("docker"):
        print("ERROR: docker CLI not found")
        return 1
    checked = 0
    failures = []
    for name, compose in iter_compose(TEMPLATES.read_text(encoding="utf-8")):
        checked += 1
        if compose is None:
            failures.append((name, "missing compose block"))
            continue
        result = subprocess.run(
            ["docker", "compose", "-f", "-", "config", "-q"],
            input=compose,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if result.returncode != 0:
            detail = (result.stderr or result.stdout).strip().splitlines()
            failures.append((name, detail[0] if detail else "invalid compose"))
    for name, error in failures:
        print(f"ERROR: {name}: {error}")
    if failures:
        print(f"FAILED: {len(failures)} of {checked} Compose documents are invalid")
        return 1
    print(f"OK: all {checked} Compose documents parse")
    return 0


if __name__ == "__main__":
    sys.exit(main())
