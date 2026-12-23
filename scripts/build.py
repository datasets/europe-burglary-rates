"""Build data/*.csv from archive/crim_off_cat.csv (Eurostat, police-recorded offences by offence category).
    python3 scripts/build.py        (standard library only)

rates.csv    one row per country and year: offences per 100,000 people and numbers of offences
change.csv   one row per country: how home burglary has changed since the last break in its series
breaks.csv   years when a country's figures jump or its counting changed, from scripts/breaks.csv

scripts/breaks.csv was read by hand from a scan of each series, year with a figure to next year with a figure: the
rate rises by half or more, or falls by a third or more, the higher rate is at least FLOOR and the higher number at
least 100. Left out: falls of less than half in 2020 and 2021 (the pandemic), changes short of a doubling or halving in
SMALL countries, all of Liechtenstein, and Latvia's steady slide before 2016. A few smaller jumps with a reason are listed too.
The build prints any jump the scan finds in the newest year that is not yet listed.

Stops if columns, units, offence codes, flags or the list of countries change, a key repeats, a rate is
implausible, or the file holds fewer figures than before.
"""
import csv, pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["DATAFLOW", "LAST UPDATE", "freq", "iccs", "unit", "geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"]
OFFENCES = {"ICCS05012": ("home burglary", "home_burglary_rate", "home_burglaries"),
            "ICCS0501": ("burglary", "burglary_rate", "burglaries"),
            "ICCS0502": ("theft", "theft_rate", "thefts"),
            "ICCS05021": ("vehicle theft", "vehicle_theft_rate", "vehicle_thefts"),
            "ICCS0401": ("robbery", "robbery_rate", "robberies")}
MIN_FIGURES = 6100
COMPARE_FROM = 2012
FLOOR = {"home burglary": 20, "burglary": 20, "theft": 50, "vehicle theft": 10, "robbery": 10}
SMALL = {"IS", "LU", "MT", "ME", "CY"}


def stop(msg):
    raise SystemExit(f"build: {msg}")


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


def tidy(text):
    """88.0 -> 88, 23.70 -> 23.7"""
    return f"{float(text):.2f}".rstrip("0").rstrip(".")


with open(ROOT / "scripts" / "countries.csv", newline="", encoding="utf-8") as f:
    countries = {r["eurostat_code"]: r for r in csv.DictReader(f)}

val = {}
with open(ROOT / "archive" / "crim_off_cat.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    if reader.fieldnames != HEADER:
        stop(f"columns changed: {reader.fieldnames}")
    for r in reader:
        if r["freq"] != "A" or r["iccs"] not in OFFENCES or r["unit"] not in ("NR", "P_HTHAB"):
            stop(f"unexpected row: {r}")
        if r["geo"] not in countries:
            stop(f"country not in scripts/countries.csv: {r['geo']}")
        if r["OBS_FLAG"] or r["CONF_STATUS"]:
            stop(f"Eurostat now flags figures; add a status column: {r}")
        k = (r["geo"], int(r["TIME_PERIOD"]), r["iccs"], r["unit"])
        if k in val:
            stop(f"repeated key {k}")
        if r["OBS_VALUE"]:
            if not 0 <= float(r["OBS_VALUE"]) < (1e7 if r["unit"] == "NR" else 10000):
                stop(f"implausible value: {r}")
            val[k] = r["OBS_VALUE"]
if len(val) < MIN_FIGURES:
    stop(f"only {len(val)} figures, expected at least {MIN_FIGURES}")
if {k[0] for k in val} != set(countries):
    stop(f"countries gone: {sorted(set(countries) - {k[0] for k in val})}")
if {k[2] for k in val} != set(OFFENCES):
    stop("an offence has gone")
years = sorted({k[1] for k in val})
if years != list(range(2008, years[-1] + 1)):
    stop(f"years have gaps: {years}")

rows = []
for g, c in countries.items():
    for y in years:
        cells = [val.get((g, y, i, u), "") for u in ("P_HTHAB", "NR") for i in OFFENCES]
        if any(cells):
            rows.append([c["country"], c["iso2"], c["iso3"], c["eu_member"], y] + [tidy(x) if x else "" for x in cells])
write("rates.csv", ["country", "iso2", "iso3", "eu_member", "year"] + [o[1] for o in OFFENCES.values()] + [o[2] for o in OFFENCES.values()], rows)

code = {o[0]: i for i, o in OFFENCES.items()}
last_break, listed, out = defaultdict(int), set(), []
with open(ROOT / "scripts" / "breaks.csv", newline="", encoding="utf-8") as f:
    for b in csv.DictReader(f):
        g, y, i = b["eurostat_code"], int(b["first_year"]), code[b["offence"]]
        have = sorted(k[1] for k in val if k[0] == g and k[2] == i and k[3] == "P_HTHAB")
        before = max(x for x in have if x < y)
        if y not in have:
            stop(f"break year has no figure: {b}")
        listed.add((g, i, y))
        if b["offence"] == "home burglary":
            last_break[g] = max(last_break[g], y)
        out.append([countries[g]["country"], countries[g]["iso3"], b["offence"], y, tidy(val[g, y, i, "P_HTHAB"]), before,
                    tidy(val[g, before, i, "P_HTHAB"]), b["basis"], b["note"]])
write("breaks.csv", ["country", "iso3", "offence", "first_year", "rate", "previous_year", "previous_rate", "basis", "note"],
      sorted(out, key=lambda r: (list(code).index(r[2]), r[0], r[3])))

change = []
for g, c in countries.items():
    s = {k[1]: float(v) for k, v in val.items() if k[0] == g and k[2:] == ("ICCS05012", "P_HTHAB") and k[1] >= last_break[g]}
    if len(s) < 2:
        continue
    first, last = min(s), max(s)
    peak = max(s, key=lambda y: (s[y], -y))
    since = f"{100 * (s[last] / s[COMPARE_FROM] - 1):.1f}" if COMPARE_FROM in s and last == years[-1] else ""
    change.append([c["country"], c["iso2"], c["iso3"], c["eu_member"], first, f"{s[first]:g}", peak, f"{s[peak]:g}", last, f"{s[last]:g}",
                   f"{100 * (s[last] / s[first] - 1):.1f}", since])
write("change.csv", ["country", "iso2", "iso3", "eu_member", "comparable_from", "first_rate", "peak_year", "peak_rate", "latest_year", "latest_rate",
                     "change_since_first_pct", "change_since_2012_pct"], change)
for (g, y, i, u), v in sorted(val.items()):
    before = [k[1] for k in val if k[0] == g and k[2] == i and k[3] == u and k[1] < y]
    if u != "P_HTHAB" or y != years[-1] or not before or (g, i, y) in listed or g == "LI":
        continue
    old, new = float(val[g, max(before), i, u]), float(v)
    number = max(float(val.get((g, x, i, "NR"), 0)) for x in (max(before), y))
    steep = (2, 0.5) if g in SMALL else (1.5, 2 / 3)
    if max(old, new) >= FLOOR[OFFENCES[i][0]] and number >= 100 and (new >= steep[0] * old or new <= steep[1] * old):
        print(f"check for a break: {countries[g]['country']} {OFFENCES[i][0]} {max(before)} {old} to {y} {new}")
print(f"{len(countries)} countries, {years[0]}-{years[-1]}")
