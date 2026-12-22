"""Local backup integrity and transactional restore demonstration."""
import hashlib
import json
import shutil
import sqlite3
import tempfile
from pathlib import Path

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def restore(backup, target, expected):
    if digest(backup) != expected:
        raise ValueError("Backup digest mismatch")
    if target.exists():
        raise ValueError("Restore target must be new")
    shutil.copyfile(backup, target)
    with sqlite3.connect(target) as db:
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Database integrity failure")
        return db.execute("SELECT id, amount FROM transactions ORDER BY id").fetchall()

def exercise():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        source, backup, target = (root / n for n in ("source.db", "backup.db", "restored.db"))
        with sqlite3.connect(source) as db:
            db.execute("CREATE TABLE transactions (id INTEGER PRIMARY KEY, amount INTEGER)")
            db.executemany("INSERT INTO transactions VALUES (?,?)", [(1,100),(2,250)])
            db.commit()
            with sqlite3.connect(backup) as copy:
                db.backup(copy)
            db.execute("INSERT INTO transactions VALUES (3, 50)")
        expected = digest(backup)
        rows = restore(backup, target, expected)
        if rows != [(1,100),(2,250)]:
            raise ValueError("Business data acceptance failed")
        return {"integrity_verified": True, "restored_transactions": len(rows),
                "transactions_after_backup_not_recovered": 1}

if __name__ == "__main__":
    print(json.dumps(exercise(), indent=2))
