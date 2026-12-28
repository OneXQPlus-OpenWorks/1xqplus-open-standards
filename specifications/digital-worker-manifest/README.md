# Digital Worker Manifest

**Status:** Draft for public review  
**Version:** 0.1.0

This proposal defines a portable manifest format for describing a digital worker, its issuer, interfaces, declared capabilities, constraints, compatibility information, documentation, and namespaced extensions.

## Documents

- [Specification](SPEC.md)
- [JSON Schema](schema/manifest.schema.json)
- [Conformance profile and test vectors](CONFORMANCE.md)
- [Compatibility policy](COMPATIBILITY.md)
- [Interoperability evidence register](INTEROPERABILITY.md)

## Examples

- Valid: `examples/valid/`
- Invalid: `examples/invalid/`

## Important limitations

This draft is experimental and non-normative. A manifest is descriptive metadata. It does not establish issuer identity, trust, safety, permission, or authorization to execute a declared capability.
