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
3. Resolve referenced step and capability definitions under an explicit local policy; validators MUST NOT fetch arbitrary remote references.
4. Validate graph structure: step identifiers are unique; every dependency resolves to exactly one step; self-dependencies and cycles are invalid.
5. Evaluate permissions, data boundaries, and approval requirements.
6. Execute only under the runtime's own policy and authorization controls.
7. Emit status and audit information according to the runtime's capabilities.

The workflow graph is a directed acyclic graph (DAG). The relative execution order of concurrently ready steps is implementation-defined in 0.1.0. Duplicate dependency entries are invalid.

## 5. Retry and idempotency

Retries MUST account for idempotency and duplicate effects. A step with `maxAttempts > 1` MUST declare `idempotent: true`. This declaration is not proof of idempotency and does not guarantee exactly-once execution. The runtime is responsible for idempotency keys, deduplication, and side-effect safety. If safe retry behavior cannot be established, the runtime MUST NOT retry the operation.

## 6. Execution states

The terms pending, ready, running, succeeded, failed, cancelled, and waiting-for-approval are illustrative vocabulary only in 0.1.0. Runtime state transitions, cancellation semantics, and event ordering are outside the workflow-definition schema and require a separate versioned execution-state profile. Consumers MUST NOT infer a normative state machine from these labels.

## 7. Safety and reliability

- Side effects SHOULD be declared before execution.
- Timeouts and cancellation behavior SHOULD be explicit.
- Human approval gates SHOULD identify the action and relevant context being approved.
- Data references SHOULD be used instead of embedding sensitive payloads.
- Audit events SHOULD avoid leaking secrets or unnecessary personal data.
- Unknown critical execution semantics MUST NOT be guessed by consumers.

## 8. Versioning

Workflow format version and individual step contract versions SHOULD be independently identifiable. Breaking changes to execution meaning require explicit compatibility handling.

## 9. Conformance

JSON Schema validation is necessary but insufficient. The reference semantic validator checks unique step identifiers, dependency resolution, self-dependencies, duplicate dependencies, and cycle rejection. Future work requires equivalent semantic tests in independent implementations and multi-runtime interoperability tests.
