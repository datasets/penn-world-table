"""Build Penn World Table 11.0 (Groningen Growth and Development Centre) as CSV from the official workbook,
https://dataverse.nl/api/access/datafile/554105 (pwt110.xlsx, kept in archive/).
Writes data/pwt.csv (the Data sheet, one row per country and year) and data/variables.csv (the Legend sheet).
Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent


def fmt(v):
    if v is None or v == "":
        return ""
    if isinstance(v, float):
        return f"{v:.10g}"
    return str(v).strip()


def main():
    wb = openpyxl.load_workbook(ROOT / "archive" / "pwt110.xlsx", read_only=True, data_only=True)
    rows = wb["Data"].iter_rows(values_only=True)
    head = [str(h) for h in next(rows)]
    assert head[:4] == ["countrycode", "country", "currency_unit", "year"] and len(head) == 51, head
    out = [[fmt(v) for v in r[:len(head)]] for r in rows if r and r[0]]
    assert len({r[0] for r in out}) == 185 and min(int(r[3]) for r in out) == 1950, len(out)
    with open(ROOT / "data" / "pwt.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(out)
    legend, group = [], ""
    for r in wb["Legend"].iter_rows(values_only=True):
        name, definition = (fmt(r[0]) if r else ""), (fmt(r[1]) if r and len(r) > 1 else "")
        if name in ("", "Variable name"):
            continue
        if not definition:
            group = name
            continue
        legend.append([name, " ".join(definition.split()), group])
    assert [v[0] for v in legend] == head, set(head) ^ {v[0] for v in legend}
    with open(ROOT / "data" / "variables.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["variable", "definition", "group"])
        w.writerows(legend)
    print(f"{len(out)} rows, {len({r[0] for r in out})} countries; {len(legend)} variables")


if __name__ == "__main__":
    main()
