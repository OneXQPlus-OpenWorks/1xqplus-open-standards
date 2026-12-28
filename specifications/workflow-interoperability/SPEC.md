# Workflow Interoperability — Draft Specification

**Status:** Draft for public review  
**Draft version:** 0.1.0  
**Normative status:** No ratified requirements.

## 1. Purpose

This proposal explores a portable representation for exchanging workflow definitions and execution status across independent automation systems.

It focuses on describing workflows, not prescribing a particular engine, hosting model, or execution service.

## 2. Conceptual elements

A workflow document may describe:

- Workflow identifier, version, title, and purpose.
- A set of uniquely identified steps.
- Dependencies and permitted transitions.
- Input and output data contracts.
- Timeout, retry, and failure-handling intent.
- Human review or approval checkpoints.
- References to capabilities required by steps.
- Event and execution-status vocabulary.

## 3. Execution separation

A workflow definition is not an execution authorization. A runtime MUST independently authenticate the caller, authorize each action, resolve secrets through a secure mechanism, and apply local policy.

Workflow documents MUST NOT embed credentials, access tokens, private keys, or live customer data.

## 4. Proposed processing model

1. Parse and validate the workflow document.
2. Check format and extension compatibility.
3. Resolve referenced step and capability definitions.
4. Validate graph structure, including missing references and cycles where cycles are not supported.
5. Evaluate permissions, data boundaries, and approval requirements.
6. Execute only under the runtime's own policy and authorization controls.
7. Emit status and audit information according to the runtime's capabilities.

## 5. Interoperability concerns

The format should distinguish at least: pending, ready, running, succeeded, failed, cancelled, and waiting-for-approval. Exact state transitions and retry semantics require further design.

Implementations SHOULD preserve unknown non-critical metadata and MUST NOT reinterpret unknown critical execution semantics.

## 6. Safety and reliability

- Side effects SHOULD be declared before execution.
- Retries MUST account for idempotency and duplicate effects.
- Timeouts and cancellation behavior SHOULD be explicit.
- Human approval gates SHOULD identify the action and relevant context being approved.
- Data references SHOULD be used instead of embedding sensitive payloads.
- Audit events SHOULD avoid leaking secrets or unnecessary personal data.

## 7. Versioning

Workflow format version and individual step contract versions SHOULD be independently identifiable. Breaking changes to execution meaning require explicit compatibility handling.

## 8. Open questions

- Which workflow graph model best supports interoperability?
- How should compensation and saga patterns be represented?
- How should long-running waits and event triggers be described?
- What minimum audit-event vocabulary is useful across runtimes?

## 9. Conformance

This draft does not define a final serialization or execution profile. Future versions need schema validation, reference workflows, and multi-runtime tests.
