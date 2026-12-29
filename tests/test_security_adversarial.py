"""Adversarial, policy-level tests for untrusted OpenWorks profile documents.

These checks complement JSON Schema validators. They do not verify signatures,
issuer trust, authorization, runtime sandboxing, or cryptographic interoperability.
"""
import json
import unittest
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MAX_DOCUMENT_BYTES = 1_048_576
MAX_DEPTH = 32
MAX_NODES = 10_000
SECRET_KEYS = {
    "password", "secret", "client_secret", "access_token", "refresh_token",
    "private_key", "privatekey", "api_key", "apikey", "authorization",
}


def within_resource_limits(raw_document, value):
    return len(raw_document) <= MAX_DOCUMENT_BYTES and walk_limits(value)


def walk_limits(value):
    count = 0
    stack = [(value, 1)]
    while stack:
        node, depth = stack.pop()
        count += 1
        if depth > MAX_DEPTH or count > MAX_NODES:
            return False
        if isinstance(node, dict):
            stack.extend((child, depth + 1) for child in node.values())
        elif isinstance(node, list):
            stack.extend((child, depth + 1) for child in node)
    return True


def contains_secret_key(value):
    stack = [value]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            for key, child in node.items():
                normalized = str(key).replace("-", "_").lower()
                if normalized in SECRET_KEYS:
                    return True
                stack.append(child)
        elif isinstance(node, list):
            stack.extend(node)
    return False


def has_remote_refs(value):
    stack = [value]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            for key, child in node.items():
                if key in ("$ref", "$dynamicRef") and isinstance(child, str):
                    parts = urlsplit(child)
                    if parts.scheme or parts.netloc:
                        return True
                stack.append(child)
        elif isinstance(node, list):
            stack.extend(node)
    return False


def has_only_local_refs(schema_path, schema):
    """Reject network-capable refs; resolve relative refs only inside the repo."""
    stack = [schema]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            for key, child in node.items():
                if key in ("$ref", "$dynamicRef") and isinstance(child, str):
                    parts = urlsplit(child)
                    if parts.scheme or parts.netloc:
                        return False
                    if parts.path:
                        target = (schema_path.parent / parts.path).resolve()
                        if ROOT not in target.parents and target != ROOT:
                            return False
                        if not target.is_file():
                            return False
                stack.append(child)
        elif isinstance(node, list):
            stack.extend(node)
    return True


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def identity_temporal_semantics(instance):
    try:
        issued = parse_time(instance["issuedAt"])
        expires = parse_time(instance["expiresAt"])
        if issued >= expires:
            return False
        delegation = instance.get("delegation")
        if delegation:
            delegated_expiry = parse_time(delegation["expiresAt"])
            if delegated_expiry > expires:
                return False
        return True
    except (KeyError, TypeError, ValueError):
        return False


def workflow_graph_semantics(instance):
    steps = instance.get("steps")
    if not isinstance(steps, list):
        return False
    ids = [step.get("stepId") for step in steps if isinstance(step, dict)]
    if len(ids) != len(steps) or any(not isinstance(item, str) or not item for item in ids):
        return False
    if len(ids) != len(set(ids)):
        return False
    known = set(ids)
    graph = {}
    for step in steps:
        deps = step.get("dependsOn", [])
        if not isinstance(deps, list) or any(not isinstance(dep, str) for dep in deps):
            return False
        if len(deps) != len(set(deps)) or step["stepId"] in deps:
            return False
        if any(dep not in known for dep in deps):
            return False
        graph[step["stepId"]] = deps
    visiting, visited = set(), set()

    def visit(node):
        if node in visiting:
            return False
        if node in visited:
            return True
        visiting.add(node)
        if not all(visit(dep) for dep in graph[node]):
            return False
        visiting.remove(node)
        visited.add(node)
        return True

    return all(visit(node) for node in graph)


