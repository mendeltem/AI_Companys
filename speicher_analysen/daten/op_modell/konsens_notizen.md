# Konsens SK hynix und Samsung Vorab: Notizen

Stand 2026-12-04. Dateien: `konsens.csv` (SK hynix Konsens vor jedem Bericht) und `samsung_vorab.csv` (Samsung Vorabzahlen und DS Ergebnis). Alle Betraege in Billionen KRW (조원).

## Methode und Einschraenkungen

* Die Nachrichtenseiten (Yonhap, Korea Herald, Hankyung, Money Today, Newsis, KED Global, Reuters, Naver News, FnGuide) waren in dieser Sitzung fuer direkten Abruf gesperrt (Proxy 403). Alle Konsenszahlen stammen deshalb aus den Textauszuegen der Websuche. Der Link in `link` ist der Artikel, den die Suche fuer die jeweilige Zahl lieferte. Wo die Zuordnung Zahl zu Artikel nicht eindeutig war, steht das in `anmerkung` (2024Q1, 2025Q1, 2025Q2 und einige Nebenwerte).
* Das Suchbudget (200 Suchen pro Durchgang, mit anderen Agenten geteilt) war nach rund 45 eigenen Suchen erschoepft. Offene Punkte konnten danach nicht mehr nachrecherchiert werden.
* DART (dart.fss.or.kr) war erreichbar. Daraus stammen mit Tier 1a: alle SK hynix Berichtstage und Ist Werte (Fairdisclosure 연결재무제표기준영업(잠정)실적), alle Samsung Vorabzahlen mit Datum und alle Samsung DS Werte (Segmentangaben in Quartals, Halbjahres und Jahresberichten). Rohdateien liegen in `roh/konsens/`.
* `ist_op_bio_krw` ist der Wert der vorlaeufigen, ungeprueften Meldung am Berichtstag (auf 4 Nachkommastellen gerundet aus Mio KRW).

## Abdeckung

konsens.csv (13 Zeilen, 2023Q4 bis 2026Q4):
* berichtstag 12 von 13 (2026Q4 noch offen, erwartet Ende Januar 2027).
* konsens_op 13 von 13, konsens_umsatz 13 von 13 (2025Q4 Umsatz nur gerundet 31.0; 2026Q3 Umsatz nur 98.23).
* konsens_stand 13 von 13, ist_op 12 von 13.
* FnGuide als Anbieter fuer 2023Q4 bis 2026Q3 ausgewiesen; 2026Q4 ist ein Naver Konsens ohne Anbieterangabe (Tier 3).

samsung_vorab.csv (13 Zeilen, 2023Q3 bis 2026Q3): alle Spalten gefuellt, alles Tier 1a aus DART.

## Konflikte und Auswahl je Quartal (SK hynix)

