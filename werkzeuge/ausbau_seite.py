# Baut den Datenblock von ausbau.html: KI-Ausbau nach Sektoren, mit Weltkugel.
#
# Liest
#   speicher_analysen/daten/ausbau_quellen.json     Standorte (Supply Atlas) und Nachfrage (Use-Case-Board),
#                                                    geholt von werkzeuge/ausbau_quellen.py
#   speicher_analysen/daten/rechenzentren_ausbau.csv Summen je Bereich (Strom, Gas, Rechenzentren, Kapital, ...)
#   speicher_analysen/daten/ausbau_firmen.csv        Ausbau-Kennzahlen je Firma aus den Quartalsberichten
#   speicher_analysen/daten/ausbau_standorte.csv     grosse KI-Rechenzentren mit Strom und Netz
#   speicher_analysen/daten/ausbau_kraftwerke.csv    Kraftwerke, die fuer Rechenzentren gebaut oder reaktiviert werden
#   speicher_analysen/daten/ausbau_fabs.csv          Chip-Fabs, Packaging und Speicherwerke im Bau oder Ausbau
#   speicher_analysen/daten/ausbau_telekom.csv       Seekabel und Glasfaserstrecken
#   nvidia-oekosystem.html (Block "daten")           letzte Quartalszahlen je Firma
#   beobachtung.json                                 Termine der Beobachtungsliste
#   speicher_analysen/daten/ausbau_englisch.csv      Uebersetzungen (de -> en) fuer die eigenen Texte
# und schreibt den Block <script id="ausbau-daten"> in ausbau.html. Mehrfach ausfuehrbar.
#
# Die Seite ist zweisprachig. Texte aus Supply Atlas und Use-Case-Board bringen ihr Englisch mit,
# die eigenen Texte (Kennzahl, Anmerkung, Einheit, ...) werden in ausbau_englisch.csv nachgeschlagen.
# Fehlt ein Text dort, haengt das Skript ihn mit leerer Spalte en an; die Seite zeigt so lange Deutsch.
#
#   python werkzeuge/ausbau_seite.py

import csv
import json
import math
import re
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "speicher_analysen" / "daten"
SEITE = ROOT / "ausbau.html"
heute = date.today()


def lies_csv(name):
    p = D / name
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def zahl(s):
    try:
        return float(str(s).replace(",", "."))
    except (TypeError, ValueError):
        return None


def km(a, b):
    # Abstand zweier Punkte auf der Erde (Haversine)
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


