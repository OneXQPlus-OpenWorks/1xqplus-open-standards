import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import {
  registerSchema,
  setShouldValidateFormat,
  validate
} from "@hyperjump/json-schema/draft-2020-12";
import "@hyperjump/json-schema/formats";

const readJson = (path) => JSON.parse(readFileSync(path, "utf8"));
const gitBlobSha = (path) => {
  const content = readFileSync(path);
  return createHash("sha1").update(`blob ${content.length}\\0`).update(content).digest("hex");
};

const cataloguePath = "specifications/digital-worker-manifest/conformance/0.1.0/test-vectors.json";
const catalogue = readJson(cataloguePath);
const schemaPath = catalogue.schema.path;
const schema = readJson(schemaPath);
const schemaUri = schema.$id;

if (schema.$schema !== "https://json-schema.org/draft/2020-12/schema") {
  throw new Error("Schema dialect is not Draft 2020-12");
}
if (!schemaUri) throw new Error("Schema must declare $id");
if (gitBlobSha(schemaPath) !== catalogue.schema.gitBlobSha) {
  throw new Error("Schema Git blob SHA does not match the published catalogue");
}

registerSchema(schema, schemaUri);
setShouldValidateFormat(true);

const results = [];
for (const vector of catalogue.vectors) {
  const instance = readJson(vector.path);
  const output = await validate(schemaUri, instance);
  const blobSha = gitBlobSha(vector.path);
  const passed = output.valid === vector.expectedValid && blobSha === vector.gitBlobSha;
  const result = {
    id: vector.id,
    expectedValid: vector.expectedValid,
    actualValid: output.valid,
    blobShaMatches: blobSha === vector.gitBlobSha,
    passed
  };
  results.push(result);
  if (!passed) console.error(JSON.stringify(result, null, 2));
}

const summary = {
  validator: "Hyperjump JSON Schema",
  validatorVersion: "1.18.1",
  runtime: process.version,
  dialect: schema.$schema,
  formatAssertion: "enabled",
  total: results.length,
  passed: results.filter((result) => result.passed).length,
  failed: results.filter((result) => !result.passed).length,
  results
};
console.log(JSON.stringify(summary, null, 2));
if (summary.failed > 0) process.exit(1);
