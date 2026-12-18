---
name: database-migrations
description: "Change a database schema or backfill data safely, without downtime or data loss. Use when writing or reviewing a migration, adding or removing columns and indexes, or moving data."
---

# Database migrations

A migration runs once on data you cannot recreate. Treat it as a release of its own.

## Rules
- Every schema change is a migration file in version control. Never change a database by hand, and never edit a migration that has already run anywhere shared: write a new one.
- Safe to run twice (`IF NOT EXISTS`, guards), and tested on a copy with realistic data volume.
- Know how to undo it, or say plainly that it can't be undone and take a backup first.
- Schema changes and data changes go in separate migrations.
- Never run against production without the owner's explicit go-ahead.

## Expand, then contract
Old and new code run side by side during a deploy, so never make a change that only one of them survives.
1. **Expand**: add the new column or table, nullable or with a default. Old code is unaffected.
2. **Write both**: deploy code that writes old and new.
3. **Backfill**: copy existing data in batches.
4. **Switch reads** to the new shape.
5. **Contract**: stop writing the old, then drop it in a later release.

## Dangerous operations
| Change | Risk | Safer way |
|---|---|---|
| Add `NOT NULL` column without default | Fails or rewrites the table | Add nullable, backfill, then add the constraint |
| Rename column or table | Breaks running code | Add new, write both, migrate, drop old |
| Drop column | Running code still reads it | Stop using it in code first, drop a release later |
| Add index on a big table | Locks writes | Build it concurrently / online |
| Change a column's type | Rewrite and lock | New column, backfill, switch |
| Add foreign key or check | Scans and locks | Add as not-valid, then validate |
| Large `UPDATE`/`DELETE` | Long locks, replication lag | Batches with pauses, by key range |

## Backfills
Batched, resumable, idempotent, throttled. Log progress. Verify with counts and spot checks before the next step.

## Before running
State what it does, how long it should take, what it locks, how it is verified and how it is undone. Set a lock timeout so it fails fast instead of queueing behind traffic.

## When a tool you need is missing
Inspecting the real schema and data volume needs a database connection. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → PostgreSQL, MySQL or Supabase), and what you did instead. A check that wasn't run is reported as not run.
