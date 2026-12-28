import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "specifications/digital-worker-manifest/schema/manifest.schema.json"
VALID_DIR = ROOT / "specifications/digital-worker-manifest/examples/valid"
INVALID_DIR = ROOT / "specifications/digital-worker-manifest/examples/invalid"
RUNNER = ROOT / "tools/manifest-conformance.py"
VECTOR_CATALOG = ROOT / "specifications/digital-worker-manifest/conformance/0.1.0/test-vectors.json"


class DigitalWorkerManifestSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FormatChecker())
        cls.valid_examples = {
            path.name: json.loads(path.read_text(encoding="utf-8"))
            for path in sorted(VALID_DIR.glob("*.json"))
        }

    def test_all_valid_examples_pass(self):
        self.assertGreater(len(self.valid_examples), 0, "At least one valid example is required")
        for name, document in self.valid_examples.items():
            with self.subTest(example=name):
                self.assertEqual(list(self.validator.iter_errors(document)), [])

    def test_all_invalid_examples_fail(self):
        examples = sorted(INVALID_DIR.glob("*.json"))
        self.assertGreater(len(examples), 0, "At least one invalid example is required")
        for path in examples:
            with self.subTest(example=path.name):
                document = json.loads(path.read_text(encoding="utf-8"))
                self.assertNotEqual(list(self.validator.iter_errors(document)), [])

    def test_schema_is_explicitly_draft_version(self):
        self.assertEqual(self.schema["properties"]["manifestVersion"]["const"], "0.1.0")

    def test_unsupported_manifest_version_is_rejected(self):
        document = copy.deepcopy(next(iter(self.valid_examples.values())))
        document["manifestVersion"] = "0.2.0"
        self.assertNotEqual(list(self.validator.iter_errors(document)), [])

    def test_unqualified_extension_key_is_rejected(self):
        document = copy.deepcopy(next(iter(self.valid_examples.values())))
        document["extensions"] = {"custom": {"enabled": True}}
        self.assertNotEqual(list(self.validator.iter_errors(document)), [])

    def test_namespaced_extension_key_is_accepted(self):
        document = copy.deepcopy(next(iter(self.valid_examples.values())))
        document["extensions"] = {"example.org.profile": {"revision": 1}}
        self.assertEqual(list(self.validator.iter_errors(document)), [])

    def test_unknown_top_level_property_is_rejected(self):
        document = copy.deepcopy(next(iter(self.valid_examples.values())))
        document["unexpected"] = True
        self.assertNotEqual(list(self.validator.iter_errors(document)), [])

    def test_uri_format_is_enforced(self):
        document = json.loads((INVALID_DIR / "invalid-issuer-uri.json").read_text(encoding="utf-8"))
        errors = list(self.validator.iter_errors(document))
        self.assertTrue(any(error.validator == "format" for error in errors))

    def test_conformance_runner_accepts_valid_manifest(self):
        path = VALID_DIR / "minimal.json"
        result = subprocess.run(
            [sys.executable, str(RUNNER), str(path)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["results"][0]["valid"])

    def test_conformance_runner_rejects_invalid_manifest(self):
        path = INVALID_DIR / "missing-worker-id.json"
        result = subprocess.run(
            [sys.executable, str(RUNNER), str(path)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertFalse(report["results"][0]["valid"])

    def test_conformance_runner_rejects_invalid_uri_format(self):
        path = INVALID_DIR / "invalid-issuer-uri.json"
        result = subprocess.run(
            [sys.executable, str(RUNNER), str(path)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertFalse(report["results"][0]["valid"])

    def test_conformance_runner_accepts_multiple_valid_manifests(self):
        paths = sorted(VALID_DIR.glob("*.json"))
        result = subprocess.run(
            [sys.executable, str(RUNNER), *(str(path) for path in paths)],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(len(report["results"]), len(paths))
        self.assertTrue(all(item["valid"] for item in report["results"]))

    def test_conformance_runner_returns_two_for_invalid_schema(self):
        with tempfile.TemporaryDirectory() as directory:
            schema_path = Path(directory) / "invalid-schema.json"
            schema_path.write_text(json.dumps({"type": "not-a-json-schema-type"}), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(RUNNER), str(VALID_DIR / "minimal.json"),
                 "--schema", str(schema_path)],
                cwd=ROOT, capture_output=True, text=True, check=False,
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["status"], "error")
        self.assertEqual(report["kind"], "schema")

    def test_machine_readable_catalogue_matches_all_examples(self):
        catalogue = json.loads(VECTOR_CATALOG.read_text(encoding="utf-8"))
        self.assertEqual(catalogue["profileVersion"], "0.1.0")
        self.assertEqual(catalogue["schema"]["path"], str(SCHEMA_PATH.relative_to(ROOT)).replace("\\", "/"))
        vectors = catalogue["vectors"]
        self.assertEqual(len(vectors), 7)
        self.assertEqual(len({item["id"] for item in vectors}), len(vectors))
        catalogued_paths = {item["path"] for item in vectors}
        actual_paths = {
            str(path.relative_to(ROOT)).replace("\\", "/")
            for directory in (VALID_DIR, INVALID_DIR)
            for path in directory.glob("*.json")
        }
        self.assertEqual(catalogued_paths, actual_paths)
        for item in vectors:
            self.assertEqual(item["expectedValid"], "/valid/" in item["path"])


if __name__ == "__main__":
    unittest.main()
