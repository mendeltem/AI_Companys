# SK hynix: operatives Ergebnis, Nettoergebnis und freier Cashflow je Quartal
# Drei Modelle, Schritt fuer Schritt ausserhalb der Stichprobe (2024Q1 bis 2026Q3), danach Vorhersage Q4 2026.
# Regel: fuer Quartal t nur Werte, die vor dem SK-hynix-Berichtstag zu t oeffentlich waren. Parameter werden
# nur aus frueheren Quartalen geschaetzt (wachsendes Fenster).
# Eingaben: daten/quartale.csv, daten/op_modell/*.csv (Quellen und Tier je Zeile, Notizen je Datei)
import csv
import datetime
import math
import statistics
from pathlib import Path

D = Path("/home/user/AI_Companys/speicher_analysen/daten")
M = D / "op_modell"


def lies(p):
    return list(csv.DictReader(open(p, encoding="utf-8")))


def qname(d):
    return f"{d.year}Q{(d.month - 1) // 3 + 1}"


def vor(q, n=1):
    y, k = int(q[:4]), int(q[5]) - n
    while k < 1:
        y, k = y - 1, k + 4
    return f"{y}Q{k}"


def durch_null(xs, ys):
    # Kleinste Quadrate ohne Achsenabschnitt
    return sum(a * b for a, b in zip(xs, ys)) / sum(a * a for a in xs)


# ---------------------------------------------------------------- 1 Daten
hx = {}
for z in lies(D / "quartale.csv"):
    if z["firma"] == "SKHYNIX":
        hx[qname(datetime.date.fromisoformat(z["ende"]))] = {"umsatz": float(z["umsatz_mrd"]) / 1000,
                                                             "op": float(z["operativ_mrd"]) / 1000}
for z in lies(M / "skhynix_finanzen.csv"):
    hx[z["quartal"]].update({k: float(v) for k, v in z.items() if k not in ("quartal", "quelle", "tier", "link", "anmerkung")})

sam_end = {qname(datetime.date.fromisoformat(z["ende"])): float(z["operativ_mrd"]) / 1000
           for z in lies(D / "quartale.csv") if z["firma"] == "SAMSUNG"}
sam_vorab = {z["quartal"]: float(z["vorab_op_bio_krw"]) for z in lies(M / "samsung_vorab.csv")}
konsens = {z["quartal"]: float(z["konsens_op_bio_krw"]) for z in lies(M / "konsens.csv")}
kurs = {z["quartal"]: {k: float(v) for k, v in z.items() if k.endswith(("_mittel", "_ende")) and v} for z in lies(M / "kurse_quartal.csv")}
letzter_tag = {z["quartal"]: z["letzter_tag"] for z in lies(M / "kurse_quartal.csv")}

# Micron: Umsatz je Fiskalquartal auf 13 Wochen, Ausblick fuers naechste Fiskalquartal; Schluessel = Endmonat
mu_ist, mu_guid, mu_wochen = {}, {}, {}
for z in lies(M / "micron_guidance.csv"):
    if not z["quartalsende"]:
        continue
    ende = datetime.date.fromisoformat(z["quartalsende"])
    if ende.day < 7:                     # 3.9.2026 schliesst den August ab
        ende -= datetime.timedelta(days=7)
    m = (ende.year, ende.month)
    mu_wochen[m] = float(z["wochen"])
    mu_ist[m] = float(z["umsatz_mrd_usd"]) * 13 / mu_wochen[m]
    mu_guid[(ende.year + (ende.month > 9), (ende.month + 2) % 12 + 1)] = float(z["guidance_umsatz_mitte_mrd_usd"])
for m in mu_guid:
    mu_guid[m] *= 13 / mu_wochen.get(m, 13)

na_m = {z["monat"]: float(z["nanya_mrd_twd"]) for z in lies(M / "taiwan_umsatz.csv") if z["nanya_mrd_twd"]}

pruef = [q for q in sorted(hx) if "2024Q1" <= q <= "2026Q3"]
boom = [q for q in pruef if q >= "2025Q3"]
print("SK hynix: Ergebnismodelle, Stand", datetime.date.today().isoformat())
print("Einheit Bio KRW. Test: 2024Q1 bis 2026Q3, je Quartal ein Schritt voraus, Parameter nur aus frueheren Quartalen.\n")

