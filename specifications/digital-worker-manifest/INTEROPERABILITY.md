# Digital Worker Manifest — Interoperability Evidence

**Status:** Internal cross-validator check added; external independent submission pending  
**Applies to:** Experimental manifest profile 0.1.0

## Purpose

This record tracks whether implementations maintained independently can interpret the same schema and produce the expected results for the published test vectors.

The Python helper in this repository is the reference implementation. A second command, wrapper, or port maintained in this same repository does not by itself qualify as an independently submitted implementation report.

## Published pilot package

- [Independent implementation guide](IMPLEMENTATION-GUIDE.md)
- [Machine-readable vector catalogue](conformance/0.1.0/test-vectors.json)
- [Machine-readable report template](conformance/0.1.0/implementation-report-template.json)
- Seven vectors: two positive and five negative.
- Exact schema and vector Git blob SHAs are recorded in the catalogue.

## Minimum evidence for an external independent implementation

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
| Repository Python reference helper | Same repository | Python 3.12; jsonschema 4.23.0 with format-nongpl extra | 14/14 automated tests pass | GitHub Actions Runs #20 (push) and #21 (pull_request) on commit `f9b9daf2e404d005a23108c1d31794df998d3592` | Reference only |
| Ajv cross-validator workflow | Validator maintained externally; test harness and orchestration are in this repository | Ajv 8.21.0; ajv-formats 3.0.1; Node.js 22.24.0 | 7/7 vectors pass; all schema/vector blob SHA checks match; URI format negative vector rejected | GitHub Actions Runs #5 (push) and #6 (pull_request) on commit `f9b9daf2e404d005a23108c1d31794df998d3592`; [push run](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52319585032); [PR run](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52319594521) | Internal cross-check only; not an external submission |
| External implementation report #1 | Not yet submitted | — | — | — | Pending |
| External implementation report #2 | Not yet submitted | — | — | — | Optional |

## Validator notes

- Ajv supports Draft 2020-12 through its dedicated 2020 implementation entry point. URI format assertion is supplied by the separately version-pinned `ajv-formats` plugin.
- The repository workflow is an internal cross-validator check using an independently maintained validator package. Runs #5 and #6 each passed all seven vectors, confirmed every published schema/vector Git blob SHA, and rejected the invalid URI vector. This is useful corroborating evidence, but it is not a report submitted by an external project maintainer and does not satisfy the external-submission criterion.
- Bowtie is a meta-validator for coordinating implementations; it is not itself a validator implementation.

## Current conclusion

Cross-implementation interoperability has **not** yet been demonstrated through an external independent submission. The internal Ajv cross-check is supplementary evidence only. The draft must not be described as stable, certified, or externally interoperable until a separately maintained implementation submits a complete report and maintainers review all results.
