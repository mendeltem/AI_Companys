# These 1 und 2: Ab welchem Wachstum der gesamten DRAM-Waferzufuhr behaelt
# konventionelles DRAM 2027 seine Wafer? Und ab welchem Bitwachstum seine Bits?
#
#   konv. Wafer 2027 / 2026 = (1 + g) * (1 - s27) / (1 - s26)
#   Schwelle: g* = (1 - s26) / (1 - s27) - 1
#   konv. Bits 2027 / 2026  = (1 + G) * (1 - b27) / (1 - b26)
#   Schwelle: G* = (1 - b26) / (1 - b27) - 1
# g Wachstum der Waferzufuhr, G Wachstum aller DRAM-Bits.

import csv
from pathlib import Path

P = Path(__file__).resolve().parent.parent
par = {z["name"]: float(z["wert"]) for z in csv.DictReader(open(P / "daten" / "parameter.csv", encoding="utf-8"))}

s26 = par["hbm_waferanteil_2026"]
s27 = par["hbm_waferanteil_2027"]
b26 = par["hbm_bitanteil_2026"]
b27 = par["hbm_bitanteil_2027"]
# Waferanteil 2027, wenn der Mix-Aufschlag aus 01 dazukommt (gleiche Rechnung wie dort)
w26 = (1 - par["hbm4_mix_ende_2026"]) * par["tausch_hbm3e"] + par["hbm4_mix_ende_2026"] * par["tausch_hbm4"]
w27 = (1 - par["hbm4_mix_2027"]) * par["tausch_hbm3e"] + par["hbm4_mix_2027"] * par["tausch_hbm4"]
r26 = s26 * (1 - b26) / (b26 * (1 - s26))
r27_mix = r26 * w27 / w26
s27_mix = b27 * r27_mix / (b27 * r27_mix + (1 - b27))

g_stern = (1 - s26) / (1 - s27) - 1
g_stern_mix = (1 - s26) / (1 - s27_mix) - 1
G_stern = (1 - b26) / (1 - b27) - 1
print(f"Waferschwelle: konventionelles DRAM behaelt seine Wafer nur, wenn die Waferzufuhr 2027 um mehr als "
      f"{g_stern:.1%} waechst ({1 - s26:.0%} / {1 - s27:.0%} - 1).")
print(f"  mit Mix-Aufschlag (HBM {s27_mix:.1%}): Schwelle {g_stern_mix:.1%}")
print(f"Bitschwelle: konventionelle Bits wachsen nur, wenn alle DRAM-Bits um mehr als {G_stern:.1%} wachsen.")
print()
print("Waferzufuhr g | konv. Wafer 2027 gg. 2026 | mit Mix-Aufschlag")
for g in [0.0, 0.03, 0.05, 0.08, g_stern, 0.15]:
    a = (1 + g) * (1 - s27) / (1 - s26) - 1
    b = (1 + g) * (1 - s27_mix) / (1 - s26) - 1
    print(f"  {g:6.1%}      | {a:+7.1%}                  | {b:+7.1%}")
print()
print("Bitwachstum G | konv. Bits 2027 | HBM-Bits 2027")
for G in [0.05, 0.10, 0.15, 0.20, 0.25]:
    konv = (1 + G) * (1 - b27) / (1 - b26) - 1
    hbm = (1 + G) * b27 / b26 - 1
    print(f"  {G:6.0%}      | {konv:+6.1%}          | {hbm:+6.1%}")