# ---------------------------------------------------------------- 2 Rueckwaertsrechnung: woher kam der Zuwachs?
print("1. Woher kam der Zuwachs im operativen Ergebnis? Umsatz in USD, Wechselkurs, Kosten")
print("   Quartal  dOP   = USD-Umsatz + Wechselkurs - Kosten | Grenzmarge  Kosten  USD-Umsatz Mrd")
summe = [0, 0, 0, 0]
for q in pruef:
    fx1, fx0 = kurs[q]["krw_usd_mittel"], kurs[vor(q)]["krw_usd_mittel"]
    u1, u0 = hx[q]["umsatz"] / fx1, hx[vor(q)]["umsatz"] / fx0
    usd, wk = (u1 - u0) * fx0, u1 * (fx1 - fx0)
    dk = (hx[q]["umsatz"] - hx[q]["op"]) - (hx[vor(q)]["umsatz"] - hx[vor(q)]["op"])
    dop = hx[q]["op"] - hx[vor(q)]["op"]
    if q in boom:
        summe = [summe[0] + dop, summe[1] + usd, summe[2] + wk, summe[3] + dk]
    print(f"   {q}  {dop:6.1f} = {usd:6.1f}     {wk:+6.1f}      {-dk:+6.1f} |   {dop / (usd + wk):5.2f}   {hx[q]['umsatz'] - hx[q]['op']:6.1f}   {u1 * 1000:6.1f}")
print(f"   Boom 2025Q3 bis 2026Q3 zusammen: dOP {summe[0]:.1f} = USD-Umsatz {summe[1]:.1f} {summe[2]:+.1f} Wechselkurs {-summe[3]:+.1f} Kosten")
print("   Lesart: Seit 2025Q3 bleiben von jedem zusaetzlichen Umsatz-Won rund 0,9 als operatives Ergebnis;")
print("   die Kosten stiegen in fuenf Quartalen nur um", round(summe[3], 1), "Bio.\n")

# ---------------------------------------------------------------- 3 Modelle fuer das operative Ergebnis


def grenzmarge(q):
    # Verhaeltnis der Summen ueber die letzten vier Quartale, begrenzt auf 0,3 bis 1,0
    dop = sum(hx[vor(q, i)]["op"] - hx[vor(q, i + 1)]["op"] for i in range(1, 5))
    dr = sum(hx[vor(q, i)]["umsatz"] - hx[vor(q, i + 1)]["umsatz"] for i in range(1, 5))
    return min(1.0, max(0.3, dop / dr))


def micron_proxy(q):
    # SK-hynix-Quartal = 2/3 Micron-Ist (Fiskalquartal endet im Monat 2) + 1/3 Micron-Ausblick (naechstes Fiskalquartal)
    y, k = int(q[:4]), int(q[5])
    a = mu_ist.get((y, 3 * k - 1))
    g = mu_guid.get((y + (k == 4), (3 * k + 1) % 12 + 1))
    return None if a is None or g is None else 2 / 3 * a + 1 / 3 * g


def umsatz_a(q):
    wk = kurs[q]["krw_usd_mittel"] / kurs[vor(q)]["krw_usd_mittel"]
    return hx[vor(q)]["umsatz"] * micron_proxy(q) / micron_proxy(vor(q)) * wk


def op_a(q):
    # A Micron-Bruecke: Umsatz waechst wie Micron (Ist plus Ausblick), mal Wechselkurs; Ergebnis ueber Grenzmarge
    return hx[vor(q)]["op"] + grenzmarge(q) * (umsatz_a(q) - hx[vor(q)]["umsatz"])


def faktor_b(q):
    xs = [x for x in sorted(sam_end) if "2022Q3" <= x < q and vor(x) in sam_end and vor(x) in hx]
    return durch_null([sam_end[x] - sam_end[vor(x)] for x in xs], [hx[x]["op"] - hx[vor(x)]["op"] for x in xs])


def op_b(q):
    # B Samsung-Vorabzahl (erscheint gut zwei Wochen vor SK hynix): Zuwachs mal Faktor aus der Vergangenheit
    return hx[vor(q)]["op"] + faktor_b(q) * (sam_vorab[q] - sam_end[vor(q)])


def op_c(q):
    # C gleicher Zuwachs wie im Vorquartal
    return 2 * hx[vor(q)]["op"] - hx[vor(q, 2)]["op"]


