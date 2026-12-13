"""Single-host teaching model. Time is an integer supplied by the test."""
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
from contextlib import contextmanager


@contextmanager
def transaction(path):
    db = sqlite3.connect(path, isolation_level=None)
    try:
        db.execute("BEGIN IMMEDIATE")
        yield db
        db.commit()
    except BaseException:
        db.rollback()
        raise
    finally:
        db.close()


def start(path):
    with transaction(path) as db:
        db.execute("CREATE TABLE job(epoch INTEGER, expiry INTEGER, remaining INTEGER, phase TEXT)")
        db.execute("INSERT INTO job VALUES(0, 0, 2, 'ready')")


def state(path):
    with transaction(path) as db:
        return db.execute("SELECT * FROM job").fetchone()


def acquire(path, now):
    with transaction(path) as db:
        epoch, expiry, left, phase = db.execute("SELECT * FROM job").fetchone()
        if phase in ("done", "cancelled") or now < expiry:
            raise PermissionError("not available")
        db.execute("UPDATE job SET epoch=?, expiry=?", (epoch+1, now+10))
        return epoch+1


def transition(path, epoch, now, action):
    with transaction(path) as db:
        current, expiry, left, phase = db.execute("SELECT * FROM job").fetchone()
        if current != epoch or now >= expiry or phase in ("done", "cancelled"):
            raise PermissionError("stale or closed")
        if action == "reserve" and phase in ("ready","unknown") and left:
            db.execute("UPDATE job SET remaining=remaining-1, phase='pending'")
        elif action == "recover" and phase == "pending":
            db.execute("UPDATE job SET phase='unknown'")
        elif action == "complete" and phase == "pending":
            db.execute("UPDATE job SET phase='done'")
        else:
            raise ValueError("invalid transition or no allowance")


def cancel(path):
    with transaction(path) as db:
        db.execute("UPDATE job SET epoch=epoch+1, phase='cancelled' WHERE phase NOT IN ('done','cancelled')")


def choose(phase, left):
    if phase in ("ready","unknown") and left:
        return "lookup"
    return "stop"


def lookup(capabilities):
    if "read_booking" not in capabilities:
        raise PermissionError("missing read capability")
    return "matched"  # synthetic scoped validator result


def demo(path):
    start(path)
    first = acquire(path, 0)
    transition(path, first, 1, "reserve")
    print("worker A lost", state(path))
    second = acquire(path, 10)
    transition(path, second, 10, "recover")
    print("worker B resumed", state(path))
    try:
        transition(path, first, 11, "complete")
    except PermissionError:
        print("late completion rejected")
    _, _, left, phase = state(path)
    if choose(phase, left) == "lookup":
        transition(path, second, 12, "reserve")
        if lookup({"read_booking"}) == "matched":
            transition(path, second, 13, "complete")
    print("final",state(path))


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        demo(Path(folder)/"job.db")
