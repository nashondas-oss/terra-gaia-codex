/**
 * Derived data access for the Terra-Gaia protocol registry.
 * Field names are synced with the Notion Protocol Registry Database.
 */

import type {
  CanonStatus,
  ProtocolObject,
  ProtocolRegistry,
} from "../types/canon";

import registryData from "../../data/protocol-registry.json";

const registry: ProtocolRegistry = {
  objects: registryData as unknown as ProtocolObject[],
};

/** Returns all protocol objects. */
export function getAllObjects(): ProtocolObject[] {
  return registry.objects;
}

/** Returns all objects matching a given status. */
export function getByStatus(status: CanonStatus): ProtocolObject[] {
  return registry.objects.filter((obj) => obj.Status === status);
}

/** Returns all objects in a given domain. */
export function getByDomain(domain: string): ProtocolObject[] {
  return registry.objects.filter((obj) => obj.Domain === domain);
}

/** Finds a single object by its unique ID. */
export function getById(id: string): ProtocolObject | undefined {
  return registry.objects.find((obj) => obj.ID === id);
}

/** Returns only confirmed canon objects. */
export function getConfirmed(): ProtocolObject[] {
  return getByStatus("CONFIRMED");
}

/** Returns only provisional objects. */
export function getProvisional(): ProtocolObject[] {
  return getByStatus("PROVISIONAL");
}

/** Returns only objects requiring ratification. */
export function getRequiresRatification(): ProtocolObject[] {
  return getByStatus("REQUIRES RATIFICATION");
}