def op_a_beginn(q):
    # A zum Quartalsbeginn: nur Micron-Ausblick gegen Micron-Ist, Wechselkurs unveraendert
    y, k = int(q[:4]), int(q[5])
    g, a = mu_guid.get((y, 3 * k - 1)), mu_ist.get((y - (k == 1), (3 * k - 4) % 12))
    if g is None or a is None:
        return None
    return hx[vor(q)]["op"] + grenzmarge(q) * hx[vor(q)]["umsatz"] * (g / a - 1)


def op_nanya(q):
    # verworfen: Nanya-Monatsumsatz (Standard-DRAM) als Umsatztreiber
    y, k = int(q[:4]), int(q[5])
    s = [sum(na_m[f"{yy}-{3 * kk - 2 + i:02d}"] for i in range(3)) / kurs[f"{yy}Q{kk}"]["twd_usd_mittel"]
         for yy, kk in ((y, k), (int(vor(q)[:4]), int(vor(q)[5])))]
    wk = kurs[q]["krw_usd_mittel"] / kurs[vor(q)]["krw_usd_mittel"]
    return hx[vor(q)]["op"] + grenzmarge(q) * hx[vor(q)]["umsatz"] * (s[0] / s[1] * wk - 1)


op = {"A Micron": {q: op_a(q) for q in pruef}, "B Samsung": {q: op_b(q) for q in pruef}, "C Zuwachs": {q: op_c(q) for q in pruef}}
op["E Mittel ABC"] = {q: statistics.mean(op[n][q] for n in ("A Micron", "B Samsung", "C Zuwachs")) for q in pruef}
op["Konsens"] = {q: konsens.get(q) for q in pruef}
op["wie Vorquartal"] = {q: hx[vor(q)]["op"] for q in pruef}
op["A Quartalsbeginn"] = {q: op_a_beginn(q) for q in pruef}
op["Nanya (verworfen)"] = {q: op_nanya(q) for q in pruef}


def umsatz_aus_op(q, wert):
    # Umsatz, der zu einer OP-Vorhersage passt (fuer Forderungen im FCF)
    return hx[vor(q)]["umsatz"] + (wert - hx[vor(q)]["op"]) / grenzmarge(q)


def tabelle(titel, werte, ist):
    namen = list(werte)
    print(titel)
    print("   Quartal    Ist " + "".join(f"{n[:12]:>13s}" for n in namen))
    for q in pruef:
        print(f"   {q} {ist[q]:6.1f} " + "".join(f"{werte[n][q]:13.1f}" if werte[n][q] is not None else f"{'':13s}" for n in namen))
    for zeit, qs in (("Fehler Ø %, alle", pruef), ("Fehler Ø %, Boom", boom), ("Fehler Ø Bio, alle", pruef), ("Fehler 2026Q3 %", ["2026Q3"])):
        zeile = []
        for n in namen:
            f = [(werte[n][q] - ist[q]) for q in qs if werte[n][q] is not None]
            r = [abs(werte[n][q] / ist[q] - 1) for q in qs if werte[n][q] is not None]
            if not f:
                zeile.append(f"{'':>13s}")
            elif "Bio" in zeit:
                zeile.append(f"{statistics.mean(abs(x) for x in f):13.1f}")
            elif zeit.startswith("Fehler 2026"):
                zeile.append(f"{100 * (werte[n]['2026Q3'] / ist['2026Q3'] - 1):+12.1f}%")
            else:
                zeile.append(f"{100 * statistics.mean(r):12.1f}%")
        print(f"   {zeit:18s}" + "".join(zeile))
    print()


tabelle("2. Operatives Ergebnis: Vorhersage je Modell", op, {q: hx[q]["op"] for q in pruef})
print(f"   Parameter zuletzt (fuer 2026Q3): Grenzmarge {grenzmarge('2026Q3'):.2f}, Samsung-Faktor {faktor_b('2026Q3'):.2f}")
print("   Konsens = FnGuide kurz vor dem Bericht (Tier 2). Nanya wurde getestet und verworfen: Standard-DRAM-Preise")
print("   laufen SK hynix (HBM, Server) davon. Bei 11 Quartalen sind Abstaende unter etwa 5 Prozentpunkten Rauschen.\n")

