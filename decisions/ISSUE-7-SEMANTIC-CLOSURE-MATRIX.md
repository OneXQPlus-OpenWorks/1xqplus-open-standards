# Issue #7 Semantic Closure Matrix

**Status:** Execution control document; no finding is declared closed by this matrix alone.
**Baseline:** PR #6 integration branch head `d66c4e71c31c82d09c3c35448b0676d937d0b98c`.
**Target:** Draft 0.1.0 profiles only.
**Rule:** A finding closes only when the normative decision, implementation location, positive/negative/boundary vectors, exact source provenance, passing exact-head CI, and independent review evidence are linked.

| ID | Finding | Current decision | Remaining implementation evidence | Closure state |
|---|---|---|---|---|
| OW-07-01 | Capability version alias | `version` canonical; `contractVersion` not an alias | Scan all specs/examples; add explicit rejection vector; run reference and cross-validator checks | Open |
| OW-07-02 | Remote schema/reference resolution | Offline by default; no implicit network fetch; bounded local refs | Prove network-disabled validation; test remote ref, local allowlist, depth/size/node/reference boundaries | Open |
| OW-07-03 | Extension semantics | Extensions inert; unknown non-critical may be preserved within limits; unknown critical fails closed | Define shared namespaced envelope; test oversized/deep values and unknown critical behavior | Open |
| OW-07-04 | Workflow graph semantics | Unique step IDs; valid dependencies; no self-edge/cycle/duplicate dependency; retries >1 require idempotent declaration | Implement semantic graph validator and deterministic positive/negative/boundary vectors | Open |
| OW-07-05 | Workflow runtime states | Excluded from 0.1.0 workflow-definition schema | Ensure examples/spec text cannot be mistaken for a normative runtime state machine; separate profile proposal if needed | Open |
| OW-07-06 | MCP baseline and role/transport | Baseline recorded as 2026-07-28; role and transport are independent; auth not inferred | Verify against exact official release artifacts; schema/vector matrix for role, stdio/HTTP, endpoint and old-version rejection | Open |
| OW-07-07 | Agent identity | No bespoke credential format; no trust or authorization inference | Compare established credential/proof profiles; document issuer, audience, status, key rotation, privacy and delegation threat analysis; independent review | Blocked |
| OW-07-08 | Digital Worker mapping | Descriptive envelope only; A2A/WWA mappings are not equivalence claims | Pin immutable WWA commit/tag; validate all upstream licenses; add executable fixture checks and independently maintained consumer reproduction | Blocked |
| OW-07-09 | Adversarial validation | Python adversarial suite exists | Verify each case maps to a normative requirement; add missing boundary vectors; publish exact schema/vector/test hashes and runtime versions | Open |
| OW-07-10 | Independent implementation | Internal CI is not independent evidence | Obtain at least one independently authored consumer implementation/test report against an exact commit; record reviewer independence/conflicts | Blocked |

## Required evidence packet per finding

Each finding must link:
1. Decision record section and normative MUST/MUST NOT wording.
2. Exact schema/spec path and immutable blob SHA.
3. Test vector IDs with expected pass/fail and boundary values.
4. Validator/runtime versions and exact commit SHA.
5. Exact CI run URL and job result.
6. Independent reviewer finding or explicit unresolved blocker.

## Release gate

- All five profiles remain Draft 0.1.0.
- Issue #7 remains open until every blocking row has evidence and independent review.
- A2A/WWA conversion MUST fail closed if a required target field cannot be derived from source evidence.
- No endpoint, trust score, operational status, credential proof, authorization grant or permission may be fabricated.
- No certification, broad interoperability or third-party compatibility claim may be made from schema CI alone.

## Immediate work order

1. Implement OW-07-01, OW-07-04 and OW-07-05 as bounded reference tests/docs.
2. Complete OW-07-02 and OW-07-03 with offline/boundary tests.
3. Pin WWA immutable upstream provenance before changing mapping disposition.
4. Keep OW-07-07 and OW-07-10 blocked pending standards/security and independent review.
5. Refresh all evidence on the final exact head before requesting review.
