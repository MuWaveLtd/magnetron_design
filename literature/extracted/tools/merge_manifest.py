"""Merge manifest/*.csv fragments into manifest.csv and validate them.

  python merge_manifest.py            # merge + report problems (exit 1 if hard errors)
"""
import csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parents[1]          # literature/extracted
REPO = HERE.parents[1]
COLS = "id,type,book,chapter,section,title,printed_page,pdf_page,priority,tags,related_ids,status,evidence,knowledge,benchmark,notes".split(",")
TYPES = {"section", "equation", "figure", "table", "example", "exclusion"}
PRIO = {"Core", "Prerequisite", "Reference", "Out of scope"}
STATUS = {"extracted", "verified", "approved", ""}
KNOWN_TAGS = set(
    """hull hartree cutoff brillouin hub spoke guiding-centre crossed-field planar cylindrical dispersion space-harmonics
    pi-mode mode-separation strapping rising-sun coaxial vane hole-and-slot resonator q-factor loading coupling threshold
    operating-region efficiency power-limit thermal cooling cathode back-bombardment secondary-emission magnet scaling
    dimensionless design-procedure pushing pulling rieke performance-chart spectrum mode-competition boundary-conditions
    worked-example relativistic cw pulsed high-average-power frequency-limit breakdown multipactor pic boundary-assumption""".split())

errors, warnings, rows = [], [], {}
for frag in sorted((HERE / "manifest").glob("*.csv")):
    with open(frag, newline="") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != COLS:
            errors.append(f"{frag.name}: header mismatch: {rd.fieldnames}")
            continue
        for n, r in enumerate(rd, start=2):
            where = f"{frag.name}:{n} {r['id']}"
            if not r["id"]:
                errors.append(f"{where}: empty id"); continue
            if r["id"] in rows:
                errors.append(f"{where}: duplicate id (also in {rows[r['id']]['_src']})"); continue
            if r["type"] not in TYPES: errors.append(f"{where}: bad type {r['type']!r}")
            if r["priority"] not in PRIO: errors.append(f"{where}: bad priority {r['priority']!r}")
            if r["status"] not in STATUS: errors.append(f"{where}: bad status {r['status']!r}")
            if r["type"] != "exclusion" and not (r["printed_page"] and r["pdf_page"]):
                warnings.append(f"{where}: missing printed/pdf page")
            for t in filter(None, r["tags"].split(";")):
                if t.strip() not in KNOWN_TAGS: warnings.append(f"{where}: unknown tag {t!r}")
            for col in ("evidence", "knowledge", "benchmark"):
                for p in filter(None, r[col].split(";")):
                    path = REPO / p.strip().split("#")[0]
                    if not path.exists(): errors.append(f"{where}: {col} path missing: {p}")
            r["_src"] = frag.name
            rows[r["id"]] = r

for r in rows.values():
    for rid in filter(None, r["related_ids"].split(";")):
        if rid.strip() not in rows:
            warnings.append(f"{r['id']}: related id not in manifest: {rid.strip()}")

def key(r):
    return (r["book"], r["_src"], int(r["pdf_page"] or 0), r["id"])

out = HERE / "manifest.csv"
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
    w.writeheader()
    for r in sorted(rows.values(), key=key):
        w.writerow(r)

from collections import Counter
print(f"{len(rows)} items from {len(list((HERE/'manifest').glob('*.csv')))} fragments -> {out.relative_to(REPO)}")
print("by type:", dict(Counter(r["type"] for r in rows.values())))
print("by status:", dict(Counter(r["status"] for r in rows.values())))
print("by priority:", dict(Counter(r["priority"] for r in rows.values())))
for w_ in warnings: print("WARN ", w_)
for e in errors: print("ERROR", e)
sys.exit(1 if errors else 0)
