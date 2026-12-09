# T4 Mehr Bandbreite → mehr Tokens pro Watt → Aufrüstzwang, auch wegen Platz

Stand 2026-11-21, ergänzt 2026-12-09 · These Mendel · Status: **vorschlag** · Wiki: [bandwidth-bottleneck](https://github.com/mendeltem/blackbeard_wikki/blob/main/knowledge/ai_demand_drivers/axioms/bandwidth-bottleneck.md), [hbm-gb-per-mw-three-generations](https://github.com/mendeltem/blackbeard_wikki/blob/main/knowledge/ai_demand_drivers/findings/hbm-gb-per-mw-three-generations.md), [refresh-instead-of-new-build](https://github.com/mendeltem/blackbeard_wikki/blob/main/knowledge/ai_demand_drivers/mechanisms/refresh-instead-of-new-build.md)

## Aussage

    Bandbreite/W ↑  →  Tokens/W ↑   (gilt, wenn Decode bandbreitengebunden ist)
    fester Strom ∧ feste Fläche  →  Ausstoß ∝ Tokens/W
    Tausch lohnt  ⇔  (f − 1) · Erlös je MW-Jahr · Restjahre  >  Capex neu je MW − Restwert alt je MW

## Was die Rechnung zeigt

[ergebnisse/07](../ergebnisse/07_bandbreite_je_watt.txt), B300 gegen Rubin je GPU:

| | B300 | Rubin 22 TB/s | Rubin 19,2 TB/s |
|---|---|---|---|
| TB/s je kW | 5,71 | 12,22 | 10,67 |
| Faktor Bandbreite je W | | 2,14 | 1,87 |
| Anteil am 5,4-fachen Gewinn je MW (SemiAnalysis), log | | 45 % | 37 % |
| Anteil am 10-fachen Gewinn je MW (Nvidia), log | | 33 % | 27 % |

Die Bandbreite je Watt erklärt also ein gutes Viertel bis knapp die Hälfte des Gewinns je MW. Der größere Teil kommt aus Rechenformat, NVLink, Batching und Software.

Für den Speichermarkt zählt außerdem: Je MW verbaut Rubin 22 % weniger HBM-Kapazität als B300 (160.000 gegen 205.714 GB). Mit dem höheren Tauschverhältnis gerechnet, sind die HBM-Wafer je MW fast gleich (+3,7 %). Wer bei festem Strom tauscht, kauft mehr Bandbreite und teurere Bits, aber nicht mehr Wafer. Mehr Wafer kommen nur über mehr MW, mehr GB je GPU (Rubin Ultra) oder den CPU-Speicher ([T5](t5_server_dram_agenten.md)).

## Austausch als Neukauf (Stand 2026-12-09)

Ergänzung Mendel: Bei begrenztem Strom müssen die neuesten Chips den Strom unter sich aufteilen. Alte Chips wie A100 oder H200 weichen aus.

Rechnung [ergebnisse/19](../ergebnisse/19_austausch_hbm.txt). HBM je kW Chipleistung:

| Chip | HBM | TDP | GB je kW |
|---|---|---|---|
| A100 | 80 GB | 400 W | 200 |
| H100 | 80 GB | 700 W | 114 |
| H200 | 141 GB | 700 W | 201 |
| B300 | 288 GB | 1.400 W | 206 |
| Rubin | 288 GB | 1.800 W (nicht bestätigt) | 160 |

Zwei Punkte, die oben fehlen:

1. **Der große Jahrgang ist H100, und der hat wenig HBM je kW.** Wird H100 bei festem Strom durch Rubin ersetzt, steigt der HBM-Bestand je MW um 40 % (160 / 114). Die Aussage „Tausch bringt keine Bits“ gilt nur für B300 gegen Rubin.
2. **Jeder Tausch ist ein Neukauf.** Das HBM sitzt auf dem Gehäuse der GPU und geht mit ihr. Je getauschtem MW Chipleistung sind das 160 TB HBM4, mit 4:1 rund 640 TB DDR5-Wafer-Äquivalent. Je MW Rechenzentrum (2,5 kW je GPU gesamt) sind es 115 TB.

Für die Nachfrage zählt also der Fluss, nicht nur der Bestand:

    HBM-Nachfrage je Jahr = Bestand · (g + 1/L)     (g Wachstum der KI-Leistung, L Nutzungsdauer)

| Nutzungsdauer L | g + 1/L bei g = 30 % (IEA-Basisfall) | gegen nur Wachstum | Jahrgang 2023/24 (H100) scheidet aus |
|---|---|---|---|
| 4 Jahre | 0,55 | 1,83-fach | 2027 bis 2028 |
| 5 Jahre (Amazon ab 2025) | 0,50 | 1,67-fach | 2028 bis 2029 |
| 5,5 Jahre (Meta ab 2025) | 0,48 | 1,61-fach | Mitte 2028 bis Mitte 2029 |
| 6 Jahre | 0,47 | 1,56-fach | 2029 bis 2030 |

Lesart: Bei gleichmäßigem Wachstum hebt der Austausch das Niveau der Nachfrage, nicht die Wachstumsrate. Der Sprung kommt, wenn die ersten großen Jahrgänge ausscheiden. Bei 5 Jahren ist das 2028/29, also das Fenster, in dem der Kurs laut Reverse DCF das Ende der Spitze unterstellt (Ende 2029; Rechnung im Chat vom 2026-12-09, nicht abgelegt). Weichen die alten Chips aus (billigerer Strom, Inferenz, Gebrauchtmarkt), statt verschrottet zu werden, laufen sie dort weiter, und das neue HBM kommt ganz zum Bestand hinzu.

Belege für die Nutzungsdauer sind gemischt. Amazon verkürzte einen Teil der Server ab 2025 von 6 auf 5 Jahre, mit Verweis auf das Tempo bei KI. Meta verlängerte auf 5,5 Jahre. Beides aus dem 10-K, hier über Sekundärquellen (Tier 1a über 2).

Einwand (etwa 30 %): Das Tauschtempo bremst eher die Lieferung neuer Chips (CoWoS, HBM) als der Strom. Solange jeder neue Chip ausverkauft ist, laufen die alten weiter, und die Tauschwelle kommt später. Die Engpass-These schwächt das nicht, denn jeder Tausch braucht trotzdem neues HBM.

Kippt: Steigt die Nutzungsdauer über 6 Jahre, fällt der Austausch-Anteil unter 1/6 des Bestands im Jahr.

## Trägt

- Die Richtung der Kette bis Tokens/W.
- Der Aufrüstzwang bei festem Strom als Rechenregel: Tokens je MW steigen um das 5,4- bis 10-Fache, bei voller Auslastung also auch der mögliche Erlös je MW.

## Trägt nicht

- Bandbreite als Hauptursache des Gewinns: Sie ist der kleinere Teil.
- Mehr HBM-Bits im Bestand durch Tausch von B300 auf Rubin: Je MW sind es weniger Bits, die Wafer bleiben fast gleich. Gilt nicht für H100 (siehe Austausch als Neukauf), und der Tausch selbst ist ein Neukauf.
- Die Aufrüstschwelle in USD. Eingaben fehlen mit Quelle: Rack-Preis Rubin je MW, Erlös je MW-Jahr und Restwert von Blackwell.
- „Platz“ als eigene Grenze. Er lässt sich hier nicht vom Strom trennen. Bei gleicher Rackdichte je kW fallen beide zusammen.

## Bruchindikator

- Unabhängige Messungen zeigen für Rubin weniger als das 3-Fache je MW.
- Betreiber verlängern die Nutzungsdauer von Blackwell ohne Tausch (Abschreibungsdauer steigt, Tauschquote fällt).
- Tokenpreise fallen schneller, als die Tokens je MW steigen: Dann entfällt der Zwang.

## Nächste Prüfung

1. Die Quelle der Senkung auf 19,2 TB/s ablegen (bisher nur Chat).
2. Rubin-TDP von Nvidia bestätigen (bisher ~1.800 W aus dem Wiki).
3. Für die Aufrüstschwelle: Rack-Preis je MW (OEM-Angaben, Tier 1b) und Restwert (Wiki used-accelerator-and-workstation-prices).
