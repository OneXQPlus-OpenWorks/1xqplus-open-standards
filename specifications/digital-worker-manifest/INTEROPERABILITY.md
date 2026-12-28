# Digital Worker Manifest — Interoperability Evidence

**Status:** Independent implementation pilot open; external evidence pending  
**Applies to:** Experimental manifest profile 0.1.0

## Purpose

This record tracks whether implementations maintained independently can interpret the same schema and produce the expected results for the published test vectors.

The Python helper in this repository is the reference implementation. A second command, wrapper, or port maintained in this same repository does not by itself qualify as an independently maintained implementation.

## Published pilot package

- [Independent implementation guide](IMPLEMENTATION-GUIDE.md)
- [Machine-readable vector catalogue](conformance/0.1.0/test-vectors.json)
- [Machine-readable report template](conformance/0.1.0/implementation-report-template.json)
- Seven vectors: two positive and five negative.
- Exact schema and vector Git blob SHAs are recorded in the catalogue.

## Minimum evidence for an independent implementation

A submission must identify:

1. The independently maintained project and public source location.
2. The implementation language, validator/library, and exact version.
3. The runtime version and operating environment.
4. The exact schema commit and schema Git blob SHA used.
5. The exact test-vector set and command or reproducible invocation.
6. Expected and actual results for every vector.
7. A CI run, reproducible local log, or other reviewable execution evidence.
8. Known deviations, unsupported JSON Schema features, and limitations.

The implementation must validate against the published schema rather than reimplementing only selected field checks.

## Acceptance criteria

- Both positive vectors are accepted.
- All five negative vectors are rejected.
- URI format validation is enabled and rejects the invalid issuer URI vector.
- Results are reproducible from documented instructions.
- Differences are investigated and recorded; unexplained differences block an interoperability claim.

## Evidence register

| Implementation | Maintainer/project independence | Version and runtime | Vector results | Evidence | Status |
|---|---|---|---|---|---|
| Repository Python reference helper | Same repository | Python 3.12; jsonschema 4.23.0 with format-nongpl extra | 13/13 repository tests pass | GitHub Actions Runs #12 and #13 on commit `940002a56bbbdf513e8ce8c4664861854ea846da` | Reference only |
| Independent implementation #2 | Not yet submitted | — | — | — | Pending |
| Independent implementation #3 | Not yet submitted | — | — | — | Optional |

## Candidate tools (not yet tested for this profile)

- Ajv (JavaScript/TypeScript): candidate independent validator; URI format assertion must be enabled.
- Bowtie: external meta-validator for coordinating implementations; not itself a validator implementation.

Candidate status is not evidence. No maintainer of these projects has endorsed or submitted results for this draft.

## Current conclusion

Cross-implementation interoperability has **not** yet been demonstrated. The pilot package is prepared, but the draft must not be described as stable, certified, or interoperable across independent implementations until at least one separately maintained implementation submits a complete report and maintainers review all results.
