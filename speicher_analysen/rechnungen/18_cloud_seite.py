# Daten fuer den Reiter "Cloud" auf nvidia-oekosystem.html: Cloud-Umsatz, Wachstum zum Vorjahr und Investitionen je Quartal
# Liest daten/cloud/cloud_quartale.csv, schreibt cloud.json ins Repository; werkzeuge/cloud.py setzt es auf die Seite
import csv
import datetime
import json

DATEI = "/home/user/AI_Companys/speicher_analysen/daten/cloud/cloud_quartale.csv"
ZIEL = "/home/user/AI_Companys/cloud.json"
CNY_JE_USD = 6.66          # Yahoo CNY=X Schluss 4.12.2026, ein Kurs fuer alle Quartale
QUARTALE = ["2024Q3", "2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1", "2026Q2", "2026Q3"]

# Farbplatz je Firma (fest, in dieser Reihenfolge gestapelt; Plaetze 1 bis 5 sind die Cloud-Anbieter,
# damit jedes Diagramm eine zusammenhaengende, gepruefte Farbfolge zeigt)
FIRMEN = [("Amazon", "Amazon", 1), ("Microsoft", "Microsoft", 2), ("Alphabet", "Alphabet", 3), ("Oracle", "Oracle", 4),
          ("Alibaba Group", "Alibaba", 5), ("CoreWeave", "CoreWeave", 6), ("Meta Platforms", "Meta", 7)]
# Platz 8 fasst die kleinen Neoclouds zusammen (eine neunte Farbe gibt es nicht)
SAMMEL = (["Nebius Group", "IREN"], "Nebius + IREN", 8)
SLOT = {f: s for f, _, s in FIRMEN}
KURZ = {f: k for f, k, _ in FIRMEN}

# Reihen: (Schluessel, Firma, Einheit(en) in der CSV, Name de, Name en)
WACHSTUM = [("aws", "Amazon", ["AWS"], "AWS", "AWS"),
            ("azure", "Microsoft", ["Azure", "Intelligent Cloud"], "Azure", "Azure"),
            ("gcloud", "Alphabet", ["Google Cloud"], "Google Cloud", "Google Cloud"),
            ("oci", "Oracle", ["OCI (IaaS)"], "Oracle OCI", "Oracle OCI"),
            ("alibaba", "Alibaba Group", ["Cloud Intelligence Group", "AI Cloud and Compute Services"], "Alibaba Cloud", "Alibaba Cloud")]
UMSATZ = [("aws", "Amazon", ["AWS"], "AWS", "AWS"),
          ("mscloud", "Microsoft", ["Microsoft Cloud"], "Microsoft Cloud (mit Microsoft 365)", "Microsoft Cloud (incl. Microsoft 365)"),
          ("gcloud", "Alphabet", ["Google Cloud"], "Google Cloud", "Google Cloud"),
          ("orcl", "Oracle", ["Cloud (IaaS+SaaS)"], "Oracle Cloud (IaaS + SaaS)", "Oracle Cloud (IaaS + SaaS)"),
          ("alibaba", "Alibaba Group", ["Cloud Intelligence Group", "AI Cloud and Compute Services"], "Alibaba Cloud", "Alibaba Cloud")]
# Definitionswechsel: ab diesem Quartal neue Abgrenzung
BRUCH = {"azure": "2026Q3", "alibaba": "2026Q2", "gcloud": "2026Q2"}


def zahl(x):
    return float(x) if x not in ("", None) else None


zeilen = list(csv.DictReader(open(DATEI, encoding="utf-8")))
nach = {}
for z in zeilen:
    nach.setdefault((z["firma"], z["einheit"], z["quartal_kalender"]), z)
    kurz = z["einheit"].split(" (Nachfolge")[0]   # Zusatz "(Nachfolgesegment, inkl. T-Head)" weglassen
    nach.setdefault((z["firma"], kurz, z["quartal_kalender"]), z)


def faktor(firma):
    return 1 / CNY_JE_USD if firma == "Alibaba Group" else 1.0


def wert(firma, einheiten, q, spalte):
    # erste Einheit, die im Quartal einen Wert hat (Nachfolgesegment erst ab dem Wechsel)
    for e in einheiten:
        z = nach.get((firma, e, q))
        if z and zahl(z[spalte]) is not None:
            return zahl(z[spalte]), z
    return None, None


