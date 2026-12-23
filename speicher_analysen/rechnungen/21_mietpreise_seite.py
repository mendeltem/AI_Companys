# -*- coding: utf-8 -*-
# Baut mietpreise.json fuer die Firmenseite NVDA.
#   Marktreihe: GetDeploying, GPU rental price history, CC BY 4.0
#               https://getdeploying.com/dataset/gpu-prices  (Wochenwerte, nur die letzten 53 Wochen)
#   Archivreihe: daten/mietpreise/archivpreise.csv (20_mietpreise_archiv.py)
# Weil der Anbieter alte Wochen wegwirft, sammelt marktpreise.csv sie hier: jeder Lauf ergaenzt neue
# Wochen und behaelt die alten. Danach  python werkzeuge/mietpreise.py  fuer die HTML-Seite.
# Aufruf:  python 21_mietpreise_seite.py            (mit Abruf)
#          python 21_mietpreise_seite.py --lokal    (ohne Netz, nur aus den gespeicherten Dateien)
import csv, io, json, os, subprocess, sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.normpath(os.path.join(HIER, "..", ".."))
DATEN = os.path.join(HIER, "..", "daten", "mietpreise")
MARKT = os.path.join(DATEN, "marktpreise.csv")
SPALTEN = ["gpu", "woche", "art", "monate", "median_je_anbieter", "median_alle", "min", "max", "anbieter"]
# (Kuerzel, Name auf der Seite, Slug der Quelle, Farbplatz, Art, Monate)
GPUS = [("A100", "A100 (2020)", "nvidia-a100", 1, "ON_DEMAND", ""),
        ("H100", "H100 (2022)", "nvidia-h100", 2, "ON_DEMAND", ""),
        ("H200", "H200 (2024)", "nvidia-h200", 3, "ON_DEMAND", ""),
        ("B200", "B200 (2025)", "nvidia-b200", 4, "ON_DEMAND", ""),
        ("B300", "B300 (2025)", "nvidia-b300", 7, "ON_DEMAND", ""),
        ("R100", "R100 / Vera Rubin (2026)", "nvidia-vera-rubin", 8, "RESERVATION", "36")]

bestand = {}
if os.path.exists(MARKT):
    for z in csv.DictReader(open(MARKT, encoding="utf-8")):
        bestand[(z["gpu"], z["woche"])] = [z[s] for s in SPALTEN]

if "--lokal" not in sys.argv:
    for kurz, name, slug, platz, art, monate in GPUS:
        roh = subprocess.run(["curl", "-sfL", "-m", "60", "https://getdeploying.com/dataset/gpu-prices/%s.csv" % slug],
                             capture_output=True, text=True, check=True).stdout
        for z in csv.DictReader(io.StringIO(roh)):
            if z["billing_type"] == art and z["reservation_months"] == monate:
                bestand[(kurz, z["date"])] = [kurz, z["date"], art, monate, z["provider_median_price"], z["median_price"],
                                              z["min_price"], z["max_price"], z["provider_count"]]
    with open(MARKT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(SPALTEN)
        w.writerows(bestand[k] for k in sorted(bestand))

archiv = list(csv.DictReader(open(os.path.join(DATEN, "archivpreise.csv"), encoding="utf-8")))
gpus = []
for kurz, name, slug, platz, art, monate in GPUS:
    woche = [[z[1], round(float(z[4]), 2), int(z[8])] for k, z in sorted(bestand.items()) if k[0] == kurz]
    alt = [[z["datum"], float(z["usd_je_gpu_stunde"]), z["beleg"], z["anbieter"]] for z in archiv if z["gpu"] == kurz]
    gpus.append({"kurz": kurz, "name": name, "slot": platz, "vertrag": art != "ON_DEMAND", "woche": woche, "archiv": alt})
stand = max(z[1] for z in bestand.values())
with open(os.path.join(WURZEL, "mietpreise.json"), "w", encoding="utf-8", newline="") as f:
    json.dump({"stand": stand, "gpus": gpus}, f, ensure_ascii=False, indent=1)
for g in gpus:
    print(g["kurz"], len(g["woche"]), "Wochen", g["woche"][0], "->", g["woche"][-1], "| Archiv", len(g["archiv"]))
