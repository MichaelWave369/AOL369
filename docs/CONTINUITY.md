# AOL369 continuity contract v1

Status: reference implementation, not a frozen interoperability standard.

The envelope has exactly `payload` and `digest`. Payload fields: schema (aol369.continuity.v1), agent, project, summary, next_steps (ordered text list), evidence (ordered list of label/digest pairs), predecessor (null or sha256 digest), authority (NONE), permissions (empty list). Labels are assertions, not identities. Digests use lowercase sha256: followed by 64 hex characters.

Canonical bytes are UTF-8 JSON, sorted object keys, compact separators, ASCII escaping, no nonfinite numbers. Arrays retain order. The digest covers canonical payload bytes, not the envelope. This is AOL369-specific canonicalization, not RFC 8785. No floating point values are allowed by the payload schema. Parsers reject duplicate keys, invalid UTF-8, unknown fields, invalid types and oversized input.

Limits: 64 KiB encoded envelope, 128 characters for labels, 4096 for summary, 32 next steps of up to 512 characters, 64 evidence references. Strings reject control characters and surrogate code points. Evidence digests are references only; no retrieval, existence check or proof of authorship is performed. A predecessor reference is not a verified lineage.

A successful check means the content is structurally valid and its digest recomputes. Optional expected digest can anchor the check to a separately trusted value. It does not authenticate an issuer, validate evidence bytes, authorize actions, or establish that work actually happened.

Importers must treat all text as inert, untrusted data; never execute commands or infer authority from capsule content. Future adapters must use explicit user approval and least privilege. No credentials in capsules. No silent cross-project memory transfer.
