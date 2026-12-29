import { readFileSync } from "node:fs";
import { registerSchema, setShouldValidateFormat, validate } from "@hyperjump/json-schema/draft-2020-12";
import "@hyperjump/json-schema/formats";

const profiles = [
  "specifications/agent-capability-contract/conformance/0.1.0/test-vectors.json",
  "specifications/workflow-interoperability/conformance/0.1.0/test-vectors.json",
  "specifications/mcp-integration-contract/conformance/0.1.0/test-vectors.json",
  "specifications/agent-identity-interoperability/conformance/0.1.0/test-vectors.json"
];
const readJson = (path) => JSON.parse(readFileSync(path, "utf8"));
setShouldValidateFormat(true);
let failed = 0;
let total = 0;
for (const cataloguePath of profiles) {
  const catalogue = readJson(cataloguePath);
  const schemaPath = cataloguePath.replace(/conformance\/0\.1\.0\/test-vectors\.json$/, "schema/" + catalogue.schema.split("/").pop());
  const schema = readJson(schemaPath);
  if (schema.$schema !== "https://json-schema.org/draft/2020-12/schema" || !schema.$id) {
    throw new Error(`Invalid schema metadata: ${schemaPath}`);
  }
  registerSchema(schema, schema.$id);
  for (const vector of catalogue.vectors) {
    total++;
    const output = await validate(schema.$id, vector.instance);
    const passed = output.valid === vector.expectedValid;
    if (!passed) failed++;
    console.log(JSON.stringify({ profile: catalogue.profile, id: vector.id, expectedValid: vector.expectedValid, actualValid: output.valid, passed }));
  }
}
console.log(JSON.stringify({ suite: "OpenWorks experimental draft profiles", total, passed: total - failed, failed }));
if (failed > 0) process.exit(1);
