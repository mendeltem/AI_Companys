# SK hynix in fuenf Jahren: Gewinn, freier Cashflow und wie viel Dividende je
# Aktie daraus moeglich waere. Der Aktienkurs spielt fuer die Rechnung keine
# Rolle, nur fuer die Rendite am Ende.
#
#   freier Cashflow = Umsatz * Marge * (1 - Steuer) - Investitionen
#   Investitionen   = capex_anteil_umsatz * Umsatz-Durchschnitt der letzten drei Jahre
#
# Abschreibungen werden nicht zurueckaddiert: Der freie Cashflow ist eher zu
# niedrig. Rueckkaeufe sind nicht eingerechnet, die Aktienzahl bleibt wie heute.
# Szenarien unten im Woerterbuch SZENARIEN aendern.

import csv
from pathlib import Path

P = Path(__file__).resolve().parent.parent
par = {z["name"]: float(z["wert"]) for z in csv.DictReader(open(P / "daten" / "parameter.csv", encoding="utf-8"))}
b = {z["posten"]: float(z["bio_krw"]) for z in csv.DictReader(open(P / "daten" / "skhynix_q3_2026_bruecke.csv", encoding="utf-8"))}
q = [z for z in csv.DictReader(open(P / "daten" / "quartale.csv", encoding="utf-8")) if z["firma"] == "SKHYNIX"]
dart = list(csv.DictReader(open(P / "daten" / "skhynix_dart_aktionaere.csv", encoding="utf-8")))
handel = list(csv.DictReader(open(P / "daten" / "skhynix_naver_handel.csv", encoding="utf-8")))

STUECK = 1  # eigene Stueckzahl hier eintragen, nur lokal

kurs_usd = par["kurs_krw_usd"]
kurs_eur = par["kurs_krw_eur"]
capex = par["capex_anteil_umsatz"]
steuer = b["steuern"] / (b["operatives_ergebnis"] + b["nichtoperativ_gesamt"])

letzt = max(z["stichtag"] for z in dart if z["posten"] == "ausgegeben")
ausgegeben = [float(z["aktien"]) for z in dart if z["stichtag"] == letzt and z["posten"] == "ausgegeben"][0]
eigene = [float(z["aktien"]) for z in dart if z["stichtag"] == letzt and z["posten"] == "eigene"][0]
aktien = ausgegeben - eigene

letzter_tag = max(handel, key=lambda z: z["datum"])
aktienkurs = float(letzter_tag["schluss_krw"])

basis_q = q[-1]
u_q = float(basis_q["umsatz_mrd_usd"])
marge_heute = float(basis_q["operativ_mrd_usd"]) / u_q
u0 = 4 * u_q

netto_a = 1 - par["quellensteuer_korea"] - (par["abgeltungsteuer_soli"] - par["quellensteuer_dba_korea"])
netto_b = 1 - par["quellensteuer_dba_korea"] - (par["abgeltungsteuer_soli"] - par["quellensteuer_dba_korea"])

print(f"Basis: Quartal bis {basis_q['ende']}, Umsatz {u_q:.1f} Mrd USD, operative Marge {marge_heute:.1%}, Jahresrate {u0:.0f} Mrd USD")
print(f"Steuerquote {steuer:.1%} (Q3 2026), Investitionen {capex:.0%} des Dreijahresumsatzes")
print(f"Aktien umlaufend {aktien / 1e6:.1f} Mio (Stand {letzt}), Kurs {aktienkurs:,.0f} KRW ({letzter_tag['datum']})")
print(f"Umrechnung {kurs_usd:.0f} KRW/USD, {kurs_eur:.0f} KRW/EUR")
print(f"Netto nach Steuern: Fall A {netto_a:.1%} (22 % Korea, ohne Erstattung), Fall B {netto_b:.1%} (15 % Korea)")
print()

# Umsatz der drei Geschaeftsjahre bis Q3 2029, 2030 und 2031 in Mrd USD
SZENARIEN = {
    "A weiter wie jetzt, +20 Mrd USD je Quartal": ([sum(u_q + 20 * i for i in range(a, a + 4)) for a in (9, 13, 17)], 0.80),
    "B +15 % je Jahr": ([u0 * 1.15 ** n for n in (3, 4, 5)], 0.70),
    "C Umsatz bleibt, Marge sinkt": ([u0, u0, u0], 0.50),
    "heute (Q3 x 4)": ([u0, u0, u0], marge_heute),
}

for name, (jahre, marge) in SZENARIEN.items():
    u = jahre[-1]
    inv = capex * sum(jahre) / 3
    gewinn = u * marge * (1 - steuer)
    fcf = gewinn - inv
    kuchen = (u / u0) ** (1 / 5) - 1
    preis_mix = (u / u0 / (1 + par["bitwachstum_dram_setzung"]) ** 5) ** (1 / 5) - 1
    print(f"{name}: Marge {marge:.0%}")
    print(f"  Umsatz {u:,.0f}, Investitionen {inv:,.0f} ({inv / u:.0%} des Umsatzes), Gewinn {gewinn:,.0f}, freier Cashflow {fcf:,.0f} Mrd USD")
    print(f"  noetiges Wachstum {kuchen:+.0%} je Jahr; bei {par['bitwachstum_dram_setzung']:.0%} Bitwachstum davon Preis und Mischung {preis_mix:+.0%} je Jahr")
    for anteil in (0.25, 0.50, 1.00):
        je_aktie = fcf * 1e9 * kurs_usd * anteil / aktien
        brutto = je_aktie / kurs_eur * STUECK
        print(f"  {anteil:4.0%} des FCF: {je_aktie:9,.0f} KRW je Aktie = {je_aktie / kurs_eur:6.1f} EUR; "
              f"{STUECK} Stueck brutto {brutto:8,.0f} EUR, netto A {brutto * netto_a:8,.0f}, B {brutto * netto_b:8,.0f}; "
              f"Rendite auf heutigen Kurs {je_aktie / aktienkurs:5.1%}")
    print()

schwelle = capex / (1 - steuer)
print(f"Schwelle: Bei gleichbleibendem Umsatz bleibt freier Cashflow erst ab einer operativen Marge von {schwelle:.1%}.")
print(f"Zusage SK hynix: mindestens {par['rueckgabe_min_anteil_fcf']:.0%} des freien Cashflows als Dividende und Rueckkauf zusammen.")
print("Lesart: Die Marge entscheidet mehr als der Umsatz. Szenario A verlangt, dass der ganze Kuchen fuenf Jahre lang")
print("so schnell waechst wie SK hynix. Rueckkaeufe senken die Aktienzahl und heben spaetere Betraege je Aktie, das fehlt hier.")
