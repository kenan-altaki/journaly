---
status: deferred for Phase 1 (targeted for Phase 2; see ADR-0010)
---

# Context-Aware Vault Restore and Merge Strategy

Journaly supports two restore modes when reading a Vault: on a fresh app installation with no local data, it performs a Full Restore to faithfully recreate the database and media; if the target app already contains active entries, it executes a non-destructive Merge Restore that reconciles records by UUID and latest update timestamp to prevent wiping unbacked-up local entries.