# Sektoren in der Reihenfolge der Kette: wer zahlt, was gebaut wird, was es braucht
SEKTOREN = [
    {"key": "nachfrage", "titel": "Cloud-Nachfrage", "titel_en": "Cloud demand",
     "firmen": ["MSFT", "GOOGL", "AMZN", "ORCL", "CRWV", "NBIS"],
     "seiten": ["nachfrage"], "kugel": ["nachfrage", "rechenzentren"],
     "frage": "Fließt das Geld zurück? Cloud-Umsatz, Auftragsbestand und Anwendungen im Einsatz.",
     "frage_en": "Is the money coming back? Cloud revenue, backlog and applications in use."},
    {"key": "kapital", "titel": "Kapital", "titel_en": "Capital", "firmen": ["MSFT", "GOOGL", "AMZN", "META", "ORCL"],
     "seiten": ["kapital"], "kugel": ["rechenzentren"],
     "frage": "Wie viel investieren die großen Abnehmer, und steigt es weiter?",
     "frage_en": "How much are the big buyers investing, and is it still rising?"},
    {"key": "chips", "titel": "Chips", "titel_en": "Chips", "firmen": ["NVDA", "AMD", "AVGO", "MRVL"],
     "seiten": [], "kugel": ["fabs"],
     "frage": "Wie viel Rechenleistung wird verkauft, und was sagen die Ausblicke?",
     "frage_en": "How much compute is being sold, and what do the outlooks say?"},
    {"key": "fabs", "titel": "Fabs und Packaging", "titel_en": "Fabs and packaging", "firmen": ["TSM", "ASML"],
     "seiten": ["fabs"], "kugel": ["fabs"],
     "frage": "Wo wird gefertigt und verpackt, und reicht die Kapazität?",
     "frage_en": "Where are chips made and packaged, and is there enough capacity?"},
    {"key": "speicher", "titel": "Speicher", "titel_en": "Memory", "firmen": ["SKHYNIX", "SAMSUNG", "MU"],
     "seiten": ["speicher"], "kugel": ["speicher"],
     "frage": "HBM und DRAM: knapp oder schon im Ausgleich?",
     "frage_en": "HBM and DRAM: still tight, or already balancing?"},
    {"key": "server", "titel": "Server, Netzwerk, Kühlung", "titel_en": "Servers, networking, cooling",
     "firmen": ["DELL", "HPE", "SMCI", "ANET", "VRT"],
     "seiten": ["server"], "kugel": ["rechenzentren"],
     "frage": "Auftragsbestand der Systembauer: wartet er auf Teile?",
     "frage_en": "System builders' backlog: is it waiting for parts?"},
    {"key": "rechenzentren", "titel": "Rechenzentren", "titel_en": "Data centers", "firmen": [],
     "seiten": ["rechenzentren", "bau", "standorte"], "kugel": ["rechenzentren"],
     "frage": "Wie viel GW sind im Bau, und wo ballt es sich?",
     "frage_en": "How many GW are under construction, and where does it cluster?"},
    {"key": "energie", "titel": "Energie", "titel_en": "Energy", "firmen": ["GEV"],
     "seiten": ["strom", "kraftwerke", "gas", "oel", "kernkraft", "netz"], "kugel": ["kraftwerke"],
     "frage": "Strom, Gas, Öl, Kernkraft und Netz: was bremst zuerst?",
     "frage_en": "Power, gas, oil, nuclear and the grid: which one binds first?"},
    {"key": "telekom", "titel": "Telekommunikation", "titel_en": "Telecommunications", "firmen": [],
     "seiten": ["telekom"], "kugel": ["telekom"],
     "frage": "Seekabel und Glasfaser zwischen den Rechenzentren.",
     "frage_en": "Subsea cables and fiber between the data centers."},
]
SEKTOR_JE_SPALTE = {"chips": "chips", "foundry": "fabs", "ausruestung": "fabs", "speicher": "speicher",
                    "server": "server", "netzwerk": "server", "kuehlung": "server", "energie": "energie"}

# Quellen der Schwesterseiten
quellen = json.load(open(D / "ausbau_quellen.json", encoding="utf-8"))

# Firmenzahlen aus nvidia-oekosystem.html
haupt = open(ROOT / "nvidia-oekosystem.html", encoding="utf-8").read()
m = re.search(r'<script id="daten" type="application/json">(.*?)</script>', haupt, re.S)
F = json.loads(m.group(1).replace("<\\/", "</"))["firmen"]
m = re.search(r'<script id="segmente" type="application/json">(.*?)</script>', haupt, re.S)
SEG = json.loads(m.group(1).replace("<\\/", "</"))

firmen = {}
for sym in sorted({s for sek in SEKTOREN for s in sek["firmen"]}):
    f = F.get(sym)
    if not f or not f.get("quartale"):
        print("keine Quartalszahlen:", sym)
        continue
    q = f["quartale"][0]
    ende = date.fromisoformat(q["ende"])
    vorjahr = [v for v in f["quartale"] if abs((ende - date.fromisoformat(v["ende"])).days - 365) <= 20]
    yoy = None
    if vorjahr and q.get("umsatz") and vorjahr[0].get("umsatz"):
        yoy = (q["umsatz"] / vorjahr[0]["umsatz"] - 1) * 100
    marge = q["operativ"] / q["umsatz"] * 100 if q.get("operativ") is not None and q.get("umsatz") else None
    firmen[sym] = {"symbol": sym, "name": f["name"], "rolle": f.get("rolle"), "waehrung": f.get("waehrung"),
                   "ende": q["ende"], "umsatz": q.get("umsatz"), "umsatz_yoy": yoy, "operativmarge": marge,
                   "quelle": q.get("quelle"), "kennzahlen": [], "naechster_bericht": None}

