# Digital Worker Manifest — Draft Specification

**Status:** Draft for public review  
**Draft version:** 0.1.0  
**Normative status:** None. The key words MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY are provisional drafting terms and are not yet a ratified conformance requirement.

## 1. Purpose

A Digital Worker Manifest describes a software-based worker in a portable way so that independent tools can discover its declared purpose, interfaces, capabilities, requirements, and limitations.

A manifest is descriptive metadata. It MUST NOT be interpreted as proof of trust, permission, safety, or authorization to execute actions.

## 2. Design goals

- Be machine-readable and versionable.
- Separate identity, capability description, and authorization.
- Avoid embedding secrets or personal/customer data.
- Permit extensions without silently changing core meaning.
- Support validation before a consumer relies on a manifest.

## 3. Proposed conceptual fields

| Field | Meaning | Draft requirement |
|---|---|---|
| manifestVersion | Version of this manifest format | Required |
| workerId | Stable identifier within its issuer namespace | Required |
| name | Human-readable name | Required |
| description | Intended purpose and operating context | Required |
| issuer | Entity publishing the manifest | Required |
| interfaces | Declared input/output interfaces | Required; may be empty |
| capabilities | References to capability declarations | Required; may be empty |
| constraints | Declared operational limitations | Recommended |
| compatibility | Supported protocol/schema versions | Recommended |
| documentation | Public documentation references | Optional |
| extensions | Namespaced extension data | Optional |

This table and the companion schema are proposals, not finalized normative requirements.

## 4. Serialization and validation profile

For this draft profile, JSON is the canonical example serialization. YAML may be considered in a future revision but is not part of this validation profile.

- The companion schema uses JSON Schema Draft 2020-12.
- Schema file: [manifest.schema.json](schema/manifest.schema.json).
- Valid and invalid test vectors are in [examples/](examples/).
- Automated checks are implemented in [tests/test_digital_worker_manifest.py](../../../tests/test_digital_worker_manifest.py).
- The schema accepts exactly the 0.1.0 manifest version; consumers should reject unsupported versions rather than silently reinterpret them.
- Core objects reject undeclared properties. Extension data is isolated under extensions and uses namespaced keys.
- URI format checks are performed by validators that enable the JSON Schema format checker.

The schema is an experimental validation aid for this draft, not a stable or normative conformance target. A successful validation only establishes structural compatibility with this draft schema.

## 5. Processing model

1. A producer creates a manifest and identifies its format version.
2. A consumer validates syntax and required fields.
3. The consumer checks whether it supports the declared manifest version.
4. The consumer resolves referenced capability and interface definitions.
5. The consumer independently evaluates issuer trust and authorization before any operation.

Consumers SHOULD reject malformed manifests and MUST NOT silently treat unknown critical fields as understood.

## 6. Security and privacy

- Secrets, credentials, access tokens, private keys, and customer records MUST NOT be included.
- Public URLs SHOULD be limited to information intended for public disclosure.
- Consumers MUST treat manifest content as untrusted input.
- A declared capability MUST NOT grant permission to invoke it.
- Implementations SHOULD limit resource use while parsing untrusted manifests.
- Schema validation does not verify the truth of claims, issuer identity, signatures, trustworthiness, or authorization.
- Extension values are untrusted input and must not be executed or interpreted as instructions.

## 7. Compatibility and evolution

Format versions SHOULD use explicit major/minor/patch semantics. A breaking change to required-field meaning or interpretation requires a new major version. Unknown optional extension fields SHOULD be preserved where safe.

The 0.1.0 schema is intentionally narrow. Changes to its required fields or interpretation must be documented and reviewed as draft compatibility changes; consumers must not assume forward compatibility.

## 8. Open questions

- Should worker identifiers be formally constrained to URI syntax, or remain issuer-scoped opaque identifiers?
- How should signatures and provenance be represented without coupling the format to one identity system?
- Which fields are essential for a minimal interoperable profile?
- Should future revisions define a standard vocabulary for constraints and capability references?

## 9. Conformance

No conformance claim is available for this draft. The schema and test vectors are development aids only. A future stable version must publish a normative schema, test vectors, security analysis, and interoperability criteria.
