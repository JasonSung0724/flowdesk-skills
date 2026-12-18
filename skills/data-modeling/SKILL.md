---
name: data-modeling
description: "Design a database schema: entities, relationships, constraints, indexes. Use when adding tables or collections, changing how data is stored, or reviewing a schema."
---

# Data modeling

Data outlives the code around it. Let the database guarantee what must always be true.

## Start from the facts
- List the things the system must remember and how they relate (one-to-many, many-to-many). Use the domain's words.
- For each, ask: what identifies it, what must always be true, who can change it, how long is it kept?
- List the main reads and writes. The model serves them; it isn't abstract.

## Structure
- Each fact in one place. Normalize first; denormalize later for a measured need, and note what keeps the copies in step.
- Primary keys that never change and carry no meaning. Natural keys get a unique constraint instead.
- Many-to-many through a join table, which often turns out to have fields of its own.
- Prefer explicit columns to free-form blobs for anything queried, validated or joined.

## Let the database enforce
- `NOT NULL` unless absence is meaningful. Decide what null means for every nullable column.
- Foreign keys with a deliberate delete rule (restrict, cascade, set null).
- Unique constraints for real uniqueness; check constraints for ranges and allowed values.
- Correct types: timestamps with time zone stored in UTC, exact decimals or integer minor units for money, never floats.

## Time and history
- `created_at` and `updated_at` on most tables.
- Decide early whether deletes are real or soft, and whether changes need a history. Retrofitting an audit trail is hard.
- Keep what was true at the time: copy the price onto the order line instead of pointing at a price that will change.

## Indexes
- Index what queries filter, join and sort on; every foreign key.
- Composite indexes in the order queries use them. Each index slows writes, so add them for known queries and check the plan.

## Multi-tenant and sensitive data
Put the tenant id on every row that belongs to one and in every query and unique constraint. Mark personal and secret fields; store the minimum; plan how it is deleted.

## Review
Walk the top queries against the schema. Try to create an invalid state: if the database allows it, a bug will find it.

## When a tool you need is missing
Inspecting the real schema needs a database connection. If you don't have it, or it fails, say so at once instead of skipping the step or claiming it was done: name what is missing, where it is set up (in Flowdesk: Settings → Connections → PostgreSQL, MySQL or Supabase), and what you did instead. A check that wasn't run is reported as not run.
