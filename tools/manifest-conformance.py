#!/usr/bin/env python3
"""Validate Digital Worker Manifest JSON files against the draft schema.

This is a structural conformance helper for the experimental 0.1.0 draft.
It does not establish identity, trust, safety, or authorization.
"""
import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "specifications/digital-worker-manifest/schema/manifest.schema.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="JSON manifest file(s) to validate")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA, help="Schema file")
    args = parser.parse_args()

    try:
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
    except Exception as exc:
        print(json.dumps({"status": "error", "kind": "schema", "message": str(exc)}))
        return 2

    results = []
    for path in args.files:
        try:
            instance = json.loads(path.read_text(encoding="utf-8"))
            errors = sorted(validator.iter_errors(instance), key=lambda error: list(map(str, error.path)))
            results.append({
                "file": str(path),
                "valid": not errors,
                "errors": [
                    {"path": "/" + "/".join(map(str, error.absolute_path)), "message": error.message}
                    for error in errors
                ],
            })
        except Exception as exc:
            results.append({
                "file": str(path),
                "valid": False,
                "errors": [{"path": "", "message": str(exc)}],
            })

    print(json.dumps({"schemaVersion": "0.1.0", "results": results}, indent=2))
    return 0 if all(result["valid"] for result in results) else 1


if __name__ == "__main__":
    sys.exit(main())
