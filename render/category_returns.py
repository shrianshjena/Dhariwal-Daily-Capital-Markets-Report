"""Category returns for six equity categories from AMFI's NAV history reports.

Usage: python3 -I render/category_returns.py <raw_dir> <out_dir>
Keep <raw_dir> and <out_dir> outside the repository (a scratch folder): the internal CSV names
every scheme and is for checking only; copy just category_returns.json to
data/monthly/<YYYY-MM>-category-returns.json. END and PERIODS below are set for each issue.
Reads nav_<YYYY-MM-DD>.txt files (AMFI DownloadNAVHistoryReport_Po, open-ended schemes, a few days
ending on the reference date). For every Growth-option scheme in each category on 30 Nov 2026, finds
its last NAV on or before each reference date (by AMFI scheme code, which survives renames and
recategorisation), computes point-to-point returns (absolute up to one year, CAGR beyond), and writes
category averages, medians, counts and the strongest and weakest scheme return (kept unnamed in the
newsletter; names stay in the internal CSV for checking only).
"""
import csv
import datetime as dt
import json
import re
import statistics
import sys
from pathlib import Path

RAW, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

CATS = {
    "Large Cap Fund": "Large Cap",
    "Mid Cap Fund": "Mid Cap",
    "Small Cap Fund": "Small Cap",
    "Multi Cap Fund": "Multi Cap",
    "Flexi Cap Fund": "Flexi Cap",
    "Large & Mid Cap Fund": "Large & Mid Cap",
}
END = dt.date(2026, 11, 30)
PERIODS = [  # key, label, reference date, annualise
    ("nov", "November 2026", dt.date(2026, 10, 30), False),
    ("since_low", "Since 8 Oct 2026", dt.date(2026, 10, 8), False),
    ("m3", "3 months", dt.date(2026, 8, 30), False),
    ("y1", "1 year", dt.date(2025, 11, 30), False),
    ("y3", "3 years", dt.date(2023, 11, 30), True),
    ("y5", "5 years", dt.date(2021, 11, 30), True),
    ("y10", "10 years", dt.date(2016, 11, 30), True),
]
# AMFI's file uses both "Equity Scheme - X" and the 2026 master circular's "Equity Schemes - X"
HEAD = re.compile(r"^Open Ended Schemes\s*\(\s*Equity Schemes?\s*-\s*(.+?)\s*\)\s*$")


def parse(path, want_cats=False):
    """code -> list of (date, nav, name, plan, option, category)"""
    out, cat = {}, None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line:
            continue
        m = HEAD.match(line)
        if m:
            cat = m.group(1)
            continue
        if line.startswith("Open Ended Schemes") or line.startswith("Close Ended") or line.startswith("Interval Fund"):
            cat = None  # a non-equity or other header
            continue
        parts = line.split(";")
        if len(parts) < 8 or not parts[0].isdigit():
            continue
        try:
            nav = float(parts[6])
            d = dt.datetime.strptime(parts[7], "%d-%b-%Y").date()
        except ValueError:
            continue
        if nav <= 0:
            continue
        out.setdefault(int(parts[0]), []).append((d, nav, parts[1], parts[2], parts[3], cat))
    return out


def last_on_or_before(series, day):
    c = [x for x in series if x[0] <= day]
    return max(c, key=lambda x: x[0]) if c else None


end = parse(RAW / "nav_2026-11-30.txt")
starts = {k: parse(RAW / f"nav_{ref.isoformat()}.txt") for k, _, ref, _ in PERIODS}

schemes = []
for code, series in end.items():
    last = last_on_or_before(series, END)
    if not last:
        continue
    d_end, nav_end, name, plan, option, cat = last
    low = name.lower()
    if not plan:        # some AMCs leave plan and option blank: read them from the scheme name
        plan = "Direct Plan" if "direct" in low else "Regular Plan" if "regular" in low else ""
    if not option:
        option = "Growth" if "growth" in low and not any(x in low for x in ("idcw", "dividend", "bonus")) else ""
    if cat not in CATS or "GROWTH" not in option.upper() or not plan:
        continue        # legacy plans such as "Plan B" or "Plan C" have neither label and are left out
    # AMFI's file sometimes labels an income distribution (IDCW) line "Growth" in the option
    # column (two such lines in these categories on 30 Nov 2026), so the scheme name decides as well
    if any(x in low for x in ("idcw", "dividend", "income distribution", "payout", "reinvest")):
        continue
    if "segregated" in low or "bonus" in low:
        continue
    row = {"code": code, "name": name, "plan": "Direct" if "direct" in plan.lower() else "Regular",
           "category": CATS[cat], "nav_end": nav_end, "end_date": d_end.isoformat()}
    for key, _, ref, ann in PERIODS:
        s = starts[key].get(code)
        st = last_on_or_before(s, ref) if s else None
        if not st or (ref - st[0]).days > 6:          # no NAV within a week of the reference date
            row[key] = None
            continue
        days = (d_end - st[0]).days
        r = nav_end / st[1]
        row[key] = round(((r ** (365 / days)) - 1) * 100 if ann else (r - 1) * 100, 2)
        row[key + "_start"] = st[0].isoformat()
    schemes.append(row)

# internal CSV for checking (names stay internal)
cols = ["category", "plan", "code", "name", "nav_end", "end_date"] + [k for k, *_ in PERIODS]
with open(OUT / "category_schemes_internal.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for r in sorted(schemes, key=lambda x: (x["category"], x["plan"], x["name"])):
        w.writerow(r)

summary = {"as_of": END.isoformat(), "source": "AMFI NAV history (portal.amfiindia.com DownloadNAVHistoryReport_Po)",
           "method": "Growth option; point-to-point; absolute up to 1 year, CAGR for 3, 5 and 10 years; "
                     "schemes without a NAV within a week of the start date are left out of that period",
           "periods": [{"key": k, "label": l, "start": r.isoformat(), "annualised": a} for k, l, r, a in PERIODS],
           "categories": {}}
flags = []
for cat in CATS.values():
    summary["categories"][cat] = {}
    for plan in ("Regular", "Direct"):
        rows = [s for s in schemes if s["category"] == cat and s["plan"] == plan]
        st = {"schemes": len(rows)}
        for k, *_ in PERIODS:
            vals = [s[k] for s in rows if s[k] is not None]
            if not vals:
                st[k] = None
                continue
            st[k] = {"n": len(vals), "avg": round(statistics.mean(vals), 2), "median": round(statistics.median(vals), 2),
                     "max": max(vals), "min": min(vals)}
            for s in rows:
                v = s[k]
                if v is not None and (v > 150 or v < -60 or (k in ("nov", "since_low") and abs(v) > 40)):
                    flags.append(f"{cat} {plan} {k} {v} {s['name']}")
        summary["categories"][cat][plan] = st
summary["flags"] = flags
(OUT / "category_returns.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")

for cat, plans in summary["categories"].items():
    for plan, st in plans.items():
        print(f"{cat:16} {plan:8} n={st['schemes']:>3} " + "  ".join(
            f"{k}:{st[k]['avg']:+.2f} [{st[k]['min']:+.2f},{st[k]['max']:+.2f}] n{st[k]['n']}" if st[k] else f"{k}:-"
            for k, *_ in PERIODS))
print("flags:", flags[:20])
