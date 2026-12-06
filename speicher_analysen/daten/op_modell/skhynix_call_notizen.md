# SK hynix Earnings Calls 2023Q3 bis 2026Q3: Notizen zu skhynix_call.csv

Stand: 2026-12-04. Datei: skhynix_call.csv (13 Zeilen, ein Quartal je Zeile).

## Arbeitsbedingungen (wichtig fuer die Bewertung)

* Kein direkter Seitenabruf moeglich: Die Sitzung blockiert ausgehende Verbindungen (news.skhynix.com, news.skhynix.co.kr, zdnet.co.kr, koreaherald.com, businesskorea.co.kr, trendforce.com, google.com: alle vom Proxy abgewiesen oder nicht aufloesbar). Es wurde nichts heruntergeladen; roh/hynix/ ist leer.
* Alle Werte stammen aus Auszuegen und Zusammenfassungen der Websuche, die die Quellseiten zitieren. Wo ein Auszug den Call-Wortlaut woertlich wiedergibt, ist das in anmerkung zitiert. Wo nur eine Paraphrase vorlag, steht NIEDRIGE SICHERHEIT.
* Das gemeinsame Websuche-Budget der Sitzung war nach den Recherchen zu 2023Q3 bis 2024Q4 (und einzelnen Treffern fuer 2025/2026) erschoepft. Fuer 2025Q1 bis 2026Q3 konnten deshalb keine gezielten Nachsuchen mehr laufen. Das ist die Hauptursache der Luecken.

## Abdeckung je Spalte (gefuellt von 13)

* berichtstag: 10 (leer: 2025Q4, 2026Q1, 2026Q3)
* dram_bits_qoq_pct: 9 (leer: 2025Q3, 2025Q4, 2026Q1, 2026Q2)
* dram_asp_qoq_pct: 10 (leer: 2025Q1, 2025Q3, 2026Q1)
* nand_bits_qoq_pct: 8 (leer: 2025Q1, 2025Q3, 2025Q4, 2026Q1, 2026Q3)
* nand_asp_qoq_pct: 7 (leer: 2023Q3, 2025Q1, 2025Q2, 2025Q3, 2025Q4, 2026Q1)
* dram_anteil_umsatz_pct: 1 (nur 2025Q1, niedrige Sicherheit)
* hbm_anteil_dram_umsatz_pct: 1 (nur 2024Q3 = 30, aus dem Release)
* guidance_dram_bits_pct: 9 (leer: 2025Q3, 2025Q4, 2026Q1, 2026Q2)
* guidance_nand_bits_pct: 9 (leer: 2025Q2, 2025Q3, 2025Q4, 2026Q2)

Gut belegt (Call-Wortlaut, meist The Elec Volltranskript plus englische Transkripte): 2023Q3 bis 2024Q4. Schwach belegt: 2025Q1 bis 2026Q3.

## Kodierregeln und Entscheidungen

* Wortangaben nach Vorgabe: low single digit 2, mid single digit 5, high single digit 8, low teens 12, mid teens 15, high teens 18, low 20s 22, mid 20s 25, high 20s 28, about X = X. Koreanisch: 한 자릿수 초반 = 2, 한 자릿수 중반 = 5, 10% 초반 = 12, 10% 중반 = 15, 10% 후반 = 18, 20% 초반 = 22, 20% 중반 = 25, 약 X% = X.
* Erweiterung der Regel: mid-50% range = 55 (2026Q2 NAND ASP), high-20% = 28.
* "X% 이상" (X% oder mehr, "more than X%") als Untergrenze X kodiert: 2024Q1 DRAM ASP 20, NAND ASP 30; 2023Q4 NAND ASP 40; 2025Q1 Guidance NAND 20; 2025Q2 NAND Bits 70; 2025Q4 DRAM ASP 20; 2025Q1 DRAM Anteil 80.
* "전기 수준 유지" / "flat" / "similar level" als 0 kodiert (2024Q1 NAND Bits, Guidance NAND fuer 2024Q2).
* "10%대" (Bereich 10 bis 19%) bei der 3Q23 NAND Guidance als 10 kodiert, weil die englische Fassung "around 10%" sagt.
* Ohne Zahl (leer gelassen, Wortlaut in anmerkung): 2023Q3 NAND ASP "소폭 하락" (leichter Rueckgang); 2026Q3 NAND Bits "slightly declined"; 2025Q2 NAND Guidance "제한적 성장"; 2026Q2 Guidance "출하량 확대".
* Bei Konflikten wurde Call-Wortlaut (The Elec Transkript) vor Presseschlagzeilen bevorzugt.
* tier je Zeile = ueberwiegende Quelle der Zeile; abweichende Einzelzellen (z. B. Release = 1a, Presse = 2) sind in anmerkung benannt.

