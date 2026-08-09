> **Canon Status: UNKNOWN / QUARANTINED**
> This file was synced from Notion to GitHub via a connector action that did not pass the GOV-EGR-001 Egress Gate. It does not inherit canonical status from its Notion source. Storage does not grant authority (EVENT-004). Persistence does not grant weight (EVENT-005). Pending Architect review.
> **Event ID:** EXEC-2026-08-09-01 | **Logged:** 2026-08-09 (retroactive)

# Terra-Gaia — Canon Spec v1.0 (Framework)

> **Source:** Synced from Notion — [Canon Spec v1.0](https://app.notion.com/p/f19a85967c5d4f54a1b1da01b82218c7)
> **Last synced:** 2026-08-09

---

## Purpose

Define the constitutional rules for Terra-Gaia: primitives, constraints, and validation needed to author, simulate, and observe canon-safe narratives.

## Scope

### Entities in scope
- **Primitives:** Sigil, Echo, Gate, Consent Band, φ-Checkpoint, Evidence Anchor, Consequence Half-life, Debt Balance
- **Systems:** Rituals, Scenes, Manuscripts, Worldbuilding Elements, Characters

### Out of scope for v1.0
- Rollup metrics beyond dashboards
- Non-canon experimental mechanics

## Core Principles

- **Consent Gate** — Ask > Aim
- Consent-first operations
- Transformation over erasure
- Traceability and reversibility
- Rate limits and budget bands
- Version then broaden

---

## A-Articles — Canon Constitution

### A1 — Principles and Posture
- **A1.P1** Consent-first operations
- **A1.P2** Transformation over erasure
- **A1.P3** Traceability and reversibility
- **A1.P4** Rate limits and budget bands
- **A1.P5** Version then broaden

### A2 — Signals and Thresholds
- **A2.R1** φ-baseline 61.8 rule
- **A2.R2** φ-dip recovery protocol
- **A2.R3** Evidence anchors: required types

### A3 — Consent and Cost Bands
- **A3.C1** Band taxonomy: None, Implied, Declared, Witnessed, Sealed
- **A3.C2** Band-specific exceptions: Emergency Close at φ < 59.5 with mandatory ledger and half-life note

### A4 — Gateways
- **A4.G1** Taxonomy: G.Portal.Minor, G.Threshold.Silver, G.Aperture.Major, G.Mirage.Conditional
- **A4.G2** Lock criteria:
  - **Minor:** Witnessed, φ ≥ 61.8 sustained 90s, 2 anchors
  - **Silver:** Sealed, φ ≥ 62.5 sustained 180s, 3 anchors incl. silvering
  - **Major:** Sealed + Council exception, φ ≥ 63.0 sustained 300s, 4 anchors, Debt Balance ≥ 0
  - **Conditional:** Decl. only, never locks
- **A4.G3** Refusal and rollback: Mirror-back, rate-limited repair, ledger close; restore φ to prior stable window ±0.2

### A5 — Operations
- **A5.O1** Allowed ops by primitive:
  - **Echo:** Observe, Name, Repair Flow, Mirror-back
  - **Gate:** Pre-stabilize, Stabilize, Close Procedure
  - **Sigil:** Present, Encode state, Retire
  - **Evidence Anchor:** Record, Correlate, Promote to Canon Evidence
  - **Debt Balance:** Assess, Settle
- **A5.O2** Rate limits:
  - Repair Flow: ≤ 1 per scene per echo class per 15 min (real-time equiv.)
  - Gateway lock attempts: ≤ 1 per scene unless φ ↑ ≥ 0.6 since last attempt
- **A5.O3** Audit requirements for every op:
  - Consent band, operator, φ before/after, evidence anchors, consequence half-life

---

## Band → Operation Matrix (excerpt)

| Band | Allowed Operations |
|---|---|
| **None** | — |
| **Implied** | Observe, Name, Repair Flow only |
| **Declared** | Close Procedure allowed; no gateway lock |
| **Witnessed** | Mirror-back, Pre-stabilize |
| **Sealed** | Stabilize, Gateway lock per A4.G2 |

## Allowed Operations (by Primitive)

| Primitive | Allowed Ops | Preconditions | Costs | Evidence |
|---|---|---|---|---|
| **Echo** | Observe, Name, Repair Flow | Consent Band ≥ Implied | Low (rate-limited) | Silvering, auric spikes |
| **Gate** | Stabilize (conditional), Close Procedure | Explicit Band | Moderate–High | Gateway telemetry |

## Cost/Consent Bands

- **Bands:** None • Implied • Declared • Witnessed • Sealed
- Mapping to allowed ops and safeguards

## φ-Checkpoint Rules

- **Thresholds:** 61.8 hold, 59.8 dip protocol
- Recovery protocols and rate limiting

## Gateway Conditions

- Preconditions, lock criteria, refusal pathways
- Audit trail: who, when, evidence anchors

## Evidence & Telemetry

- Required anchors per operation
- Minimal metrics: φ trend, Echo class, Consent band, half-life

## Safeguards & Rollback

- Auto-abort criteria
- Mirror-back procedure
- Versioning strategy

## Compliance Checklist

- Preflight
- During-op guardrails
- Post-op ledgering

## Appendix (living)

- Examples and reference snippets
