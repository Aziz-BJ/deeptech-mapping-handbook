# MoE system — Mixture-of-Experts pipeline

A multi-agent system that produces DeepTech country tabs by splitting the work
across **specialist agents** and gating everything through a **cross-checking /
verification agent** that independently re-verifies every source.

Start here → **[00-architecture.md](00-architecture.md)** (roster, data flow,
routing, and the live demo results).

```
moe/
├── 00-architecture.md     The system: experts, gate, routing, live demo
├── agents/                Ready-to-paste role briefs (system prompts)
│   ├── orchestrator.md
│   ├── context-ingestion-expert.md
│   ├── research-expert-rnd-talent-infra.md
│   ├── research-expert-funding-policy-actors.md
│   ├── crosscheck-verification-expert.md   ⭐ the quality gate
│   ├── synthesis-expert.md
│   ├── sheet-entry-expert.md
│   └── qa-consistency-expert.md
└── demo/                  A real run on Namibia
    ├── namibia_R1_rnd_talent_infra.md      Research Expert A output
    ├── namibia_R2_funding_policy_actors.md Research Expert B output
    └── namibia_crosscheck_report.md        Verification verdicts (caught real errors)
```

**TL;DR of the demo:** the cross-checker verdicted the already-published Namibia
research at **24 PASS / 7 FLAG / 0 FAIL / 3 UNVERIFIABLE** and caught concrete
factual errors (wrong university enrolment/faculty counts, an unsupported "52%"
claim, an over-stated research-institute headcount, a stale ranking source) that
a normal review had missed. That's the value: an adversarial verifier as a hard
gate before anything reaches the sheet.

This system sits on top of the base method in [`../docs/`](../docs/) — the experts
follow the same sheet reference, data-quality rules, and verification checklist.
