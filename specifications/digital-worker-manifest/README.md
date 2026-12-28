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

## Validation and conformance materials

- [Draft specification](SPEC.md)
- [Experimental JSON Schema](schema/manifest.schema.json)
- [Compatibility policy](COMPATIBILITY.md)
- [Conformance profile and test-vector catalogue](CONFORMANCE.md)
- [Valid examples](examples/valid/)
- [Invalid examples](examples/invalid/)
- [Automated tests](../../../tests/test_digital_worker_manifest.py)
- [Portable conformance runner](../../../tools/manifest-conformance.py)

### Quick start

Requires Python 3.12+ and `jsonschema==4.23.0`.

```sh
python -m pip install "jsonschema==4.23.0"
python tools/manifest-conformance.py specifications/digital-worker-manifest/examples/valid/minimal.json
```

The runner accepts multiple JSON files. Exit code 0 means all inputs passed structural validation; 1 means one or more inputs are invalid; 2 means the schema could not be loaded or validated.

The schema and tests are experimental aids for the 0.1.0 draft. They are not a stable or normative conformance target. A passing validation does not establish trust, safety, identity, or authorization.

## Out of scope for this draft

This proposal does not define an execution runtime, hosting model, commercial service, vendor-specific control plane, or permission to perform actions.

## Open questions

- Should worker identifiers use URI-based identifiers or a registry-specific namespace?
- How should extensions and unknown fields be handled?
- How should signatures and provenance be represented?

No stable standard is published. Feedback and alternative designs are welcome.
