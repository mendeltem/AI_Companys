# Notizen: Taiwan DRAM Monatsumsatz und DRAM Spotpreise

Stand: 2026-12-04. Erstellt nur aus Websuche (Suchtreffer mit Textauszuegen). Seitenabrufe (WebFetch) auf technews.tw, nanya.com und andere Hosts waren in dieser Sitzung per Netzwerkregel gesperrt, curl ebenfalls (Proxy 403). Es wurden keine Dateien heruntergeladen, das Verzeichnis roh/taiwan/ ist leer. Das gemeinsame Suchbudget (200 Suchen pro Turn fuer alle Agenten) war am Ende aufgebraucht, deshalb blieben Winbond und die Spotpreise lueckenhaft.

## Datei taiwan_umsatz.csv

### Abdeckung
- Nanya (2408.TW): 58 von 59 Monaten gefuellt (2022-01 bis 2026-10). Leer: 2026-11 (bis 2026-12-04 nicht in der Suche auffindbar; Nanya meldet meist um den 3. bis 6. des Folgemonats, Frist ist der 10.).
- Winbond (2344.TW): nur 2026-09 (28.249) und 2026-10 (29.361). 57 Monate leer, aus Zeitgruenden (Suchbudget) nicht erhoben.

### Quelle und Einheit
- Hauptquelle fuer jeden Nanya-Monat ist der automatische Finanz-Schnellbericht von TechNews (finance.technews.tw, URL-Muster ntc-2408-JJJJMM-financial-report), der die MOPS-Selbstmeldung von Nanya wiedergibt. Daher tier 1b. Wo zusaetzliche Medien (CNA, UDN, ETtoday, cnyes, Chinatimes, Taipei Times) dieselbe Zahl brachten, steht das in anmerkung.
- Die Meldungen lauten in Yi (100 Mio) TWD; umgerechnet auf Mrd TWD durch exakte Kommaverschiebung (z. B. 464.76 Yi = 46.476 Mrd). Der Originalwert in Yi steht jeweils in anmerkung.
- Winbond-Werte sind konsolidiert inklusive Tochter Nuvoton (新唐), also nicht reiner Speicherumsatz.

### veroeffentlicht
- Datum = Datum im URL-Pfad des TechNews-Schnellberichts (oder des frühesten gefundenen Artikels). Die MOPS-Meldung kann am selben Tag oder selten einen Tag frueher erfolgt sein; fuer einen Backtest ist das Datum damit eher konservativ (spaeter).
- Unsichere Faelle: 2022-06 (TechNews 2022-07-08), 2022-12 (Artikel 2023-01-05, Monatsbericht erst 2023-01-09), 2025-07 (TechNews 2025-08-08, fruehere Meldung nicht geprueft).
- Fuer Winbond 2026-10 lautet das TechNews-Datum 2026-11-06 und weicht vom Nanya-Datum der Zeile ab; Winbond-Datum und Link stehen in anmerkung, weil die Zeile nur eine Spalte veroeffentlicht und link hat.

### Plausibilitaetspruefung (Quartalssummen der Monate gegen gemeldete Quartalsumsaetze, Yi TWD)
- Exakt gleich: 2022Q1 199.46, 2022Q3 110.21, 2024Q1 95.03, 2024Q4 65.75, 2025Q1 71.88, 2025Q2 105.26, 2025Q3 187.79, 2025Q4 300.94, 2026Q1 490.87, 2026Q2 825.49, 2026Q3 1336.49 (Nanya meldete NT$133649 Mio).
- Rundungsdifferenz 0.01 Yi: 2022Q2 (180.30 vs 180.31), 2022Q4 (79.53 vs 79.54), 2023Q1 (64.24 vs 64.25 aus Kumulativwert), 2023Q4 (87.04 vs 87.03), 2024Q2 (99.20 vs 99.21), 2024Q3 (81.32 vs 81.33). Monatswerte wurden nicht angepasst.
- Jahreswerte passen: 2022 569.52, 2023 298.92, 2024 341.32, 2025 665.87 Yi.

### Konflikte
- 2022-03: Taipei Times (2022-04-07) schreibt NT$6.47 Mrd; TechNews 67.41 Yi. Taipei Times nennt aber Q1 NT$19.95 Mrd, was nur mit 67.41 aufgeht. Gewaehlt: 67.41.
- 2023-12: TechNews Schnellbericht 31.62, anderer TechNews-Artikel 31.61. Gewaehlt: 31.62.
- 2026-03: 181.70 vs 181.69 in einzelnen Berichten. Gewaehlt: 181.70.
- 2026-05: 276.70 vs 276.69 (Chinatimes). Gewaehlt: 276.70.
- 2026-10: Ein LinkedIn-Treffer nannte fuer "Oktober" NT$7.908 Mrd; das ist erkennbar ein alter Wert (Oktober 2025: 79.08 Yi) und wurde verworfen.

