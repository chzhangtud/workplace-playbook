"""Synthetic absolute position images. Run with Python 3; no external I/O."""
import sqlite3
from itertools import permutations

# One synthetic trading-day/account/contract/side/bucket key per row.
KEY = "D1|SIM|INDEX-FUT|LONG|TODAY"
UPSERT = """
INSERT INTO positions VALUES (?, ?, ?)
ON CONFLICT(k) DO UPDATE SET seq=excluded.seq, qty=excluded.qty
"""
GUARDED = UPSERT + " WHERE excluded.seq > positions.seq"


def replay(events, mode):
    """Each event is (path, recovery_epoch, position_seq, absolute_qty)."""
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE positions(k TEXT PRIMARY KEY, seq INT, qty INT)")
        for path, epoch, seq, qty in events:
            if mode in ("epoch-only", "candidate") and epoch != 7:
                continue
            if path == "snapshot" and mode in ("#781", "epoch-only"):
                db.execute(UPSERT, (KEY, seq, qty))
                continue
            with db:
                db.execute(GUARDED, (KEY, seq, qty))
                row = db.execute("SELECT seq, qty FROM positions WHERE k=?", (KEY,)).fetchone()
                if row[0] == seq and row[1] != qty:
                    raise ValueError("conflicting quantities at the same ledger version")
        return db.execute("SELECT seq, qty FROM positions WHERE k=?", (KEY,)).fetchone()
    finally:
        db.close()


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


if __name__ == "__main__":
    modes = ("main", "#781", "epoch-only", "candidate")
    for case, current, old in [
        ("open", (8842, 120), (8841, 20)),
        ("flat", (8843, 0), (8842, 120)),
    ]:
        live = ("live", 7, *current)
        snapshot = ("snapshot", 7, *old)
        results = [replay([live, snapshot], m) for m in modes]
        check(results, [current, old, old, current])
        print(case, dict(zip(modes, results)))
        for order in permutations([snapshot, live, live]):
            check(replay(order, "candidate"), current)
    # A retired loader cannot write even if its row has a higher sequence.
    check(replay([("live", 7, 8842, 120), ("snapshot", 6, 8843, 0)], "candidate"),
          (8842, 120))
    try:
        replay([("live", 7, 8842, 120), ("snapshot", 7, 8842, 20)], "candidate")
    except ValueError:
        print("PASS: same-version conflict rejected")
    else:
        raise AssertionError("conflicting image accepted")
