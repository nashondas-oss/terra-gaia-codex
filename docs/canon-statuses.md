# Canon Statuses

The Terra-Gaia canon workspace uses three statuses for protocol objects. Every object in the registry must be assigned exactly one.

## CONFIRMED

An object that has been ratified and is considered settled canon. Changes to a CONFIRMED object require a new ratification cycle.

- May be referenced in any draft, narrative, or derived work as authoritative.
- Must have a traceable `ratification_source`.
- Supersedes any provisional version of the same object.

## PROVISIONAL

A working object that is actively used in drafting but has not yet been ratified.

- May be referenced in drafts and working documents.
- Must not be treated as settled canon.
- Can be promoted to CONFIRMED through the ratification workflow.
- Can be demoted to REQUIRES RATIFICATION if contested or deprecated.

## REQUIRES RATIFICATION

An object that has been proposed or identified but is not yet stable enough for provisional use, or one that has been contested and needs re-evaluation.

- Must not be referenced as canon in any context.
- Must not be used as a dependency for CONFIRMED objects.
- Enters the ratification workflow to move to PROVISIONAL or CONFIRMED.
