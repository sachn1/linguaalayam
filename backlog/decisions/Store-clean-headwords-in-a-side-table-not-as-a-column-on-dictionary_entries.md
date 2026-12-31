---
updated_date: '2026-12-31T22:38:03Z'
id: decision-1
title: Store clean headwords in a side table, not as a column on dictionary_entries
date: '2026-12-31T21:53:50Z'
status: accepted
---
## Context

<!-- SECTION:CONTEXT:BEGIN -->
PR #58 added headword_clean as a column on dictionary_entries. Measured on the maintainer's local database (214,061 rows, 2.1 GB, HNSW index on the embedding): the migration took close to 14 minutes. Each updated row is rewritten with its 3 KB vector and re-inserted into the HNSW index. The migration is one transaction, so its table lock blocks all search reads for the whole run, and Cloud Run's job timeout (believed 10 minutes by default, not verified) could kill it.
<!-- SECTION:CONTEXT:END -->

## Decision

<!-- SECTION:DECISION:BEGIN -->
Put the clean headword in a small side table, headword_lookup(entry_id, headword_clean), with an index on headword_clean. dictionary_entries and its vectors are not rewritten. Exact and fuzzy lookups join the side table. Decided by the maintainer on 2026-12-31.
<!-- SECTION:DECISION:END -->

## Consequences

<!-- SECTION:CONSEQUENCES:BEGIN -->
Creating and filling the table should take seconds and not block reads; to be measured on a copy of the local database before merge. Lookup queries gain a join. batch_insert must write the lookup row for each new entry. The PR #58 migration and tests are rewritten under a new revision id; a local database that already ran the old revision must be downgraded first.
<!-- SECTION:CONSEQUENCES:END -->

## Alternatives

<!-- SECTION:ALTERNATIVES:BEGIN -->
Keep the column and raise the migrate job timeout through terraform/scripts/safe-apply.sh: rejected, search stays blocked for the whole run. Split the migration into short transactions: rejected for now, still rewrites every vector row and churns the HNSW index, and can leave a half-filled column.
<!-- SECTION:ALTERNATIVES:END -->

