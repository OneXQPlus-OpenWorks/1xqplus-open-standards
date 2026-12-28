# Digital Worker Manifest

**Status:** Draft  
**Version:** 0.1.0-draft

## Purpose

Define a portable, machine-readable way to describe a digital worker, including its declared purpose, interfaces, capabilities, and operating boundaries.

## Proposed scope

- Stable manifest identifier and version.
- Human-readable name and purpose.
- Declared input and output interfaces.
- Capability references.
- Required runtime or protocol compatibility declarations.
- Links to applicable policy and security documentation.

## Validation materials

- [Draft specification](SPEC.md)
- [Experimental JSON Schema](schema/manifest.schema.json)
- [Valid examples](examples/valid/)
- [Invalid examples](examples/invalid/)
- [Automated schema tests](../../../tests/test_digital_worker_manifest.py)

The schema and tests are experimental aids for the 0.1.0 draft. They are not a stable or normative conformance target. A passing validation does not establish trust, safety, identity, or authorization.

## Out of scope for this draft

This proposal does not define an execution runtime, hosting model, commercial service, vendor-specific control plane, or permission to perform actions.

## Open questions

- Should worker identifiers use URI-based identifiers or a registry-specific namespace?
- How should extensions and unknown fields be handled?
- How should signatures and provenance be represented?

No stable standard is published. Feedback and alternative designs are welcome.
