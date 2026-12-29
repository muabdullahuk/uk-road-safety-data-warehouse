WITH per_collision AS (
  SELECT collision_index, count(*) AS observed, count(number_of_casualties) AS populated,
         min(number_of_casualties) AS reported_min,
         max(number_of_casualties) AS reported_max
  FROM fact_collisions
  GROUP BY collision_index
)
SELECT count(*) AS collisions, sum(observed) AS rows_at_casualty_grain,
       sum(CASE WHEN observed > 1 THEN 1 ELSE 0 END) AS multi_casualty_events,
       sum(CASE WHEN populated <> observed OR reported_min <> observed
                OR reported_max <> observed THEN 1 ELSE 0 END) AS inconsistent_events,
       (SELECT count(DISTINCT casualty_id) FROM fact_collisions) AS unique_casualties,
       (SELECT sum(number_of_casualties) FROM fact_collisions) AS naive_sum
FROM per_collision;