# Cloud-Sparten (Google Cloud, AWS, Intelligent Cloud, Oracle Cloud) aus den Segmentdaten der Hauptseite
cloud = []
for sym, sparten in [("GOOGL", ["Google Cloud"]), ("AMZN", ["AWS", "Amazon Web Services", "AWS Segment"]),
                     ("MSFT", ["Intelligent Cloud", "Microsoft Cloud"]), ("ORCL", ["Cloud And Software Business"])]:
    for name, reihe in SEG.get(sym, {}).get("sparten", {}).items():
        if any(name.lower().startswith(s.lower()) for s in sparten):
            punkte = sorted(reihe.items())[-9:]
            cloud.append({"symbol": sym, "sparte": name, "reihe": [[k, v] for k, v in punkte]})

# Ausbau-Kennzahlen je Firma (aus den Berichten, von Hand bzw. recherchiert)
for z in lies_csv("ausbau_firmen.csv"):
    sym = z["firma"]
    if sym not in firmen:
        f = F.get(sym)
        firmen[sym] = {"symbol": sym, "name": f["name"] if f else sym, "rolle": f.get("rolle") if f else None,
                       "kennzahlen": [], "naechster_bericht": None}
    if "capex" in z["kennzahl"].lower():
        sektor = "kapital"
    elif z["sektor"] == "kapital":
        sektor = "nachfrage"
    else:
        sektor = SEKTOR_JE_SPALTE.get(z["sektor"], z["sektor"])
    firmen[sym]["kennzahlen"].append({"sektor": sektor, "ende": z["ende"], "kennzahl": z["kennzahl"],
                                      "wert": zahl(z["wert"]), "einheit": z["einheit"],
                                      "yoy": zahl(z["gegen_vorjahr"]), "quelle": z["quelle"], "tier": z["tier"],
                                      "link": z["link"], "anmerkung": z["anmerkung"]})
    if z.get("naechster_bericht"):
        firmen[sym]["naechster_bericht"] = z["naechster_bericht"]

# Summen je Bereich
summen = []
for z in lies_csv("rechenzentren_ausbau.csv"):
    summen.append({"stand": z["stand"], "seite": z["seite"], "region": z["region"], "kennzahl": z["kennzahl"],
                   "wert": zahl(z["wert"]), "einheit": z["einheit"], "quelle": z["quelle"], "tier": z["tier"],
                   "link": z["link"], "anmerkung": z["anmerkung"]})

# Gerechnete Summen aus den Firmenkennzahlen: Auftragsbestand der Cloud-Anbieter und Capex im letzten Quartal
def summe_aus(syms, muster, ohne, seite, kennzahl, kennzahl_en, notiz, notiz_en):
    teile = []
    for sym in syms:
        for k in firmen.get(sym, {}).get("kennzahlen", []):
            if re.search(muster, k["kennzahl"], re.I) and not re.search(ohne, k["kennzahl"], re.I) and k["wert"] is not None:
                teile.append((sym, k["wert"], k["ende"]))
                break
    if teile:
        rechnung = " + ".join(f"{sym} {nf_de(w)}" for sym, w, _ in teile)
        rechnung_en = " + ".join(f"{sym} {w:,.1f}" for sym, w, _ in teile)
        summen.append({"stand": max(e for _, _, e in teile), "seite": seite, "region": "welt", "kennzahl": kennzahl,
                       "kennzahl_en": kennzahl_en, "wert": round(sum(w for _, w, _ in teile), 1), "einheit": "Mrd USD",
                       "quelle": "Summe der Quartalsberichte (Tabelle unten)", "tier": "1a", "link": "",
                       "anmerkung": f"{rechnung}. {notiz}", "anmerkung_en": f"{rechnung_en}. {notiz_en}"})


def nf_de(x):
    return f"{x:,.1f}".replace(",", " ").replace(".", ",").replace(" ", ".")


summe_aus(["GOOGL", "AMZN", "MSFT", "ORCL", "CRWV", "NBIS"], r"auftragsbestand|rpo", r"gesamt", "nachfrage",
          "Auftragsbestand Cloud, sechs Anbieter", "Cloud backlog, six providers",
          "Vertraglich gebuchte, noch nicht erbrachte Leistung; Microsoft kommerzielle RPO, Alphabet nur Cloud. Definitionen unterscheiden sich.",
          "Contracted services not yet delivered; Microsoft commercial RPO, Alphabet cloud only. Definitions differ.")
