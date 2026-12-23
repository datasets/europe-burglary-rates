"""Download police-recorded burglary, theft, vehicle theft and robbery from Eurostat's API into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes archive/crim_off_cat.csv as downloaded (about 1 MB) and archive/sources.json (URL, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/CRIM_OFF_CAT/"
       "A.ICCS0401+ICCS0501+ICCS05012+ICCS0502+ICCS05021.NR+P_HTHAB.?format=SDMX-CSV")

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=180) as r:
            body = r.read()
        if not body.startswith(b"DATAFLOW,"):
            raise ValueError(f"not the CSV expected: {body[:200]!r}")
        break
    except Exception as e:  # noqa: BLE001 - retry, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "crim_off_cat.csv").write_bytes(body)
print(f"{URL}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "crim_off_cat.csv", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
