# Schema Mapping: Notion Database ↔ Local JSON

This document describes the property mapping between the Notion Protocol Registry Database and the local `data/protocol-registry.json` file.

## Notion Database

- **Database ID:** `59b942065fef49b8993cf626e7899d32`
- **Data Source ID:** `37f97216-a0b7-4ee1-acd6-0ba444b0acde`
- **URL:** [Protocol Registry Database](https://app.notion.com/p/59b942065fef49b8993cf626e7899d32)
- **Parent page:** [Protocol Registry](https://app.notion.com/p/3aeb698f4e5881369413cbad038c686e)

## Property Mapping

| JSON Field | Notion Property | Notion API Key | Type | Notes |
|---|---|---|---|---|
| `Object` | Object | `Object` | Title | Primary title; shown as the page name in Notion |
| `ID` | ID | `userDefined:ID` | Rich Text | Unique identifier (e.g. `COSM-001`). Prefixed with `userDefined:` in the Notion API because `id` is a reserved name |
| `Domain` | Domain | `Domain` | Select | See domain options below |
| `Status` | Status | `Status` | Select | See status options below |
| `Notes` | Notes | `Notes` | Rich Text | Free-form context and rationale |
| `Ratification Source` | Ratification Source | `Ratification Source` | Rich Text | Traceable ratification reference; `null` if not yet ratified |
| `Last Updated` | Last Updated | `Last Updated` | Date | ISO date string (`YYYY-MM-DD`) |
| `GitHub Issue` | GitHub Issue | `GitHub Issue` | Relation | Links to the GitHub Issues database (`07e2cdb0-9bb1-4921-9a62-4f1644abbf7e`). Dual relation: the GitHub Issues database has a synced `Registry Entries` property. |

## Select Options

### Domain

| Option | Color |
|---|---|
| Cosmological architecture | blue |
| Character canon | purple |
| Settlement design | green |
| Governance and infrastructure | orange |
| Implementation and tooling | gray |

### Status

| Option | Color | Description |
|---|---|---|
| CONFIRMED | green | Ratified and settled canon |
| PROVISIONAL | yellow | Working object used in drafting; not yet ratified |
| REQUIRES RATIFICATION | red | Proposed or contested; not stable enough for provisional use |

## Sync Script

Use `scripts/sync-notion.py` to keep the JSON file and Notion database in sync.

### Setup

1. Create a Notion integration at [https://www.notion.so/my-integrations](https://www.notion.so/my-integrations)
2. Copy the integration token
3. Share the Protocol Registry Database page with the integration
4. Set the environment variable:
   ```bash
   export NOTION_TOKEN="your-integration-token"
   ```

### Commands

| Command | Direction | Description |
|---|---|---|
| `python scripts/sync-notion.py pull` | Notion → JSON | Download latest entries from Notion into `data/protocol-registry.json` |
| `python scripts/sync-notion.py push` | JSON → Notion | Upload local JSON changes to Notion (creates new pages, updates existing) |
| `python scripts/sync-notion.py status` | Both | Show a diff between local JSON and Notion database |

### Recommended workflow

1. Edit entries in Notion during the weekly Friday review
2. Run `python scripts/sync-notion.py status` to see what changed
3. Run `python scripts/sync-notion.py pull` to sync changes to the repo
4. Commit and push the updated `data/protocol-registry.json` to GitHub