summe_aus(["GOOGL", "AMZN", "MSFT", "META", "ORCL"], r"^capex quartal", r"inkl", "kapital",
          "Capex im letzten Quartal, fünf große Abnehmer", "Capex in the latest quarter, five big buyers",
          "Ohne Finanzierungsleasing außer Meta; Oracle Quartal bis 31.8., die anderen bis 30.9.",
          "Excluding finance leases except Meta; Oracle quarter to Aug 31, the others to Sep 30.")

# Punkte fuer die Kugel: Supply Atlas als Grundlage, recherchierte Standorte ergaenzen oder ersetzen ihn
STATUS = {"in betrieb": "op", "hochlauf": "ru", "im ausbau": "ex", "im bau": "co", "genehmigt": "pl",
          "geplant": "pl", "angekuendigt": "pl", "angekündigt": "pl", "neustart geplant": "pl"}
punkte = []
for s in quellen["standorte"]:
    mw = None
    if s["schicht"] in ("rechenzentren", "kraftwerke"):
        mw = zahl(s.get("ziel")) or zahl(s.get("wert"))
    punkte.append({"schicht": s["schicht"], "name": s["name"], "lat": s["lat"], "lon": s["lon"], "land": s["land"],
                   "art": s["art"], "status": s["status"], "betreiber": s["betreiber"], "jahr": s["jahr"],
                   "mw": mw, "wert": s.get("wert"), "ziel": s.get("ziel"), "einheit": s["einheit"],
                   "einheit_en": s.get("einheit_en"), "art_en": s.get("art_en"), "notiz": s["notiz"],
                   "notiz_en": s.get("notiz_en"), "quelle": s["quelle"], "tier": "", "link": s["link"]})


# Recherchierte Standorte, die denselben Campus wie ein Atlas-Punkt beschreiben: recherchierter Name -> Atlas-Name.
# Nur diese ersetzen den Atlas-Punkt (Notiz bleibt, wenn die eigene fehlt); alle anderen kommen als eigener Punkt dazu.
# Frueher wurde nach Abstand ersetzt; das hat Singapur durch den Johor-Cluster verdraengt und Colossus 1 und 2 vertauscht.
GLEICH = {
    "xAI Colossus 1": "Colossus 1",
    "xAI Colossus 2": "Colossus 2",
    "Amazon Project Rainier": "New Carlisle (Project Rainier)",
    "Microsoft Fairwater Atlanta": "Fairwater Atlanta",
    "Microsoft Fairwater Wisconsin": "Fairwater Mount Pleasant",
    "Meta Prometheus": "Prometheus",
    "Meta Hyperion": "Hyperion",
    "Stargate Abilene": "Stargate Abilene",
    "Crusoe Abilene Erweiterung (Microsoft)": "Crusoe Abilene (Microsoft)",
    "Stargate Shackelford County (Frontier)": "Stargate Shackelford",
    "Stargate Saline Township": "Stargate Saline Township",
    "Stargate Port Washington (Lighthouse)": "Stargate Port Washington",
    "Stargate Milam County": "Stargate Milam County",
    "Stargate Lordstown": "Stargate Lordstown",
    "Homer City Energy Campus": "Homer City",
    "Nord-Virginia Cluster": "Ashburn Data Center Alley",
    "Johor Cluster": "Johor",
    "Stargate UAE": "Stargate UAE",
    "Humain Rechenzentren": "Humain Riyadh",
    "Reliance Jamnagar": "Jamnagar AI",
    "Nscale Narvik (ehem. Stargate Norway)": "Stargate Norwegen",
    "Envision Galaxy Ulanqab": "Ulanqab",
}
ersetzt = set()


def einfuegen(neu):
    alt = GLEICH.get(neu["name"])
    for i, p in enumerate(punkte):
        if alt and p["schicht"] == neu["schicht"] and p["quelle"] == "Supply Atlas 3D" and p["name"] == alt:
            if not neu["notiz"]:
                neu["notiz"], neu["notiz_en"] = p["notiz"], p.get("notiz_en")
            neu["atlas"] = p["name"]
            punkte[i] = neu
            ersetzt.add(neu["name"])
            return
    punkte.append(neu)


