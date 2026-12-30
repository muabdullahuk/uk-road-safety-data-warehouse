# Counting collisions correctly in a casualty-level warehouse

![How a join inflates the casualty count](figure.svg)

A collision can involve several casualties. Summing an event-level casualty count after joining it to each casualty inflated the total by **420,050** in the recovered warehouse.

| Measure | Count |
|---|---:|
| Distinct collision IDs | 503,475 |
| Collisions with multiple casualties | 93,833 |
| Fact rows and distinct casualty IDs | 640,522 |
| Naive sum of repeated casualty counts | 1,060,572 |

## Reproduce the counting error without the database

A collision involving two casualties contributes two rows, each reporting two casualties. A second collision contributes one row. The repeated totals add to five even though only three people appear.

```sql
WITH sample(collision_id, casualty_id, reported_total) AS (
  VALUES ('A', 1, 2), ('A', 2, 2), ('B', 3, 1)
)
SELECT COUNT(DISTINCT collision_id) AS collisions,
       COUNT(DISTINCT casualty_id) AS people,
       SUM(reported_total) AS repeated_sum
FROM sample;
```

Expected output is **2 collisions, 3 people and a repeated sum of 5**. In the full warehouse, the same error adds 420,050 to the true count of 640,522. The [audit query](audit.sql) also flags missing totals and conflicting counts within a collision.

## Audit design

[SQL](audit.sql) groups by collision before comparing recorded counts to observed row counts. [Python](study.py) opens an existing SQLite file in read-only mode, runs the integrity check and tests key membership in four dimensions. No mismatches were detected in this snapshot. Key membership cannot establish that the right vehicle was linked to each casualty. Vehicle references may repeat across collisions.

For event frequency use distinct collision IDs. For individual counts use unique casualty IDs. The [result](results.json) captures an audit of a saved database. Rebuilding from raw files still requires the original collision, vehicle and casualty extracts.

## Choosing a denominator

The repeated sum overstates the distinct casualty count by 65.58%. The audit checks every row for missing counts before comparing group minima and maxima. See the [schema and investigation query](SCHEMA.md) for the join keys and an example of the counting error.

The chart can be regenerated without private records. Install the optional plotting dependency with `python -m pip install matplotlib==3.10.8` and run `python figure.py` from the repository root.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m unittest -v
python study.py /path/to/road_safety_dw.db
```

## Provenance and scope

Portfolio adaptation of university work. Source records are omitted. Use only authorised inputs and keep them outside the repository.
