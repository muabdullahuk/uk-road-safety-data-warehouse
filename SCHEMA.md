# Reading the casualty warehouse

The fact table contains one row per casualty. A collision with three casualties contributes three rows. If each carries the reported event total of three, summing the field produces nine.

| Fact field | Lookup | Audit question |
| --- | --- | --- |
| collision_index | dim_collision | Is this collision key present? |
| casualty_id | dim_casualty | Is this individual casualty key present? |
| time_id | dim_time | Is the time reference present? |
| vehicle_reference | dim_vehicle | Does the reference occur anywhere in the dimension? |
| number_of_casualties | Repeated event attribute | Does every row contain the observed group count? |

The vehicle check is deliberately weak. A reference reused across events can pass even when linked to the wrong collision. Confirm a collision-specific vehicle key before using vehicle attributes.

## Investigate discrepancies

Run on a read-only copy. This query returns one row per inconsistent collision for local review. Keep identifiers outside published reports.

```sql
SELECT collision_index, COUNT(*) AS observed,
       COUNT(number_of_casualties) AS populated,
       MIN(number_of_casualties) AS smallest,
       MAX(number_of_casualties) AS largest
FROM fact_collisions
GROUP BY collision_index
HAVING COUNT(number_of_casualties) <> COUNT(*)
    OR MIN(number_of_casualties) <> COUNT(*)
    OR MAX(number_of_casualties) <> COUNT(*)
```

Use distinct collision IDs for events and distinct casualty IDs for people recorded in those events. Check key completeness and uniqueness before interpreting either measure. The regression tests use an in-memory SQLite database and require no warehouse download.
