# Digital Worker Manifest

**Status:** Draft for public review  
**Version:** 0.1.0

This proposal defines a portable manifest format for describing a digital worker, its issuer, interfaces, declared capabilities, constraints, compatibility information, documentation, and namespaced extensions.

## Documents

- [Specification](SPEC.md)
- [JSON Schema](schema/manifest.schema.json)
- [Conformance profile](CONFORMANCE.md)
- [Compatibility policy](COMPATIBILITY.md)
- [Independent implementation guide](IMPLEMENTATION-GUIDE.md)
- [Interoperability evidence register](INTEROPERABILITY.md)

## Test vectors and reports

- Machine-readable catalogue: [conformance/0.1.0/test-vectors.json](conformance/0.1.0/test-vectors.json)
- Report template: [conformance/0.1.0/implementation-report-template.json](conformance/0.1.0/implementation-report-template.json)
- Valid examples: `examples/valid/`
- Invalid examples: `examples/invalid/`

## Important limitations

This draft is experimental and non-normative. A manifest is descriptive metadata. It does not establish issuer identity, trust, safety, permission, or authorization to execute a declared capability.
