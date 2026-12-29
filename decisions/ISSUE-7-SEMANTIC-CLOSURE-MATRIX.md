# Issue #7 Semantic Closure Matrix

**Status:** Evidence-tracking document; no finding is closed by this matrix alone.
**Baseline reviewed:** PR #6 integration branch head `d66c4e71c31c82d09c3c35448b0676d937d0b98c`.
**Target:** Draft 0.1.0 profiles only.
**Closure rule:** A finding closes only when normative decision, implementation, positive/negative/boundary vectors, exact source provenance, passing exact-head CI, and independent review evidence are all linked.

| ID | Finding | Decision / implementation evidence observed | Remaining evidence | State |
|---|---|---|---|---|
| OW-07-01 | Capability version alias | `version` is canonical. Vector `capability-contract-version-alias-invalid` rejects `contractVersion`. Vector blob SHA: `9bda8dab826aff2da4305148e126ba7b200511ab`. | Complete repository-wide scan of SPEC/examples/build notes; exact-head reference + cross-validator evidence; independent review. | Partial |
| OW-07-02 | Remote schema/reference resolution | Offline-by-default policy and local-reference-only test exist in D2 and `tests/test_security_adversarial.py` (blob SHA `76b81c4eb39e0b5a165852ad3bc31a26a0156fb8`). Resource limits are represented in policy-level tests. | Demonstrate the validator process cannot perform network fetches; prove local allowlist behavior and exact boundary values for byte/depth/node/reference limits; test adversarial embedded schemas at runtime. | Partial |
| OW-07-03 | Extension semantics | D3 declares extensions inert; unknown critical semantics fail closed. | Define one shared namespaced extension envelope and explicit criticality field before a portable implementation claim; add positive, negative, oversized/deep and unknown-critical vectors. | Open |
| OW-07-04 | Workflow graph semantics | DAG policy and reference semantic validator exist. Test vectors cover valid DAG, duplicate IDs, dangling dependency, self-dependency and cycle. Vector blob SHA: `2aaa99ff8f45b3f55ac0bf64bd7b2a21084cb1b2`; adversarial test blob SHA: `76b81c4eb39e0b5a165852ad3bc31a26a0156fb8`. | Add exact boundary/malformed-type cases; link the reference runner step and exact-head CI output; independently reproduce the semantic results. | Partial |
| OW-07-05 | Workflow runtime states | SPEC section 6 and D4 explicitly mark state labels illustrative and runtime transitions/cancellation/event ordering outside the 0.1.0 workflow-definition schema. | Independent review that no schema/example or downstream mapping treats the vocabulary as a normative state machine; separate profile only if runtime interoperability is later required. | Partial |
| OW-07-06 | MCP baseline and role/transport | D5 pins protocol baseline to `2026-07-28`; vectors reject `2025-11-25`, reject endpoint on stdio, and require HTTPS for Streamable HTTP. Vector blob SHA: `e7768b01721eeab9bed3d3194519c64ab907a866`. | Complete role × transport × endpoint compatibility matrix; exact-release review of auth/transport guidance; add missing role/transport and malformed tool-schema boundary cases; independent review. | Partial |
| OW-07-07 | Agent identity | D6 explicitly prohibits a bespoke credential format and treats current schema as experimental/non-normative. W3C VC 2.0 + JOSE/COSE is an evaluation direction only. | Select an established proof profile; complete issuer trust, audience, signature, status/revocation, key lifecycle, clock skew, privacy and delegation threat model; tests and independent security review. | Blocked |
| OW-07-08 | Digital Worker mapping | D7 and mapping research document distinguish OpenWorks manifest from A2A/WWA. A2A v1.0.1 is pinned; mapping fixtures and negative cases exist. Mapping document blob SHA: `878b541e3671ad2e34d1933eaa984916051911bf`. | WWA immutable upstream commit/tag and license provenance; independently maintained consumer implementation; field-by-field reproduction. No adapter or equivalence claim is established. | Blocked |
| OW-07-09 | Adversarial validation | Python suite covers document size/depth/node limits, local refs, secret-like keys, workflow graph semantics and identity time/delegation expiry. | Add exact limit-boundary acceptance tests, unknown-critical extension cases, audience/scope confusion, retry/idempotency duplicate-effect cases; map every case to normative requirements and publish runtime/hash evidence. | Partial |
| OW-07-10 | Independent implementation | Internal reference and three cross-validator suites have passed on PR #6 head; these are internal CI only. | Obtain independently authored consumer implementation/test report against an immutable commit; record reviewer independence/conflicts. | Blocked |

## Exact-head CI evidence currently recorded

The PR #6 head `d66c4e71c31c82d09c3c35448b0676d937d0b98c` had five successful internal Actions runs recorded in the Issue #7 timeline:

- Python reference, adversarial and mapping suite: run `52543637684`.
- Ajv: run `52543637566`.
- Hyperjump: run `52543637713`.
- JSONSchemer: run `52543637620`.
- DCO: run `52543637518`.

These results establish only the checks run at that exact commit. They do not establish external interoperability, identity proof, authorization, certification or independent review. Re-run and re-record all checks on the final reviewed head before requesting promotion.

## Separate repository-governance blocker — DCO

PR #9's DCO run `52546972211` failed on head `323ca2365b942dae8b1fb8b1d46b02ef666c6bfa`. The five DCO checker unit tests passed, but enforcement reported 39 commits after the published baseline without a matching `Signed-off-by` trailer, including inherited PR #6 integration history. This is a commit-governance failure, not a semantic test result. No history rewrite, force-push, fabricated sign-off or policy weakening was performed. Resolve this through an explicit, auditable governance decision; do not treat the DCO gate as passed.

## Release gate

- All five specifications remain Draft 0.1.0.
- Issue #7 remains open until all applicable findings have evidence and independent review.
- A2A/WWA conversion MUST fail closed when a required target field cannot be derived from source evidence.
- No endpoint, trust score, operational status, credential proof, authorization grant or permission may be fabricated.
- No certification, broad interoperability or third-party compatibility claim may be made from schema CI alone.

## Next work order

1. Complete the missing OW-07-02/03/06/09 boundary and adversarial cases.
2. Complete WWA immutable provenance and independent consumer reproduction.
3. Keep OW-07-07 and OW-07-10 blocked pending established-standard and independent review.
4. Resolve the DCO governance blocker without rewriting or fabricating historical sign-offs.
5. Refresh all evidence on the final exact head before requesting review.
