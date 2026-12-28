# Digital Worker Manifest — Draft Compatibility Policy

**Status:** Draft for discussion  
**Applies to:** Manifest format 0.1.0 and future revisions

This policy is a proposal. It does not create a stable compatibility guarantee.

## Version identification

Every manifest declares `manifestVersion`. A consumer must identify the exact supported version before processing a manifest. The current experimental schema accepts exactly `0.1.0`.

## Proposed semantic rules

- **Major version:** increment when a change breaks required fields, field meaning, validation behavior, or processing semantics. Consumers must not assume compatibility across major versions.
- **Minor version:** increment when adding optional fields or capabilities that preserve existing interpretation. Consumers may ignore unknown optional extensions only when doing so is safe.
- **Patch version:** increment for clarifications or corrections that do not change the data model or interpretation.
- **Draft versions:** may change incompatibly. Consumers should pin the exact draft schema and should not treat draft compatibility as a production guarantee.

## Unknown data

- Unknown top-level fields are rejected by the 0.1.0 schema.
- Extension data is permitted only under `extensions`.
- Extension keys must use a namespaced form, such as `example.org.profile`.
- Consumers must treat extension values as untrusted data and must not execute them.
- A consumer that does not understand an extension must not infer permissions or security properties from it.

## Capability and authorization boundary

A declared capability is descriptive metadata only. It does not grant access, authorize execution, establish issuer identity, or prove that a worker actually implements the capability.

## Compatibility test expectations

A future candidate release should provide:
1. Schema validation for each supported version.
2. Positive and negative test vectors for each version.
3. Explicit expected behavior for unknown fields and extensions.
4. A documented migration guide for breaking changes.
5. Interoperability results from at least two independently maintained implementations.

## Open decisions

- Whether the project will adopt formal SemVer for stable manifest versions.
- Whether a stable profile should permit selected unknown top-level extension points.
- How long older major versions should remain supported.
