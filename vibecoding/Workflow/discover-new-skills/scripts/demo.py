"""Replay two fictional catalog imports using only Python's standard library."""
import csv
from io import StringIO


def import_prices(source, *, select_by_name):
    header, *rows = csv.reader(StringIO(source))
    item = header.index("item") if select_by_name else 0
    column = header.index("price") if select_by_name else 1
    return {row[item]: int(row[column]) for row in rows}


def main():
    expected = {"bag": 24}
    for label, source in [
        ("Original", "item,price,stock\nbag,24,6"),
        ("Reordered", "item,stock,price\nbag,6,24"),
    ]:
        for by_name in (False, True):
            result = import_prices(source, select_by_name=by_name)
            should_pass = label == "Original" or by_name
            if (result == expected) != should_pass:
                raise SystemExit("Unexpected demo result")
            method = "header" if by_name else "column 2"
            status = "PASS" if result == expected else "FAIL (expected)"
            print(label, method, "expected", expected, "observed", result, status)


if __name__ == "__main__":
    main()
