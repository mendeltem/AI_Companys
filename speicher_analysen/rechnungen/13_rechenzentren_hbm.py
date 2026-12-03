# Ausbau der Rechenzentren beobachten: zeigt die gesicherten Zahlen je Seite und
# rechnet Rechenzentrumsleistung (GW) grob in GPUs und HBM um.
#
#   GPUs je GW  = 1.000.000 kW / kw_je_gpu_gesamt
#   HBM je GW   = GPUs je GW * hbm_gb_rubin
#
# Neue Berichte als Zeile in daten/rechenzentren_ausbau.csv anhaengen, dann neu laufen lassen.

import csv
from pathlib import Path

P = Path(__file__).resolve().parent.parent
par = {z["name"]: float(z["wert"]) for z in csv.DictReader(open(P / "daten" / "parameter.csv", encoding="utf-8"))}
zeilen = list(csv.DictReader(open(P / "daten" / "rechenzentren_ausbau.csv", encoding="utf-8")))

kw = par["kw_je_gpu_gesamt"]
gb = par["hbm_gb_rubin"]
gpus_je_gw = 1_000_000 / kw
pb_je_gw = gpus_je_gw * gb / 1_000_000

print(f"Umrechnung: {kw} kW je GPU gesamt, {gb:.0f} GB HBM je GPU (Rubin)")
print(f"  1 GW = {gpus_je_gw:,.0f} GPUs = {pb_je_gw:,.0f} PB HBM")
print()

# Bekannte Seiten zuerst, neue (gas, oel, kernkraft, netz, standorte, telekom) danach in Dateireihenfolge
seiten = ["strom", "kraftwerke", "rechenzentren", "bau", "kapital", "server"]
seiten += [s for s in dict.fromkeys(z["seite"] for z in zeilen) if s not in seiten]
for seite in seiten:
    print(seite.upper())
    for z in sorted([z for z in zeilen if z["seite"] == seite], key=lambda z: (z["kennzahl"], z["region"], z["stand"])):
        zeile = f"  {z['stand']:<11} {z['region']:<7} {z['kennzahl']:<52} {float(z['wert']):>8,.1f} {z['einheit']:<8} ({z['quelle']}, {z['tier']})"
        if seite == "rechenzentren" and z["einheit"] == "GW":
            zeile += f"  -> {float(z['wert']) * pb_je_gw / 1000:,.1f} EB HBM"
        print(zeile)
    print()

# Veraenderung gleicher Kennzahlen ueber die Zeit
print("VERLAUF (gleiche Kennzahl, Region und Quelle)")
gruppen = {}
for z in zeilen:
    gruppen.setdefault((z["kennzahl"], z["region"], z["quelle"].split(" ")[0]), []).append(z)
for (kennzahl, region, quelle), g in sorted(gruppen.items()):
    if len(g) < 2:
        continue
    g = sorted(g, key=lambda z: z["stand"])
    a, b = float(g[0]["wert"]), float(g[-1]["wert"])
    print(f"  {kennzahl} ({region}, {quelle}): {g[0]['stand']} {a:,.1f} -> {g[-1]['stand']} {b:,.1f} {g[-1]['einheit']}, {b / a - 1:+.0%}")

print()
print("Lesart: Zaehlungen unterscheiden sich stark je nach Definition (angekuendigt, in Entwicklung, im Bau, am Netz).")
print("Nur Zeilen derselben Quelle sind ueber die Zeit vergleichbar. Die HBM-Umrechnung ist eine Obergrenze,")
print("weil nicht jedes GW Rechenzentrum mit Rubin-GPUs gefuellt wird.")
