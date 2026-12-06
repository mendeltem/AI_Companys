# Cloud- und Rechenzentrumsfirmen je Quartal: Umsatz, Ergebnis, Wachstum zum Vorjahr, Investitionen gegen operativen Cashflow
# Liest daten/cloud/cloud_quartale.csv (SEC-Meldungen, Tier 1a), schreibt nichts; Ausgabe nach ergebnisse/17_cloud_vergleich.txt umleiten
import csv
from collections import defaultdict

DATEI = "/home/user/AI_Companys/speicher_analysen/daten/cloud/cloud_quartale.csv"
CNY_JE_USD = 6.66          # fuer Alibaba; Yahoo CNY=X Schluss 4.12.2026, ein Kurs fuer alle Quartale (Vereinfachung)
ERSTES, LETZTES = "2024Q3", "2026Q3"


def zahl(x):
    return float(x) if x not in ("", None) else None


def vorjahr(q):
    return f"{int(q[:4]) - 1}{q[4:]}"


def quartale_bis(q, n):
    # die n Quartale bis einschliesslich q
    y, k = int(q[:4]), int(q[5])
    aus = []
    for _ in range(n):
        aus.append(f"{y}Q{k}")
        k -= 1
        if k == 0:
            y, k = y - 1, 4
    return aus


zeilen = list(csv.DictReader(open(DATEI, encoding="utf-8")))
usd = {}                                   # Umrechnung je Firma auf USD
for z in zeilen:
    usd[z["firma"]] = 1 / CNY_JE_USD if z["waehrung"] == "CNY" else 1.0

# Segmente: (firma, einheit) -> quartal -> Zeile
seg = defaultdict(dict)
for z in zeilen:
    seg[(z["firma"], z["einheit"])][z["quartal_kalender"]] = z

# Konzern: je Firma und Quartal die erste Zeile mit Konzernwerten
konz = defaultdict(dict)
for z in zeilen:
    if any(z[s] for s in ("umsatz_konzern", "capex_konzern", "ocf_konzern")):
        konz[z["firma"]].setdefault(z["quartal_kalender"], z)

alle_q = [q for q in sorted({z["quartal_kalender"] for z in zeilen}) if ERSTES <= q <= LETZTES]

print("1. Cloud-Umsatz je Quartal (Mrd USD) und Wachstum zum Vorjahr")
print("   Wachstum aus den Zahlen gerechnet; in Klammern der gemeldete Wert, falls die Firma nur eine Rate nennt\n")
for (firma, einheit), qs in sorted(seg.items()):
    werte = [(q, zahl(qs[q]["umsatz_segment"])) for q in alle_q if q in qs]
    if not any(v for _, v in werte):
        continue
    print(f"   {firma} / {einheit}")
    for q, v in werte:
        if v is None:                      # Einheit in diesem Quartal nicht gemeldet
            continue
        z = qs[q]
        vj = zahl(qs[vorjahr(q)]["umsatz_segment"]) if vorjahr(q) in qs else None
        wachs = f"{100 * (v / vj - 1):+6.1f} %" if v and vj else "       "
        gemeldet = f"({z['wachstum_segment_pct']} %)" if z["wachstum_segment_pct"] else ""
        op = zahl(z["op_segment"]) if firma != "Oracle" else None   # Oracle: Segmentmarge enthaelt Lizenzen, keine Cloud-Marge
        marge = f"Marge {100 * op / v:5.1f} %" if op is not None and v else ""
        print(f"     {q}  {v * usd[firma] if v else 0:8.2f}  {wachs}  {gemeldet:12s} {marge}")
    print()

print("2. Letztes Quartal je Cloud-Einheit, sortiert nach Umsatz (Mrd USD)")
print(f"   {'Firma / Einheit':42s} {'Quartal':8s} {'Umsatz':>8s} {'z. Vj.':>8s} {'Ergebnis':>9s} {'Marge':>7s} {'4Q-Umsatz':>10s}")
letzte = []
for (firma, einheit), qs in seg.items():
    mit = [q for q in alle_q if q in qs and zahl(qs[q]["umsatz_segment"])]
    if not mit:
        continue
    q = mit[-1]
    v = zahl(qs[q]["umsatz_segment"]) * usd[firma]
    vj = zahl(qs[vorjahr(q)]["umsatz_segment"]) * usd[firma] if vorjahr(q) in qs and zahl(qs[vorjahr(q)]["umsatz_segment"]) else None
    op = zahl(qs[q]["op_segment"]) if firma != "Oracle" else None
    op = op * usd[firma] if op is not None else None
    vier = [zahl(qs[x]["umsatz_segment"]) for x in quartale_bis(q, 4) if x in qs]
    ttm = sum(vier) * usd[firma] if len(vier) == 4 and all(vier) else None
    letzte.append((v, firma, einheit, q, vj, op, ttm))
for v, firma, einheit, q, vj, op, ttm in sorted(letzte, reverse=True):
    w = f"{100 * (v / vj - 1):+7.1f}%" if vj else ""
    o = f"{op:9.2f}" if op is not None else ""
    m = f"{100 * op / v:6.1f}%" if op is not None else ""
    t = f"{ttm:10.1f}" if ttm else ""
    print(f"   {(firma + ' / ' + einheit)[:42]:42s} {q:8s} {v:8.2f} {w:>8s} {o:>9s} {m:>7s} {t:>10s}")

print("\n3. Konzern: Investitionen (Capex), operativer Cashflow und Gewinn je Quartal (Mrd USD)")
for firma, qs in sorted(konz.items()):
    print(f"   {firma}")
    print(f"     {'Quartal':8s} {'Umsatz':>8s} {'Betr.erg.':>9s} {'Netto':>8s} {'OCF':>8s} {'Capex':>8s} {'Capex/OCF':>9s} {'Capex z.Vj.':>11s}")
    for q in alle_q:
        if q not in qs:
            continue
        z = qs[q]
        f = usd[firma]
        u, o, n, c, k = (zahl(z[s]) for s in ("umsatz_konzern", "op_konzern", "netto_konzern", "ocf_konzern", "capex_konzern"))
        kvj = zahl(qs[vorjahr(q)]["capex_konzern"]) if vorjahr(q) in qs else None
        txt = [f"{x * f:8.2f}" if x is not None else f"{'':8s}" for x in (u, o, n, c, k)]
        quote = f"{k / c:9.2f}" if k and c else f"{'':9s}"
        wk = f"{100 * (k / kvj - 1):+10.1f}%" if k and kvj else ""
        print(f"     {q:8s} " + " ".join(txt[:3]) + " " + " ".join(txt[3:]) + f" {quote} {wk}")
    print()

print("4. Summe Investitionen je Kalenderquartal (Mrd USD, nur Firmen mit Wert im Quartal)")
for q in alle_q:
    teile = {f: zahl(qs[q]["capex_konzern"]) * usd[f] for f, qs in konz.items() if q in qs and zahl(qs[q]["capex_konzern"])}
    vj = {f: zahl(qs[vorjahr(q)]["capex_konzern"]) * usd[f] for f, qs in konz.items()
          if vorjahr(q) in qs and zahl(qs[vorjahr(q)]["capex_konzern"]) and f in teile}
    summe = sum(teile.values())
    gleich = sum(teile[f] for f in vj)
    w = f"{100 * (gleich / sum(vj.values()) - 1):+6.1f} % (gleiche Firmen)" if vj else ""
    print(f"   {q}  {summe:7.1f}  {w}   " + ", ".join(f"{f} {v:.1f}" for f, v in sorted(teile.items(), key=lambda x: -x[1])))
