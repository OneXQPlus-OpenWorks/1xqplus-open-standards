# MCP Integration Contract

**Status:** Draft  
**Version:** 0.1.0-draft

## Purpose

Explore a consistent way to describe integrations that expose or consume tools and resources through the Model Context Protocol (MCP).

## Proposed scope

- Protocol and compatibility declarations.
- Server and tool metadata.
- Input and output schema references.
- Authentication method declarations without embedding credentials.
- Trust, provenance, and security considerations.
- Error and capability negotiation expectations.

## Safety principles

Protocol compatibility does not imply that an integration is trusted or authorized. Implementations should validate schemas, constrain permissions, protect secrets, and apply their own approval policies.

## Open questions

- Which metadata belongs in this contract versus MCP itself?
- How should trust and provenance be represented?
- How should protocol version changes be negotiated?

This proposal does not replace the MCP specification.