def reihe(defn, spalte, umrechnen):
    aus = []
    for schl, firma, einheiten, de, en in defn:
        werte = []
        for q in QUARTALE:
            # Alibaba: altes Segment bis 2026Q1, neues ab 2026Q2
            eins = einheiten if not (firma == "Alibaba Group" and q >= "2026Q2") else einheiten[::-1]
            v, _ = wert(firma, eins, q, spalte)
            werte.append(round(v * faktor(firma), 3) if v is not None and umrechnen else v)
        aus.append({"id": schl, "firma": KURZ[firma], "slot": SLOT[firma], "name": {"de": de, "en": en},
                    "werte": werte, "bruch": BRUCH.get(schl)})
    return aus


wachstum = reihe(WACHSTUM, "wachstum_segment_pct", False)
umsatz = reihe(UMSATZ, "umsatz_segment", True)

# Investitionen und operativer Cashflow je Firma (Konzern)
capex, quellen = [], {}
for firma, kurz, slot in FIRMEN:
    qs = {}
    for z in zeilen:
        if z["firma"] == firma and (z["capex_konzern"] or z["ocf_konzern"]):
            qs.setdefault(z["quartal_kalender"], z)
    if not qs:
        continue
    f = faktor(firma)
    capex.append({"firma": kurz, "slot": slot,
                  "werte": [round(zahl(qs[q]["capex_konzern"]) * f, 3) if q in qs and qs[q]["capex_konzern"] else None for q in QUARTALE],
                  "ocf": [round(zahl(qs[q]["ocf_konzern"]) * f, 3) if q in qs and qs[q]["ocf_konzern"] else None for q in QUARTALE]})
    letzt = max(qs)
    quellen[kurz] = qs[letzt]["link"]

# Nebius und IREN zusammen auf Platz 8
sammel = {"firma": SAMMEL[1], "slot": SAMMEL[2], "werte": [], "ocf": []}
for q in QUARTALE:
    teile = [nach.get((f, "Konzern", q)) for f in SAMMEL[0]]
    c = [zahl(z["capex_konzern"]) for z in teile if z and zahl(z["capex_konzern"]) is not None]
    o = [zahl(z["ocf_konzern"]) for z in teile if z and zahl(z["ocf_konzern"]) is not None]
    sammel["werte"].append(round(sum(c), 3) if c else None)
    sammel["ocf"].append(round(sum(o), 3) if o else None)
capex.append(sammel)
for f in SAMMEL[0]:
    quellen[f.replace(" Group", "")] = nach[(f, "Konzern", QUARTALE[-1])]["link"]

# Kennzahlen fuer die Kopfzeile
i, j = QUARTALE.index("2026Q3"), QUARTALE.index("2025Q3")
summe = lambda k: sum(c["werte"][k] for c in capex if c["werte"][k] is not None)
azure = {q: zahl(nach[("Microsoft", "Azure", q)]["umsatz_segment"]) for q in ("2025Q3", "2026Q3") if ("Microsoft", "Azure", q) in nach}
vier = lambda q: (wert("Amazon", ["AWS"], q, "umsatz_segment")[0] + azure.get(q, 0)
                  + wert("Alphabet", ["Google Cloud"], q, "umsatz_segment")[0] + wert("Oracle", ["Cloud (IaaS+SaaS)"], q, "umsatz_segment")[0])
verkaeufer = lambda k: sum(c["werte"][k] for c in capex if c["firma"] in ("Amazon", "Microsoft", "Alphabet", "Oracle"))
kopf = {"capex_q": round(summe(i), 1), "capex_vj": round(100 * (summe(i) / summe(j) - 1)), "capex_q_alt": round(summe(QUARTALE.index("2024Q3")), 1),
        "cloud4_q": round(vier("2026Q3"), 1), "cloud4_vj": round(100 * (vier("2026Q3") / vier("2025Q3") - 1)),
        "capex_je_umsatz": round(verkaeufer(i) / vier("2026Q3"), 2), "quartal": "2026Q3", "anzahl_capex": len(capex),
        "verkaeufer_capex_q": round(verkaeufer(i), 1)}

