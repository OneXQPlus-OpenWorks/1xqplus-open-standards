import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import Ajv2020 from "ajv/dist/2020.js";
import addFormats from "ajv-formats";

const profiles = [
  "specifications/agent-capability-contract/conformance/0.1.0/test-vectors.json",
  "specifications/workflow-interoperability/conformance/0.1.0/test-vectors.json",
  "specifications/mcp-integration-contract/conformance/0.1.0/test-vectors.json",
  "specifications/agent-identity-interoperability/conformance/0.1.0/test-vectors.json"
];
const readJson = (path) => JSON.parse(readFileSync(path, "utf8"));
const ajv = new Ajv2020({ allErrors: true, strict: true, validateFormats: true });
addFormats(ajv);
let failed = 0;
let total = 0;

for (const cataloguePath of profiles) {
  const catalogue = readJson(cataloguePath);
  const schemaPath = resolve(dirname(cataloguePath), catalogue.schema);
  const schema = readJson(schemaPath);
  if (schema.$schema !== "https://json-schema.org/draft/2020-12/schema" || !schema.$id) {
    throw new Error(`Invalid Draft 2020-12 schema metadata: ${schemaPath}`);
  }
  const validate = ajv.compile(schema);
  for (const vector of catalogue.vectors) {
    total++;
    const actualValid = Boolean(validate(vector.instance));
    const passed = actualValid === vector.expectedValid;
    if (!passed) failed++;
    console.log(JSON.stringify({ profile: catalogue.profile, id: vector.id, expectedValid: vector.expectedValid, actualValid, passed, errors: validate.errors ?? [] }));
  }
}
console.log(JSON.stringify({ validator: "Ajv", version: "8.21.0", dialect: "Draft 2020-12", formatAssertion: "ajv-formats enabled", total, passed: total - failed, failed }));
if (failed > 0) process.exit(1);
