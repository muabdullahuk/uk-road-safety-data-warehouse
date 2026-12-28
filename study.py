"""Read-only audit of the supplied SQLite warehouse."""
from contextlib import closing
from pathlib import Path
import json
import sqlite3
import sys


def audit(db):
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA query_only=ON')
    if db.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
        raise ValueError('SQLite integrity check failed')
    sql = Path(__file__).with_name('audit.sql').read_text()
    result = dict(db.execute(sql).fetchone())
    for dimension, key in [('collision','collision_index'), ('time','time_id'),
                           ('casualty','casualty_id'), ('vehicle','vehicle_reference')]:
        result['unmatched_'+dimension] = db.execute(
            f'SELECT count(*) FROM fact_collisions WHERE {key} IS NULL OR '
            f'{key} NOT IN (SELECT {key} FROM dim_{dimension} WHERE {key} IS NOT NULL)'
        ).fetchone()[0]
    return result


if __name__ == '__main__':
    uri = Path(sys.argv[1]).resolve().as_uri() + '?mode=ro'
    with closing(sqlite3.connect(uri, uri=True)) as db:
        print(json.dumps(audit(db),indent=2))
