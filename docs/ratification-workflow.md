# Ratification Workflow

This document describes how a protocol object moves from draft to ratified status in the Terra-Gaia canon workspace.

## Status flow

```
REQUIRES RATIFICATION → PROVISIONAL → CONFIRMED
```

An object may also move backward:

```
PROVISIONAL → REQUIRES RATIFICATION  (contested or deprecated)
CONFIRMED → REQUIRES RATIFICATION    (contested after ratification)
```

## Steps

### 1. Proposal

A new object is identified and added to the registry with status `REQUIRES RATIFICATION`. The proposer fills in:
- `id`
- `domain`
- `object`
- `notes` (rationale and context)

### 2. Review

The authority (Nashonda) reviews the proposed object during the weekly registry review (Friday, 9:00 AM). The review determines whether the object:
- Is ready for provisional use → status moves to `PROVISIONAL`
- Needs more development → remains `REQUIRES RATIFICATION`
- Is rejected → removed from the registry

### 3. Provisional use

While in `PROVISIONAL` status, the object may be used in drafts and working documents. Feedback from use may inform the ratification decision.

### 4. Ratification

The authority ratifies the object by:
- Confirming the object's final form
- Recording the `ratification_source` (e.g., "Ratified by Nashonda, 2026-XX-XX")
- Updating status to `CONFIRMED`
- Updating `last_updated`

### 5. Post-ratification

A `CONFIRMED` object is settled canon. Any change requires:
- Opening a new proposal
- Moving the object back to `REQUIRES RATIFICATION`
- Completing a new ratification cycle

## Ratification source format

```
Ratified by Nashonda, YYYY-MM-DD
```

Or for external references:

```
Ratified by Nashonda per [source name], YYYY-MM-DD
```
