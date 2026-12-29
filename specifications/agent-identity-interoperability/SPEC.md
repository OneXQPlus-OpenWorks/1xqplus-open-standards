# Agent Identity Interoperability — Draft Specification

**Status:** Draft for public review  
**Draft version:** 0.1.0  
**Normative status:** No ratified requirements.  
**Wire-format status:** No credential or identity wire format is selected by this draft.

## 1. Purpose

This proposal explores interoperable representation and verification of claims about an agent's identity and issuer across independent systems.

It does not prescribe a single identity provider, credential format, trust registry, or authorization system. This draft MUST NOT be treated as a deployable credential format or as proof of identity interoperability.

## 2. Identity concepts

A future profile may distinguish:
- **Subject:** the agent or software entity being identified.
- **Issuer:** the entity making or signing an identity claim.
- **Audience:** the intended verifier or relying context.
- **Credential:** a signed or otherwise verifiable set of claims.
- **Key reference:** information needed to locate verification material.
- **Status:** validity, expiration, suspension, or revocation information.
- **Delegation:** a bounded statement that one subject may act on behalf of another, subject to separate authorization.

## 3. Verification model

A future verifier profile should validate credential integrity, issuer, audience, validity period, and status; evaluate whether the issuer is trusted for the claim; and apply local authorization policy.

A valid identity credential MUST NOT be treated as permission to access a resource or perform an action. If required signature, issuer trust, audience, or status verification cannot be established, a relying implementation MUST fail closed for protected operations.

## 4. Privacy principles

- Use identifiers appropriate to the context.
- Avoid unnecessary cross-service correlation.
- Minimize personal data and persistent tracking identifiers.
- Do not place secrets or private keys in identity documents.
- Define retention and disclosure expectations for identity-related logs.

## 5. Key and credential lifecycle

A complete future profile must address issuance, key rotation, expiration, compromise response, revocation, and recovery. Verifiers SHOULD fail safely when required status or verification information is unavailable, according to the risk of the operation.

## 6. Delegation

Delegation claims, if supported, should be bounded by subject, audience, purpose, scope, and time. Delegation expiry must not exceed the parent credential expiry, and delegated scopes must not exceed parent scopes. Delegation does not override the relying party's own authorization policy. Unbounded or implicit delegation is out of scope.

## 7. Security considerations

Implementations should consider replay, credential theft, issuer compromise, key substitution, audience confusion, clock skew, revocation delay, and privacy leakage. High-impact operations may require additional authentication or human approval.

## 8. Open questions

- Which established identity and verifiable-credential profile should be adopted?
- What is the minimum interoperable claim set?
- How should agent identity relate to operator, organization, and runtime identity?
- How should delegation and revocation work across disconnected environments?

No bespoke OpenWorks signing or credential format will be introduced. Candidate profiles for evaluation include established W3C Verifiable Credentials and compatible proof mechanisms, subject to an exact standards and implementation review.

## 9. Conformance

No identity format or trust framework is normative in this draft. The current schema is an experimental data-shape proposal only; it does not establish signature verification, issuer trust, audience validation, status checking, key rotation, or delegation enforcement. Future work requires selection of an established profile, temporal and trust-boundary test vectors, and independent implementation review.
