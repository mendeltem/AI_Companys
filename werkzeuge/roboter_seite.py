# -*- coding: utf-8 -*-
# Liest speicher_analysen/daten/roboter_nischen.csv (91 Arbeitsnischen, je mit
# Ebene 1 bis 6 und Reifestufe 1 bis 4) und schreibt den Block
# <script id="roboter-daten"> in roboter.html. Mehrfach ausfuehrbar.
#
#     python werkzeuge/roboter_seite.py

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "speicher_analysen" / "daten" / "roboter_nischen.csv"
SEITE = ROOT / "roboter.html"
STAND = "2026-12-07"

zeilen = list(csv.DictReader(CSV.open(encoding="utf-8")))
print(len(zeilen), "Nischen gelesen")

# Die Pyramide braucht 36, 25, 16, 9, 4 und 1 Block auf den Ebenen 1 bis 6.
soll = {1: 36, 2: 25, 3: 16, 4: 9, 5: 4, 6: 1}
ist = Counter(int(z["ebene"]) for z in zeilen)
for e, n in soll.items():
    if ist[e] != n:
        raise SystemExit(f"Ebene {e}: {ist[e]} Nischen, die Pyramide braucht {n}")

ids = [z["id"] for z in zeilen]
if len(set(ids)) != len(ids):
    raise SystemExit("doppelte id in der CSV")

# Keine Gedankenstriche auf der Seite.
for z in zeilen:
    for k, v in z.items():
        if re.search("[\\u2013\\u2014]|--", v or ""):
            raise SystemExit(f"Strich in {z['id']} / {k}: {v}")

nischen = []
for z in zeilen:
    s = int(z["status"])
    if s not in (1, 2, 3, 4):
        raise SystemExit(f"Status {s} in {z['id']}")
    nischen.append({
        "id": z["id"],
        "e": int(z["ebene"]),
        "s": s,
        "de": z["name_de"],
        "en": z["name_en"],
        "bsp": z["beispiele"],
        "tde": z["text_de"],
        "ten": z["text_en"],
    })

zaehlung = Counter((n["e"], n["s"]) for n in nischen)
for e in range(6, 0, -1):
    print("Ebene", e, [zaehlung[(e, s)] for s in (4, 3, 2, 1)])

daten = {"stand": STAND, "nischen": nischen}
text = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

alt = SEITE.read_text(encoding="utf-8")
neu, n = re.subn(r'(<script id="roboter-daten" type="application/json">)(.*?)(</script>)',
                 lambda m: m.group(1) + text + m.group(3), alt, count=1, flags=re.S)
if n != 1:
    raise SystemExit("Datenblock in roboter.html nicht gefunden")
if neu != alt:
    SEITE.write_text(neu, encoding="utf-8")
    print("roboter.html geschrieben,", len(text), "Zeichen Daten")
else:
    print("roboter.html unveraendert")