# ---------------------------------------------------------------- 4 Nettoergebnis
# Vorsteuer = OP + Kioxia (FVTPL plus Kioxia-Waehrung) + uebrige Waehrung + Derivate + Rest (Zinsen, Dividenden, Sonstiges)
kio_bestand = {"2024Q4": 4.041}      # langfristige Finanzanlagen Ende 2024 (DART), ueberwiegend Kioxia ueber das Bain-Konsortium
for q in [x for x in sorted(hx) if "2025Q1" <= x <= "2026Q3"]:
    kio_bestand[q] = kio_bestand[vor(q)] + hx[q]["davon_fvtpl_beteiligungen"] + hx[q]["davon_waehrung_kioxia"]


def kio_rendite(q):
    # Kioxia-Kurs in KRW, Quartalsende gegen Vorquartalsende
    w = lambda x: kurs[x]["kioxia_jpy_ende"] * kurs[x]["krw_usd_ende"] / kurs[x]["jpy_usd_ende"]
    return w(q) / w(vor(q)) - 1


def kio_ist(q):
    return hx[q]["davon_fvtpl_beteiligungen"] + hx[q]["davon_waehrung_kioxia"]


def kio_faktor(q):
    # Durchreichquote Kurs -> Bewertung (Level 3, Hebel der Zweckgesellschaft); 1 solange zu wenig Geschichte
    xs = [x for x in kio_bestand if "2025Q1" <= x < q]
    if len(xs) < 2:
        return 1.0
    return durch_null([kio_bestand[vor(x)] * kio_rendite(x) for x in xs], [kio_ist(x) for x in xs])


def kio_hat(q):
    return kio_faktor(q) * kio_bestand[vor(q)] * kio_rendite(q) if vor(q) in kio_bestand else 0.0


def netto_usd(q):
    return hx[q]["forderungen_lul_ende"] + hx[q]["kasse_ende"] - hx[q]["finanzschulden_ende"]


def fx_ist(q):
    return hx[q]["davon_waehrung"] - hx[q]["davon_waehrung_kioxia"]


def fx_aend(q):
    return kurs[q]["krw_usd_ende"] / kurs[vor(q)]["krw_usd_ende"] - 1


def fx_faktor(q):
    xs = [x for x in sorted(hx) if "2023Q2" <= x < q]
    return durch_null([netto_usd(vor(x)) * fx_aend(x) for x in xs], [fx_ist(x) for x in xs])


def fx_hat(q):
    return fx_faktor(q) * netto_usd(vor(q)) * fx_aend(q)


def rest_ist(q):
    return hx[q]["vorsteuer"] - hx[q]["op"] - hx[q]["davon_fvtpl_beteiligungen"] - hx[q]["davon_waehrung"] - hx[q]["davon_derivate"]


def rest_hat(q):
    return statistics.median(rest_ist(vor(q, i)) for i in range(1, 5) if vor(q, i) in hx and "vorsteuer" in hx[vor(q, i)])


def steuerquote(q):
    r = [hx[vor(q, i)]["steueraufwand"] / hx[vor(q, i)]["vorsteuer"] for i in range(1, 5)
         if "vorsteuer" in hx[vor(q, i)] and hx[vor(q, i)]["vorsteuer"] > 0]
    return statistics.median(r) if r else 0.20


def netto_hat(q, op_wert):
    # Derivate (Umtauschanleihe, seit H1 2026 getilgt) werden nicht vorhergesagt
    return (op_wert + kio_hat(q) + fx_hat(q) + rest_hat(q)) * (1 - steuerquote(q))


netto = {n: {q: netto_hat(q, op[n][q]) for q in pruef} for n in ("A Micron", "B Samsung", "C Zuwachs", "E Mittel ABC")}
netto["E ohne Finanzteil"] = {q: op["E Mittel ABC"][q] * (1 - steuerquote(q)) for q in pruef}
netto["mit Ist-OP"] = {q: netto_hat(q, hx[q]["op"]) for q in pruef}
netto["wie Vorquartal"] = {q: hx[vor(q)]["netto"] for q in pruef}
tabelle("3. Nettoergebnis: Vorhersage je Modell (OP aus dem Modell plus Finanzteil, minus Steuer)", netto, {q: hx[q]["netto"] for q in pruef})

