# MCP Integration Contract — Draft Specification

**Status:** Draft for public review  
**Draft version:** 0.1.0  
**Normative status:** No ratified requirements.  
**MCP compatibility baseline:** 2026-07-28 (exact protocol revision; compatibility remains unverified).

## 1. Purpose

This proposal explores a profile for documenting integrations that provide or consume tools and resources through the Model Context Protocol (MCP).

It is intended to complement, not replace, the MCP specification. The protocol baseline is pinned to the official stable revision 2026-07-28. Implementations must not infer compatibility merely because a protocolVersion field is date-shaped.

## 2. Scope

The proposed contract may describe:
- Integration identifier, publisher, and version.
- Supported MCP protocol version and transport.
- Declared tools, resources, and prompts.
- Input and output schema references.
- Authentication approach at a high level.
- Required permissions and expected side effects.
- Operational limits, error behavior, and documentation.
- Provenance and security review metadata.

## 3. Trust boundaries

Protocol compatibility does not establish trust. A client MUST independently evaluate the server, authenticate through an appropriate mechanism, authorize access, validate returned content, and apply local policy.

A contract MUST NOT contain secrets, tokens, private keys, or user credentials. Authentication metadata should identify the method, not disclose the secret. Tool descriptions and capability declarations never authorize invocation.

## 4. Tool and resource declarations

Tool declarations SHOULD document purpose, input constraints, output shape, side effects, and risk. Resource declarations SHOULD document content type, sensitivity expectations, and access conditions where applicable.

Clients MUST treat tool descriptions, resource content, and server responses as untrusted data. They SHOULD defend against prompt injection, schema confusion, excessive resource consumption, unsafe reference resolution, and unexpected side effects.

Input schemas use JSON Schema Draft 2020-12 for this profile. Validation MUST be offline by default; a validator MUST NOT fetch arbitrary remote schema references as a side effect of validating an integration document. Any preloaded references must be explicitly allowlisted and bounded.

## 5. Role and transport

Role (client, server, or both) and transport (stdio or streamable-http) are independent dimensions. A stdio integration MUST NOT declare a network endpoint. A streamable-http integration MUST declare an HTTPS endpoint in this public profile.

Authentication and authorization are deployment-specific. Transport selection, protocol compatibility, and tool descriptions do not grant authorization.

## 6. Operational expectations

Implementations SHOULD document timeout behavior, pagination or streaming support where relevant, error categories, cancellation behavior, and version compatibility. Retries SHOULD be used only when duplicate execution is safe or idempotency is established.

The 2026-07-28 MCP revision changes core lifecycle/session behavior. Implementations built for an earlier protocol revision MUST NOT be presumed compatible without explicit migration and conformance testing.

## 7. Relationship to MCP

This proposal does not redefine MCP messages, transport, lifecycle, or protocol semantics. It references MCP revision 2026-07-28 and avoids duplicating normative material maintained by the MCP project.

## 8. Open questions

- Which fields add value beyond existing MCP server and tool metadata?
- How should trust and provenance evidence be represented?
- How should authentication profiles be described without constraining deployments?
- Should a conformance profile distinguish tool providers from MCP clients?

## 9. Conformance

No interoperability conformance claim is defined. The schema pins the protocol revision and constrains endpoint representation, but compatibility requires exact-release protocol tests, role/transport matrix tests, and independently reproduced implementation evidence.
