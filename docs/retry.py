"""Reproduce a lost response, overlapping submissions and a workspace control.
Run python -B retry.py beside lab.py. All records are temporary.
"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
from threading import Barrier

from lab import submit


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def exercise(path):
    # Baseline from the workshop. Even a sequential retry creates a duplicate
    # if the caller assigns a fresh key every time it loses a response.
    broken = {}
    submit(broken, 'attempt-1', 'CSV')
    submit(broken, 'attempt-2', 'CSV')
    require(len(broken) == 2, 'Expected a duplicate in the broken example')
    print('Baseline    Two attempts with different keys produced two jobs.')

    with closing(sqlite3.connect(path)) as db:
        db.execute('''CREATE TABLE jobs (
          id INTEGER PRIMARY KEY, workspace TEXT, request_key TEXT, format TEXT,
          UNIQUE (workspace, request_key))''')
        db.commit()

    def enqueue(workspace, key, fmt, gate=None):
        if fmt not in ('CSV', 'PDF'):
            raise ValueError('Choose one format')
        with closing(sqlite3.connect(path, timeout=10)) as db:
            if gate:
                gate.wait(timeout=10)
            with db:
                db.execute('''INSERT INTO jobs(workspace, request_key, format) VALUES (?, ?, ?)
                    ON CONFLICT(workspace, request_key) DO NOTHING''', (workspace, key, fmt))
                job, saved = db.execute('''SELECT id, format FROM jobs
                    WHERE workspace = ? AND request_key = ?''', (workspace, key)).fetchone()
                if fmt != saved:
                    raise ValueError('The same key cannot change format')
                return job

    def count():
        with closing(sqlite3.connect(path)) as db:
            return db.execute('SELECT COUNT(*) FROM jobs').fetchone()[0]

    # A closed connection loses its response after commit. Reopen and retry.
    enqueue('A', 'sample-1', 'CSV')
    first = enqueue('A', 'sample-1', 'CSV')
    require(count() == 1, 'Lost response created a duplicate')
    print('Reconnect   One committed job after the lost response and retry.')

    # Two callers start together on a fresh key, using separate connections.
    gate = Barrier(2)
    with ThreadPoolExecutor(max_workers=2) as pool:
        calls = [pool.submit(enqueue, 'A', 'sample-2', 'CSV', gate) for _ in range(2)]
        second, replay = [f.result() for f in calls]
    require(second == replay and first != second and count() == 2, 'Unexpected race result')
    print('Overlap     Both callers received the same ID for the new key.')

    try:
        enqueue('A', 'sample-1', 'PDF')
    except ValueError:
        pass
    else:
        raise RuntimeError('A conflicting format was silently accepted')
    other = enqueue('B', 'sample-1', 'PDF')
    require(other not in (first, second) and count() == 3, 'Workspace collision')
    require(enqueue('A', 'sample-1', 'CSV') == first, 'Original job changed')
    print('Controls    Three jobs across two workspaces. Format conflict rejected.')
    print('Local pass  Job identity only. File delivery and user acceptance remain open.')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        exercise(Path(tmp) / 'jobs.db')
