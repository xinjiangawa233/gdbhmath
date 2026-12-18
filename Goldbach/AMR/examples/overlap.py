"""Enumerate all feasible four-cell tables for the README example."""
tables = [(t, 40-t, 50-t, 10+t) for t in range(101) if min(t,40-t,50-t,10+t)>=0]
for label, rows, expected in [
    ("margins", tables, "N"),
    ("neither <= 9", [r for r in tables if r[3] <= 9], "UNKNOWN"),
    ("neither >= 11", [r for r in tables if r[3] >= 11], "Y"),
]:
    verdict = "UNKNOWN" if not rows else "N" if any(r[0]==0 for r in rows) else "Y"
    assert verdict == expected
    print(label, verdict, len(rows), "tables", "minimum example", rows[0] if rows else None)
