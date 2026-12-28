# Digital Worker Manifest — Interoperability Evidence

**Status:** Pending independent implementation evidence  
**Applies to:** Experimental manifest profile 0.1.0

## Purpose

This record tracks whether implementations maintained independently can interpret the same manifest schema and produce the expected results for the published conformance vectors.

The Python helper in this repository is the reference implementation. A second command, wrapper, or port maintained in this same repository does not by itself qualify as an independently maintained implementation.

## Minimum evidence for an independent implementation

A submission should identify:

1. The independently maintained project and public source location.
2. The implementation language, validator/library, and exact version.
3. The manifest schema version and schema digest used.
4. The exact test-vector set and command or reproducible invocation.
5. The expected and actual result for every vector.
6. A CI run, reproducible local log, or other reviewable execution evidence.
7. Known deviations, unsupported JSON Schema features, and limitations.

The implementation must validate against the published schema rather than reimplementing only selected field checks.

## Acceptance criteria

- Every positive vector is accepted.
- Every negative vector is rejected.
- URI format validation is enabled and behaves as specified by the profile.
- Results are reproducible from documented instructions.
- Differences are investigated and recorded; unexplained differences block an interoperability claim.

## Evidence register

| Implementation | Maintainer/project independence | Version and runtime | Vector results | Evidence | Status |
|---|---|---|---|---|---|
| Repository Python reference helper | Same repository | Python 3.12; jsonschema 4.23.0 | Covered by repository CI | GitHub Actions R1.3 CI; extended R1.3.1 run pending | Reference only |
| Independent implementation #2 | Not yet submitted | — | — | — | Pending |

## Current conclusion

Cross-implementation interoperability has **not** yet been demonstrated. Do not describe this draft as stable, certified, or interoperable across independent implementations until the evidence register contains a reviewed second implementation and all acceptance criteria pass.
