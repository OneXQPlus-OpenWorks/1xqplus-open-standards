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

## Out of scope for this draft

This proposal does not define an execution runtime, hosting model, commercial service, vendor-specific control plane, or permission to perform actions.

## Open questions

- Which fields must be mandatory for the first interoperable version?
- How should extensions and unknown fields be handled?
- Which existing schema format best supports validation and evolution?

No schema is normative yet. Feedback and alternative designs are welcome.