## Datei dram_spot.csv

### Abdeckung
- DDR4 8Gb (DRAMeXchange DDR4 1Gx8 3200, laut TrendForce "mainstream chip"): 13 von 47 Monaten (2025-05, 2025-10, 2025-11, 2026-01 bis 2026-04, 2026-06 bis 2026-11). Alle Monate 2023 und 2024 sowie 2025-01 bis 04, 2025-06 bis 09, 2025-12 und 2026-05 fehlen. Die Datei enthaelt nur Zeilen mit Wert.
- DDR5 16Gb: kein Wert eingetragen. Die woechentlichen TrendForce-Berichte nennen fuer DDR5 in den Suchtreffern nur Richtung und Prozent, keinen Dollarwert. Ein Suchtreffer zur DRAMeXchange-Startseite zeigte fuer DDR5 16Gb (2Gx8) 4800/5600 einen Sitzungsdurchschnitt 39.567 (Spanne 26 bis 52) mit Stand angeblich 2026-03-11, ohne Waehrungsangabe und ohne verifizierbares Datum; deshalb nicht eingetragen.

### Art der Werte
- Alle Werte stammen aus den woechentlichen TrendForce-Berichten "Memory Spot Price Update" (tier 2), ausser 2026-11 (XenoSpectrum, das den TrendForce-Bericht vom 2026-11-25 zitiert, tier 3, weil die TrendForce-URL nicht identifiziert wurde).
- art ist immer "einzeltag": entweder der im Bericht genannte Stichtag (z. B. "this week (June 30)") oder, wenn kein Stichtag genannt war, das Berichtsdatum (in anmerkung vermerkt). Es sind keine Monatsend- oder Monatsmittelwerte; mehrere Werte liegen am Monatsanfang (2026-03, 2026-07, 2025-10, 2025-11).
- Wenn fuer einen Monat ein spaeterer Wert nur ohne nachpruefbare URL vorlag (2026-07: 41.1 am 2026-07-21; 2026-08: 43.64 Ende August, Datum abgeschnitten; 2026-05: 32.40 am 2026-05-05), steht er nur in anmerkung bzw. hier und nicht in der Zahlenspalte. Fuer 2026-05 gibt es deshalb keine Zeile.

### Konflikte und Zweifel
- TrendForce revidiert offenbar Vorwochenwerte: Bericht 2026-10-28 nennt 47.04 "this week", der Bericht 2026-11-04 nennt als Vorwoche 46.86. Gleiches Muster 2026-07-01 (36.00) gegen 2026-07-08 (Vorwoche 2026-07-01: 36.10) und 2026-02-04 (30.88) gegen 2026-02-11 (Vorwoche 30.86). Eingetragen ist jeweils der Wert aus dem Bericht der jeweiligen Woche.
- Eine Suchzusammenfassung nannte fuer Mitte Oktober 2026 (UDN, angeblich 2026-10-14) DDR4 8Gb 3200 bei 22.4 USD, und fuer Huaqiangbei im August 19.5 bis 22 USD. Das passt nicht zur TrendForce-Reihe (ca. 46 USD) und stammt vermutlich aus 2025 oder aus einer anderen Reihe; verworfen.
- DigiTimes (laut Tom's Hardware) nennt fuer Februar 2026 8Gb 1Gx8 33 USD (+6.8 %); andere Reihe, nur in anmerkung.
- Die Spanne von 2.16 USD (Mai 2025) auf rund 46 USD (Herbst 2026) ist extrem, aber ueber viele Wochenberichte konsistent (6.36 Okt 2025, 11.86 Nov 2025, 25.41 Jan 2026, 30.90 Ende Jan 2026).

## Offene Punkte fuer eine Folgerunde
- Nanya 2026-11 nach Veroeffentlichung (bis 2026-12-10) nachtragen.
- Winbond 2022-01 bis 2026-08 (TechNews-Muster wec-2344-JJJJMM-financial-report).
- DDR4 8Gb 2023 bis 2025 und DDR5 16Gb insgesamt; besser mit Zugriff auf trendforce.com, dramexchange.com oder news.metal.com (SMM veroeffentlicht taegliche DRAMeXchange-Meldungen zu DDR5 16Gb).
