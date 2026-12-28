# Counting collisions correctly in a casualty-level warehouse

A collision can involve several casualties. Summing an event-level casualty count after joining it to each casualty inflated the total by **420,050** in the recovered warehouse.

| Measure | Count |
|---|---:|
| Distinct collision IDs | 503,475 |
| Collisions with multiple casualties | 93,833 |
| Fact rows and distinct casualty IDs | 640,522 |
| Naive sum of repeated casualty counts | 1,060,572 |

## Audit design

[SQL](audit.sql) groups by collision before comparing recorded counts to observed row counts. [Python](study.py) opens an existing SQLite file in read-only mode, runs the integrity check and tests key membership in four dimensions. No mismatches were detected in this snapshot. Key membership cannot establish that the right vehicle was linked to each casualty. Vehicle references may repeat across collisions.

For event frequency use distinct collision IDs. For individual counts use unique casualty IDs. The [result](results.json) captures an audit of a saved database. Rebuilding from raw files still requires the original collision, vehicle and casualty extracts.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m unittest -v
python study.py /path/to/road_safety_dw.db
```

## Provenance and scope

Portfolio adaptation of university work with AI-assisted redevelopment and testing. Source records are omitted. Use only authorised inputs and keep them outside the repository.
