#!/usr/bin/env python3
"""
Sync script for the Terra-Gaia Protocol Registry.

Bidirectional sync between the Notion Protocol Registry Database and the local
JSON file (data/protocol-registry.json).

Usage:
  python scripts/sync-notion.py pull    # Notion → JSON (download latest from Notion)
  python scripts/sync-notion.py push    # JSON → Notion (upload local changes to Notion)
  python scripts/sync-notion.py status  # Show diff between local and Notion

Requirements:
  pip install requests

Configuration:
  Set the NOTION_TOKEN environment variable to your Notion integration token.
  Create one at: https://www.notion.so/my-integrations

  Share the Protocol Registry Database page with the integration.
"""

import json
import os
import sys
from datetime import datetime
from pathlib import Path

try:
    import requests
except ImportError:
    print("Error: requests library required. Install with: pip install requests")
    sys.exit(1)

# ── Configuration ──────────────────────────────────────────────────────────

NOTION_TOKEN = os.environ.get("NOTION_TOKEN", "")
NOTION_API = "https://api.notion.com/v1"
NOTION_VERSION = "2022-06-28"

DATABASE_ID = "59b942065fef49b8993cf626e7899d32"
DATA_SOURCE_ID = "37f97216-a0b7-4ee1-acd6-0ba444b0acde"

JSON_PATH = Path(__file__).parent.parent / "data" / "protocol-registry.json"

# Property name mapping: Notion API key → JSON field name
# Most properties map 1:1, but ID has a special prefix in the Notion API
NOTION_TO_JSON = {
    "Object": "Object",
    "userDefined:ID": "ID",
    "Domain": "Domain",
    "Status": "Status",
    "Notes": "Notes",
    "Ratification Source": "Ratification Source",
    "Last Updated": "Last Updated",
}

JSON_TO_NOTION = {v: k for k, v in NOTION_TO_JSON.items()}


# ── Notion API helpers ─────────────────────────────────────────────────────

def notion_headers():
    if not NOTION_TOKEN:
        print("Error: NOTION_TOKEN environment variable not set.")
        print("Create a token at: https://www.notion.so/my-integrations")
        sys.exit(1)
    return {
        "Authorization": f"Bearer {NOTION_TOKEN}",
        "Notion-Version": NOTION_VERSION,
        "Content-Type": "application/json",
    }


def query_database():
    """Query all pages from the Notion database. Returns list of property dicts."""
    url = f"{NOTION_API}/databases/{DATABASE_ID}/query"
    headers = notion_headers()
    results = []
    has_more = True
    start_cursor = None

    while has_more:
        body = {}
        if start_cursor:
            body["start_cursor"] = start_cursor
        resp = requests.post(url, headers=headers, json=body)
        resp.raise_for_status()
        data = resp.json()
        results.extend(data.get("results", []))
        has_more = data.get("has_more", False)
        start_cursor = data.get("next_cursor")

    return results


def extract_properties(page):
    """Extract a ProtocolObject dict from a Notion page's properties."""
    props = page.get("properties", {})
    obj = {}

    for notion_key, json_key in NOTION_TO_JSON.items():
        prop = props.get(notion_key, {})
        ptype = prop.get("type", "")

        if ptype == "title":
            texts = prop.get("title", [])
            obj[json_key] = texts[0]["plain_text"] if texts else ""
        elif ptype == "rich_text":
            texts = prop.get("rich_text", [])
            obj[json_key] = texts[0]["plain_text"] if texts else ""
        elif ptype == "select":
            sel = prop.get("select")
            obj[json_key] = sel["name"] if sel else None
        elif ptype == "date":
            d = prop.get("date")
            obj[json_key] = d["start"] if d else None
        else:
            obj[json_key] = None

    return obj


def create_page(properties):
    """Create a new page in the Notion database from a ProtocolObject dict."""
    url = f"{NOTION_API}/pages"
    headers = notion_headers()
    notion_props = {}

    for json_key, notion_key in JSON_TO_NOTION.items():
        value = properties.get(json_key)

        if notion_key == "Object":
            notion_props[notion_key] = {
                "title": [{"text": {"content": value or ""}}]
            }
        elif notion_key == "userDefined:ID":
            notion_props[notion_key] = {
                "rich_text": [{"text": {"content": value or ""}}] if value else []
            }
        elif notion_key == "Domain":
            notion_props[notion_key] = {"select": {"name": value}} if value else {"select": None}
        elif notion_key == "Status":
            notion_props[notion_key] = {"select": {"name": value}} if value else {"select": None}
        elif notion_key == "Notes":
            notion_props[notion_key] = {
                "rich_text": [{"text": {"content": value or ""}}] if value else []
            }
        elif notion_key == "Ratification Source":
            notion_props[notion_key] = {
                "rich_text": [{"text": {"content": value or ""}}] if value else []
            }
        elif notion_key == "Last Updated":
            if value:
                notion_props[notion_key] = {"date": {"start": value}}
            else:
                notion_props[notion_key] = {"date": None}

    body = {
        "parent": {"database_id": DATABASE_ID},
        "properties": notion_props,
    }
    resp = requests.post(url, headers=headers, json=body)
    resp.raise_for_status()
    return resp.json()


