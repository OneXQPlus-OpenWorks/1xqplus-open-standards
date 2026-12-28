# Digital Worker Manifest — Interoperability Evidence

**Status:** Three internal validator paths pass; external independent submission pending  
**Applies to:** Experimental manifest profile 0.1.0

## Purpose

This record tracks whether implementations can interpret the same schema and produce the expected results for the published test vectors.

The Python helper in this repository is the reference implementation. Ajv and JSONSchemer are independently maintained validator packages, but their runners and CI orchestration are maintained in this repository. Their successful runs are internal cross-validator evidence, not external maintainer submissions.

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

All six latest CI runs below were verified on PR head `868574b33af408c8c2d7220f887dc93bf2900cc4`.

| Implementation path | Validator/runtime | Results | Evidence | Classification |
|---|---|---|---|---|
| Python reference helper | jsonschema 4.23.0 with format-nongpl; Python 3.12 | 14/14 automated tests passed in both push and pull_request workflows | [Push Run #31](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325058217); [PR Run #32](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325063941) | Internal reference implementation |
| Ajv cross-validator | Ajv 8.21.0; ajv-formats 3.0.1; Node.js 22 | 7/7 vectors passed in both push and pull_request workflows; schema/vector blob SHA checks and URI-format assertion passed | [Push Run #16](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325058116); [PR Run #17](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325063952) | Internal cross-validator only |
| JSONSchemer cross-validator | JSONSchemer 2.5.0; Ruby 3.3.14 | 7/7 vectors passed in both push and pull_request workflows; schema/vector blob SHA checks and URI-format assertion passed | [Push Run #6](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325058097); [PR Run #7](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325064030) | Internal cross-validator only |
| External implementation report #1 | Not yet submitted | — | — | Pending |
| External implementation report #2 | Not yet submitted | — | — | Optional |

## Validator notes

- Ajv supports Draft 2020-12 through its dedicated 2020 implementation entry point. URI format assertion is supplied by the separately version-pinned `ajv-formats` plugin.
- JSONSchemer 2.5.0 supports Draft 2020-12 and exposes an explicit `format: true` option. The internal runner selects `JSONSchemer.draft202012`, enables format validation, and checks the exact Git blob SHAs before classifying each vector.
- The three successful paths provide useful internal corroboration across Python, JavaScript, and Ruby validator ecosystems. However, the Ajv and JSONSchemer runners were authored and executed by this repository's maintainers/CI; neither is an external submission from those projects.
- Bowtie is a meta-validator for coordinating implementations; it is not itself a validator implementation.

## Current conclusion

The seven-vector package currently passes through three internal validator paths: Python reference tests, Ajv, and JSONSchemer. This does **not** establish external independent interoperability. No separately maintained project has submitted a completed report or endorsement. The draft must not be described as stable, certified, or externally interoperable until an external implementation submits a complete report and maintainers review all results.


## Latest verification — PR head 79d2fd4fe3f2a7640203ae7216cd921d7cdcda49

Six fresh GitHub Actions runs completed successfully on the current head:

| Implementation path | Push | Pull request | Verified step |
|---|---|---|---|
| Python reference | [Run #38](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328764457) | [Run #39](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328778543) | Schema, test-vector and conformance-runner tests |
| Ajv | [Run #23](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328764576) | [Run #24](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328778748) | Seven-vector cross-validator |
| JSONSchemer | [Run #13](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328765386) | [Run #14](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328778649) | Seven-vector cross-validator |

All six jobs completed with conclusion `success`; the corresponding validation steps completed successfully. These are internal repository CI runs, not external implementation submissions.

Hyperjump Discussion #216 was checked live on 28 December 2026 and showed zero replies. No external report, endorsement, or independently reproduced implementation is recorded. External interoperability remains unproven.


## Additional verified CI snapshot — commit 57c493ce3b3ef33393ddd45156bf2855582b959f

Six push and pull_request workflows completed successfully on this commit:
- Python: [push #41](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330455589), [PR #42](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330460801); schema, test-vector, and conformance-runner test steps passed.
- Ajv: [push #26](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330455513), [PR #27](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330461024); seven-vector validation steps passed.
- JSONSchemer: [push #16](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330455516), [PR #17](https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330460849); seven-vector validation steps passed.

These are internal CI checks only. External maintainer response, independent report, and external reproduction remain absent.