class ResourceBoundaryTests(unittest.TestCase):
    def test_document_size_limit_fails_closed(self):
        small = b'{"ok":true}'
        oversized = b"x" * (MAX_DOCUMENT_BYTES + 1)
        self.assertTrue(within_resource_limits(small, {"ok": True}))
        self.assertFalse(within_resource_limits(oversized, {"ok": True}))

    def test_depth_limit_fails_closed(self):
        shallow = {"a": {"b": 1}}
        deep = current = {}
        for _ in range(MAX_DEPTH + 1):
            current["next"] = {}
            current = current["next"]
        self.assertTrue(walk_limits(shallow))
        self.assertFalse(walk_limits(deep))

    def test_node_limit_fails_closed(self):
        self.assertTrue(walk_limits({"items": [1, 2, 3]}))
        self.assertFalse(walk_limits(list(range(MAX_NODES))))

    def test_secret_like_fields_rejected_by_policy(self):
        self.assertFalse(contains_secret_key({"description": "public metadata"}))
        self.assertTrue(contains_secret_key({"extensions": {"vendor.token": {"private_key": "REDACTED"}}}))

    def test_all_published_schemas_use_local_or_fragment_refs_only(self):
        schemas = list((ROOT / "specifications").rglob("*.schema.json"))
        schemas += [p for p in (ROOT / "specifications").rglob("schema.json") if p not in schemas]
        for path in schemas:
            schema = json.loads(path.read_text(encoding="utf-8"))
            self.assertTrue(has_only_local_refs(path, schema), f"unsafe or unresolved reference in {path}")

    def test_embedded_tool_and_capability_schemas_do_not_use_remote_refs(self):
        catalogues = list((ROOT / "specifications").rglob("test-vectors.json"))
        for path in catalogues:
            catalogue = json.loads(path.read_text(encoding="utf-8"))
            for vector in catalogue.get("vectors", []):
                self.assertFalse(
                    has_remote_refs(vector.get("instance", {})),
                    f"remote schema reference in {path}:{vector.get('id')}",
                )

    def test_published_manifest_examples_do_not_contain_secret_like_keys(self):
        candidates = list((ROOT / "specifications/digital-worker-manifest").rglob("*.json"))
        for path in candidates:
            document = json.loads(path.read_text(encoding="utf-8"))
            self.assertFalse(contains_secret_key(document), f"secret-like field in {path}")


class WorkflowSemanticTests(unittest.TestCase):
    def test_valid_dag(self):
        self.assertTrue(workflow_graph_semantics({"steps": [
            {"stepId": "a"}, {"stepId": "b", "dependsOn": ["a"]}
        ]}))

    def test_duplicate_ids_dangling_self_and_cycle_rejected(self):
        cases = [
            [{"stepId": "a"}, {"stepId": "a"}],
            [{"stepId": "a", "dependsOn": ["missing"]}],
            [{"stepId": "a", "dependsOn": ["a"]}],
            [{"stepId": "a", "dependsOn": ["b"]}, {"stepId": "b", "dependsOn": ["a"]}],
            [{"stepId": "a", "dependsOn": ["a", "a"]}],
        ]
        for steps in cases:
            self.assertFalse(workflow_graph_semantics({"steps": steps}))


class IdentityTemporalTests(unittest.TestCase):
    def test_validity_window_and_delegation_bounds(self):
        base = {
            "issuedAt": "2026-12-29T00:00:00Z",
            "expiresAt": "2027-01-01T00:00:00Z",
            "scope": ["read", "search"],
        }
        self.assertTrue(identity_temporal_semantics(base))
        expired_child = {**base, "delegation": {
            "expiresAt": "2027-01-02T00:00:00Z"
        }}
        self.assertFalse(identity_temporal_semantics(expired_child))
        reversed_window = {**base, "issuedAt": "2027-01-01T00:00:00Z"}
        self.assertFalse(identity_temporal_semantics(reversed_window))


if __name__ == "__main__":
    unittest.main(verbosity=2)
