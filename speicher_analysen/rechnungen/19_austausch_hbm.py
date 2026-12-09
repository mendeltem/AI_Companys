# These 4, Ergaenzung zu Rechnung 13: Bei festem Strom ist jeder Austausch ein Neukauf von HBM.
#
#   HBM je kW (Chip)             = GB je GPU / TDP
#   Nachfrage je Jahr / Bestand  = g + 1 / L     (g Wachstum der KI-Leistung, L Nutzungsdauer)
#
# Das HBM sitzt auf demselben Gehaeuse wie die GPU und geht mit ihr. Wer bei festem Strom tauscht,
# hat danach nicht mehr HBM im Bestand (Rechnung 07, T4), kauft es aber neu.

import csv
from pathlib import Path

P = Path(__file__).resolve().parent.parent
par = {z["name"]: float(z["wert"]) for z in csv.DictReader(open(P / "daten" / "parameter.csv", encoding="utf-8"))}

print("HBM JE kW CHIPLEISTUNG")
for name in ["a100", "h100", "h200", "b300", "rubin"]:
    gb = par["hbm_gb_" + name]
    w = par["tdp_" + name]
    print(f"  {name.upper():<6} {gb:4.0f} GB / {w:5.0f} W = {gb / w * 1000:4.0f} GB je kW")
print("  Rubin-TDP 1.800 W nicht von Nvidia bestaetigt.")
print()

tb_rubin = par["hbm_gb_rubin"] / par["tdp_rubin"] * 1000
tb_b300 = par["hbm_gb_b300"] / par["tdp_b300"] * 1000
tb_rubin_rz = 1000 / par["kw_je_gpu_gesamt"] * par["hbm_gb_rubin"] / 1000
print("NEUKAUF JE GETAUSCHTEM MW")
print(f"  Rubin: {tb_rubin:5.1f} TB HBM4 je MW Chipleistung, x{par['tausch_hbm4']:.0f} = {tb_rubin * par['tausch_hbm4']:5.0f} TB DDR5-Wafer-Aequivalent")
print(f"  B300:  {tb_b300:5.1f} TB HBM3E je MW Chipleistung, x{par['tausch_hbm3e']:.0f} = {tb_b300 * par['tausch_hbm3e']:5.0f} TB DDR5-Wafer-Aequivalent")
print(f"  Rubin je MW Rechenzentrum ({par['kw_je_gpu_gesamt']} kW je GPU gesamt): {tb_rubin_rz:5.1f} TB HBM4")
print()

g = par["wachstum_ki_strom"]
print(f"NACHFRAGE JE JAHR ALS ANTEIL DES BESTANDS (g = {g:.0%}, IEA-Basisfall)")
print("  L Jahre | g + 1/L | gegen nur Wachstum | Jahrgang 2023/24 (H100) scheidet aus")
for L in [4, 5, par["nutzungsdauer_server_meta"], 6]:
    anteil = g + 1 / L
    print(f"  {L:5.1f}   | {anteil:5.2f}   | {anteil / g:4.2f}-fach            | {2023 + L:g} bis {2024 + L:g}")
print(f"  Amazon: {par['nutzungsdauer_server_amazon']:.0f} Jahre, Meta: {par['nutzungsdauer_server_meta']:.1f} Jahre (Abschreibung ab 2025).")
print()
print("Lesart: Bei gleichmaessigem Wachstum hebt der Austausch das Niveau der Nachfrage, nicht die")
print("Wachstumsrate. Der Sprung kommt, wenn die ersten grossen Jahrgaenge ausscheiden. Weichen alte")
print("Chips aus (billigerer Strom, Inferenz, Gebrauchtmarkt), statt verschrottet zu werden, kommt das")
print("neue HBM ganz zum Bestand hinzu.")