def update_page(page_id, properties):
    """Update an existing Notion page with new property values."""
    url = f"{NOTION_API}/pages/{page_id}"
    headers = notion_headers()
    notion_props = {}

    for json_key, notion_key in JSON_TO_NOTION.items():
        value = properties.get(json_key)

        if notion_key == "Object":
            notion_props[notion_key] = {
                "title": [{"text": {"content": value or ""}}]
            }
        elif notion_key == "userDefined:ID":
            notion_props[notion_key] = {
                "rich_text": [{"text": {"content": value or ""}}] if value else []
            }
        elif notion_key in ("Domain", "Status"):
            notion_props[notion_key] = {"select": {"name": value}} if value else {"select": None}
        elif notion_key in ("Notes", "Ratification Source"):
            notion_props[notion_key] = {
                "rich_text": [{"text": {"content": value or ""}}] if value else []
            }
        elif notion_key == "Last Updated":
            notion_props[notion_key] = {"date": {"start": value}} if value else {"date": None}

    resp = requests.patch(url, headers=headers, json={"properties": notion_props})
    resp.raise_for_status()
    return resp.json()


# ── JSON helpers ───────────────────────────────────────────────────────────

def load_json():
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(data):
    JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


# ── Sync commands ──────────────────────────────────────────────────────────

def cmd_pull():
    """Pull latest data from Notion into the local JSON file."""
    print("Pulling from Notion...")
    pages = query_database()
    objects = [extract_properties(p) for p in pages]

    # Sort by ID for stable ordering
    objects.sort(key=lambda o: o.get("ID", ""))

    save_json(objects)
    print(f"Pulled {len(objects)} entries from Notion → {JSON_PATH}")


def cmd_push():
    """Push local JSON data to Notion (creates new pages, updates existing ones)."""
    print("Pushing to Notion...")
    local_data = load_json()

    # Get current Notion pages to match by ID
    notion_pages = query_database()
    notion_by_id = {}
    for page in notion_pages:
        obj = extract_properties(page)
        if obj.get("ID"):
            notion_by_id[obj["ID"]] = page

    created = 0
    updated = 0

    for local_obj in local_data:
        obj_id = local_obj.get("ID", "")
        if obj_id in notion_by_id:
            # Update existing page
            page_id = notion_by_id[obj_id]["id"]
            update_page(page_id, local_obj)
            updated += 1
        else:
            # Create new page
            create_page(local_obj)
            created += 1

    print(f"Push complete: {created} created, {updated} updated in Notion")


def cmd_status():
    """Show differences between local JSON and Notion database."""
    print("Comparing local JSON with Notion...\n")
    local_data = load_json()
    local_by_id = {o.get("ID", ""): o for o in local_data}

    notion_pages = query_database()
    notion_by_id = {}
    for page in notion_pages:
        obj = extract_properties(page)
        if obj.get("ID"):
            notion_by_id[obj["ID"]] = obj

    local_ids = set(local_by_id.keys())
    notion_ids = set(notion_by_id.keys())

    only_local = local_ids - notion_ids
    only_notion = notion_ids - local_ids
    common = local_ids & notion_ids

    changed = []
    for obj_id in sorted(common):
        local_obj = local_by_id[obj_id]
        notion_obj = notion_by_id[obj_id]
        diffs = []
        for key in local_obj:
            if local_obj.get(key) != notion_obj.get(key):
                diffs.append(f"    {key}: local={local_obj.get(key)!r}  notion={notion_obj.get(key)!r}")
        if diffs:
            changed.append((obj_id, diffs))

    print(f"Local JSON:  {len(local_ids)} entries")
    print(f"Notion DB:   {len(notion_ids)} entries")
    print()

    if only_local:
        print(f"In local only ({len(only_local)}):")
        for oid in sorted(only_local):
            print(f"  {oid} — {local_by_id[oid].get('Object', '?')}")
        print()

    if only_notion:
        print(f"In Notion only ({len(only_notion)}):")
        for oid in sorted(only_notion):
            print(f"  {oid} — {notion_by_id[oid].get('Object', '?')}")
        print()

    if changed:
        print(f"Modified entries ({len(changed)}):")
        for oid, diffs in changed:
            print(f"  {oid} — {local_by_id[oid].get('Object', '?')}")
            for d in diffs:
                print(d)
        print()

    if not only_local and not only_notion and not changed:
        print("In sync — local JSON and Notion database match.")


# ── Entry point ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/sync-notion.py [pull|push|status]")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == "pull":
        cmd_pull()
    elif cmd == "push":
        cmd_push()
    elif cmd == "status":
        cmd_status()
    else:
        print(f"Unknown command: {cmd}")
        print("Usage: python scripts/sync-notion.py [pull|push|status]")
        sys.exit(1)