print("   Finanzteil im Einzelnen (Vorhersage / Ist), Bio KRW:")
print("   Quartal   Kioxia          uebrige Waehrung  Derivate     Rest           Steuerquote")
for q in pruef:
    print(f"   {q}  {kio_hat(q):6.1f} / {kio_ist(q):6.1f}   {fx_hat(q):5.1f} / {fx_ist(q):5.1f}    0 / {hx[q]['davon_derivate']:5.1f}"
          f"   {rest_hat(q):5.1f} / {rest_ist(q):5.1f}   {steuerquote(q):.0%} / {hx[q]['steueraufwand'] / hx[q]['vorsteuer']:.0%}")
print(f"   Kioxia-Durchreichquote zuletzt {kio_faktor('2026Q3'):.2f} (Bewertungsaenderung je Kursaenderung mal Bestand);")
print(f"   Waehrungsfaktor zuletzt {fx_faktor('2026Q3'):.2f} (auf Forderungen plus Kasse minus Schulden).")
print("   Lesart: Ohne Kioxia-Baustein (Spalte E ohne Finanzteil) verdreifacht sich der Fehler im Boom. Der Kioxia-Kurs")
print("   ist neben dem OP der wichtigste Treiber des Nettoergebnisses; die Umtauschanleihe (2025Q4 -8,4) war nicht vorhersagbar.\n")


# ---------------------------------------------------------------- 5 Freier Cashflow
# FCF = OP + Abschreibungen - Zuwachs Forderungen - gezahlte Steuern + uebriges - Investitionen
fcf_ist = {q: hx[q]["ocf"] - hx[q]["capex_sachanlagen"] - hx[q]["capex_immateriell"] for q in hx if "ocf" in hx[q]}


def steuer_zahlung_hat(q):
    # Steuerkalender Korea: Abschluss fuers Vorjahr im Maerz/April (Q1, Q2), Vorauszahlung im August (Q3) auf das
    # erste Halbjahr; Q4 klein. Anteile gerundet aus 2024 und 2025, nicht optimiert.
    y, k = int(q[:4]), int(q[5])
    aufwand = lambda yy, ks: sum(hx[f"{yy}Q{i}"]["steueraufwand"] for i in ks)
    if k in (1, 2):
        rest = max(0.0, aufwand(y - 1, (1, 2, 3, 4)) - hx[f"{y - 1}Q3"]["steuer_gezahlt"])
        return (0.45 if k == 1 else 0.55) * rest
    if k == 3:
        return 0.45 * max(0.0, aufwand(y, (1, 2)))
    return 0.15 * max(0.0, aufwand(y, (1, 2, 3)))


def uebriges_ist(q):
    dford = hx[q]["forderungen_lul_ende"] - hx[vor(q)]["forderungen_lul_ende"]
    return hx[q]["ocf"] - (hx[q]["op"] + hx[q]["abschreibungen"] - dford - hx[q]["steuer_gezahlt"])


def uebriges_hat(q):
    r = [uebriges_ist(vor(q, i)) for i in range(1, 5) if "ocf" in hx.get(vor(q, i + 1), {})]
    return statistics.median(r)


def fcf_hat(q, op_wert, umsatz_wert):
    v = vor(q)
    dford = hx[v]["forderungen_lul_ende"] / hx[v]["umsatz"] * umsatz_wert - hx[v]["forderungen_lul_ende"]
    capex = hx[v]["capex_sachanlagen"] + hx[v]["capex_immateriell"]
    return op_wert + hx[v]["abschreibungen"] - dford - steuer_zahlung_hat(q) + uebriges_hat(q) - capex


fcf = {}
fcf["A Micron"] = {q: fcf_hat(q, op["A Micron"][q], umsatz_a(q)) for q in pruef}
for n in ("B Samsung", "C Zuwachs", "E Mittel ABC"):
    fcf[n] = {q: fcf_hat(q, op[n][q], umsatz_aus_op(q, op[n][q])) for q in pruef}
fcf["mit Ist-OP"] = {q: fcf_hat(q, hx[q]["op"], hx[q]["umsatz"]) for q in pruef}
fcf["wie Vorquartal"] = {q: fcf_ist[vor(q)] for q in pruef}
tabelle("4. Freier Cashflow: Vorhersage je Modell", fcf, fcf_ist)

