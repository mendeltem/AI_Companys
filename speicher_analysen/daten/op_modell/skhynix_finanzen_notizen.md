# SK hynix Konzern, Quartalswerte 2023Q1 bis 2026Q3: Notizen

Datei: skhynix_finanzen.csv (gleicher Ordner). Stand der Recherche: 2026-12-04.

## Abdeckung

- 15 Quartale (2023Q1 bis 2026Q3), alle 20 Zahlenspalten in allen 15 Zeilen gefuellt. Keine leeren Zellen.
- Alle Werte aus den Konzernabschluessen (K-IFRS) der periodischen DART-Berichte von SK hynix (Tier 1a). Keine Aggregatoren verwendet.
- Benutzte Berichte (Konzernabschluss Abschnitt III.2 und Anhang III.3, Viewer https://dart.fss.or.kr/dsaf001/main.do?rcpNo=...):
  - 2023: Q1 20230515001677, H1 20230814002376, Q3 20231114002574, GJ 20240319000684
  - 2024: Q1 20240516001638, H1 20240814001887, Q3 20241114001712, GJ 20250319000665
  - 2025: Q1 20250515002103, H1 20250814003049, Q3 20251114001805, GJ 20260317000635
  - 2026: Q1 20260515002287, H1 20260814003509, Q3 20261116001715
- Gegenprobe Q3 2026: englische Fassung des Quartalsberichts als SEC 6-K vom 2026-11-16 (https://www.sec.gov/Archives/edgar/data/2120882/000119312526461909/d166755d6k.htm); Stichproben (Umsatz, op, Konzernergebnis, Forderungen, Vorraete, gezahlte Steuern) identisch.
- Restatement-Pruefung: GuV (3M und kumuliert), Cashflow (kumuliert) und Jahresend-Bilanz jedes Berichts gegen die Vergleichsspalten des Folgejahres abgeglichen. Keine Abweichung gefunden. Abstimmung op plus finanzergebnis_netto plus sonstiges_nicht_operativ gleich vorsteuer sowie vorsteuer minus steueraufwand gleich netto ist fuer alle 15 Quartale exakt (auf Mio KRW).

## Einheiten, Definitionen, Vorzeichen

- Alle Betraege in Bio KRW (Billionen Won), gerundet auf 3 Dezimalen; Quelle in Mio KRW.
- umsatz, op, vorsteuer, steueraufwand, netto: Konzern-GuV, 3-Monats-Spalte. netto = Konzernergebnis inkl. Minderheiten; der Anteil der Konzernaktionaere steht in anmerkung (Minderheiten bis 2026Q1 unter 0.03, 2026Q2 0.102, 2026Q3 0.241).
- finanzergebnis_netto = Finanzertraege minus Finanzaufwendungen (GuV-Zeilen 금융수익, 금융비용). Equity-Ergebnis ist nicht enthalten.
- sonstiges_nicht_operativ = Equity-Ergebnis (지분법투자 관련 손익) plus sonstige nicht-operative Ertraege minus Aufwendungen (기타영업외수익, 기타영업외비용).
- davon_waehrung = Kursdifferenzen (외환차이) Ertrag minus Aufwand aus dem Anhang Finanzertraege/Finanzaufwendungen.
- davon_derivate = Derivateertraege minus Derivateverluste (파생상품관련이익/손실, 2023 파생상품거래손실).
- davon_fvtpl_beteiligungen = Bewertungsgewinne minus Bewertungsverluste aus Finanzinstrumenten FVTPL (금융상품평가이익/손실; GJ 2023 im Original 장기투자자산평가손실). Realisierte Abgangsgewinne (금융자산처분이익) sind nicht enthalten.
- Rest des Finanzergebnisses (nicht in den davon-Spalten): Zinsergebnis, Dividenden, Abgangsgewinne, Sonstiges. Bis 2025Q3 zwischen minus 0.32 und minus 0.06; 2025Q4 0.932, 2026Q1 4.017, 2026Q2 10.317 (Dividendenertraege 0.929, 3.952, 10.028; Herkunft im Anhang nicht aufgeschluesselt), 2026Q3 0.730.
- ocf = Cashflow aus laufender Taetigkeit (영업활동 현금흐름, nach gezahlten Steuern und Zinsen, inkl. erhaltene Dividenden).
- capex_sachanlagen = Auszahlungen fuer Sachanlagen (유형자산의 취득), capex_immateriell = Auszahlungen fuer immaterielle VG (무형자산의 취득), steuer_gezahlt = 법인세의 납부. Alle drei als positive Auszahlungsbetraege.
- abschreibungen = 감가상각비 (Sachanlagen inkl. Nutzungsrechte) plus 무형자산상각비 laut Anhang zum Cashflow (Ueberleitung). Im Original Q3 2023 ist die Abschreibung auf Nutzungsrechte separat gezeigt; die Werte 2023 stammen deshalb aus den Vergleichsspalten 2024, die sie einheitlich enthalten (Summe identisch).
- forderungen_lul_ende = 매출채권 (kurzfristig), vorraete_ende = 재고자산.
- kasse_ende = 현금및현금성자산 plus 단기금융상품. Nicht enthalten sind die kurzfristigen Anlagen 단기투자자산 (2025Q4 5.339, 2026Q1 14.943, 2026Q2 38.724, 2026Q3 38.210) und langfristige Anlagen; Werte stehen in anmerkung.
- finanzschulden_ende = 차입금 kurzfristig plus langfristig; laut Anhang Kredite und Anleihen inkl. Grundschuld der Umtauschanleihe (단기차입금, 유동성장기차입금, 유동성사채, 장기차입금, 사채). Ohne Leasingverbindlichkeiten und ohne das EB-Derivat.

## Ableitung durch Subtraktion

- Q1: alle Werte direkt (3M gleich kumuliert).
- Q2 und Q3: GuV und Finanzanhang direkt aus der 3M-Spalte; Cashflow-Werte und Abschreibungen aus kumulierten Werten abgeleitet (6M minus 3M, 9M minus 6M), da der Cashflow nur kumuliert berichtet wird.
- Q4: kein Q4-Bericht. Alle Stromgroessen (GuV, Finanzanhang, Cashflow, Abschreibungen) = Geschaeftsjahr minus 9M aus dem Q3-Bericht. Bestandsgroessen aus der Jahresbilanz.
- Finanzanhang mit unterschiedlicher Gliederungstiefe je Jahrgang: fuer 2023Q1, 2024Q1 bis Q3 und 2025Q1 bis Q3 wurde die Vergleichsspalte des Folgejahresberichts verwendet (feiner gegliedert, z.B. FVTPL-Gewinne gesondert). Q4 = GJ-Wert (bei 2023 und 2024 aus der Vergleichsspalte des Folgejahres) minus Summe der gewaehlten Q1 bis Q3, damit die vier Quartale genau das GJ ergeben. 2026Q2 im Finanzanhang = 9M minus Q3 (beide Q3-Bericht 2026) minus Q1, weil der H1-Bericht Bewertungsverluste und einen kleinen Derivateertrag (0.0005) unter Sonstiges zeigt; Abweichung zur 3M-Spalte des H1-Berichts unter 0.001.

## Was hinter Derivaten steckt

- Fast ausschliesslich das eingebettete Derivat der Umtauschanleihe (EB) vom 11.04.2023: USD 1.7 Mrd, Kupon 1.75 Prozent, Laufzeit bis 11.04.2030, umtauschbar in eigene (Treasury-)Aktien von SK hynix, Umtauschpreis 108,811 KRW (Stand Q3 2025), mit Emittenten-Call und Investoren-Put. Umtauschrecht plus Call/Put sind als Derivat zum Fair Value unter sonstigen finanziellen Verbindlichkeiten bilanziert; der Wert steigt mit dem Aktienkurs, Verluste bei steigendem Kurs.
- Bilanzwert EB-Derivat (Bio KRW): 2023Q2 0.634, Q3 0.637, Q4 1.478; 2024Q1 1.543, Q2 1.592, Q3 1.481, Q4 1.739; 2025Q1 1.725, Q2 1.596, Q3 1.649, Q4 4.912; 2026Q1 1.597, danach 0 (Umtausch vollstaendig im H1 2026; Umtausch USD 35.2 Mio in 2024, USD 926.4 Mio in 2025, laut Q3-Bericht 2025 davon nichts im 9M, USD 510.8 Mio im Q1 2026, Rest im Q2 2026; Clean-up-Call laut 6-K vom Oktober 2026 im Mai 2026).
- Auffaelligkeit (eigene Schlussfolgerung, nicht im Bericht so erlaeutert): In 2023 bis 2025 zeigen die Quartale Q1 bis Q3 praktisch kein Derivateergebnis, waehrend sich der Bilanzwert des EB-Derivats nur etwa im Gleichlauf mit USD/KRW bewegt. Die aktienkursgetriebene Neubewertung erscheint jeweils im Q4 (2023Q4 minus 0.855, 2024Q4 minus 0.074, 2025Q4 minus 8.365). Fuer ein Backtest-Modell heisst das: Q4 enthaelt den Jahreseffekt, die Q1 bis Q3 Ergebnisse sind um den unterjaehrigen Kurseffekt nicht belastet. 2026 wurde bei Umtausch unterjaehrig bewertet (2026Q1 minus 1.499, 2026Q2 minus 2.479).
- Die waehrungsbedingte Veraenderung des USD-basierten EB-Derivats koennte in davon_waehrung gebucht sein; der Anhang sagt dazu nichts.
- Sonstige Derivate: Zins- und Waehrungsswaps im Cashflow-Hedge (Wertaenderung im OCI, nicht in der GuV), Devisentermingeschaefte ohne Hedge-Accounting (klein). 2023Q2 Verlust aus Derivategeschaeften 0.059 und 2024Q3 0.020 ohne Erlaeuterung.
- 2026Q3: Derivateertrag 1.223, bar vereinnahmt (Investitions-Cashflow 파생상품거래로 인한 현금유입 1.222, auf Ebene der Muttergesellschaft). Das Grundgeschaeft wird weder im koreanischen Bericht noch in der englischen 6-K-Fassung genannt; das EB-Derivat war zu diesem Zeitpunkt bereits ausgebucht.

## Was hinter FVTPL steckt

- Ueberwiegend die Kioxia-Beteiligung ueber das Bain-Konsortium: Eigenkapitalanteil an BCPE Pangea Intermediate Holdings Cayman, L.P. (SPC1) und Wandelanleihe der BCPE Pangea Cayman2 Limited (SPC2), beide als langfristige Finanzanlagen (장기투자자산) FVTPL, Level 3. Ende 2025: SPC1 7.405, SPC2 6.747 Bio KRW (SPC2 auf Basis Kioxia-Eigenkapitalwert und SPC2-Anteil 14.30 Prozent). Ab 2026 nennt der Bericht nur noch SPC2 im Kioxia-Zusammenhang.
- Level-3-Bewertung der langfristigen Finanzanlagen je Quartal (aus kumulierten Level-3-Ueberleitungen, Bio KRW): 2023 Q1 minus 0.001, Q2 0, Q3 0.000, Q4 minus 1.426; 2024 Q1 minus 0.005, Q2 minus 0.010, Q3 minus 0.001, Q4 minus 0.192; 2025 Q1 1.888, Q2 0.236, Q3 3.243, Q4 6.570; 2026 Q1 9.881, Q2 53.063. Fuer 2026Q3 nicht sauber trennbar (Umgliederungen Level 3 nach Level 2: 9M Ueberleitung Bewertung 39.425 nach 62.944 im 6M); FVTPL-Ergebnis 2026Q3 minus 22.918.
- Langfristige Finanzanlagen gesamt (Bilanz): Ende 2023 4.106, Ende 2024 4.041, Ende 2025 14.547, 2026Q1 20.658, 2026Q2 85.310, 2026Q3 83.998. 2026 sind darin auch Neuanlagen enthalten (Auszahlungen fuer langfristige Anlagen 9M 2026: 38.397), also nicht alles Kioxia.
- 2023 werden Bewertungsgewinne im Anhang nicht getrennt gezeigt; sie stecken in den sonstigen Finanzertraegen (je Quartal 0.019 bis 0.032). Eingetragen sind fuer 2023Q1 bis Q3 nur die gesondert gezeigten Bewertungsverluste.
- 2024Q2 und 2024Q3: der Level-3-Bewertungsverlust (0.010 bzw. 0.001) steht im Bericht unter sonstigen Finanzaufwendungen; er ist in davon_fvtpl einbezogen (Quelle Level-3-Ueberleitung).

## FX-Effekt der Kioxia-Beteiligung in davon_waehrung

- Der Anhang nennt je Periode den in den Kursdifferenzen enthaltenen Wechselkurseffekt der langfristigen Finanzanlagen (kumuliert; Quartal durch Subtraktion; Gewinn positiv): 2023 Q1 0.157, Q2 minus 0.413, Q3 minus 0.026, Q4 0.059; 2024 Q1 minus 0.092, Q2 minus 0.100, Q3 0.240, Q4 0.048; 2025 Q1 0.170, Q2 minus 0.237, Q3 0.028, Q4 minus 0.207; 2026 Q1 0.426, Q2 0.070, Q3 minus 6.165.
- Vorzeichen: Die Berichte 2023 und Q1 2024 geben nur Betraege ohne Gewinn/Verlust-Bezeichnung; das Vorzeichen wurde aus den spaeteren Vergleichsangaben (z.B. "전기: 외환손실 223,687") und der Level-3-Ueberleitung (Spalte 환율변동) abgeleitet; Q1 2023 ist dort ein Gewinn, H1 und 9M 2023 Verluste.
- 2026Q3: Kursdifferenzen netto minus 11.633, davon Kioxia-Beteiligung minus 6.165, Rest minus 5.468.

## Luecken und Zweifel

- Q4-Werte sind durchweg abgeleitet (GJ minus 9M), nicht berichtet.
- EB-Derivat: Periodisierung wie oben beschrieben; fuer Quartalsmodelle von netto ist der Q4-Klumpen (vor allem 2025Q4 minus 8.365) zu beachten.
- 2024Q4 Derivate: GJ-Derivateertrag 0.009 war 2024 unterjaehrig nicht gesondert ausgewiesen; unterstellt, dass er ganz im Q4 liegt. Liegt er im 9M, waere 2024Q4 minus 0.083 statt minus 0.074.
- 2024Q4 FVTPL: unterstellt, dass im 9M 2024 ausser den gezeigten Werten keine weiteren Bewertungsverluste unter Sonstiges stecken (maximal etwa 0.002).
- Abgangsgewinne finanzieller Vermoegenswerte sind erst ab dem Ausweis 2025 gesondert; daher nicht als eigene Spalte, nur in anmerkung fuer 2026Q3 (0.290).
- Hohe Steuerzahlungen 2026Q3 (17.198) und hohe Dividendenertraege 2026Q1 bis Q2 sind berichtete Werte; ihre Hintergruende werden im Anhang nicht erlaeutert.
- 2026 hat SK hynix Eigenkapital zugefuehrt (유상증자 9M 39.143) und eigene Aktien gekauft (9M 28.842); das erklaert einen Teil des Kassenanstiegs, betrifft aber keine CSV-Spalte.
- Kleine Gliederungsunterschiede zwischen Berichtsjahrgaengen bei Sonstiges im Finanzanhang (unter 0.02) koennen die davon-Spalten einzelner Quartale minimal verschieben; das Finanzergebnis insgesamt ist davon unberuehrt.

## Nachtrag 2026-12-04: Spalte davon_waehrung_kioxia

Die Werte aus dem Abschnitt "FX-Effekt der Kioxia-Beteiligung in davon_waehrung" stehen jetzt als eigene Spalte davon_waehrung_kioxia in der CSV (Gewinn positiv, Bio KRW, Quartal durch Subtraktion der kumulierten Anhangangaben). Sie sind ein Teil von davon_waehrung, nicht zusaetzlich.
