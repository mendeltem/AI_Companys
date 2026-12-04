# Micron: Ergebnisse und Guidance je Fiskalquartal (Notizen)

Stand: 2026-12-04. Datei: micron_guidance.csv (gleicher Ordner).

## Abdeckung

- 12 berichtete Quartale FQ1 2024 bis FQ4 2026 vollständig: Umsatz, non-GAAP Bruttomarge, DRAM-Umsatz, Guidance-Mitte für das Folgequartal, Wochen.
- FQ1 2027: bis 2026-12-04 nicht berichtet. Im EDGAR 8-K Feed gibt es nach dem 2026-09-30 nur ein 8-K mit Item 5.02 (2026-11-05), kein Item 2.02. Eine Websuche nennt den 2026-12-17 als Berichtstermin (Micron PR vom 2026-11-19, gefunden über finviz). Die Seite selbst war nicht abrufbar, daher unbestätigt. Die Zeile bleibt in den Zahlenzellen leer. Die Guidance für FQ1 2027 steht in der Zeile FQ4 2026.

## Quellen

- Primär (tier 1a): Micron-Pressemitteilungen, eingereicht als 8-K Exhibit 99.1 (Item 2.02) auf www.sec.gov. Die Accession Numbers stehen in den Links.
- DRAM-Umsatz: Die Pressemitteilungen enthalten keinen DRAM-Umsatz. Der Wert stammt aus der Tabelle "Revenue by Technology" im 10-Q. Das 10-Q wurde jeweils einen Tag nach dem Bericht eingereicht.
- Für die FQ4-Quartale gibt es kein 10-Q. Der DRAM-Umsatz ist dort abgeleitet: Geschäftsjahr laut 10-K minus 9 Monate laut 10-Q FQ3. Die 10-Ks wurden am 2024-10-04, 2025-10-03 und 2026-10-09 eingereicht.
- Am Berichtstag selbst nennen die Prepared Remarks einen gerundeten DRAM-Wert. Sie liegen auf investors.micron.com bzw. s25.q4cdn.com, und beide Hosts sind in dieser Sitzung gesperrt.
- Gegenprobe FQ4 2026: Presse (TrendForce, Unite.AI) zitiert DRAM mit 39.8 Mrd USD (73 %). Das passt zum abgeleiteten Wert 39.771.
- Mid-Quarter-Updates per 8-K (Item 7.01, Ex. 99.1):
  - 2023-11-28: FQ1 2024 angehoben.
  - 2025-08-11: FQ4 2025 angehoben auf 11.2 +/- 0.1 Mrd und non-GAAP BM 44.5 +/- 0.5.
  - Diese Updates stehen nur in der Spalte anmerkung. Die Guidance-Spalten enthalten immer die Guidance aus dem Quartalsbericht.
- 8-K vom 2024-04-11: Auswirkung des Erdbebens in Taiwan auf die DRAM-Versorgung, ohne formale Änderung der Guidance.
- Übrige 8-Ks aus 2023 bis 2026 ohne Bezug zur Guidance: Anleihen, Tender Offers, Personalien, Hauptversammlung.

## Entscheidungen

- umsatz_mrd_usd: GAAP-Umsatz, aus Mio. umgerechnet, 3 Nachkommastellen. GAAP und non-GAAP-Umsatz sind identisch.
- bruttomarge_pct: non-GAAP, wie in der Ergebnistabelle der Pressemitteilung angegeben (1 Nachkommastelle). Die GAAP-Marge steht in anmerkung.
- guidance_umsatz_mitte: Mitte der Spanne. Die Spanne steht in anmerkung.
- guidance_bruttomarge_mitte: Mitte der non-GAAP-Spanne. Ab dem Release FQ2 2026 gibt Micron nur noch Punktwerte an ("approximately 81%", "86%", "86.25%"). Dieser Wert ist eingetragen.
- wochen: GJ 2024 und GJ 2025 haben je 52 Wochen, GJ 2026 hat 53 Wochen. Laut 10-Q/10-K hat FQ4 2026 14 Wochen (2026-05-29 bis 2026-09-03). Alle anderen Quartale haben 13 Wochen, nachgerechnet aus den Quartalsenden (jeweils Donnerstag).
- Zuordnung Kalender: Das Micron-FQ endet etwa einen Monat vor dem Kalenderquartal. FQ2 (Dez bis Feb) überlappt also mit Q1 von SK hynix (Jan bis Mrz), und so weiter.
- Zeitpunkt: Micron berichtet etwa 3 bis 5 Wochen vor SK hynix. Die DRAM-Werte aus 10-Q bzw. 10-K liegen ebenfalls vor dem jeweiligen SK hynix Bericht vor.

## Lücken und Zweifel

- Prepared Remarks waren nicht abrufbar (Host gesperrt). Deshalb gibt es keine am Berichtstag gerundeten DRAM-Werte und keine qualitativen Aussagen, etwa zu Bit-Wachstum oder Preisen.
- Ab FY2026 liegen die Werte extrem hoch (Umsatz FQ4 2026 54.2 Mrd USD, BM 87 %). Sie stammen aber direkt aus SEC-Filings und sind zwischen Release, 10-Q und 10-K konsistent: Die Quartale summieren sich zum Geschäftsjahr.
- Das Quartalsende von FQ1 2027 (voraussichtlich 2026-12-03) ist nur aus der Fiskalkalender-Regel abgeleitet. Die Zelle ist daher leer.