print()
print("Lesart: Fuer die Bits reicht schon eine kleine Zahl, die Wafer brauchen zweistellig.")
print("Die Waferzufuhr waechst nicht beliebig (ASML sieht 2027/28 eine Bestueckungsluecke);")
print("wo sie liegt, ist offen (Wiki dram-wafer-capacity-by-fab).")
print()
print()
# HBM4-Aufschlag in drei Varianten (2026-12-09). r = Wafer je Bit gegen Standard-DRAM.
#   A TrendForce: r wie in den gemeldeten Anteilen (implizit, siehe 03)
#   B relativ:    TrendForce-r 2026, fuer 2027 mit Microns Mixverhaeltnis w27 / w26 hochskaliert (s27_mix oben)
#   C absolut:    Microns 3:1 (HBM3E) und 4:1 (HBM4) in beiden Jahren beim Wort genommen
# Dichte und Waferkapazitaet sind die Setzungen aus T2 (Nachfrage gegen Dichte), nicht geprueft.
dichte = 0.15
kap = 0.08
r27 = s27 * (1 - b27) / (b27 * (1 - s27))
s26_abs = b26 * w26 / (b26 * w26 + (1 - b26))
s27_abs = b27 * w27 / (b27 * w27 + (1 - b27))
varianten = [
    ("A TrendForce", r26, r27, s26, s27),
    ("B relativ", r26, r27_mix, s26, s27_mix),
    ("C absolut", w26, w27, s26_abs, s27_abs),
]
print("HBM4-AUFSCHLAG: WAFER")
print("Variante      | r 2026 | r 2027 | HBM-Wafer 2026 -> 2027 | Schwelle konv. Wafer | konv. Wafer bei +8 % | bei +11,4 %")
for name, ra, rb, sa, sb in varianten:
    schwelle = (1 - sa) / (1 - sb) - 1
    k8 = (1 + kap) * (1 - sb) / (1 - sa) - 1
    k11 = (1 + g_stern) * (1 - sb) / (1 - sa) - 1
    print(f"  {name:<12}| {ra:5.2f}  | {rb:5.2f}  | {sa:5.1%} -> {sb:5.1%}         | {schwelle:6.1%}               | {k8:+6.1%}               | {k11:+6.1%}")
print()
print("HBM4-AUFSCHLAG: BITNACHFRAGE GEGEN DICHTE (Dichte +15 % je Jahr)")
print("  DRAM bleibt knapp, solange die Bitnachfrage schneller waechst als die Grenze.")
print("Variante      | Mischfaktor 2026 -> 2027 | Waferbedarf durch HBM | Grenze bei Kapazitaet +8 % | bei +11,4 %")
for name, ra, rb, sa, sb in varianten:
    m26 = b26 * ra + (1 - b26)
    m27 = b27 * rb + (1 - b27)
    zuwachs = m27 / m26
    G8 = (1 + kap) * (1 + dichte) / zuwachs - 1
    G11 = (1 + g_stern) * (1 + dichte) / zuwachs - 1
    print(f"  {name:<12}| {m26:5.3f} -> {m27:5.3f}            | {zuwachs - 1:+6.1%}                | {G8:6.1%}                     | {G11:6.1%}")
print()
print(f"Setzung Bitnachfrage: {par['bitwachstum_dram_setzung']:.0%} je Jahr, also in allen drei Varianten ueber der Grenze.")
print("Was traegt: tausch_hbm4 (Micron, obere Marke, 1b ueber 2) und hbm4_mix_2027 (Herkunft offen).")
print()
print()
# 2028: Gehen fast alle Wafer in HBM? (2026-12-10)
#   s28 = s27 * (1 + h) * q / ((1 + d) * (1 + g))
#   h Wachstum der HBM-Bits 2028, q Waferbedarf je HBM-Bit 2028 gegen 2027 (Mix HBM4/HBM4E),
#   d Dichte, g Wachstum der gesamten Waferkapazitaet
#   Anteil der neuen Wafer, der an HBM geht = (s28 * (1 + g) - s27) / g
#   alle neuen Wafer an HBM ab   h = (1 + d) * (1 + g / s27) / q - 1
#   80 % aller Wafer an HBM ab   h = 0,8 * (1 + d) * (1 + g) / (s27 * q) - 1
w28 = (1 - par["hbm4_mix_2028"]) * par["tausch_hbm3e"] + par["hbm4_mix_2028"] * par["tausch_hbm4"]
q_mix = w28 / w27
print("2028: GEHEN FAST ALLE WAFER IN HBM?")
print(f"  Setzungen: Dichte +{dichte:.0%}, Waferkapazitaet +8 % oder +12 %, Mix HBM4/HBM4E {par['hbm4_mix_2027']:.0%} -> "
      f"{par['hbm4_mix_2028']:.0%}, also Wafer je HBM-Bit x {q_mix:.3f} (oder x 1,000 ohne weiteren Mix-Aufschlag)")
print()
print("Grundfall: Variante A (HBM-Wafer 2027 30,0 %), Kapazitaet +8 %, Mix-Aufschlag")
print("HBM-Bits 2028 | HBM-Anteil Wafer | neue Wafer an HBM | konv. Wafer | konv. Bits")
for h in [0.30, 0.50, 0.70, 1.00]:
    s28 = s27 * (1 + h) * q_mix / ((1 + dichte) * (1 + kap))
    neu = (s28 * (1 + kap) - s27) / kap
    konv_w = (1 - s28) * (1 + kap) / (1 - s27) - 1
    konv_b = (1 + konv_w) * (1 + dichte) - 1
    print(f"  {h:+5.0%}       | {s28:5.1%}            | {neu:5.0%}             | {konv_w:+6.1%}     | {konv_b:+6.1%}")
