# Digital Worker Manifest — Draft Conformance Profile

**Status:** Experimental, non-normative  
**Profile version:** 0.1.0

## What this checks

The current conformance helper checks JSON parsing and structural validity against the 0.1.0 JSON Schema, including URI format checks.

It does not verify issuer identity, signatures, capability truthfulness, runtime behavior, safety, permission, or authorization.

## Test-vector catalogue

The authoritative machine-readable catalogue is [conformance/0.1.0/test-vectors.json](conformance/0.1.0/test-vectors.json). It records seven vectors, expected results, and Git blob SHAs so independent testers can identify the exact files used.

| Vector | Expected result | Purpose |
|---|---|---|
| `examples/valid/minimal.json` | Pass | Minimum required fields |
| `examples/valid/with-interfaces.json` | Pass | Interfaces, capability reference, compatibility and namespaced extension |
| `examples/invalid/missing-worker-id.json` | Fail | Required identifier absent |
| `examples/invalid/unknown-interface-direction.json` | Fail | Unsupported interface direction |
| `examples/invalid/unsupported-manifest-version.json` | Fail | Exact version mismatch |
| `examples/invalid/unqualified-extension-key.json` | Fail | Extension key lacks namespace |
| `examples/invalid/invalid-issuer-uri.json` | Fail | URI format constraint is violated |

The automated suite also checks the runner's documented exit code for an invalid schema and verifies the catalogue against the example files.

## Run the Python reference helper

Requires Python 3.12+ and `jsonschema[format-nongpl]==4.23.0`. The optional format validators are required because JSON Schema's `format` keyword is not fully enforced when the corresponding checker dependency is absent.

From the repository root:

```sh
python -m pip install "jsonschema[format-nongpl]==4.23.0"
python tools/manifest-conformance.py specifications/digital-worker-manifest/examples/valid/minimal.json
```

Validate multiple files in one invocation:

```sh
python tools/manifest-conformance.py specifications/digital-worker-manifest/examples/valid/*.json
```

A successful invocation exits with code 0. Invalid input exits with code 1. An invalid schema exits with code 2. Output is JSON so other tools can consume it.

## Independent implementation pilot

External implementers should follow [IMPLEMENTATION-GUIDE.md](IMPLEMENTATION-GUIDE.md) and submit a completed [report template](conformance/0.1.0/implementation-report-template.json). The guide describes candidate validators, expected test procedure, and evidence requirements.

The helper is a reference implementation, not proof of interoperability. See [INTEROPERABILITY.md](INTEROPERABILITY.md) for the evidence register and current status.
