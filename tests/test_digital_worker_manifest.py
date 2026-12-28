import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "specifications/digital-worker-manifest/schema/manifest.schema.json"
VALID_DIR = ROOT / "specifications/digital-worker-manifest/examples/valid"
INVALID_DIR = ROOT / "specifications/digital-worker-manifest/examples/invalid"


class DigitalWorkerManifestSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(
            cls.schema, format_checker=FormatChecker()
        )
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


if __name__ == "__main__":
    unittest.main()