for z in lies_csv("ausbau_standorte.csv"):
    if not zahl(z["lat"]) or not zahl(z["lon"]):
        continue
    ziel, betrieb = zahl(z["gw_ziel"]), zahl(z["gw_betrieb"])
    einfuegen({"schicht": "rechenzentren", "name": z["name"], "lat": zahl(z["lat"]), "lon": zahl(z["lon"]),
               "land": z["land"], "art": z["strom"] or "KI-Rechenzentrum", "status": STATUS.get(z["status"].strip().lower(), "pl"),
               "betreiber": z["betreiber"], "kunde": z["kunde"], "netz": z["netz"], "kraftwerk": z["kraftwerk"],
               "jahr": None, "mw": ziel * 1000 if ziel else None, "wert": betrieb * 1000 if betrieb else None,
               "ziel": ziel * 1000 if ziel else None, "einheit": "MW", "notiz": z["anmerkung"],
               "ort": ", ".join(x for x in (z["ort"], z["region"]) if x), "stand": z["stand"],
               "quelle": z["quelle"], "tier": z["tier"], "link": z["link"]})

for z in lies_csv("ausbau_kraftwerke.csv"):
    if not zahl(z["lat"]) or not zahl(z["lon"]):
        continue
    gw = zahl(z["gw"])
    einfuegen({"schicht": "kraftwerke", "name": z["name"], "lat": zahl(z["lat"]), "lon": zahl(z["lon"]),
               "land": z["land"], "art": z["art"], "status": STATUS.get(z["status"].strip().lower(), "pl"),
               "betreiber": z["betreiber"], "kunde": z["abnehmer"], "netz": z["netz"], "jahr": z["inbetrieb"],
               "mw": gw * 1000 if gw else None, "wert": None, "ziel": gw * 1000 if gw else None, "einheit": "MW",
               "notiz": z["anmerkung"], "ort": ", ".join(x for x in (z["ort"], z["region"]) if x),
               "stand": z["stand"], "quelle": z["quelle"], "tier": z["tier"], "link": z["link"]})

# Fabs und Speicherwerke: Spalte schicht sagt, auf welche Ebene der Kugel der Punkt gehoert.
# Neue Zeilen sind meist neue Ausbaustufen auf einem Campus, der im Atlas als Ganzes steht; sie kommen dazu.
for z in lies_csv("ausbau_fabs.csv"):
    if z["schicht"] not in ("fabs", "speicher") or zahl(z["lat"]) is None or zahl(z["lon"]) is None:
        continue
    einfuegen({"schicht": z["schicht"], "name": z["name"], "lat": zahl(z["lat"]), "lon": zahl(z["lon"]),
               "land": z["land"], "art": z["art"], "status": STATUS.get(z["status"].strip().lower(), "pl"),
               "betreiber": z["betreiber"], "kunde": z["kunde"], "jahr": z["inbetrieb"], "mw": None,
               "wert": zahl(z["kapazitaet"]), "ziel": None, "einheit": z["einheit"],
               "investition": zahl(z["investition_mrd_usd"]), "notiz": z["anmerkung"],
               "ort": ", ".join(x for x in (z["ort"], z["region"]) if x), "stand": z["stand"],
               "quelle": z["quelle"], "tier": z["tier"], "link": z["link"]})

for name in sorted(set(GLEICH) - ersetzt):
    print("Hinweis: kein Atlas-Punkt ersetzt für", name, "->", GLEICH[name])

for o in quellen["nachfrage"]["orte"]:
    punkte.append({"schicht": "nachfrage", "name": o["name"], "name_en": o.get("name_en"), "ort": o["ort"],
                   "lat": o["lat"], "lon": o["lon"], "status": "op", "notiz": o["notiz"], "notiz_en": o.get("notiz_en"),
                   "quelle": "AI Use Cases Board", "link": o["link"]})

linien = []
for z in lies_csv("ausbau_telekom.csv"):
    weg = []
    for teil in z["punkte"].split(";"):
        stuecke = teil.split("|")
        if len(stuecke) == 3 and zahl(stuecke[1]) is not None and zahl(stuecke[2]) is not None:
            weg.append([zahl(stuecke[2]), zahl(stuecke[1]), stuecke[0].strip()])
    if len(weg) < 2:
        continue
    linien.append({"name": z["name"], "art": z["art"], "betreiber": z["betreiber"],
                   "status": STATUS.get(z["status"].strip().lower(), "pl"), "fertig": z["fertig"],
                   "laenge_km": zahl(z["laenge_km"]), "tbps": zahl(z["kapazitaet_tbps"]), "weg": weg,
                   "stand": z["stand"], "quelle": z["quelle"], "tier": z["tier"], "link": z["link"],
                   "notiz": z["anmerkung"]})

