"""Executable, fail-closed mapping-policy fixtures for the Draft 0.1.0 manifest.

These tests deliberately do not implement a protocol adapter. They prevent
unsupported or lossy mappings from being represented as interoperable output.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "specifications/digital-worker-manifest/mapping/0.1.0/mapping-fixtures.json"
MANIFEST = ROOT / "specifications/digital-worker-manifest/examples/valid/with-interfaces.json"
ALLOWED_CLASSIFICATIONS = {"direct", "derived", "lossy", "unsupported"}


class ManifestMappingPolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        cls.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_fixture_versions_and_source_provenance_are_pinned(self):
        sources = self.fixture["sources"]
        self.assertEqual(sources["openworksManifest"]["version"], "0.1.0")
        self.assertEqual(sources["a2a"]["releaseTag"], "v1.0.1")
        self.assertRegex(sources["a2a"]["commit"], r"^[0-9a-f]{40}$")
        self.assertRegex(sources["a2a"]["specificationBlobSha"], r"^[0-9a-f]{40}$")
        self.assertEqual(sources["worksWithAgents"]["manifestVersion"], "1.1.0")
        self.assertRegex(sources["worksWithAgents"]["contentBlobSha"], r"^[0-9a-f]{40}$")
        self.assertIn("immutable-commit-required", sources["worksWithAgents"]["status"])

    def test_all_classifications_are_explicit_and_disjoint_per_target(self):
        self.assertEqual(set(self.fixture["classifications"]), ALLOWED_CLASSIFICATIONS)
        for target in ("a2a", "worksWithAgents"):
            groups = self.fixture[target]
            flattened = [
                field
                for classification in ALLOWED_CLASSIFICATIONS
                for field in groups.get(classification, [])
            ]
            self.assertEqual(len(flattened), len(set(flattened)), target)

    def test_a2a_mapping_only_marks_present_source_fields(self):
        groups = self.fixture["a2a"]
        self.assertIn("name", groups["direct"])
        self.assertIn("description", groups["direct"])
        self.assertIn("capabilities[].id", groups["derived"])
        self.assertIn("workerId", groups["unsupported"])
        self.assertEqual(self.manifest["name"], "Report Builder")
        self.assertTrue(self.manifest["capabilities"])
        # A valid Agent Card cannot be synthesized from this manifest alone.
        self.assertEqual(
            self.fixture["expectedDisposition"]["a2a"],
            "blocked-incomplete-target-card",
        )
        self.assertTrue(groups["requiredTargetFieldsNotDerivable"])

    def test_works_with_agents_mapping_does_not_invent_endpoint_or_status(self):
        groups = self.fixture["worksWithAgents"]
        self.assertIn("workerId", groups["derived"])
        self.assertIn("interfaces", groups["unsupported"])
        self.assertIn("issuer", groups["unsupported"])
        self.assertTrue(groups["targetFieldsNotSafelyDerivable"])
        self.assertEqual(
            self.fixture["expectedDisposition"]["worksWithAgents"],
            "blocked-no-lossless-agent-id-endpoint-or-operational-state-mapping",
        )

    def test_negative_fixtures_forbid_fabricated_claims(self):
        cases = {item["id"]: item for item in self.fixture["negativeCases"]}
        self.assertEqual(
            set(cases),
            {"MAP-NEG-001", "MAP-NEG-002", "MAP-NEG-003", "MAP-NEG-004"},
        )
        forbidden = {
            field
            for item in cases.values()
            for field in item["forbiddenTargetFields"]
        }
        self.assertTrue({"endpoint", "authorization", "trust_score", "proof"}.issubset(forbidden))

    def test_mapping_policy_never_promotes_capability_declaration_to_permission(self):
        capability_ids = [item["id"] for item in self.manifest["capabilities"]]
        self.assertTrue(capability_ids)
        self.assertNotIn("authorization", self.manifest)
        self.assertNotIn("permissions", self.manifest)
        self.assertNotIn("grants", self.manifest)

    def test_mapping_policy_never_claims_issuer_verification_or_runtime_health(self):
        self.assertIn("issuer", self.manifest)
        self.assertNotIn("verifiedIssuer", self.manifest)
        self.assertNotIn("status", self.manifest)
        self.assertNotIn("trust_score", self.manifest)
        self.assertNotIn("heartbeat", self.manifest)


if __name__ == "__main__":
    unittest.main(verbosity=2)
