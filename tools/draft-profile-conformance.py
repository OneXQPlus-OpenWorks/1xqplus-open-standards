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

def workflow_semantics(instance):
    steps = instance.get("steps", [])
    ids = [step.get("stepId") for step in steps]
    if any(not isinstance(step_id, str) for step_id in ids):
        return False
    if len(ids) != len(set(ids)):
        return False
    known = set(ids)
    graph = {}
    for step in steps:
        step_id = step["stepId"]
        dependencies = step.get("dependsOn", [])
        if len(dependencies) != len(set(dependencies)):
            return False
        if step_id in dependencies or any(dep not in known for dep in dependencies):
            return False
        graph[step_id] = dependencies

    visiting = set()
    visited = set()
    def visit(node):
        if node in visiting:
            return False
        if node in visited:
            return True
        visiting.add(node)
        for dependency in graph[node]:
            if not visit(dependency):
                return False
        visiting.remove(node)
        visited.add(node)
        return True

    return all(visit(node) for node in graph)

total = 0
failed = 0
semantic_total = 0
semantic_failed = 0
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

        if catalogue["profile"] == "workflow-interoperability" and "expectedSemanticValid" in vector:
            semantic_total += 1
            actual_semantic = workflow_semantics(vector["instance"]) if actual_valid else False
            semantic_passed = actual_semantic == vector["expectedSemanticValid"]
            if not semantic_passed:
                semantic_failed += 1
            print(json.dumps({
                "profile": catalogue["profile"],
                "id": vector["id"],
                "expectedSemanticValid": vector["expectedSemanticValid"],
                "actualSemanticValid": actual_semantic,
                "semanticPassed": semantic_passed
            }, sort_keys=True))

print(json.dumps({
    "validator": "python-jsonschema",
    "version": "4.23.0",
    "dialect": "Draft 2020-12",
    "formatAssertion": "FormatChecker enabled",
    "schemaVectors": {"total": total, "passed": total - failed, "failed": failed},
    "workflowSemanticVectors": {"total": semantic_total, "passed": semantic_total - semantic_failed, "failed": semantic_failed}
}, sort_keys=True))

sys.exit(1 if failed or semantic_failed else 0)
