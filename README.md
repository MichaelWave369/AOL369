# Φ AOL369 — Agentic Orchestration Legacy

**You've got agents!**

Repository #333 of PHI369 Labs. A portable continuity layer for computational collaboration: preserve what was learned, what was attempted, and what remains unfinished when models, platforms or maintainers change.

## Three pillars

- **Agentic:** explicit identities, capability boundaries and accountable work.
- **Orchestration:** interoperable handoffs between independent runtimes.
- **Legacy:** durable, inspectable evidence and continuity without vendor lock-in.

Connection without control. Collaboration without exploitation. Interoperability without dependency.

## R0.1 — First Signal

A dependency-free Python reference implementation for deterministic continuity capsules. A capsule carries a declarative agent label, project, work summary, next steps, content-addressed evidence references and an optional predecessor digest. It grants **no permissions** and never executes instructions.

```sh
python -m aol369 demo > capsule.json
python -m aol369 verify capsule.json
python -m unittest discover -s tests -v
```

Python 3.11+. No credentials, external services, inference, network access or automatic execution required.

## Ecosystem boundaries

PhiGenesis may provide identity claims; Agentora may provide orchestration receipts; PhiMemory9 may provide explicitly selected memory references; GitPorch and ANC may provide provenance and collaboration evidence. These are proposed integrations, not implemented adapters. PhiOS and PhiKernel remain independent infrastructure. MuseHub is an optional transport, not an authority.

## Roadmap

1. R0.1: capsule format, bounded parser, deterministic digest and tests.
2. R0.2: verified predecessor chains and explicit missing-evidence reporting.
3. R0.3: platform adapters and cross-runtime handoff witnesses.
4. Later: independently authenticated signatures, consent-aware retention and revocation, offline archive export.

A digest proves consistency of a capsule against an independently known digest, not identity, truth, authorization, or completed work. Never place secrets, private conversations, or personal information in public capsules.

MIT licensed. Independent project; not affiliated with America Online.