# Tabelle 1: Cloud-Einheiten der grossen Anbieter im letzten Quartal (Umsatz, Wachstum, Ergebnis)
# (Firma, Einheit, Name de, Name en, Art des Ergebnisses; None = keins gemeldet oder nicht vergleichbar)
GEWINN = [("Amazon", "AWS", "AWS", "AWS", "op"),
          ("Microsoft", "Azure", "Azure", "Azure", None),
          ("Microsoft", "Agents and Infra", "Microsoft Agents and Infra (Segment mit Microsoft 365)", "Microsoft Agents and Infra (segment incl. Microsoft 365)", "op"),
          ("Alphabet", "Google Cloud", "Google Cloud", "Google Cloud", "op"),
          ("Oracle", "OCI (IaaS)", "Oracle OCI", "Oracle OCI", None),
          ("Oracle", "Cloud (IaaS+SaaS)", "Oracle Cloud (IaaS + SaaS)", "Oracle Cloud (IaaS + SaaS)", None),
          ("Alibaba Group", "AI Cloud and Compute Services", "Alibaba AI Cloud and Compute", "Alibaba AI Cloud and Compute", "ebita")]


def vorjahr(q):
    return f"{int(q[:4]) - 1}{q[4:]}"


def wachs(firma, einheit, q):
    z, zv = nach.get((firma, einheit, q)), nach.get((firma, einheit, vorjahr(q)))
    if z and z["wachstum_segment_pct"]:
        return float(z["wachstum_segment_pct"])
    if z and zv and zahl(z["umsatz_segment"]) and zahl(zv["umsatz_segment"]):
        return round(100 * (zahl(z["umsatz_segment"]) / zahl(zv["umsatz_segment"]) - 1), 1)
    return None


tab_cloud = []
for firma, einheit, de, en, art in GEWINN:
    q = QUARTALE[-1]
    z = nach[(firma, einheit, q)]
    f = faktor(firma)
    u = zahl(z["umsatz_segment"]) * f
    op = zahl(z["op_segment"]) * f if art and zahl(z["op_segment"]) is not None else None
    tab_cloud.append({"firma": KURZ[firma], "slot": SLOT[firma], "name": {"de": de, "en": en}, "periodenende": z["periodenende"],
                      "umsatz": round(u, 2), "wachstum": wachs(firma, einheit, q),
                      "ergebnis": round(op, 2) if op is not None else None,
                      "marge": round(100 * op / u, 1) if op is not None else None, "art": art or ("lizenz" if firma == "Oracle" and "SaaS" in einheit else "keins"),
                      "link": z["link"]})

# Tabelle 2: Neoclouds (ganzer Konzern, dazu der Cloud-Umsatz, wo es ein eigenes Segment gibt)
NEO = [("CoreWeave", "Konzern"), ("Nebius Group", "AI Cloud"), ("IREN", "AI Cloud")]
tab_neo = []
for firma, einheit in NEO:
    q = QUARTALE[-1]
    k, s_ = nach[(firma, "Konzern", q)], nach[(firma, einheit, q)]
    u, c = zahl(k["umsatz_konzern"]), zahl(k["capex_konzern"])
    tab_neo.append({"firma": firma.replace(" Group", ""), "periodenende": k["periodenende"],
                    "cloud_umsatz": zahl(s_["umsatz_segment"]), "cloud_wachstum": wachs(firma, einheit, q),
                    "umsatz": u, "op": zahl(k["op_konzern"]), "netto": zahl(k["netto_konzern"]),
                    "capex": c, "capex_je_umsatz": round(c / u, 1) if c and u else None,
                    "auftrag": zahl(k["auftragsbestand"]), "schulden": zahl(k["schulden_konzern"]), "link": k["link"]})

daten = {"_stand": datetime.date.today().isoformat(), "quartale": QUARTALE, "cny_je_usd": CNY_JE_USD,
         "wachstum": wachstum, "umsatz": umsatz, "capex": capex, "kopf": kopf, "quellen": quellen,
         "azure_q": azure, "tab_cloud": tab_cloud, "tab_neo": tab_neo}
json.dump(daten, open(ZIEL, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("geschrieben:", ZIEL)
print("Kopf:", kopf)
for r in wachstum:
    print("Wachstum", r["id"], r["werte"])
for r in umsatz:
    print("Umsatz  ", r["id"], r["werte"])
for c in capex:
    print("Capex   ", c["firma"], c["werte"])
for t in tab_cloud:
    print("Tab1    ", t)
for t in tab_neo:
    print("Tab2    ", t)
