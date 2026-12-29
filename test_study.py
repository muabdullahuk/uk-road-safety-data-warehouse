import unittest
import sqlite3
from study import audit


class Grain(unittest.TestCase):
    def test_multiple_casualties_and_unmatched_vehicle(self):
        with sqlite3.connect(':memory:') as db:
            db.executescript('''
            CREATE TABLE fact_collisions(collision_index,casualty_id,time_id,vehicle_reference,number_of_casualties);
            INSERT INTO fact_collisions VALUES (1,1,1,1,2),(1,2,1,2,2),(2,3,1,1,1);
            CREATE TABLE dim_collision AS SELECT DISTINCT collision_index FROM fact_collisions;
            CREATE TABLE dim_time AS SELECT 1 AS time_id;
            CREATE TABLE dim_vehicle AS SELECT 1 AS vehicle_reference;
            CREATE TABLE dim_casualty AS SELECT casualty_id FROM fact_collisions;
            ''')
            result = audit(db)
            self.assertEqual((result['collisions'],result['unique_casualties'],result['naive_sum']),(2,3,5))
            self.assertEqual(result['unmatched_vehicle'],1)
            with self.assertRaises(sqlite3.OperationalError):
                db.execute('DELETE FROM dim_time')

    def test_one_missing_count_in_a_collision(self):
        from pathlib import Path
        with sqlite3.connect(':memory:') as db:
            db.executescript("""
                CREATE TABLE fact_collisions(collision_index, casualty_id, number_of_casualties);
                INSERT INTO fact_collisions VALUES (1, 10, 2), (1, 11, NULL);
            """)
            sql = Path(__file__).with_name("audit.sql").read_text()
            db.row_factory = sqlite3.Row
            self.assertEqual(db.execute(sql).fetchone()["inconsistent_events"], 1)
