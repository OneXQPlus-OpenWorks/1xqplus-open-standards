# Five-Specification Conformance Build Plan

**Status:** Draft implementation plan; all five specifications remain Draft  
**Baseline:** JSON Schema Draft 2020-12  
**Branch:** `work/openworks-integration-governance-r1`

## 1. Objective

Move the five existing conceptual drafts toward testable, interoperable profiles without prematurely declaring them stable. Each specification will have a versioned JSON Schema, valid and invalid examples, a machine-readable test-vector catalogue, a deterministic validator runner, and security/compatibility tests.

## 2. Shared conformance conventions

Each profile MUST publish:

- A unique schema `$id`, exact `$schema` dialect URI, and profile version.
- Explicit required fields, types, bounds, and controlled values where justified.
- A documented extension point; unknown critical semantics must not be silently accepted.
- Positive and negative examples with stable vector IDs and expected outcomes.
- Security tests for secrets, unsafe URLs/references, unbounded payloads, and authorization confusion as relevant.
- A conformance report recording tested commit, schema blob SHA, vector-catalogue blob SHA, validator/runtime versions, configuration, and per-vector outcomes.
- A statement that structural validation is not proof of identity, truthfulness, authorization, runtime safety, or certification.

The existing Digital Worker Manifest 0.1.0 profile is the reference pattern, not a source of assumptions that every other profile has identical fields.

## 3. Specification work packages

### WP-1 — Digital Worker Manifest 0.1.0

Existing:
- JSON Schema Draft 2020-12 schema.
- Seven vectors: two positive and five negative.
- Python, Ajv, and JSONSchemer internal validation paths.

Remaining:
- Review its mapping to A2A Agent Card and Works With Agents capability metadata.
- Review identifier and issuer semantics, extension handling, and compatibility policy.
- Add Hyperjump as an additional internal validator only after a pinned runner is tested.
- Keep all validation claims scoped to the exact schema and vectors.

### WP-2 — Agent Capability Contract 0.1.0

Proposed minimum model:
- `capabilityId`: namespaced stable identifier.
- `contractVersion`: explicit profile version.
- `title` and `description`.
- `inputSchema` and `outputSchema`: JSON Schema references or embedded schemas under a bounded policy.
- `preconditions`, `effects`, `risk`, and `errors`.
- Optional `evidence` references.

Required negative cases:
- Missing identifier/version.
- Invalid identifier or unsupported version.
- Missing input/output contract.
- Unknown risk/effect values where a controlled vocabulary is adopted.
- Embedded secret or credential.
- Invalid schema reference or unsupported external reference.

Design gate: align A2A skills and MCP tool schemas without asserting they are semantically identical.

### WP-3 — Workflow Interoperability 0.1.0

Proposed minimum model:
- Workflow ID, version, declared steps, unique step IDs, and dependency edges.
- Input/output contracts and capability references.
- Explicit timeout and retry policy.
- Idempotency declaration for retryable side effects.
- Cancellation and failure behavior.
- Human approval checkpoint metadata.
- Execution state vocabulary kept separate from the static workflow definition.

Required negative cases:
- Duplicate or missing step IDs.
- Dangling dependency references.
- Cycles where the selected profile forbids cycles.
- Invalid state or transition.
- Retry configured for a non-idempotent side effect without a safe key.
- Embedded secret or executable script where not allowed.

Design gate: choose graph and state-transition semantics before finalizing schema; do not invent engine-specific execution semantics.

### WP-4 — MCP Integration Contract 0.1.0

Proposed minimum model:
- Integration ID, publisher, contract version, exact MCP protocol version.
- Declared role (client, server, or both) and transport.
- Tool/resource/prompt metadata references.
- Input/output schema references where applicable.
- Authentication method identifier without secret material.
- Permission/scope description, side effects, operational limits, and error behavior.
- Provenance and security review metadata.

Required negative cases:
- Missing or unsupported MCP version.
- Invalid role/transport combination.
- Secret or token embedded in the contract.
- Missing tool input schema where the declared tool requires one.
- Unsafe or malformed endpoint reference.
- Claim that discovery or schema validity alone authorizes invocation.

Design gate: pin an MCP release and map only to its published semantics; never redefine MCP wire messages.

### WP-5 — Agent Identity Interoperability 0.1.0

Proposed minimum model:
- Subject, issuer, audience, credential type/profile, issuance and expiry.
- Verification-key reference and algorithm/profile identifier.
- Status/revocation reference where the chosen credential format supports it.
- Optional bounded delegation with subject, audience, purpose, scope, and expiry.
- Privacy and disclosure metadata where justified.

Required negative cases:
- Missing issuer, subject, or audience.
- Expired or invalid time interval.
- Unbounded delegation.
- Audience mismatch.
- Embedded private key or shared secret.
- Unsupported algorithm/profile.
- Missing status evidence where local policy requires it.

Design gate: select and profile an established credential standard before defining wire-level identity claims. A valid identity credential MUST NOT itself grant authorization.

## 4. Implementation sequence

1. Complete upstream mapping and version decisions.
2. Approve field semantics and threat model for each profile.
3. Author schema and examples for one profile at a time.
4. Add positive/negative vectors and deterministic tests.
5. Run Python reference validation and at least two distinct validator implementations where technically supported.
6. Verify schema/vector blob hashes and publish reproducible reports.
7. Obtain independent technical review before Candidate status.

## 5. Release gates

A specification cannot move from Draft to Review until its schema, examples, vector catalogue, security considerations, and compatibility notes are complete.

A specification cannot move from Review to Candidate until:
- no unresolved blocking review findings remain;
- all published vectors pass expected outcomes on at least two independent validator implementations where applicable;
- protocol/version mapping is explicit;
- security and privacy review is recorded;
- implementation report is reproducible.

Candidate is not Stable. Stable requires public review, maintainer decision, documented versioning and deprecation policy, and release approval.

## 6. Non-goals

- No claim of A2A, MCP, JSON Schema, or Works With Agents endorsement.
- No automatic trust, identity, or authorization based on a manifest.
- No deployment runtime, hosted service, or production integration in this repository.
- No copying of upstream source or specification text without provenance and license review.