## Konflikte

* 2024Q1 DRAM Bits: eine englische Transkriptfassung (Alpha Spread) sagt mid single digit decline; The Elec und EarningsCall sagen 10% 중반 (mid teens) und "in line with guidance". Gewaehlt: -15.
* 2024Q1 Guidance DRAM fuer 2Q24: mid teens laut Elec; eine Transkriptfassung nennt 18%. Gewaehlt: 15. Das 2Q24 Ist wurde spaeter als "above guidance of mid-teen percent" beschrieben, was 15 stuetzt.
* 2024Q2 NAND ASP: asiae Call-Bericht high teens; Edaily Schlagzeile "2분기 D램 ASP 15%↑..낸드도 8%↑" (Jahr nicht verifizierbar). Gewaehlt: 18.
* 2024Q3 DRAM ASP: Release mid 10% (15); eine Transkriptfassung 18%. Gewaehlt: 15 (Release).
* 2024Q4 Guidance DRAM fuer 1Q25: Transkript 10% 초반 감소 (-12); Aju News Schlagzeile "10% 감소". Gewaehlt: -12.
* 2023Q4 NAND ASP: nur Presse (Smart Today "40% 이상"), kein Call-Zitat gefunden.
* Guidance vs Ist als Plausibilitaetscheck: 3Q23 Guidance NAND -10 vs 4Q23 Ist -2 ("outperforming"); 2Q24 Guidance DRAM +2 vs 3Q24 Ist -2 (Call bestaetigt die Abweichung); 2Q24 Guidance NAND -5 vs 3Q24 Ist -15 (Call bestaetigt); 3Q24 Guidance NAND +12 vs 4Q24 Ist -5 (grosse Abweichung, Guidance stammt aus Suchauszuegen von The Elec und Quartr, sollte geprueft werden).

## Werte mit niedriger Sicherheit (vor Nutzung pruefen)

* 2025Q1 dram_bits -18: nur Paraphrase eines Suchauszugs ("D램 출하량이 10% 후반 줄었다").
* 2025Q1 dram_anteil 80: eToday Schlagzeile "D램 매출 비중 80% 돌파"; Quartal nur ueber die Artikel-ID Reihenfolge erschlossen.
* 2025Q2 dram_asp 2 und nand_bits 70: je ein Suchauszug. Umsatz +26% QoQ passt zu DRAM ASP +2; NAND Bits +70 wuerde einen sehr starken NAND ASP Rueckgang verlangen.
* 2025Q2 Guidance DRAM 2: nur Paraphrase, unklar ob Bit Guidance.
* 2025Q4 dram_asp 20: nur Top Daily Bericht, kein Call-Zitat, Berichtstag unbekannt.
* 2026Q1 Guidance NAND 15: eToday Schlagzeile "2분기 D램 출하 증가…낸드 10%대 중반 확대", Quartal erschlossen, nicht bestaetigt.
* 2026Q2 dram_asp 30: inews24 spricht von 범용 D램 (Standard DRAM), TrendForce von DRAM insgesamt.

## Berichtstage

* Belegt ueber Artikeldaten oder Zeitstempel: 2023-10-26, 2024-01-25, 2024-04-25, 2024-07-25, 2024-10-24, 2025-01-23, 2025-04-24, 2025-07-24, 2025-10-29, 2026-07-29.
* Offen: 2025Q4 (vermutlich Ende Januar 2026), 2026Q1 (vermutlich Ende April 2026), 2026Q3 (2026-10-28 oder 2026-10-29 KST; Quellen widerspruechlich, US Datum 2026-10-27 bei BigGo deutet auf 2026-10-28 KST).
* Hinweis: Zeitangaben von US Seiten (Motley Fool, MarketBeat, BigGo) liegen oft einen Tag vor dem koreanischen Datum, weil der Call um etwa 9 Uhr KST stattfindet.

## Groesste Luecken und naechste Schritte

* DRAM Umsatzanteil und HBM Anteil fast komplett leer. Quelle waere die IR Praesentation (Umsatz nach Produkt) oder der DART Quartalsbericht (주요 제품 매출); beide waren nicht erreichbar.
* 2025Q3 bis 2026Q1 fast ohne Zahlen. Beste Kandidaten fuer eine Nachsuche: The Elec Volltranskripte ("SK하이닉스 2025년 3분기 실적발표 컨퍼런스콜 전문", "2025년 4분기", "2026년 1분기"), sowie die bereits gefundenen Elec Seiten idxno=35308 (1Q25), 38585 (2Q25), 60209 (2Q26).
* Erforderlich: Freigabe der Hosts thelec.kr, news.skhynix.com, news.skhynix.co.kr und dart.fss.or.kr in den Netzwerkeinstellungen der Sitzung, oder ein neues Websuche-Budget.
