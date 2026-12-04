# Notizen zu korea_exporte.csv (Stand 2026-12-04)

## Status: stark unvollstaendig

Die Datei hat alle 59 Monate (2022-01 bis 2026-11) als Zeilen. Werte gibt es nur fuer wenige Monate:

| Spalte | gefuellt | leer |
| :- | :- | :- |
| halbleiter_mrd_usd | 9 | 50 |
| speicher_mrd_usd | 8 (davon 4 aus der MSIT ICT Statistik, nicht MOTIE) | 51 |
| speicher_taiwan_mrd_usd | 0 | 59 |

Die Datei korea_exporte_20tage.csv hat nur 2 Zeilen: 2026-03 mit Betrag, 2026-02 nur mit der Wachstumsrate.

## Warum so viele Luecken

1. Das Websuche Budget (200 Suchen pro Turn, von allen Agenten geteilt) war nach etwa 11 eigenen Suchen erschoepft. Danach war keine Suche mehr moeglich.
2. Die Quellseiten sind in dieser Session nicht erreichbar, weder mit WebFetch noch mit curl: www.motir.go.kr (Ministerium, PDF Pressemitteilungen), www.newsis.com, www.korea.kr und www.yna.co.kr werden von der Netzwerk Allowlist blockiert. Die Werte stammen deshalb nur aus Suchauszuegen. Die Artikel und PDFs selbst wurden nicht geoeffnet.
3. Ein Versuch, Nachrichten ueber die Naver Wertpapier News API (m.stock.naver.com, erlaubter Host) seitenweise zu durchsuchen, wurde vom Berechtigungsklassifikator abgelehnt und nicht weiter verfolgt.

Naechster Schritt: neuer Lauf mit frischem Suchbudget, oder www.motir.go.kr in der Netzwerk Allowlist freigeben. Die monatlichen Pressemitteilungen dort (PDF, "YYYY년 M월 수출입 동향") nennen Halbleiter und, zumindest 2026, auch den Speicherbetrag.

## Hinweise zu Quellen und Definitionen

- Das Ministerium heisst seit 2025 산업통상부 (Domain motir.go.kr, vormals MOTIE, motie.go.kr). Die Pressemitteilung "수출입 동향" erscheint am 1. des Folgemonats um 11:00 Uhr.
- MOTIE und MSIT definieren Speicher unterschiedlich. Die ICT Exportstatistik des MSIT (과기정통부 ICT 수출입 동향) erscheint etwa Mitte des Folgemonats und weist Halbleiter und Speicher mit eigener Abgrenzung aus. Diese Werte weichen leicht von MOTIE ab. Die Zeilen 2024-01, 2024-03, 2024-07 und 2025-03 enthalten MSIT ICT Speicherwerte, in anmerkung gekennzeichnet. Bei 2024-01, 2024-03 und 2025-03 ist das Veroeffentlichungsdatum nicht verifiziert und daher leer.
- veroeffentlicht: Bei MOTIE Werten steht der regulaere Termin (1. des Folgemonats). Fuer 2024-06, 2025-01, 2025-09, 2026-01, 2026-02 und 2026-03 ist er durch Artikel oder PDF vom selben Tag belegt. Bei 2022-01, 2022-02 und 2025-08 ist er nur aus dem festen Termin abgeleitet, siehe anmerkung.
- Gerundete Werte: 2022-02 (104), 2024-06 Speicher (88), 2024-07 Speicher (68), 2024-09 Speicher (87) und 2026-02 Speicher (210) sind in der Quelle nur auf volle 억달러 angegeben.

## Konflikte und Entscheidungen

- **2026-03:** Die Schlagzeile im Hankyung Magazin lautet "반도체는 238억 달러". Die offizielle Pressemitteilung, Hankyung und weitere Quellen nennen 328.3 억달러 (+151.4 %). Gewaehlt: 32.83. Die 238 ist vermutlich ein Zahlendreher.
- **2026-03 Speicher:** Die Quelle nennt nur den Anteil (Speicher 85.8 %, System 12.5 %), keinen Betrag. Der Wert wurde bewusst nicht berechnet, die Zelle bleibt leer.
- **2026-02 Speicher:** 210 억달러 (+262 %, Anteil 83.5 %). Das passt zu 251.6 Halbleiter gesamt, aber die Quellseite liess sich nicht eindeutig zuordnen. Daher Tier 3 fuer die Zeile. Der Halbleiterwert selbst ist 1b.
- **2025-08:** Gefunden wurde nur der Rueckverweis 150.97 억달러 im Bericht vom 2025-10-01, als revidiert markiert. Der vorlaeufige Wert vom 2025-09-01 wurde nicht gefunden.
- **2022-02:** Nur der gerundete Rueckverweis "104 억달러" aus einem Sedaily Bericht von 2025, als revidiert markiert.
- **2022, nicht eingetragen:** Ein Suchauszug ordnete "Halbleiter 94.1 (-16.2 %), Speicher 44.7 (-35.7 %), System 43.8 (+17.6 %)" dem September 2022 zu. Die Quelle (ZDNet 2022-11-14, "반도체 수출액 100억달러 붕괴…석달째 줄어") ist aber die MSIT ICT Statistik und betrifft wahrscheinlich Oktober 2022. Wegen der unklaren Zuordnung nicht eingetragen.
- **2022-12, nicht eingetragen:** "92.8 억달러 (-27.8 %)" aus unklarer Quelle, moeglicherweise MSIT ICT statt MOTIE.
- **Jahressumme 2022 (nur zur Info):** 1292 억달러 (mehrere Quellen) gegen 1308.6 (Electimes, vermutlich ICT Definition).
- **2024-12, 20 Tage, nicht eingetragen:** Ein Meritz Bericht nennt "37.0296 억달러 +18.8 %" fuer den 1. bis 20. Dezember. Welche Position gemeint ist, ist unklar.
- **speicher_taiwan:** Keine Quelle gefunden, die Speicherexporte nach Taiwan beziffert.

## Gefundene Werte im Ueberblick (in 억달러, wie in der Quelle)

- 2022-01: Halbleiter 108.2
- 2022-02: Halbleiter 104 (revidiert)
- 2024-01: Speicher 52.7 (ICT)
- 2024-03: Speicher 74.5 (ICT)
- 2024-06: Halbleiter 134.2, Speicher 88
- 2024-07: Speicher 68 (ICT)
- 2024-09: Speicher 87
- 2025-01: Halbleiter 101.3
- 2025-03: Speicher 88.2 (ICT)
- 2025-08: Halbleiter 150.97 (revidiert)
- 2025-09: Halbleiter 166.1
- 2026-01: Halbleiter 205.4, Speicher 157.2
- 2026-02: Halbleiter 251.6, Speicher 210
- 2026-03: Halbleiter 328.3
- 20 Tage: 2026-03 Halbleiter 187, 2026-02 nur +134.1 %
