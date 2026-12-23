"""Count real SQLite reads and replay a fictional page timeline. Python 3.8+."""
import sqlite3
from contextlib import closing


def orders(db, size, batch):
    rows = {i: [] for i, in db.execute(
        "SELECT id FROM orders WHERE shop=1 ORDER BY id LIMIT ?", (size,)
    )}
    if batch and rows:
        marks = ",".join("?" for _ in rows)
        for key, item in db.execute(
            f"SELECT parent, item FROM items WHERE parent IN ({marks}) ORDER BY parent, pos",
            tuple(rows),
        ):
            rows[key].append(item)
    else:
        for key in rows:
            rows[key] = [item for item, in db.execute(
                "SELECT item FROM items WHERE parent=? ORDER BY pos", (key,)
            )]
    return rows


def check(db):
    db.executescript("""
        CREATE TABLE orders(id INTEGER PRIMARY KEY, shop INTEGER);
        CREATE TABLE items(parent INTEGER, pos INTEGER, item TEXT);
        INSERT INTO orders VALUES(0,2);
        INSERT INTO items VALUES(0,1,'Other shop'),(1,2,'Tea'),(1,1,'Milk');
    """)
    db.executemany("INSERT INTO orders VALUES(?,1)", [(i,) for i in range(1, 41)])
    db.executemany("INSERT INTO items VALUES(?,1,'Bread')", [(i,) for i in range(3, 41)])
    reads = []
    db.set_trace_callback(reads.append)
    for size in (0, 1, 10, 40):
        expected = {i: {1: ['Milk', 'Tea'], 2: []}.get(i, ['Bread'])
                    for i in range(1, size + 1)}
        counts = []
        for batch in (False, True):
            reads.clear()
            result = orders(db, size, batch)
            counts.append(len(reads))
            if result != expected or list(result) != list(expected):
                raise SystemExit("Unexpected order, item, or shop data")
        if counts != [1 + size, 2 if size else 1]:
            raise SystemExit(f"Unexpected read counts {counts}")
        before, after = counts
        verdict = "FAIL" if before > 2 else "PASS"
        print(f"{size} orders | before {before} {verdict} | after {after} PASS | same data")

    # Both requests start together. Only the display condition changes.
    ready = {"orders": 300, "banner": 900}
    for required in (("orders", "banner"), ("orders",)):
        visible = max(ready[key] for key in required)
        print(f"Simulated wait for {' + '.join(required)} = {visible} ms")


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as connection:
        check(connection)
