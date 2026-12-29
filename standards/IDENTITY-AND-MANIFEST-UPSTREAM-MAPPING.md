# R1.5 — Identity and Digital Worker Manifest Upstream Mapping

**Status:** Research baseline; non-normative; no interoperability claim.  
**Reviewed:** 2026-12-29  
**Applies to:** Draft 0.1.0 profiles only.

## 1. Purpose and safety boundary

This document records field-level comparisons against named upstream sources. It is not an implementation adapter, credential profile, certification, or endorsement. A mapping marked `direct` means the concepts are close enough to compare; it does not mean the wire fields are interchangeable.

The OpenWorks Digital Worker Manifest remains a descriptive envelope. It MUST NOT be interpreted as an A2A Agent Card, a Works With Agents manifest, proof of issuer identity, or authorization to invoke a capability.

## 2. Pinned upstream evidence

| Upstream source | Version / revision | Immutable evidence | License / status |
|---|---|---|---|
| A2A | Release tag `v1.0.1`; protocol specification identifies the 1.0.0 data model and the 1.0.1 patch release | Repository: `a2aproject/A2A`; release commit `3303592588e388e62e0f69f701af531d2f4e3991`; `docs/specification.md` Git blob `382185a53b312cd6a60f5ac536ec5a356437ce77` | Upstream project license applies; no upstream text or schema copied |
| Works With Agents Agent Capability Manifest | Published version `1.1.0` | `workswithagents/specs/capability-manifest.md` Git blob `71d973a8b0cb265dcb2b5ea531dcca51b0c42e55` | CC BY 4.0 stated by upstream; comparison only, no copied content |
| W3C Verifiable Credentials Data Model | `2.0`, W3C Recommendation 15 May 2025 | https://www.w3.org/TR/vc-data-model/ | W3C Recommendation |
| W3C Securing Verifiable Credentials using JOSE and COSE | W3C Recommendation 13 October 2026 | https://www.w3.org/TR/vc-jose-cose/ | W3C Recommendation |
| W3C Verifiable Credentials Data Model | `2.1` | Working Draft, 26 September 2026 | Monitor only; not a stable normative baseline |

The A2A repository's versioned specification and release record must be read together: the specification document identifies 1.0.0 as its latest released data-model version, while the v1.0.1 release records patch-level corrections. The exact tag is pinned above so future reviews can reproduce this comparison.

The Works With Agents file is published as 1.1.0, but the source is currently retrieved from the repository's `main` path. Its content blob SHA is pinned here; a future normative compatibility claim additionally requires an upstream immutable tag or commit reference. Until then this is a versioned research comparison, not a formal conformance baseline.

## 3. Digital Worker Manifest → A2A Agent Card

| OpenWorks field | A2A Agent Card concept | Classification | Mapping constraint |
|---|---|---|---|
| `name` | `name` | Direct | Human-readable display name only; not a stable identifier |
| `description` | `description` | Direct | Descriptive text; never an authorization instruction |
| `workerId` | No equivalent stable top-level Agent Card field | Unsupported | Do not overload `name` or implementation `version`; preserve in an explicitly governed extension only if a future profile defines it |
| `issuer.name` | `provider.organization` | Lossy | Provider is optional and does not establish trusted issuer identity |
| `issuer.identifier` | `provider.url` | Lossy | URL is descriptive metadata, not proof of control or signature |
| `interfaces` | `supportedInterfaces[]` | Lossy | OpenWorks interface names/directions/schemas do not contain all A2A endpoint, binding, and protocol-version semantics |
| `capabilities[].id` | `skills[].id` | Derived | Only when the URI identifier is valid for the A2A skill identifier profile; preserve original identifier |
| `capabilities[].description` | `skills[].description` | Direct / partial | Does not supply the required full skill vocabulary or prove the skill exists |
| `compatibility.protocols` | `supportedInterfaces[].protocolBinding` | Lossy | Protocol names require an explicit registry/value mapping; do not infer a version |
| `compatibility.schemas` | No direct Agent Card field | Unsupported | Keep as OpenWorks metadata; do not silently convert to A2A extensions |
| `documentation[]` | `documentationUrl` | Lossy | A2A field is singular; selecting one URL loses the rest |
| `extensions` | A2A extensions / metadata | Unsupported by default | A2A extension declarations have their own semantics and identifiers; no generic pass-through is approved |