print("  Ueber 100 % neue Wafer heisst: HBM nimmt alle neuen Wafer und dazu welche vom konventionellen DRAM.")
print()
print("Schwellen fuer das HBM-Bitwachstum 2028")
print("Variante      | HBM-Wafer 2027 | Kapazitaet | Mix-Aufschlag | alle neuen Wafer ab | 80 % aller Wafer ab")
for name, ra, rb, sa, sb in varianten:
    for g in [0.08, 0.12]:
        for q in [q_mix, 1.0]:
            alle = (1 + dichte) * (1 + g / sb) / q - 1
            achtzig = 0.8 * (1 + dichte) * (1 + g) / (sb * q) - 1
            print(f"  {name:<12}| {sb:5.1%}          | {"+" + format(g, ".0%"):<10} | x {q:.3f}       | {alle:+5.0%}               | {achtzig:+5.0%}")
print()
print("Lesart: Alle neuen Wafer gehen 2028 an HBM, wenn die HBM-Bits um mehr als etwa 30 bis 61 % wachsen.")
print("Fast alle Wafer (80 %) erst, wenn sich die HBM-Bits in einem Jahr ungefaehr verdreifachen.")
print("Bleiben die konventionellen Wafer gleich, wachsen die konventionellen Bits durch die Dichte trotzdem um etwa 15 %.")
print()
print()
# Nach CoWoS: wird HBM der Engpass? (2026-12-10)
#   HBM-Angebot 2027 = (1 + DRAM-Bitangebot) * b27 / b26 - 1
#   HBM-Bedarf ueber CoWoS = CoWoS-Wachstum * HBM je Rechen-Die (Rubin Ultra braucht doppelt so viel Flaeche)
hbm_angebot_27 = (1 + par["dram_bitangebot_2027"]) * b27 / b26 - 1
cowos_27 = par["cowos_kap_2027"] / par["cowos_kap_ende_2026"] - 1
cowos_jahr = (par["cowos_kap_ende_2028"] / par["cowos_kap_ende_2026"]) ** 0.5 - 1
je_die_rubin = par["hbm_gb_rubin"] / par["dies_rubin"]
print("NACH COWOS: WIRD HBM DER ENGPASS?")
print(f"2027: HBM-Angebot +{hbm_angebot_27:.0%} ((1 + {par['dram_bitangebot_2027']:.0%}) x {b27:.0%} / {b26:.0%} - 1) "
      f"gegen CoWoS +{cowos_27:.0%} (Ziel 2027) oder +{cowos_jahr:.0%} im Jahr (Verdopplung bis Ende 2028)")
print(f"  HBM je Paket 2027 fast gleich (Rubin {par['hbm_gb_rubin']:.0f} GB wie B300), also kein HBM-Engpass 2027.")
print()
print(f"2028: Rubin Ultra mit {par['dies_rubin_ultra']:.0f} Rechen-Dies, Rubin {je_die_rubin:.0f} GB HBM je Die, CoWoS +{cowos_jahr:.0%}")
preis_gb = par["preis_hbm4_ask_2027"] * 8
print(f"Ausbau   | HBM je Die | gegen Rubin | HBM-Bedarf 2028 | HBM je Paket bei {preis_gb:.0f} $/GB | je Kyber-Rack ({par['pakete_kyber']:.0f} Pakete)")
for gb in [576, 768, 1024]:
    je_die = gb / par["dies_rubin_ultra"]
    faktor = je_die / je_die_rubin
    bedarf = (1 + cowos_jahr) * faktor - 1
    paket = gb * preis_gb
    print(f"  {gb:>5} GB | {je_die:5.0f} GB   | {faktor - 1:+5.0%}       | {bedarf:+5.0%}            | {paket:8,.0f} $                  | {paket * par['pakete_kyber'] / 1e6:5.2f} Mio $")
print("  Rubin Ultra ist 2028 nur ein Teil der Stueckzahl; der Bedarf gilt fuer den Teil, der auf Rubin Ultra laeuft.")
print("Lesart: HBM bindet 2028 nur bei 768 GB oder mehr und vollem Hochlauf. Der Ausbau selbst folgt dem Angebot")
print("(Menge und Ausbeute bei 16 Lagen); Knappheit zeigt sich als kleinerer Ausbau und hoeherer Preis.")
