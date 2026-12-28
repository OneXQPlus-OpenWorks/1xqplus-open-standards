# Agent Capability Contract — Draft Specification

**Status:** Draft for public review  
**Draft version:** 0.1.0  
**Normative status:** No ratified requirements.

## 1. Purpose

An Agent Capability Contract describes an operation or capability an agent implementation claims to support. It gives clients a structured basis for discovery, validation, and policy evaluation.

A capability declaration is not an authorization grant, a guarantee of correctness, or evidence that an agent is safe.

## 2. Conceptual model

A capability declaration may contain:

| Field | Meaning |
|---|---|
| capabilityId | Stable identifier in a defined namespace |
| version | Version of the capability contract |
| title | Human-readable name |
| description | Intended behavior and limitations |
| inputSchema | Schema for accepted input |
| outputSchema | Schema for returned output |
| preconditions | Conditions required before invocation |
| effects | Expected side effects and resource classes |
| risk | Declared impact category and rationale |
| errors | Documented error conditions |
| evidence | Optional references to tests or implementation documentation |

The exact schema and controlled vocabularies remain open.

## 3. Capability lifecycle

A consumer discovers a declaration, validates its structure, checks compatibility, and evaluates it against local policy. Before invocation, the consumer separately verifies identity, authorization, input constraints, and any required human approval.

A provider SHOULD document behavior that is destructive, externally visible, financially consequential, privacy-impacting, or difficult to reverse.

## 4. Required design principles

- Capability identifiers SHOULD be stable and namespaced.
- Input and output schemas SHOULD be explicit and machine-validatable.
- Side effects SHOULD be declared.
- Unsupported behavior and limitations SHOULD be documented.
- Unknown critical semantics MUST NOT be guessed by consumers.
- A capability contract MUST NOT contain credentials or grant access by itself.

## 5. Risk description

The draft proposes that providers describe impact using categories such as informational, reversible change, externally visible change, sensitive-data access, and high-impact or irreversible action. These labels are descriptive only; each consumer must define its own policy mapping.

## 6. Security considerations

Consumers MUST treat declarations and payloads as untrusted. They SHOULD validate input and output, enforce least privilege, impose resource limits, record appropriate audit events, and require human authorization where local policy demands it.

## 7. Versioning

Changes to the meaning of a capability, required inputs, side effects, or authorization assumptions may be breaking. Providers SHOULD publish explicit version and compatibility information.

## 8. Open questions

- Should capability identifiers be registered centrally or remain decentralized?
- Which schema dialects should be supported?
- How should capability composition and delegation be represented?
- What evidence is sufficient to substantiate a capability claim?

## 9. Conformance

This draft defines no final conformance profile. Future work should include schemas, positive and negative test vectors, and cross-implementation interoperability tests.