* 2023Q4: FnGuide OP -0.0896 (Umsatz 10.4447) gewaehlt. Daneben Newsis 3 Monats Mittel -0.0515, Reuters Erwartung -0.192, Yonhap Infomax +0.0603 (letztere nur aus Suchauszug, Fundstelle nicht zugeordnet). Spanne also Verlust 0.19 bis Gewinn 0.06; Ist 0.346.
* 2024Q1: FnGuide 1.8551 / 12.1575. Kein abweichender Anbieter gefunden. Artikelzuordnung unsicher.
* 2024Q2: FnGuide 5.1923 / 16.1886 Stand 2024-07-19 (ein Monat zuvor 4.6541). Korea Herald nennt am Berichtstag FnGuide gerundet 5.2 / 16.2, also wohl unveraendert. Bloomberg 5.24.
* 2024Q3: FnGuide 6.7628 / 18.0370 (Newsis 2024-10-23). Andere: 6.7644 / 18.0382 (The Fact), Yonhap Infomax 6.8145.
* 2024Q4: FnGuide 8.0210 / 19.7001 Stand 2025-01-17. Ein anderer Bericht 8.0132 / 19.6548 (nicht zugeordnet).
* 2025Q1: Einzige explizit FnGuide zugeordnete Zahl ist 6.5194 / 17.1842 vom 2025-04-10 (gewaehlt). Am Berichtstag nannten Medien ohne Anbieterangabe 6.59 bis 6.75 (Asiae 6.5929, Smart Today 6.6324, KED 6.75); LSEG 6.62. Wer den juengsten Stand will, nimmt etwa 6.6.
* 2025Q2: FnGuide 9.0648 / 20.7186 laut Suchauszug; LSEG 9.0. Artikelzuordnung unsicher.
* 2025Q3: FnGuide Stand Vortag 11.5585 / 24.8684 (Hankyung, Newsis). Deutlich abweichend: FnGuide 2025-10-14 11.1507, Yonhap Infomax 11.3294, Bloomberg 11.23, Chosun 11.41, Smart Today 11.6278. Ob Ist (11.3834) ueber oder unter Konsens lag, haengt also vom Anbieter ab.
* 2025Q4: Groesste Unsicherheit. Gewaehlt 16.46 / rund 31 (Korea JoongAng Daily am Berichtstag, dazu FnGuide Jahreskonsens 44.5 / 95.3; 44.5 minus Q1 bis Q3 Ist ergibt 16.46). Fruehere FnGuide Staende 15.1095 (Anfang Januar) und 15.7926 (Mitte Januar), Yonhap Infomax 16.7135 (2026-01-11), Korea Herald 16.1, LSEG 17.7. Der Konsens stieg im Januar schnell.
* 2026Q1: FnGuide 3 Monats Mittel 36.3955 / 51.9346 gewaehlt (Standarddefinition). Der FnGuide 1 Monats Konsens lag bei 38.26 (Newsis) bzw. 38.29 (SBS); gegen diesen lag das Ist (37.6103) darunter. Fuer ein Modell mit schnell steigenden Schaetzungen ist der 1 Monats Wert vermutlich aussagekraeftiger.
* 2026Q2: FnGuide 63.9868 / 83.9391. Yonhap Infomax 63.5525 / 83.4601, Hankyung (22 Broker) 63.6594 / 83.6460. Ist 60.5426 lag unter allen.
* 2026Q3: OP 76.9640 (FnGuide, Money Today 2026-10-19), Umsatz 98.23 (TrendForce 2026-10-26, Korea Times). Dealsite 2026-10-14: 77.2 / 98.5; LSEG rund 77.
* 2026Q4: Juengster Wert Naver 2026-12-04: 102.6364 / 127.1672 (Anbieter nicht ausgewiesen, Tier 3). Letzter FnGuide Wert mit Quelle 87.2701 stammt vom 2026-10-19, also vor dem Q3 Bericht und daher veraltet. Brokerschaetzungen: KB 104, Daol 101, Hana 82.7.

## Hinweise zur Zeitlogik fuer den Backtest

* Samsung Vorab kommt in allen Quartalen vor dem SK hynix Bericht (Abstand 15 bis 22 Tage) und ist damit nutzbar.
* Samsung DS Ergebnis desselben Quartals kommt in allen Quartalen nach dem SK hynix Bericht (1 bis 8 Tage spaeter; z.B. 2025Q4: SK hynix 2026-01-28, Samsung 2026-01-29). Vor dem SK hynix Bericht ist nur das DS Ergebnis des Vorquartals oeffentlich.
* DS Werte: exakte Werte aus den Periodenberichten, die erst Mitte des Folgemonats erscheinen. Am ds_berichtstag hat Samsung den Wert gerundet veroeffentlicht (Pressemitteilung, nicht abgerufen). Q4 Werte (2023Q4, 2024Q4, 2025Q4) sind berechnet: Jahreswert minus 9 Monatswert.
* SK hynix 2025Q4: DART Meldung am 2026-01-28 (Eingangsnummer deutet auf Meldung am Abend), Telefonkonferenz 2026-01-29 9 Uhr. Alle anderen Berichte morgens am berichtstag.
* SK hynix 2026Q3: Money Today nannte am 2026-10-19 noch den 29.10.; die DART Meldung kam am 2026-10-28.
* konsens_stand liegt meist 0 bis 2 Tage vor dem Bericht; Ausnahmen 2024Q2 (6 Tage), 2024Q4 (6 Tage), 2025Q1 (14 Tage).

## Offene Punkte

* Direktabruf der verlinkten Artikel, um die unsicheren Zuordnungen (2024Q1, 2025Q1, 2025Q2) und die Nebenwerte zu bestaetigen.
* Exakter FnGuide Quartalskonsens fuer 2025Q4 kurz vor dem 2026-01-28 und FnGuide Stand fuer 2026Q4 nach dem Q3 Bericht.
* Samsung Pressemitteilungen (news.samsung.com) waren nicht abrufbar; die gerundeten DS Werte der Mitteilungen sind daher nicht separat belegt.
