# Notizen zu cloud_quartale.csv

Quartalszahlen 2024 Q3 bis 2026 Q3 der Cloud- und Rechenzentrumsfirmen, je Zeile mit Quelle, Tier und Link. Gesammelt am 5. und 6.12.2026 aus Mitteilungen und Berichten bei der SEC (Tier 1a), wo nicht anders vermerkt. Gelesen von den Rechnungen 17 (Vergleich) und 18 (Daten für den Reiter „Cloud“ auf `nvidia-oekosystem.html`).

## Firmen und Einheiten

| Firma | Einheiten | Währung |
|---|---|---|
| Amazon | AWS | USD |
| Microsoft | Intelligent Cloud (bis 2026 Q2), Microsoft Cloud, Agents and Infra, Azure (nur 2025 Q3 und 2026 Q3) | USD |
| Alphabet | Google Cloud | USD |
| Oracle | Cloud (IaaS + SaaS), OCI (IaaS) | USD |
| Alibaba Group | Cloud Intelligence Group (bis 2026 Q1), AI Cloud and Compute Services (ab 2026 Q2, mit T-Head) | CNY |
| Meta Platforms | nur Konzern, verkauft keine Cloud | USD |
| CoreWeave, Nebius Group, IREN | Konzern; Nebius und IREN zusätzlich Segment AI Cloud | USD |

## Definitionswechsel

- **Microsoft** hat im September 2026 die Segmente neu geschnitten (8-K vom 2.9.2026). Intelligent Cloud endet mit 2026 Q2; ab 2026 Q3 gibt es „Agents and Infra“. Azure wird ab dem Bericht vom 28.10.2026 in Dollar gemeldet, enger abgegrenzt als vorher („Azure and other cloud services“). Die beiden Azure-Zeilen (2025 Q3 restated 22,384; 2026 Q3 33,165; +48 %) sind von Hand ergänzt. In den Intelligent-Cloud-Zeilen steht in `wachstum_segment_pct` das gemeldete Azure-Wachstum, nicht das des Segments.
- **Google Cloud** enthält ab 2026 Q2 Verkäufe von TPU-Systemen; das Wachstum danach ist nicht mit den Quartalen davor vergleichbar.
- **Alibaba** hat die Cloud Intelligence Group ab dem Juni-Quartal 2026 mit T-Head (Chipdesign) zusammengelegt. Ergebnis ist bereinigtes EBITA (non-GAAP).
- **Oracle**: Geschäftsjahr endet im Mai; das Kalenderquartal Q3 ist das Quartal bis Ende August. Die Segmentmarge „cloud and software“ enthält Lizenzen und Support und wird deshalb nicht als Cloud-Marge gezeigt. Der operative Cashflow enthält Vorauszahlungen von Kunden (4,6 und 11,4 Mrd USD in zwei Quartalen).

## Investitionen

`capex_konzern` ist der Kauf von Sachanlagen laut Kapitalflussrechnung, ohne Finanzierungsleasing. `capex_inkl_leasing` bei Microsoft für 2025 Q4 bis 2026 Q3 stammt aus den Aussagen des Finanzchefs im Call (Tier 1b), nicht aus SEC-Meldungen. CoreWeave: die Neunmonatssumme 2025 wurde später um 0,89 Mrd USD gesenkt (als nicht zahlungswirksam umgegliederte Finanzierung); die Quartale behalten die zuerst gemeldeten Werte.

## Neoclouds

- Wachstum, wo nicht gemeldet, aus Umsatz und Vorjahresumsatz gerechnet (in `anmerkung` vermerkt).
- Schulden = kurz- plus langfristig, ohne Leasing.
- Nebius AI Cloud 2024 Q4 = Jahreswert aus dem 20-F minus neun Monate; `op_segment` ist bereinigtes EBITDA.
- IREN: Geschäftsjahr bis Juni; OCF und Capex für Dez 2024 bis Jun 2025 als Differenz der aufgelaufenen Werte; Capex aus zwei Zeilen (Sachanlagen plus Computer-Hardware); `op_segment` im Segment AI Cloud ist Segment-Bruttogewinn. AI-Cloud-Umsatz 2026 Q3 0,200 enthält 0,065 Leasing (nur Dienste wären 0,135). Schulden Dez 2024 und Mär 2025 nach IFRS.
- CoreWeave-Auftragsbestand 2024 Q4 ist der RPO aus dem Börsenprospekt, anders abgegrenzt als später.
- Nicht börsennotiert, daher nicht enthalten: Lambda, Crusoe, Fluidstack (nur Form D), Nscale (S-1/A vom 12.11.2026, noch ohne Preisspanne).

## Umrechnung

Alibaba in CNY gemeldet; Rechnungen 17 und 18 rechnen alle Quartale mit 6,66 CNY je USD (Yahoo CNY=X, Schluss 4.12.2026). Das verschiebt die Dollarwerte älterer Quartale um wenige Prozent, nicht das Wachstum in CNY.
