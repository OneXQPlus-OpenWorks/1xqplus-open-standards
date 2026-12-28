# MCP Integration Contract — Draft Specification

**Status:** Draft for public review  
**Draft version:** 0.1.0  
**Normative status:** No ratified requirements.

## 1. Purpose

This proposal explores a profile for documenting integrations that provide or consume tools and resources through the Model Context Protocol (MCP).

It is intended to complement, not replace, the MCP specification.

## 2. Scope

The proposed contract may describe:

- Integration identifier, publisher, and version.
- Supported MCP protocol versions and transports.
- Declared tools, resources, and prompts.
- Input and output schema references.
- Authentication approach at a high level.
- Required permissions and expected side effects.
- Operational limits, error behavior, and documentation.
- Provenance and security review metadata.

## 3. Trust boundaries

Protocol compatibility does not establish trust. A client MUST independently evaluate the server, authenticate through an appropriate mechanism, authorize access, validate returned content, and apply local policy.

A contract MUST NOT contain secrets, tokens, private keys, or user credentials. Authentication metadata should identify the method, not disclose the secret.

## 4. Tool and resource declarations

Tool declarations SHOULD document purpose, input constraints, output shape, side effects, and risk. Resource declarations SHOULD document content type, sensitivity expectations, and access conditions where applicable.

Clients MUST treat tool descriptions, resource content, and server responses as untrusted data. They SHOULD defend against prompt injection, schema confusion, excessive resource consumption, and unexpected side effects.

## 5. Operational expectations

Implementations SHOULD document timeout behavior, pagination or streaming support where relevant, error categories, cancellation behavior, and version compatibility. Retries SHOULD be used only when duplicate execution is safe or idempotency is established.

## 6. Security considerations

- Apply least-privilege scopes.
- Separate discovery from invocation authorization.
- Validate input and output against declared schemas.
- Keep credentials in a dedicated secret-management mechanism.
- Log security-relevant events without logging secrets.
- Require additional approval for sensitive or high-impact actions according to local policy.

## 7. Relationship to MCP

This proposal does not redefine MCP messages, transport, lifecycle, or protocol semantics. It should reference the relevant MCP version and avoid duplicating normative material maintained by the MCP project.

## 8. Open questions

- Which fields add value beyond existing MCP server and tool metadata?
- How should trust and provenance evidence be represented?
- How should authentication profiles be described without constraining deployments?
- Should a conformance profile distinguish tool providers from MCP clients?

## 9. Conformance

No conformance claim is defined. Future work should map the contract to a named MCP version and include interoperability tests.