A2A Agent Card is a protocol discovery object with its own required fields and interface semantics. The OpenWorks manifest currently lacks enough information to construct a valid Agent Card without additional data. An adapter MUST reject incomplete mappings rather than fabricate endpoints, protocol versions, authentication requirements, or skills.

## 4. Digital Worker Manifest → Works With Agents Capability Manifest 1.1.0

| OpenWorks field | Works With Agents concept | Classification | Mapping constraint |
|---|---|---|---|
| `workerId` | `agent_id` | Derived | Namespace and uniqueness rules differ; preserve source identifier and issuer scope |
| `name` | No dedicated equivalent in the published example | Unsupported | Do not derive an ID from a display name |
| `description` | Capability descriptions | Lossy | WWA description is capability-oriented, not a single worker description |
| `capabilities[].id` | `capabilities[].action` + `target` | Unsupported / lossy | URI identifiers cannot safely be split into action and target without a governed vocabulary |
| `capabilities[].description` | `capabilities[].description` | Direct / partial | Descriptive only; no proof of performance |
| `interfaces` | `endpoint` | Unsupported | Manifest interfaces have no endpoint address or protocol binding |
| `constraints` | `resources` / requirements | Lossy | A free-text constraint is not a typed resource requirement |
| `issuer` | No direct equivalent | Unsupported | WWA agent identity/registry claims need separate provenance treatment |
| `compatibility` | `endpoint.protocol` | Lossy | Protocol vocabulary and protocol version must be explicitly mapped |
| `documentation` | No dedicated field in the published full example | Unsupported | Preserve outside the WWA manifest unless an extension profile is agreed |
| `extensions` | No agreed common extension envelope | Unsupported | Do not assume arbitrary namespaced fields are portable |
| No OpenWorks equivalent | WWA `status`, `metrics`, `resources`, `trust_score`, heartbeat and registry lifecycle | Unsupported | Do not invent live status, trust scores, performance metrics, or operational telemetry |

The WWA 1.1.0 document is a discovery/registry manifest with operational status and performance concepts. The OpenWorks manifest is deliberately narrower and descriptive. It cannot be promoted into a WWA manifest by renaming fields.

## 5. Agent Identity interoperability direction

The current OpenWorks identity schema is explicitly experimental and does not select a credential wire format. The preferred standards evaluation baseline is:

1. **W3C Verifiable Credentials Data Model 2.0** for the issuer / holder / verifier model and credential claims.
2. **W3C Securing Verifiable Credentials using JOSE and COSE** for standardized securing mechanisms, including JOSE, SD-JWT, and COSE.
3. A separately selected proof format and cryptographic suite, with issuer trust, audience, key discovery/rotation, status/revocation, privacy, and delegation rules.

This is a candidate direction for a future profile, not an adoption decision for Draft 0.1.0. The current OpenWorks fields (`subject`, `issuer`, `audience`, `issuedAt`, `expiresAt`, `verificationKey`) are not a drop-in W3C VC representation. No credentials should be issued or accepted based on the current experimental schema.

The W3C VC Data Model 2.1 is a Working Draft and is monitored for future changes; it is not substituted for the Recommendation baseline without a new compatibility review.

## 6. Required adapter and conformance behavior

A future adapter must publish:

- source and target versions, exact tags/commits and schema/proto digests;
- a field-by-field mapping manifest using only `direct`, `derived`, `lossy`, and `unsupported`;
- explicit required-field completion rules;
- positive, negative, boundary, and round-trip-loss fixtures;
- unknown-field and extension behavior;
- negative cases for fabricated endpoint, protocol, issuer, trust, authorization, status, and performance claims;
- evidence from at least two independently implemented consumers, with exact versions and reproducible test commands.

No conversion may create an identity assertion, trust score, capability permission, endpoint, or operational status that was not present in trusted source data.

## 7. Disposition

- Digital Worker Manifest ↔ A2A: mapping research recorded; adapter blocked pending exact schema/protobuf fixtures and independent reproduction.
- Digital Worker Manifest ↔ WWA: mapping research recorded; formal source pin and independent reproduction remain open.
- Agent Identity: W3C VC 2.0 + JOSE/COSE is the preferred evaluation direction; no wire profile selected and no identity interoperability claim.
- All five OpenWorks specifications remain Draft 0.1.0.
