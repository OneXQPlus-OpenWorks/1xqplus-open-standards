# External Validator Outreach Pack — Digital Worker Manifest 0.1.0

**Status:** Preparation only. No external maintainer has been contacted.
**Profile:** Experimental, non-normative Draft 2020-12.
**Evidence target:** All seven vectors in `specifications/digital-worker-manifest/conformance/0.1.0/test-vectors.json`.

## Purpose

Invite independently maintained JSON Schema validator projects to execute the published seven-vector profile and optionally submit reproducible evidence. This is not a certification, endorsement, or request to change another project's roadmap.

## Candidate shortlist (research only; not tested against this profile)

| Candidate | Public project | Draft 2020-12 evidence | Format assertion considerations | Priority |
|---|---|---|---|---|
| Hyperjump JSON Schema | https://github.com/hyperjump-io/json-schema | Project documents Draft 2020-12 support | Load `@hyperjump/json-schema/formats` and explicitly enable format validation with `setShouldValidateFormat(true)`; verify URI format behavior in the pilot | First |
| JSONSchemer (Ruby) | https://github.com/davishmcclurg/json_schemer | Project documentation and release metadata list Draft 2020-12 | Confirm the exact release's URI format assertion behavior and options before execution | Second |
| SchemaSafe | https://github.com/ExodusOSS/schemasafe | Project documents Draft 2020-12 support | URI format may require explicit custom-format configuration; do not assume default format behavior | Third |

These candidates are not endorsements. A support statement for a dialect does not prove that every profile keyword, format assertion, or test vector behaves as required.

## Acceptance protocol

1. Use the exact schema and seven vectors from the current PR head linked below.
2. Confirm Draft 2020-12 is selected explicitly.
3. Enable URI format assertion; annotation-only format handling is insufficient for this profile.
4. Record exact validator version, runtime version, operating system (optional), tested commit SHA, and command/configuration.
5. Report expected and actual outcomes for every vector ID.
6. Provide a public CI run or reproducible log.
7. Disclose unsupported features, deviations, and any custom configuration.
8. Do not submit credentials, customer data, or confidential implementation details.

A result is eligible for the evidence register only after maintainers can reproduce or independently inspect the complete report. A project merely listed here is not evidence.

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

**Send status:** Not sent. Obtain maintainer approval before contacting any external project or posting this invitation outside this repository.

## Evidence classification

- `RESEARCHED_CANDIDATE`: public documentation indicates relevant dialect support; no profile execution evidence.
- `EXECUTED_INTERNAL`: run by this repository's maintainers or CI; not an external report.
- `EXTERNAL_REPORT_RECEIVED`: report submitted by an independently maintained project.
- `REPRODUCED`: maintainers verified all seven outcomes and supporting evidence.
- `DISCREPANCY`: one or more expected outcomes differ; investigate before making compatibility claims.

## Current known evidence

- Internal Python reference runner: 14 automated tests passed in R1.3.3 CI.
- Internal Ajv cross-validator: seven of seven vectors passed in R1.3.3 CI.
- External implementation reports received: none.
- External interoperability claim: not established.

## References

- JSON Schema specification: https://json-schema.org/specification
- Hyperjump JSON Schema: https://github.com/hyperjump-io/json-schema
- Hyperjump format configuration: https://www.npmjs.com/package/@hyperjump/json-schema
- JSONSchemer: https://github.com/davishmcclurg/json_schemer
- SchemaSafe: https://github.com/ExodusOSS/schemasafe
- Public pilot issue: https://github.com/OneXQPlus-OpenWorks/1xqplus-open-standards/issues/2
