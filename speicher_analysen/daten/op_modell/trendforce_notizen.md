# TrendForce Kontraktpreise: Notizen (Stand 2026-12-04)

Dateien:
* /tmp/claude-0/-home-user-AI-Companys/5764a934-cd5f-593e-adba-79da9c3afa75/scratchpad/op_modell/trendforce_preise.csv (48 Zeilen)
* /tmp/claude-0/-home-user-AI-Companys/5764a934-cd5f-593e-adba-79da9c3afa75/scratchpad/op_modell/trendforce_ranking.csv (12 Zeilen, optional)

## Methodik und Einschraenkungen (wichtig)

* www.trendforce.com und alle Reprint-Hosts (techpowerup, storagenewsletter usw.) sind im Sandbox-Netz gesperrt (DNS/Proxy 403). Kein einziger Volltext konnte geladen werden; im Ordner roh/trendforce liegen daher keine Downloads, nur arbeitsnotizen.txt.
* Alle Werte stammen aus Websuche-Ergebnissen (Suchindex-Auszuege der TrendForce-Press-Center-Seiten bzw. der Reprints). Das Datum ist bei Press-Center-Links aus der URL ablesbar (presscenter/news/JJJJMMTT-nnnnn.html) und daher verlaesslich.
* Das gemeinsame Websuche-Budget der Sitzung (200 Suchen) war nach ca. 30 eigenen Suchen erschoepft. Deshalb bleiben grosse Luecken, vor allem 2025Q4 bis 2026Q2. Mit Freigabe von www.trendforce.com im Netzwerk oder neuem Suchbudget laesst sich das gezielt nachziehen (Press-Center-URLs unten).
* tier 2 = Wert aus Suchindex der TrendForce-Press-Center-Seite; tier 3 = Reprint oder TrendForce-News-Blogbeitrag.

## Konventionen

* von_pct = unterer, bis_pct = oberer Zahlenwert. Rueckgang "3 bis 8%" wird als von -8, bis -3 kodiert. "flat" = 0/0. "ca. X%" = X/X.
* Bis 2Q24 nennt TrendForce nur Gesamt-DRAM; diese Werte stehen unter dram_konventionell (HBM-Anteil damals klein), siehe anmerkung.
* Pro Quartal und Produkt nur eine Revision (die letzte gefundene vor Quartalsende); fruehere Zwischenstaende stehen in anmerkung.

## Abdeckung (Quartal: vorhandene Zeilen)

* 2023Q4: DRAM prognose, revision; NAND prognose, revision, ist; Server und Mobile prognose. DRAM ist fehlt.
* 2024Q1: DRAM prognose, revision; NAND prognose, revision. ist fehlt fuer beide.
* 2024Q2: DRAM prognose, revision, ist; NAND prognose, revision. NAND ist fehlt.
* 2024Q3: DRAM konventionell prognose, revision, ist; inkl. HBM prognose; Server/PC/Mobile prognose; NAND prognose. NAND ist fehlt.
* 2024Q4: DRAM konventionell und inkl. HBM prognose; PC, Server prognose; NAND prognose. Revisionen nur qualitativ (3Q24-Ranking 2024-11-26: konventionell und inkl. HBM "expected to decline", keine Zahl). ist fehlt (4Q24-Ranking 2025-02-27: meiste Kontraktpreise drehten nach unten, ASP gesunken, keine Zahl).
* 2025Q1: DRAM konventionell und inkl. HBM prognose; NAND prognose, ist (-15%). DRAM ist fehlt (1Q25-Ranking nennt nur "lower conventional DRAM contract prices").
* 2025Q2: DRAM konventionell und inkl. HBM prognose; NAND revision (Blog). Keine DRAM-Revision mit Zahl; Teilsegmente: Server DDR4 von +5 bis 10 auf +18 bis 23%, PC DDR4 von +3 bis 8 auf +13 bis 18% angehoben (2025-06-05, 20250605-12608). NAND-Prognose 2025-03-26 hat keinen Gesamtwert.
* 2025Q3: DRAM konventionell, inkl. HBM, PC, Server prognose; NAND prognose. Keine Revision, kein ist.
* 2025Q4: DRAM konventionell und inkl. HBM prognose (September 2025, Tag unbekannt, veroeffentlicht leer); DRAM konventionell revision 45 bis 50% (2025-11-26). NAND komplett fehlend.
* 2026Q1: keine verifizierten Werte.
* 2026Q2: Prognose-Release existiert (2026-03-31, 20260331-12995, "AI Server Demand to Drive Memory Contract Price Increases in 2Q26 as CSPs Secure Supply via Long-Term Agreements"), Zahlen nicht ermittelt.
* 2026Q3: DRAM konventionell und NAND prognose (2026-07-03). Keine Revision, kein ist.
* 2026Q4: DRAM konventionell und inkl. HBM revision (2026-12-01). Prognose-Release existiert (2026-09-30, 20260930-13258), Zahlen nicht ermittelt. ist liegt naturgemaess noch nicht vor.
* hbm: keine Quartalsprognosen gefunden (nur Jahreswerte, z. B. 2024-05-06: HBM-Preise 2025 +5 bis 10%; 2026-06-02: HBM-Kontraktpreise 2027 vielfach hoeher). Keine Zeilen.

