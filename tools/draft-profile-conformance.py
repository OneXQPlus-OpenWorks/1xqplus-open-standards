import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

PROFILES = [
    "specifications/agent-capability-contract/conformance/0.1.0/test-vectors.json",
    "specifications/workflow-interoperability/conformance/0.1.0/test-vectors.json",
    "specifications/mcp-integration-contract/conformance/0.1.0/test-vectors.json",
    "specifications/agent-identity-interoperability/conformance/0.1.0/test-vectors.json",
]

def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

total = 0
failed = 0
format_checker = FormatChecker()

for catalogue_name in PROFILES:
    catalogue_path = Path(catalogue_name)
    catalogue = read_json(catalogue_path)
    schema_path = (catalogue_path.parent / catalogue["schema"]).resolve()
    schema = read_json(schema_path)

    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema" or not schema.get("$id"):
        raise SystemExit(f"Invalid Draft 2020-12 schema metadata: {schema_path}")

    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=format_checker)

    for vector in catalogue["vectors"]:
        total += 1
        actual_valid = validator.is_valid(vector["instance"])
        passed = actual_valid == vector["expectedValid"]
        if not passed:
            failed += 1
        print(json.dumps({
            "profile": catalogue["profile"],
            "id": vector["id"],
            "expectedValid": vector["expectedValid"],
            "actualValid": actual_valid,
            "passed": passed
        }, sort_keys=True))

print(json.dumps({
    "validator": "python-jsonschema",
    "version": "4.23.0",
    "dialect": "Draft 2020-12",
    "formatAssertion": "FormatChecker enabled",
    "total": total,
    "passed": total - failed,
    "failed": failed
}, sort_keys=True))

sys.exit(1 if failed else 0)
