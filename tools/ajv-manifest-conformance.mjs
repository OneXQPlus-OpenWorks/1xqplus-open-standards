import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import Ajv2020 from "ajv/dist/2020.js";
import addFormats from "ajv-formats";

const readJson = (path) => JSON.parse(readFileSync(path, "utf8"));
const gitBlobSha = (path) => {
  const content = readFileSync(path);
  return createHash("sha1").update(`blob ${content.length}\0`).update(content).digest("hex");
};

const cataloguePath = "specifications/digital-worker-manifest/conformance/0.1.0/test-vectors.json";
const catalogue = readJson(cataloguePath);
const schemaPath = catalogue.schema.path;
const schema = readJson(schemaPath);

if (schema.$schema !== "https://json-schema.org/draft/2020-12/schema") {
  throw new Error("Schema dialect is not Draft 2020-12");
}
if (gitBlobSha(schemaPath) !== catalogue.schema.gitBlobSha) {
  throw new Error("Schema Git blob SHA does not match the published catalogue");
}

const ajv = new Ajv2020({ allErrors: true, strict: true, validateFormats: true });
addFormats(ajv, ["uri"]);
const validate = ajv.compile(schema);

const results = [];
for (const vector of catalogue.vectors) {
  const actualValid = Boolean(validate(readJson(vector.path)));
  const blobSha = gitBlobSha(vector.path);
  const passed = actualValid === vector.expectedValid && blobSha === vector.gitBlobSha;
  results.push({
    id: vector.id,
    expectedValid: vector.expectedValid,
    actualValid,
    blobShaMatches: blobSha === vector.gitBlobSha,
    passed,
    errors: validate.errors ?? []
  });
  if (!passed) {
    console.error(JSON.stringify(results.at(-1), null, 2));
  }
}

const summary = {
  validator: "Ajv",
  validatorVersion: "8.21.0",
  formatPlugin: "ajv-formats@3.0.1",
  dialect: schema.$schema,
  formatAssertion: "uri enabled",
  total: results.length,
  passed: results.filter((item) => item.passed).length,
  failed: results.filter((item) => !item.passed).length,
  results
};
console.log(JSON.stringify(summary, null, 2));
if (summary.failed > 0) process.exit(1);
