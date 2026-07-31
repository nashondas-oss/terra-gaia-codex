# Terra-Gaia Codex

The Open-Source Reference Library for the Terra-Gaia Multiverse.

## Protocol Registry

This repository contains the Protocol Registry — a structured system for managing canon objects in the Terra-Gaia worldbuilding workspace.

### Structure

```
docs/
  protocol-registry.md      — Human-readable registry with rules and categories
  canon-statuses.md         — Definitions for CONFIRMED, PROVISIONAL, REQUIRES RATIFICATION
  ratification-workflow.md   — How objects move from draft to ratified status
  schema-mapping.md         — Property mapping between Notion database and local JSON
data/
  protocol-registry.json     — Registry instances (synced with Notion)
src/types/
  canon.ts                   — TypeScript types: CanonStatus, CanonDomain, ProtocolObject
src/lib/
  canon-data.ts              — Derived data access functions
scripts/
  sync-notion.py             — Bidirectional sync between Notion and JSON
```

### Canon Statuses

| Status | Color | Description |
|---|---|---|
| CONFIRMED | green | Ratified and settled canon |
| PROVISIONAL | yellow | Working object used in drafting; not yet ratified |
| REQUIRES RATIFICATION | red | Proposed or contested; not stable enough for provisional use |

### Notion Integration

The registry is synced with a [Notion database](https://app.notion.com/p/59b942065fef49b8993cf626e7899d32) that includes filtered views for each status and a Kanban-style status board.

See [docs/schema-mapping.md](docs/schema-mapping.md) for setup instructions and the sync script usage.

### Weekly Review

Protocol registry entries are reviewed every Friday at 9:00 AM CDT.

## License

See [LICENSE](LICENSE).
