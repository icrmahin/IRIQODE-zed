#!/usr/bin/env python3
"""Validate IRIQODE's Zed theme against Zed's published v0.2.0 schema."""

import json
import sys
import urllib.request
from pathlib import Path

from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parents[1]
THEME_PATH = ROOT / "themes" / "IRIQODE.json"
SCHEMA_URL = "https://zed.dev/schema/themes/v0.2.0.json"


def main() -> int:
    with THEME_PATH.open(encoding="utf-8") as file:
        theme = json.load(file)

    request = urllib.request.Request(
        SCHEMA_URL,
        headers={"User-Agent": "IRIQODE-Zed-Theme-Validator"},
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        schema = json.load(response)

    Draft7Validator.check_schema(schema)
    Draft7Validator(schema).validate(theme)

    assert theme["name"] == "IRIQODE"
    assert len(theme["themes"]) == 1
    assert theme["themes"][0]["name"] == "IRIQODE Dark"
    assert theme["themes"][0]["appearance"] == "dark"

    print("IRIQODE Zed theme passed JSON Schema validation.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:  # Surface validation details in CI.
        print(f"Theme validation failed: {error}", file=sys.stderr)
        raise
