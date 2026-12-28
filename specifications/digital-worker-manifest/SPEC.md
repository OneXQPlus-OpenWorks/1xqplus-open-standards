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

This table is a proposal, not a finalized schema.

## 4. Processing model

1. A producer creates a manifest and identifies its format version.
2. A consumer validates syntax and required fields.
3. The consumer checks whether it supports the declared manifest version.
4. The consumer resolves referenced capability and interface definitions.
5. The consumer independently evaluates issuer trust and authorization before any operation.

Consumers SHOULD reject malformed manifests and MUST NOT silently treat unknown critical fields as understood.

## 5. Security and privacy

- Secrets, credentials, access tokens, private keys, and customer records MUST NOT be included.
- Public URLs SHOULD be limited to information intended for public disclosure.
- Consumers MUST treat manifest content as untrusted input.
- A declared capability MUST NOT grant permission to invoke it.
- Implementations SHOULD limit resource use while parsing untrusted manifests.

## 6. Compatibility and evolution

Format versions SHOULD use explicit major/minor/patch semantics. A breaking change to required-field meaning or interpretation requires a new major version. Unknown optional extension fields SHOULD be preserved where safe.

## 7. Open questions

- Should the canonical serialization be JSON, YAML, or both?
- Should worker identifiers use URI-based identifiers or a registry-specific namespace?
- How should signatures and provenance be represented without coupling the format to one identity system?
- Which fields are essential for a minimal interoperable profile?

## 8. Conformance

No conformance claim is available for this draft. A future stable version must publish a normative schema, test vectors, and interoperability criteria.
