/**
 * Canon object types for the Terra-Gaia canon workspace.
 * Property names are synced with the Notion Protocol Registry Database.
 *
 * Notion database ID: 59b942065fef49b8993cf626e7899d32
 * Data source ID:     37f97216-a0b7-4ee1-acd6-0ba444b0acde
 * Notion URL:         https://app.notion.com/p/59b942065fef49b8993cf626e7899d32
 */

export type CanonStatus = "CONFIRMED" | "PROVISIONAL" | "REQUIRES RATIFICATION";

export type CanonDomain =
  | "Cosmological architecture"
  | "Character canon"
  | "Settlement design"
  | "Governance and infrastructure"
  | "Implementation and tooling";

export interface ProtocolObject {
  Object: string;                          // Title property in Notion
  ID: string;                              // Text property (userDefined:ID in Notion API)
  Domain: CanonDomain;                     // Select property
  Status: CanonStatus;                     // Select property
  Notes: string;                           // Text property
  "Ratification Source": string | null;    // Text property
  "Last Updated": string;                  // Date property (ISO date string YYYY-MM-DD)
  "GitHub Issue": string[] | null;          // Relation property (array of Notion page IDs/URLs)
}

export interface ProtocolRegistry {
  objects: ProtocolObject[];
}

/**
 * Mapping between Notion API property keys and ProtocolObject fields.
 * Used by the sync script to translate between Notion and JSON.
 */
export const NOTION_PROPERTY_MAP: Record<string, keyof ProtocolObject> = {
  Object: "Object",
  "userDefined:ID": "ID",
  Domain: "Domain",
  Status: "Status",
  Notes: "Notes",
  "Ratification Source": "Ratification Source",
  "Last Updated": "Last Updated",
  "GitHub Issue": "GitHub Issue",
};

/**
 * Notion select option colors (for reference when creating new options).
 */
export const NOTION_COLORS = {
  Domain: {
    "Cosmological architecture": "blue",
    "Character canon": "purple",
    "Settlement design": "green",
    "Governance and infrastructure": "orange",
    "Implementation and tooling": "gray",
  },
  Status: {
    CONFIRMED: "green",
    PROVISIONAL: "yellow",
    "REQUIRES RATIFICATION": "red",
  },
} as const;
