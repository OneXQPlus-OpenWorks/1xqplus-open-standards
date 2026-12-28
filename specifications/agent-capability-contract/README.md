# Agent Capability Contract

**Status:** Draft  
**Version:** 0.1.0-draft

## Purpose

Explore a common contract for declaring what an AI agent can and cannot do, in a way that can be inspected by tools, platforms, and relying parties.

## Proposed scope

- Capability identifiers and descriptions.
- Input and output schemas.
- Preconditions and environmental requirements.
- Risk or impact classification.
- Explicit limitations and unsupported operations.
- Versioning and compatibility rules.

## Safety principles

A capability declaration is descriptive, not an authorization grant. Actual execution must be separately authorized by the system responsible for the resource and operation.

## Open questions

- How should capability identifiers be governed?
- How should capabilities be composed or delegated?
- What evidence is appropriate for capability claims?

No normative format is defined yet.
