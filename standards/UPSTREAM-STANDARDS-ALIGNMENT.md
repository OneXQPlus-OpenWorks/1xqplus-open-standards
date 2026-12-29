# Upstream Standards Alignment and Integration Policy

**Status:** Draft integration policy for public review  
**Scope:** OneXQPlus-OpenWorks / 1xqplus-open-standards  
**Decision:** Align by reference and compatibility profiles; do not vendor, fork, or claim affiliation with upstream projects.

## 1. Purpose

OpenWorks will reuse established public protocols where they solve an existing interoperability problem. Its specifications will define only the additional contract needed to connect those protocols safely and consistently. Upstream projects remain independently governed and authoritative for their own protocol semantics.

## 2. Canonical upstream references

| Area | Upstream authority / reference | OpenWorks relationship | Integration rule |
|---|---|---|---|
| JSON data model and validation | JSON Schema Draft 2020-12 — https://json-schema.org/draft/2020-12 | Canonical schema dialect for machine-readable OpenWorks profiles unless a profile explicitly states otherwise | Declare exact dialect URI; test schema and format assertions; do not redefine JSON Schema keywords |
| JSON Schema implementations | Hyperjump — https://github.com/hyperjump-io/json-schema | Optional independent validator implementation for internal cross-validation | Pin exact package version; record configuration; distinguish OpenWorks-run CI from an upstream-maintained report |
| Agent-to-agent communication | A2A Protocol — https://github.com/a2aproject/A2A and https://a2a-protocol.org/ | Referenced protocol for agent discovery, task exchange, and peer collaboration | Map OpenWorks agent identity/capability/workflow metadata to A2A Agent Cards and task semantics; do not restate A2A wire protocol |
| Tool and context integration | Model Context Protocol — https://modelcontextprotocol.io/ and https://github.com/modelcontextprotocol | Referenced protocol for tools, resources, and prompts | OpenWorks MCP Integration Contract is an integration profile, not a replacement for MCP; record exact protocol version and transport |
| Agent ecosystem vocabulary and profiles | Works With Agents specifications — https://github.com/workswithagents/specs and https://workswithagents.dev/specs/ | Comparative reference for capability, identity, discovery, trust, and coordination concepts | Maintain a mapping and gap analysis; do not copy specifications or imply endorsement |

## 3. Layer boundaries

OpenWorks MUST keep these concerns separate:

1. **Description:** manifests and capability declarations describe what an implementation claims to provide.
2. **Protocol:** A2A and MCP define message exchange and protocol behavior within their respective scopes.
3. **Identity:** credentials and identity assertions identify subjects and issuers; identity is not authorization.
4. **Authorization:** each relying runtime independently decides whether an operation is permitted.
5. **Execution:** workflow and agent runtimes enforce local policy, limits, approvals, and audit requirements.
6. **Evidence:** conformance results describe observed behavior for a named version and test set; they do not certify safety or trustworthiness.

No manifest, Agent Card, MCP tool description, WWA profile, or schema validation result grants permission to execute an action.

## 4. Mapping to the five OpenWorks drafts

| OpenWorks draft | Upstream mapping | OpenWorks-specific gap to define |
|---|---|---|
| Digital Worker Manifest | JSON Schema 2020-12; A2A Agent Card; WWA Agent Capability Manifest | Stable envelope, provenance references, explicit limitations, extension policy, and cross-reference rules |
| Agent Capability Contract | WWA capability declarations; A2A skills; MCP tool input/output schemas | Side-effect taxonomy, risk declaration, evidence references, and policy-neutral capability semantics |
| Workflow Interoperability | A2A task lifecycle; MCP tool invocation as an external capability | Portable graph, idempotency, retry/cancellation, approval gates, and event semantics |
| MCP Integration Contract | MCP specification and versioned transport/auth profiles | Security metadata and operational profile without redefining MCP messages |
| Agent Identity Interoperability | A2A security/authentication concepts; WWA identity references; applicable credential standards | Issuer trust, audience, status/revocation, key lifecycle, privacy, and bounded delegation |

## 5. Compatibility process

For every upstream dependency or normative reference, maintain:

- Canonical project and specification URL.
- Exact released version or commit/tag used for the compatibility review.
- License and attribution record for any reused text or artifacts.
- Mapping to affected OpenWorks sections and fields.
- Known incompatibilities and intentionally unsupported features.
- Test cases demonstrating the mapping.
- Date and reviewer for the compatibility assessment.

Use released versions for compatibility claims. Development branches may be monitored but MUST NOT be treated as stable baselines.

## 6. Reuse and licensing safeguards

- Prefer references, links, and independently authored mapping tables over copying upstream prose or schemas.
- Before copying any code, schema, test vector, diagram, or specification text, record its source, license, copyright notice, and required attribution.
- Do not assume that a repository's overall license applies to every third-party file.
- Do not use upstream names, marks, or logos in a way that implies sponsorship, partnership, certification, or endorsement.
- Keep OpenWorks-authored additions clearly distinguishable from upstream normative requirements.

## 7. Validation and evidence

The OpenWorks CI may run upstream implementations as validators. Such results are classified as **internal cross-validator evidence** because the workflow, test selection, and execution are controlled by OpenWorks. An external interoperability report requires execution and submission by an independently maintained project or operator, with versioned, reproducible evidence.

## 8. Initial version baseline

- JSON Schema: Draft 2020-12.
- A2A: released protocol version 1.0.0 as the initial mapping baseline; review release notes before claiming compatibility.
- MCP: exact release version to be recorded in the MCP profile before implementation; do not infer a version from a moving documentation URL.
- Works With Agents: reference the published specification identifiers and versions individually; do not treat the whole repository as one indivisible normative dependency.
- Hyperjump: select and pin a package release only after the conformance runner has been tested against the seven published manifest vectors.

## 9. Acceptance criteria

This policy is ready for adoption only when:
- each of the five OpenWorks drafts has a reviewed upstream mapping;
- every referenced protocol version is explicit;
- no copied material lacks provenance and license review;
- all compatibility claims point to reproducible tests;
- security boundaries between description, identity, authorization, and execution are explicit;
- upstream alignment is not presented as endorsement.
