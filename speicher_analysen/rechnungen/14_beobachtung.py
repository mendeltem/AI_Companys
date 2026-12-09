# Beobachtungsliste: welche Zahl wann kommt, was sie zeigt und ab welcher Schwelle sie die Kette bricht.
#
#   Kette: Anwendungen wachsen -> Bitnachfrage waechst schneller als Dichte und Fabriken
#          -> HBM kannibalisiert Wafer -> DRAM bleibt knapp -> hohe Margen -> freier Cashflow -> Dividende
#
# Neue Werte in daten/beobachtungsliste.csv eintragen (letzter_wert, stand_wert), den naechsten Termin
# nachziehen und neu laufen lassen. Die Ausgabe haengt vom heutigen Datum ab.

import csv
import json
from datetime import date, timedelta
from pathlib import Path

P = Path(__file__).resolve().parent.parent
zeilen = list(csv.DictReader(open(P / "daten" / "beobachtungsliste.csv", encoding="utf-8")))
heute = date.today()
fenster = 45

print(f"Stand {heute}, {len(zeilen)} Zahlen")
print()

termine = sorted([z for z in zeilen if z["naechster_termin"]], key=lambda z: z["naechster_termin"])

print(f"TERMINE IN DEN NAECHSTEN {fenster} TAGEN")
for z in termine:
    tag = date.fromisoformat(z["naechster_termin"])
    if heute <= tag <= heute + timedelta(days=fenster):
        print(f"  {z['naechster_termin']} {z['termin_art']:<11} [{z['nr']:>2}] {z['kennzahl']}")
print()

print("TERMIN VORBEI (Wert eintragen, naechsten Termin nachziehen)")
vorbei = [z for z in termine if date.fromisoformat(z["naechster_termin"]) < heute]
for z in vorbei:
    print(f"  {z['naechster_termin']} [{z['nr']:>2}] {z['kennzahl']}")
if not vorbei:
    print("  keine")
print()

print("STATUS (von Hand gesetzt: ok, achtung, gekippt, offen)")
for st in ["gekippt", "achtung", "ok", "offen"]:
    nummern = [z["nr"] for z in zeilen if z["status"] == st]
    print(f"  {st:<8} {len(nummern):>2}  {' '.join(nummern)}")
print()

print("ZUERST ANSEHEN (prio 1)")
for z in [z for z in zeilen if z["prio"] == "1"]:
    print(f"  [{z['nr']:>2}] {z['kennzahl']}  ({z['status']})")
    print(f"       zeigt:   {z['zeigt']}")
    print(f"       kippt:   {z['schwelle']} [{z['schwelle_art']}]")
    if z["letzter_wert"]:
        print(f"       zuletzt: {z['letzter_wert']} ({z['stand_wert'] or 'ohne Datum'})")
print()

for bereich in ["vorlauf", "gleichlauf", "quartal", "speicher_je_rechenleistung", "anwendungen", "binaer", "graduell"]:
    print(bereich.upper())
    for z in [z for z in zeilen if z["bereich"] == bereich]:
        print(f"  [{z['nr']:>2}] {z['kennzahl']}  ({z['rhythmus']}; {z['quelle']}; Tier {z['tier'] or '-'})")
        print(f"       kippt: {z['schwelle']} [{z['schwelle_art']}]  bezug: {z['bezug']}")
        if z["letzter_wert"]:
            print(f"       zuletzt: {z['letzter_wert']} ({z['stand_wert'] or 'ohne Datum'})")
    print()

print("SCHWELLEN NACH HERKUNFT")
for art in ["these", "setzung", "hinweis", "ereignis"]:
    print(f"  {art:<9} {sum(z['schwelle_art'] == art for z in zeilen):>2}")
print()

print("BEZUG")
for teil in ["Nachfrage", "T2-kurz", "T2-B1", "T2-B2", "T2-B3", "T2-B4", "A2"]:
    print(f"  {teil:<10} {sum(teil in z['bezug'].split() for z in zeilen):>2} Zahlen")
print()

print("Lesart: these = Schwelle aus T2, einer Rechnung oder einer Firmenzusage; setzung = eigene Schwelle, nicht")
print("geprueft; hinweis = keine feste Schwelle; ereignis = binaeres Risiko, getrennt von den graduellen.")
print("Nachfrage = erstes Glied der Kette (fliesst das Geld zurueck?); T2-B1 bis B4 = langfristige Bruchindikatoren")
print("in T2 (Angebot ab 2029, Anteil gegen Samsung, 3D-DRAM, Kapazitaetsdilemma); T2-kurz = kurzfristige")
print("Bruchindikatoren in T2; A2 = Dividende aus dem freien Cashflow (Rechnung 12).")
print("Eine einzelne Schwelle bricht die These nicht; zaehlt, ob mehrere Zahlen derselben Gruppe gleichzeitig kippen.")

# Fuer den Reiter "Beobachtung" auf nvidia-oekosystem.html; werkzeuge/beobachtung.py traegt ihn auf.
json.dump({"_stand": heute.isoformat(), "zeilen": zeilen},
          open(P.parent / "beobachtung.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print()
print("-> beobachtung.json im Repository (Reiter Beobachtung auf der Seite)")