# Termine: naechste Quartalsberichte und Termine der Beobachtungsliste
termine = []
for f in firmen.values():
    if f.get("naechster_bericht"):
        termine.append({"datum": f["naechster_bericht"], "was": f"{f['name']}: Quartalszahlen",
                        "was_en": f"{f['name']}: quarterly results", "art": "bericht", "symbol": f["symbol"]})
beob = json.load(open(ROOT / "beobachtung.json", encoding="utf-8"))
for z in beob["zeilen"]:
    if z.get("naechster_termin"):
        termine.append({"datum": z["naechster_termin"], "was": z["kennzahl"], "art": "beobachtung",
                        "quelle": z["quelle"], "link": z["link"]})
termine = sorted([t for t in termine if heute - timedelta(days=7) <= date.fromisoformat(t["datum"][:10]) <= heute + timedelta(days=120)],
                 key=lambda t: t["datum"])

# Englisch fuer die eigenen Texte nachschlagen; was fehlt, wird in ausbau_englisch.csv angehaengt
UE = D / "ausbau_englisch.csv"
woerter = {z["de"]: z["en"] for z in lies_csv("ausbau_englisch.csv")}
fehlt = []


def uebersetze(obj, felder):
    for f in felder:
        t = obj.get(f)
        if not t or not isinstance(t, str) or obj.get(f + "_en"):
            continue
        if woerter.get(t):
            obj[f + "_en"] = woerter[t]
        elif t not in woerter and t not in fehlt:
            fehlt.append(t)


for z in summen:
    uebersetze(z, ["kennzahl", "einheit", "anmerkung", "region", "quelle"])
for f in firmen.values():
    uebersetze(f, ["rolle"])
    for k in f["kennzahlen"]:
        uebersetze(k, ["kennzahl", "einheit", "anmerkung", "quelle"])
for p in punkte:
    uebersetze(p, ["art", "notiz", "einheit", "kraftwerk", "land"])
    if p["quelle"] not in ("Supply Atlas 3D", "AI Use Cases Board"):
        # eigene Recherche: Namen, Betreiber und Orte enthalten teils deutsche Woerter
        uebersetze(p, ["name", "betreiber", "ort", "kunde", "quelle"])
for l in linien:
    uebersetze(l, ["art", "notiz", "quelle", "betreiber"])
for t in termine:
    uebersetze(t, ["was"])
if fehlt:
    neu_datei = not UE.exists()
    with open(UE, "a", encoding="utf-8", newline="") as h:
        w = csv.writer(h)
        if neu_datei:
            w.writerow(["de", "en"])
        for t in fehlt:
            w.writerow([t, ""])

daten = {"stand": heute.isoformat(), "quellen_stand": quellen["_stand"], "status": quellen["status"],
         "status_en": quellen.get("status_en", {}),
         "sektoren": SEKTOREN, "firmen": firmen, "cloud": cloud, "summen": summen, "punkte": punkte,
         "linien": linien, "termine": termine, "nachfrage": {k: v for k, v in quellen["nachfrage"].items() if k != "orte"},
         "links": {"atlas": quellen["_quellen"]["atlas"], "board": quellen["_quellen"]["board"],
                   "haupt": "nvidia-oekosystem.html", "beobachtung": "nvidia-oekosystem.html#/de/beobachtung"}}

text = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
s = open(SEITE, encoding="utf-8").read()
neu = re.sub(r'(<script id="ausbau-daten" type="application/json">)(.*?)(</script>)',
             lambda m: m.group(1) + text + m.group(3), s, count=1, flags=re.S)
open(SEITE, "w", encoding="utf-8").write(neu)

zaehl = {}
for p in punkte:
    zaehl[p["schicht"]] = zaehl.get(p["schicht"], 0) + 1
print(f"ausbau.html: {len(firmen)} Firmen, {len(summen)} Summen, {len(punkte)} Punkte {zaehl}, {len(linien)} Linien, {len(termine)} Termine")
offen = sum(1 for v in woerter.values() if not v) + len(fehlt)
print(f"Englisch: {len(woerter) - offen + len(fehlt)} Texte übersetzt, {offen} noch offen ({len(fehlt)} neu angehängt) -> {UE.relative_to(ROOT)}")