## Zweifel, Konflikte und Entscheidungen

* Prognosen nach Quartalsbeginn: 2023Q4 DRAM (2023-10-13), 2024Q4 DRAM (2024-10-09) und NAND (2024-10-15), 2025Q3 DRAM (2025-07-07) und NAND (2025-07-09), 2026Q3 (2026-07-03). Fuer 4Q24 existiert ein kostenpflichtiger Report "Memory Price Forecast for 4Q24" vom 2024-09-30 ohne oeffentliche Zahlen. Fruehere Monatsberichte (DRAM Contract Price, Market Bulletin) sind kostenpflichtig.
* Jahresausblick 2024-01-19 (20240119-12005) enthielt bereits grobe Quartalswerte fuer 2Q24 bis 4Q24 (z. B. NAND 4Q24 0 bis 5%); diese wurden bewusst nicht als prognose gewertet, weil es spaetere quartalsspezifische Releases gibt.
* 2023Q4 NAND: Revision 13% stammt aus einer chinesischen TechNews-Zusammenfassung (tier 3); der englische Titel nennt nur Umsatz +20%. Der ist-Wert "nearly 10%" ist der Release 2024-03-06 nur ueber die Suchzusammenfassung zugeordnet; ASP oder Kontraktpreis unklar. Beide mit Vorsicht nutzen.
* 2024Q1 DRAM revision "ca. 20%" ist ein Einzelwert aus dem 4Q23-Ranking (2024-03-05), bestaetigt durch eeNews Europe Reprint.
* 2024Q2 DRAM ist 13 bis 18% und 2024Q3 DRAM ist 8 bis 13% stammen aus Zusammenfassungen der Ranking-Releases; beim 3Q24-Wert ist nicht eindeutig, ob konventionell oder inkl. HBM gemeint ist.
* 2025Q2 NAND revision 3 bis 8% stammt aus einem TrendForce-News-Beitrag (2025-05-20), der vor allem Medienberichte zu Produktionskuerzungen zusammenfasst; tier 3.
* 2025Q4 revision 45 bis 50%: die Suchzusammenfassung sprach von "a November 2025 release"; die Zuordnung zum 3Q25-DRAM-Ranking 2025-11-26 ist wahrscheinlich, aber nicht im Volltext belegt. Moegliche Alternative: Release 2025-11-17 (20251117-12784).
* 2026Q3 Werte (13 bis 18% DRAM konventionell, 10 bis 15% NAND) nur aus Suchzusammenfassung. Nicht verwechseln mit ADATA-Aussage (TrendForce News 2026-07-08: DRAM +20 bis 30%, NAND +35 bis 40%), die keine TrendForce-Prognose ist.
* Ranking 1Q25 NAND: TrendForce nennt nur den Top-5-Markenumsatz (12.02 Mrd USD), daher nand_branche_umsatz leer. 4Q24 NAND-Ranking: laut Tom's Hardware Umsatz -6.2% QoQ und Ausblick 1Q25 rund -20%; Release-Datum nicht ermittelt, daher keine Zeile.
* Ranking-Datei: je Quartal getrennte Zeilen fuer DRAM- und NAND-Ranking, weil beide Releases an verschiedenen Tagen erscheinen.

## Hinweise zur Nachrecherche (NICHT verifiziert, NICHT in den CSV)

Aus Modellgedaechtnis, nur als Suchhinweis; vor Nutzung pruefen:
* 1Q26: Anfang Januar 2026 Prognose konventionelles DRAM etwa +55 bis 60%, NAND etwa +33 bis 38%; Anfang Februar 2026 Revision auf etwa +90 bis 95% bzw. +55 bis 60%.
* 4Q25: inkl. HBM in der November-Revision etwa +50 bis 55%; NAND-Prognose September 2025 etwa +5 bis 10%.
* Ranking-Absolutwerte 2Q24 bis 3Q26 und SK-hynix-Werte fehlen weitgehend; die Press-Center-URLs der Rankings sind in trendforce_ranking.csv verlinkt.

Benoetigte Hosts fuer eine Vervollstaendigung: www.trendforce.com (Press Center), optional www.techpowerup.com, www.dramexchange.com.