print("   Lesart: Der FCF-Fehler kommt vor allem aus dem Rest des Umlaufvermoegens (Vorraete, Anzahlungen, Verbindlichkeiten)")
print("   und aus dem Zeitpunkt der Steuerzahlungen, weniger aus dem OP.\n")
print("   Bausteine 2026Q3, Modell E (Vorhersage / Ist):")
q, v = "2026Q3", "2026Q2"
u = umsatz_aus_op(q, op["E Mittel ABC"][q])
print(f"   OP {op['E Mittel ABC'][q]:.1f} / {hx[q]['op']:.1f}; Abschreibungen {hx[v]['abschreibungen']:.1f} / {hx[q]['abschreibungen']:.1f};"
      f" Forderungen +{hx[v]['forderungen_lul_ende'] / hx[v]['umsatz'] * u - hx[v]['forderungen_lul_ende']:.1f}"
      f" / +{hx[q]['forderungen_lul_ende'] - hx[v]['forderungen_lul_ende']:.1f};"
      f" Steuer {steuer_zahlung_hat(q):.1f} / {hx[q]['steuer_gezahlt']:.1f}; uebriges {uebriges_hat(q):+.1f} / {uebriges_ist(q):+.1f};"
      f" Investitionen {hx[v]['capex_sachanlagen'] + hx[v]['capex_immateriell']:.1f} / {hx[q]['capex_sachanlagen'] + hx[q]['capex_immateriell']:.1f}\n")

# ---------------------------------------------------------------- 6 Vorhersage Q4 2026 mit dem heutigen Stand
q = "2026Q4"
hx[q] = {}
print(f"5. Vorhersage {q} mit Kursen bis {letzter_tag[q]}")
gm = grenzmarge(q)
wk = kurs[q]["krw_usd_mittel"] / kurs["2026Q3"]["krw_usd_mittel"]
g, a = mu_guid[(2026, 11)], mu_ist[(2026, 8)]
umsatz_q4_a = hx["2026Q3"]["umsatz"] * g / a * wk
op_q4 = {"A Micron (Ausblick FQ1 2027, Kurs bisher)": hx["2026Q3"]["op"] + gm * (umsatz_q4_a - hx["2026Q3"]["umsatz"]),
         "C gleicher Zuwachs": op_c(q)}
op_q4["E Mittel A und C (B fehlt bis zur Samsung-Vorabzahl Anfang Januar)"] = statistics.mean(op_q4.values())
print(f"   Micron: Ausblick {g:.1f} gegen Ist {a:.1f} Mrd USD (13 Wochen) = {g / a - 1:+.1%}; Wechselkurs Q4 bisher {wk - 1:+.1%}; Grenzmarge {gm:.2f}")
for n, w in op_q4.items():
    print(f"   OP {n}: {w:.1f}")
print(f"   zum Vergleich: Konsens {konsens[q]:.1f} (Naver, Tier 3); eigene Bottom-up-Rechnung vom 4.12.: 111,8")
kio_q4 = kio_faktor(q) * kio_bestand["2026Q3"] * kio_rendite(q)
fx_q4 = fx_hat(q)
op_e = op_q4["E Mittel A und C (B fehlt bis zur Samsung-Vorabzahl Anfang Januar)"]
netto_q4 = (op_e + kio_q4 + fx_q4 + rest_hat(q)) * (1 - steuerquote(q))
print(f"   Netto: OP {op_e:.1f} + Kioxia {kio_q4:+.1f} (Bestand {kio_bestand['2026Q3']:.1f}, Kurs in KRW {kio_rendite(q):+.0%} seit 30.9.)"
      f" + Waehrung {fx_q4:+.1f} + Rest {rest_hat(q):+.1f}, Steuer {steuerquote(q):.0%} = {netto_q4:.1f}")
u_e = umsatz_aus_op(q, op_e)
print(f"   FCF: {fcf_hat(q, op_e, u_e):.1f} (gezahlte Steuer angesetzt {steuer_zahlung_hat(q):.1f}, Investitionen wie Q3)")
print("   Vorbehalt: Kioxia-Kurs und Wechselkurs bis Quartalsende offen; die Wandlung der SPC2-Anleihe im Dezember kann die")
print("   Bilanzierung der Beteiligung aendern. Steueranteil Q4 (15 % des Aufwands Q1 bis Q3) ist aus nur zwei Jahren gerundet.")
