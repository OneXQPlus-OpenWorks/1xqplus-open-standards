# Workflow Interoperability

**Status:** Draft  
**Version:** 0.1.0-draft

## Purpose

Explore portable representations for exchanging workflow definitions and execution expectations across independent automation systems.

## Proposed scope

- Workflow metadata and versioning.
- Tasks, transitions, and dependency representation.
- Input and output contracts.
- Error and retry semantics.
- Human review and approval checkpoints.
- Execution status and audit-event exchange.

## Safety principles

A workflow document must not itself grant access to external systems. Credentials, secrets, and tenant data must not be embedded in portable workflow definitions.

## Open questions

- Which workflow constructs should form a minimal interoperable core?
- How should platform-specific extensions be represented?
- How should deterministic and non-deterministic steps be distinguished?

No execution semantics are normative yet.
