# External Validator Outreach Pack — Digital Worker Manifest 0.1.0

**Status:** One public invitation published; three internal validator paths pass; external report pending.
**Profile:** Experimental, non-normative Draft 2020-12.
**Evidence target:** All seven vectors in `specifications/digital-worker-manifest/conformance/0.1.0/test-vectors.json`.

## Purpose

Invite independently maintained JSON Schema validator projects to execute the published seven-vector profile and optionally submit reproducible evidence. This is not a certification, endorsement, or request to change another project's roadmap.

## Candidate shortlist (research only; not external test submissions)

| Candidate | Public project | Draft 2020-12 evidence | Format assertion considerations | Priority / status |
|---|---|---|---|---|
| Hyperjump JSON Schema | https://github.com/hyperjump-io/json-schema | Project documents Draft 2020-12 support | Load `@hyperjump/json-schema/formats` and explicitly enable format validation with `setShouldValidateFormat(true)`; verify URI format behavior in the pilot | First — invitation published; awaiting response |
| JSONSchemer (Ruby) | https://github.com/davishmcclurg/json_schemer | Project documentation and release metadata list Draft 2020-12 | `format: true` enables format validation; this repository's internal runner passed all seven vectors | Second — internal cross-check passed; external invitation not sent |
| SchemaSafe | https://github.com/ExodusOSS/schemasafe | Project documents Draft 2020-12 support | URI format may require explicit custom-format configuration; do not assume default format behavior | Third — research candidate; not tested against this profile |

These candidates are not endorsements. A support statement for a dialect does not prove that every profile keyword, format assertion, or test vector behaves as required.

## Acceptance protocol

1. Use the exact schema and seven vectors from the current PR head.
2. Confirm Draft 2020-12 is selected explicitly.
3. Enable URI format assertion; annotation-only format handling is insufficient for this profile.
4. Record exact validator version, runtime version, operating system (optional), tested commit SHA, and command/configuration.
5. Report expected and actual outcomes for every vector ID.
6. Provide a public CI run or reproducible log.
7. Disclose unsupported features, deviations, and any custom configuration.
8. Do not submit credentials, customer data, or confidential implementation details.

A result is eligible for the evidence register only after maintainers can reproduce or independently inspect the complete report. A project merely listed here or an internal runner is not an external report.

## Outreach log

| Date (UTC) | Project | Channel | Reference | Status |
|---|---|---|---|---|
| 2026-12-28 | Hyperjump JSON Schema | Public GitHub Discussion, General | https://github.com/hyperjump-io/json-schema/discussions/216 | Published by `OnE-XQ-Plus-open`; awaiting maintainer response; no reply recorded at latest check |

The invitation asks for an optional independent run of all seven vectors. Publication of an invitation is not a response, test execution, endorsement, or compatibility evidence.

## Suggested public invitation

> Hello,
>
> We maintain an experimental, non-normative JSON Schema profile for Digital Worker Manifest 0.1.0. Would your project be willing to independently run our seven public test vectors using Draft 2020-12 with URI format assertion enabled?
>
> The test package, exact schema/vector hashes, implementation guide, and report template are available in our public repository. We are seeking reproducible compatibility evidence only; this is not a certification or endorsement request, and no changes to your project are expected.
>
> If this is relevant, you may submit results through our public independent-implementation issue template. Participation is entirely optional.
>
> Thank you for considering it.

**Next external contact:** JSONSchemer (Ruby), only after the outreach content and target channel are reviewed. Do not send repeated or unsolicited follow-ups. Participation remains optional.

## Evidence classification

- `RESEARCHED_CANDIDATE`: public documentation indicates relevant dialect support; no profile execution evidence.
- `INVITATION_PUBLISHED`: public invitation is visible; no response or execution evidence implied.
- `EXECUTED_INTERNAL`: run by this repository's maintainers or CI; not an external report.
- `EXTERNAL_REPORT_RECEIVED`: report submitted by an independently maintained project.
- `REPRODUCED`: maintainers verified all seven outcomes and supporting evidence.
- `DISCREPANCY`: one or more expected outcomes differ; investigate before making compatibility claims.

## Current known evidence

Verified on PR head `868574b33af408c8c2d7220f887dc93bf2900cc4`:

- Internal Python reference workflow: push Run #31 and pull_request Run #32 passed all 14 automated tests.
- Internal Ajv cross-validator: push Run #16 and pull_request Run #17 passed all seven vectors.
- Internal JSONSchemer cross-validator: push Run #6 and pull_request Run #7 passed all seven vectors using JSONSchemer 2.5.0 / Ruby 3.3.14.
- All six latest GitHub Actions jobs completed successfully. The validator workflows checked the current schema/vector blob hashes and URI-format assertion.
- Run links:
  - Python push: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325058217
  - Python pull_request: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325063941
  - Ajv push: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325058116
  - Ajv pull_request: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325063952
  - JSONSchemer push: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325058097
  - JSONSchemer pull_request: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52325064030
- External outreach: one invitation published to Hyperjump Discussion #216; no maintainer response/report recorded at latest check.
- External implementation reports received: none.
- External interoperability claim: not established.

## References

- JSON Schema specification: https://json-schema.org/specification
- Hyperjump JSON Schema: https://github.com/hyperjump-io/json-schema
- Hyperjump format configuration: https://www.npmjs.com/package/@hyperjump/json-schema
- JSONSchemer: https://github.com/davishmcclurg/json_schemer
- SchemaSafe: https://github.com/ExodusOSS/schemasafe
- Public pilot issue: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/issues/2
- Hyperjump invitation: https://github.com/hyperjump-io/json-schema/discussions/216


## Latest verification — PR head 79d2fd4 (28 December 2026)

A fresh inspection of the current PR head found six successful workflow runs:

- Python reference validator: push Run #38 and pull_request Run #39. The schema, test-vector, and conformance-runner test step succeeded in both jobs.
- Ajv cross-validator: push Run #23 and pull_request Run #24. The seven-vector cross-validator step succeeded in both jobs.
- JSONSchemer cross-validator: push Run #13 and pull_request Run #14. The seven-vector cross-validator step succeeded in both jobs.

Run links:
- Python push: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328764457
- Python pull_request: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328778543
- Ajv push: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328764576
- Ajv pull_request: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328778748
- JSONSchemer push: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328765386
- JSONSchemer pull_request: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52328778649

These are internal CI checks. They do not count as an external report or independent reproduction. Hyperjump Discussion #216 still has zero replies.

## Additional verified CI snapshot — commit 57c493ce (28 December 2026)

Six successful internal workflows were verified on commit `57c493ce3b3ef33393ddd45156bf2855582b959f`:
- Python push Run #41: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330455589
- Python pull_request Run #42: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330460801
- Ajv push Run #26: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330455513
- Ajv pull_request Run #27: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330461024
- JSONSchemer push Run #16: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330455516
- JSONSchemer pull_request Run #17: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/actions/runs/52330460849

All six workflow jobs completed successfully. Python schema/test-vector/conformance test steps and Ajv/JSONSchemer seven-vector validation steps succeeded. These remain internal repository CI checks, not external reports or independent implementation evidence.
