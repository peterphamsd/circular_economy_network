# Circular Economy Network

A graph model of San Diego's food-waste circular economy under SB 1383, the
California law requiring organic waste diversion from landfills. The project
represents waste generators, processing facilities, and end uses of
processed material (compost, digestate, biogas) as a network, with the goal
of eventually running flow-network analysis over it.

## Data model

SQLite database (`circular_economy.db`, gitignored — generated locally, not
committed). Four tables, defined in `db_setup.py`:

- **`sources`** — waste generators (grocery stores, restaurants, hotels,
  distributors, etc.) subject to SB 1383 organic waste separation
  requirements. Includes SB 1383 tier/category, estimated tons/year, and
  location.
- **`facilities`** — composting and anaerobic digestion (AD) facilities that
  process the diverted organic waste. Includes capacity and a source
  citation for where the data came from.
- **`sinks`** — end uses for processed material (farms, landscaping,
  renewable-energy/biogas use, landfill for residuals). Not yet connected to
  the rest of the graph via edges.
- **`edges`** — flow connections between sources, facilities, and sinks
  (`from_type`/`from_id` → `to_type`/`to_id`), with capacity, cost, and
  distance. Currently empty; this is what will eventually be loaded into
  NetworkX for flow analysis.

Every table has an `address` column (added in migration 001) and an
`is_synthetic` flag (added in migration 003) marking whether a row is real,
researched data or synthetically generated for modeling purposes.

## Current state

- **Real data**: 3 real facilities (`insert_data.py`) and 5 real source
  businesses in North Park / Otay Mesa / Downtown San Diego, hand-researched
  with citations (CalRecycle permits, news coverage, etc.) noted in
  `source_citation`/`notes` columns. Coordinates and category tags are
  approximate in places — see inline notes in `insert_data.py`.
- **Synthetic data**: `insert_synthetic_data.py` adds additional synthetic
  facilities, sources, and sinks (all flagged `is_synthetic = 1`) purely to
  densify the network graph for modeling/testing purposes. These are not
  real locations.
- **Sinks and edges**: the `sinks` table is currently populated only with
  synthetic rows (no real sink data yet). The `edges` table is defined but
  empty — no flow connections have been created yet.

## Running migrations

Migrations live in `migrations/`, numbered in the order they should be
applied. Each one is a standalone, idempotent script (safe to re-run) — run
them in order after `db_setup.py`:

```
python db_setup.py
python insert_data.py
python migrations/001_add_address.py
python migrations/002_unique_address_constraint.py
python migrations/003_add_is_synthetic_column.py
python insert_synthetic_data.py
python migrations/004_backfill_synthetic_facility_address.py
```

There is no migration-tracking table — idempotency is handled per-script
(checking for existing columns/rows before changing anything), so re-running
the full sequence on an already-migrated database is safe.

## Direction

The eventual goal is to load `sources`, `facilities`, `sinks`, and `edges`
into a NetworkX graph and run flow-network analysis (e.g. max-flow /
min-cost-flow) to evaluate how well San Diego's current and planned
composting/AD capacity can absorb SB 1383-mandated organic waste diversion,
and where bottlenecks or underused capacity exist. `scratch/01_basics.py` is
an early, standalone NetworkX exploration and is not wired into the data
pipeline.
