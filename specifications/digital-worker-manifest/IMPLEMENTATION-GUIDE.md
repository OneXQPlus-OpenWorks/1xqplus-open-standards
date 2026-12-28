# Independent Implementation Pilot — Digital Worker Manifest 0.1.0

**Status:** Public contribution guide for an experimental draft  
**Cost:** No paid service or account is required  
**Purpose:** Collect reproducible validation results from independently maintained JSON Schema implementations.

## What is being tested

The target is the exact JSON Schema Draft 2020-12 artifact at:

`specifications/digital-worker-manifest/schema/manifest.schema.json`

The machine-readable vector catalogue is:

`specifications/digital-worker-manifest/conformance/0.1.0/test-vectors.json`

It identifies seven vectors and records each expected result and Git blob SHA. Use the schema and vector files from the same repository commit. Do not silently substitute a newer schema or edit the examples.

## Candidate validator projects

These are candidate tools, not endorsements and not evidence of a completed test:

- [Ajv](https://github.com/ajv-validator/ajv) — JavaScript/TypeScript JSON Schema validator. Use its Draft 2020-12 mode and enable URI format validation (for example, with the appropriate format plugin).
- [Bowtie](https://github.com/bowtie-json-schema/bowtie) — a meta-validator that coordinates existing validator implementations. It can be useful for repeatable multi-validator comparisons; it is not itself a replacement for the target schema validator.

Other independently maintained Draft 2020-12 implementations are welcome.

## Required procedure

1. Record the exact repository commit SHA used in `testedCommit`.
2. Load the schema file identified by the vector catalogue.
3. Enable Draft 2020-12 and URI format assertion. Do not disable format checks.
4. Validate every vector in the catalogue without modifying the schema or instance.
5. Compare each actual validity result with `expectedValid`.
6. Save the machine-readable report using [implementation-report-template.json](conformance/0.1.0/implementation-report-template.json).
7. Include a public CI run or reproducible execution log and disclose validator/runtime versions and limitations.
8. Keep the schema blob SHA, vector-catalogue blob SHA, and each individual vector blob SHA in the report unchanged from the tested commit.

A vector passes when `actualValid` equals `expectedValid`. All seven vectors must pass for a clean pilot result.

## Report fields and reproducibility

Report template version 1.1 records:
- `testedCommit`: exact repository commit containing the tested schema and vectors.
- `schema.gitBlobSha`: exact schema file identity.
- `testVectorCatalogue.gitBlobSha`: exact catalogue file identity.
- `results[].gitBlobSha`: exact identity of each tested vector file.
- `validationSettings.dialect` and `validationSettings.formatAssertions.uri`: explicit dialect and URI-format assertion settings.
- Validator/runtime versions, command/configuration, environment, CI/log evidence, and limitations.

Do not change the recorded SHA values to match a different commit without revalidating the complete seven-vector set.

## Report submission

Open a new issue in this repository using the **Independent implementation report** template, or submit a pull request that adds the completed report under:

`specifications/digital-worker-manifest/conformance/0.1.0/reports/`

Do not include secrets, private customer data, access tokens, or unpublished implementation details.

## Independence and review

A report is eligible as independent evidence only when the validator is maintained outside this repository and its implementation is not copied from the Python reference helper. A wrapper written in this repository does not qualify by itself.

Maintainers will verify:
- project ownership and maintenance independence;
- exact schema and vector identifiers;
- validator and runtime versions;
- all expected/actual results;
- reproducibility of the evidence;
- any unsupported keywords or format differences.

A successful report is evidence for this draft profile only. It is not certification, security assurance, endorsement, or proof of runtime safety, identity, trust, or authorization.
