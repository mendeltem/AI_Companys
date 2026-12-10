# T2 Der Engpass liegt beim Angebot, nicht bei der Nachfrage

Stand 2026-11-21, ergänzt 2026-12-02, 2026-12-09 und 2026-12-10 · These Mendel · Status: **vorschlag** · Wiki: [no-standard-cycle-without-absorption-check](https://github.com/mendeltem/blackbeard_wikki/blob/main/knowledge/memory_supply/rules/no-standard-cycle-without-absorption-check.md), [demand-is-not-earnings](https://github.com/mendeltem/blackbeard_wikki/blob/main/knowledge/ai_demand_drivers/rules/demand-is-not-earnings.md)

## Aussage

Gelesen wird die schwerer zu widerlegende Fassung: Für KI-Speicher (HBM, Server-DRAM) begrenzt das Angebot die Menge, nicht die Nachfrage.

    Angebotsengpass  ⇔  bei geltenden Preisen Nachfrage > Angebot
                     ⇒  Vertragspreise ↑  ∧  Anzahlungen und Vorabverträge ↑  ∧  Herstellerlager ↓

## Was dafür spricht

| Beobachtung | Quelle | Tier |
|---|---|---|
| Micron-Kundenanzahlungen 0,57 → 12,9 Mrd USD | Micron-Bericht, Wiki micron-customer-deposits-jump | 1a |
| HBM-Menge 2027 vorab vertraglich gebunden | Fachpresse, Wiki second-source-hbm4-arrives-presold | 2 |
| TSMC: Nachfrage über Angebot, Lücke weiter groß | TSMC Q3-Call, Wiki tsmc-q3-2026-call-outlook | 1a, bis zum Transkript vorschlag |
| Q4 2026 Vertragspreise konv. DRAM +10 bis 15 % | [TrendForce](https://www.trendforce.com/presscenter/news/20260930-13258.html) | 2 |
| Kunden bekommen 2026 nur etwa 50 % der gewünschten DRAM-Menge, 2027 und 2028 enger als 2026 | Micron Japan (Kota Nosaka) im Nikkei, 2026-11-28 | 1b über 2 |
| Lieferquote DRAM 50 bis 60 %, NAND 60 bis 70 %, Lager unter 10 Tagen, Bau einer Fabrik über 3 Jahre statt 1,5 | KB Securities, Samsung-Bericht 2026-11-02, über X | 2 über 3 |

Rechnung ([ergebnisse/02](../ergebnisse/02_schwelle_standard_dram.txt)): Konventionelles DRAM behält 2027 seine Wafer nur, wenn die Waferzufuhr um mehr als 11,4 % wächst. Mit HBM4-Aufschlag liegt die Schwelle bei 13,9 %. Bei 5 % Wafer-Wachstum verliert konventionelles DRAM 5,8 bis 7,8 % seiner Wafer. Bei den Bits sieht es anders aus: Sie wachsen schon, wenn alle DRAM-Bits um mehr als 4,6 % wachsen. Die Knappheit ist also eine Frage der Wafer, nicht unbedingt der Bits.

## Nachfrage gegen Dichte (Stand 2026-12-02)

These Mendel: Die Nachfrage wächst schneller als die Dichte.

    Wafer-Bedarf ∝ Bits / Dichte × Mischfaktor
    Mischfaktor = b · r + (1 − b)   (b HBM-Bitanteil, r Wafer je Bit gegen Standard-DRAM)

Mischfaktor nach TrendForce: 0,09 × 2,85 + 0,91 = 1,167 (2026), 0,13 × 2,87 + 0,87 = 1,243 (2027), also +6,6 % Wafer allein durch HBM. Mit den Setzungen Dichte +15 % und Waferkapazität +8 % im Jahr bleibt DRAM knapp, solange die Bitnachfrage um mehr als **16,5 %** im Jahr wächst ((1 + g) / 1,15 × 1,066 = 1,08). Wächst die Waferkapazität um 11,4 % (Schwelle aus Rechnung 02), liegt die Grenze bei etwa **20 %**. Dichte und Waferwachstum sind Setzungen, nicht geprüft.

## HBM4-Aufschlag (Stand 2026-12-09)

Frage Mendel: HBM4 frisst deutlich mehr Wafer. Hält dadurch der Engpass bei Standard-DRAM (DDR5, LPDDR) länger?

Der Engpass bei Standard-DRAM besteht schon (DDR5 steigt seit Okt 2025, siehe T1; Vertragspreise Q4 2026 +10 bis 15 %, oben). Die Frage ist, wie stark HBM4 ihn verlängert. Das hängt am Tauschverhältnis r (Wafer je Bit gegen Standard-DRAM). Rechnung [ergebnisse/02](../ergebnisse/02_schwelle_standard_dram.txt), drei Varianten:

- **A TrendForce:** r wie in den gemeldeten Anteilen, 2,85 (2026) und 2,87 (2027).
- **B relativ:** TrendForce 2026, für 2027 mit Microns Mixverhältnis hochskaliert (HBM4-Mix 33 % auf 60 %).
- **C absolut:** Microns 3:1 (HBM3E) und 4:1 (HBM4) in beiden Jahren beim Wort genommen.

| Variante | r 2026 → 2027 | HBM-Wafer 2026 → 2027 | Schwelle, ab der konv. DRAM seine Wafer behält | konv. Wafer bei +8 % Kapazität | Bitnachfrage-Grenze bei +8 % / +11,4 % |
|---|---|---|---|---|---|
| A TrendForce | 2,85 → 2,87 | 22,0 → 30,0 % | 11,4 % | −3,1 % | 16,6 / 20,3 % |
| B relativ | 2,85 → 3,08 | 22,0 → 31,5 % | 13,9 % | −5,2 % | 14,0 / 17,6 % |
| C absolut | 3,33 → 3,60 | 24,8 → 35,0 % | 15,7 % | −6,6 % | 12,3 / 15,9 % |

Bitnachfrage-Grenze: DRAM bleibt knapp, solange die Bitnachfrage schneller wächst (Dichte +15 % je Jahr, Setzung).

Lesart: Je teurer HBM4 an Wafern, desto weniger bleibt für Standard-DRAM, und desto niedriger liegt die Nachfrage, die für Knappheit reicht. HBM wird zuerst beliefert, weil die Mengen vorab vertraglich gebunden sind. Mit der Setzung von 20 % Bitwachstum bleibt DRAM in allen drei Varianten knapp. Kippt, wenn die Bitnachfrage unter die Grenze fällt oder die Waferkapazität deutlich schneller wächst als 11,4 %.

Was trägt: `tausch_hbm4` (Micron, obere Marke, 1b über 2) und `hbm4_mix_2027` (Herkunft offen, siehe pruefungen/p2). Stimmen beide nicht, gilt Variante A.

## 2028: Gehen fast alle Wafer in HBM? (Stand 2026-12-10)

These Mendel: Wegen der Kannibalisierung gehen 2028 wieder fast alle Wafer in HBM. Gelesen wird die schwerer zu widerlegende Fassung: fast alle **neuen** Wafer. Die strenge Fassung (fast alle Wafer überhaupt) ist eigene Konstruktion und unten nur zum Vergleich gerechnet.

    s28 = s27 · (1 + h) · q / ((1 + d) · (1 + g))
    Anteil der neuen Wafer, der an HBM geht = (s28 · (1 + g) − s27) / g
    (h HBM-Bitwachstum 2028, q Wafer je HBM-Bit 2028 gegen 2027, d Dichte +15 %, g Waferkapazität)

Rechnung [ergebnisse/02](../ergebnisse/02_schwelle_standard_dram.txt), Grundfall Variante A (HBM-Wafer 2027 30 %), Kapazität +8 %, HBM4/HBM4E-Mix 60 → 90 % (`hbm4_mix_2028`, Setzung), also q = 1,083:

| HBM-Bits 2028 | HBM-Anteil an allen Wafern | neue Wafer an HBM | konv. Wafer | konv. Bits |
|---|---|---|---|---|
| +30 % | 34 % | 84 % | +1,8 % | +17,1 % |
| +50 % | 39 % | 155 % | −6,3 % | +7,8 % |
| +70 % | 45 % | 226 % | −14,3 % | −1,5 % |
| +100 % | 52 % | 332 % | −26,5 % | −15,4 % |

Über 100 % heißt: HBM nimmt alle neuen Wafer und dazu welche vom konventionellen DRAM.

- **Alle neuen Wafer an HBM** ab einem HBM-Bitwachstum von +34 % im Grundfall, über alle Varianten (A bis C, Kapazität +8 oder +12 %, mit oder ohne Mix-Aufschlag) **+30 bis +61 %**. Rechnung 02 ergibt für 2027 +52 bis +81 % HBM-Bits. Rutscht Rubin Ultra (576 bis 1.024 GB je Paket, Berichte uneinig) auf 2028, fällt die große Stufe beim HBM je GPU in genau dieses Jahr. Wahrscheinlichkeit, dass HBM 2028 alle neuen Wafer nimmt: etwa **55 %**.
- **Fast alle Wafer (80 %) an HBM** erst bei +162 bis +243 % HBM-Bits in einem Jahr, also etwa einer Verdreifachung. Wahrscheinlichkeit: **unter 5 %**. Realistisch liegt der HBM-Anteil 2028 bei 30 bis 60 %.

Lesart: Auch wenn HBM alle neuen Wafer nimmt, wachsen die konventionellen Bits auf gleich vielen Wafern durch die Dichte um etwa 15 %. Ob Standard-DRAM 2028 knapp bleibt, entscheidet deshalb die Nachfrage nach konventionellem DRAM: Wächst sie schneller als etwa 15 %, bleibt es knapp. So passen eine weiter steigende Kannibalisierung und die Prognose von TrendForce (Preise fallen ab Anfang 2028) zusammen.

China verstärkt die Kannibalisierung, beim Weltmarkt aber nur wenig: CXMT soll etwa 20 % seiner 320.000 bis 350.000 Wafer im Monat für HBM3 nutzen ([TechPowerUp](https://www.techpowerup.com/346207/cxmt-reportedly-plans-to-dedicate-20-of-mass-production-capacity-to-hbm3-line-in-2026), Tier 3). Das sind 64.000 bis 70.000 Wafer, 3,1 bis 3,4 % der rund 2,04 Mio. Wafer im Monat der vier großen Hersteller (Modell von Citrini Research über [Tom's Hardware](https://www.tomshardware.com/pc-components/dram/cxmt-close-to-matching-microns-memory-capacity-in-2026-research-claims-would-put-china-on-track-to-become-worlds-second-largest-dram-producer), Tier 2 über 3). Für CXMT selbst sind es 20 % weniger konventionelles DRAM, also weniger Druck vom stärksten Preisdrücker. Der Antrieb ist politisch (Huawei bekommt seit Dez 2024 kein koreanisches HBM), nicht der Preis.

Zusammenhang mit den Rückkäufen: Die Knappheit bringt hohen freien Cashflow, und die Zusage (50 % davon an die Aktionäre) macht daraus Rückkäufe, fast mechanisch. Ein eigenes Signal ist die Wahl von Rückkauf mit Einziehung statt Dividende am Allzeithoch.

Kippt, wenn die HBM-Bits 2028 um weniger als etwa 30 % wachsen (dann behält konventionelles DRAM Wafer) oder die Waferkapazität 2028 deutlich schneller als 12 % wächst.

## Nach CoWoS: wird HBM der Engpass? (Stand 2026-12-10)

These Mendel: Wenn CoWoS nicht mehr der Engpass ist, wird HBM höchstwahrscheinlich der neue Engpass beim Chip. Und: Der Ausbau von Rubin Ultra hängt am Engpass; gibt es genug CoWoS und HBM, wird er größer.

CoWoS heute: Lücke zwischen Angebot und Nachfrage von etwa 20 % auf etwa 10 % bis Ende 2026 ([TrendForce](https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands)), Kapazität 130.000 Wafer im Monat Ende 2026, 260.000 Ende 2028 ([TrendForce](https://www.trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028)), also +41 % im Jahr.

Rechnung [ergebnisse/02](../ergebnisse/02_schwelle_standard_dram.txt):

- **2027 kein HBM-Engpass:** HBM-Angebot (1 + 22 %) × 13 % / 9 % − 1 = **+76 %** (DRAM-Bits laut Micron gut 20 %, HBM-Bitanteil laut TrendForce). CoWoS wächst um +54 % (Ziel 2027) oder +41 %, HBM je Paket bleibt fast gleich (Rubin 288 GB wie B300).
- **2028 hängt an Rubin Ultra.** Rubin Ultra hat 4 Rechen-Dies statt 2, braucht also doppelt so viel CoWoS-Fläche. Es zählt deshalb HBM je Die (Rubin 144 GB):

| Rubin Ultra | HBM je Die | gegen Rubin | HBM-Bedarf 2028 bei CoWoS +41 % | HBM je Paket bei 32 $/GB | je Kyber-Rack (144 Pakete) |
|---|---|---|---|---|---|
| 576 GB | 144 GB | ±0 % | +41 % | 18.400 $ | 2,65 Mio $ |
| 768 GB | 192 GB | +33 % | +89 % | 24.600 $ | 3,54 Mio $ |
| 1.024 GB | 256 GB | +78 % | +151 % | 32.800 $ | 4,72 Mio $ |

Nimmt HBM 2028 alle neuen Wafer und einen Teil vom konventionellen DRAM, sind etwa +50 bis +70 % HBM-Bits möglich (Grundfall oben: konventionelle Wafer −6 bis −14 %). HBM bindet also nur bei 768 GB oder mehr und vollem Hochlauf. Rubin Ultra ist 2028 nur ein Teil der Stückzahl, und Kyber rutscht laut SemiAnalysis auf 2028 ([Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/nvidias-kyber-rack-for-rubin-ultra-slips-to-2028)).

**Der Ausbau folgt dem Angebot.** Die Kürzung von 1 TB auf 768 GB wird als „direkte Antwort auf erwartete Lieferengpässe“ gemeldet ([Crypto Briefing](https://cryptobriefing.com/nvidia-rubin-ultra-hbm4e-kyber-2027/), Tier 3, von Nvidia nicht bestätigt). Zwei Engpässe stecken darin:

- Menge: genug HBM-Bits und CoWoS-Fläche.
- Technik: 1 TB braucht 16 Stapel zu 64 GB (16 Lagen), 768 GB kommen mit 16 Stapeln zu 48 GB aus (12 Lagen). 16 Lagen sind wegen Bauhöhe und Ausbeute deutlich schwerer.

      Ausbau = f(HBM-Angebot, Ausbeute bei 16 Lagen)

Lesart: HBM wird kein harter Engpass mit liegen gebliebenen Bestellungen. Nvidia plant um ihn herum. Knappheit zeigt sich als kleinerer Ausbau (weniger GB je Die als gewollt) und als höherer Preis: 1.024 statt 768 GB kosten bei 32 $/GB (Samsung-Forderung 2027, `preis_hbm4_ask_2027`) etwa 8.200 $ mehr je Paket, 1,18 Mio $ je Kyber-Rack. Die Treppe beim HBM je Die (144 → 192 → 256 GB) misst dann, was das Angebot zulässt; die eigentliche Nachfrage liegt darüber. Für SK hynix ist beides gut: bei 768 GB ausverkauft zu höheren Preisen, bei 1 TB mehr Menge. Binär ist, wer 16 Lagen zuerst in Menge liefert (Beobachtungsliste Punkt 31).

Andere Kandidaten beim Chip:

- Logik-Wafer: TSMC baut 2 nm bis Mitte 2027 um etwa 22 % und 3 nm um etwa 16 % aus (Titel des TrendForce-Berichts oben), viel langsamer als CoWoS. Rubin läuft auf 3 nm.
- Konventionelles DRAM (stärkstes Gegenargument, ≈ 30 %): HBM bekommt die Wafer zuerst, weil die Mengen gebunden und teurer sind. Die Knappheit zeigt sich zuerst beim konventionellen DRAM, im Rack vor allem bei LPDDR5X für Vera (bis 1,5 TB je CPU). Dann ist der Engpass Speicher, aber nicht HBM.

Wahrscheinlichkeit, dass HBM nach CoWoS der bindende Engpass beim Chip wird: etwa **50 %**, eher 2028 als 2027. Kippt nach oben, wenn Rubin Ultra mit 1 TB und 16 Lagen bestätigt wird; nach unten, wenn es bei 576 GB oder einem 2-Die-Paket bleibt.

## Wer im Gefangenendilemma gewinnt (Stand 2026-12-02)

These Mendel: In den meisten Branchen herrscht beim KI-Einsatz ein Gefangenendilemma, und SK hynix gewinnt es.

|  | Konkurrent setzt KI ein | Konkurrent nicht |
|---|---|---|
| **ich setze KI ein** | beide sparen, die Ersparnis geht über den Preis an die Kunden | ich gewinne Marktanteile |
| **ich nicht** | ich verliere Kunden | alles bleibt, wie es ist |

KI einzusetzen ist für jeden die dominante Strategie. Im Gleichgewicht setzen alle sie ein, und keiner verdient mehr als vorher (Beispiel Hotels: Ersparnis je belegtem Zimmer höchstens rund 2 €, ein Teil davon geht an die Gäste). Das gilt, wenn vier Bedingungen zusammenkommen: viele Anbieter, ähnliche Produkte, für alle verfügbare Technik, kein knapper Rohstoff. Nicht gilt es bei Patenten, Netzwerkeffekten, starken Marken und knappen Vorleistungen.

Die Ersparnis der Kunden-Branchen landet beim Engpass. Wer gezwungen ist, KI einzusetzen, kauft Rechenleistung und damit Speicher. SK hynix verdient an jedem Teilnehmer, unabhängig davon, wer in den einzelnen Branchen gewinnt.

    SK hynix gewinnt das Dilemma der anderen, solange
      Speicher knapp ist                        (Bruchindikator 1)
      ∧ der eigene Anteil hält                  (Bruchindikator 2)
      ∧ die drei Hersteller beim Ausbau Maß halten   (Bruchindikator 4)

In der eigenen Branche steckt SK hynix selbst in einem Gefangenendilemma, bei der Kapazität: Baut einer aus, müssen die anderen mitziehen, sonst verlieren sie Anteile. Bauen alle gleichzeitig aus, entsteht Überangebot. So entstanden frühere Speicherzyklen. Mit drei Herstellern ist es leichter zu beherrschen als bei vielen Anbietern, weil jeder die Investitionen der anderen sieht. Gebrochen wurde die Disziplin in früheren Zyklen trotzdem.

## Was dagegen spricht oder gemischt ist

- Die Q4-Zuwächse sind kleiner als in den Vorquartalen.
- Spot ist schwächer: DDR5 16Gb lag am 2026-11-13 bei 60,27 USD, +0,06 % zur Vorsitzung (TrendForce-Log im Wiki, Tier 2).
- PC-Lager steigen.

Lesart: Das passt zu einer geteilten Lage. Bei Server und HBM begrenzt das Angebot. Am Konsumrand stößt die Nachfrage über den Preis an ihre Grenze (Erschwinglichkeit). Dass die Zuwächse kleiner werden, widerlegt die These nicht. Widerlegt wäre sie, wenn die Zuwächse negativ werden.

## Stärkstes Gegenargument (≈ 25 %)

In der zweiten Jahreshälfte 2027 kommen neue Werke in Betrieb. Fällt gleichzeitig die Konsumnachfrage, holt das Angebot bei konventionellem DRAM auf, und der Engpass bleibt nur bei HBM. Für Speicheraktien wäre das ein halber Bruch, weil konventionelles DRAM der größere Teil der Bits ist.

## Wahrscheinlichkeit

Server-DRAM-Vertragspreise steigen in Q2 2027 noch gegenüber dem Vorquartal: etwa 70 %. Grundlage: Branchendienst und Firmenaussagen, keine eigene Messung der Lager.

## Bruchindikator

- Vertragspreise Server-DRAM fallen gegenüber dem Vorquartal.
- Herstellerlager in Wochen steigen zwei Quartale in Folge (Berichte und Calls).
- Micron-Kundenanzahlungen fallen.
- HBM-Verträge für 2028 schließen unter dem Preis je Bit von 2027.

### Langfristig: drei Bruchindikatoren für SK hynix (Stand 2026-12-02)

Die Kette, an der die These für SK hynix hängt:

    Anwendungen wachsen → Bitnachfrage wächst schneller als Dichte und Fabriken
    → HBM kannibalisiert Wafer → DRAM bleibt knapp → hohe Margen → hoher freier Cashflow
    → Dividenden und Rückkäufe (Zusage: mindestens 50 % des freien Cashflows)

| # | Bruchstelle | woran man es sieht | Schwelle |
|---|---|---|---|
| 1 | **Angebot ab 2029:** Die heute bestellten Fabriken gehen fast gleichzeitig in Betrieb (Bauzeit über 3 Jahre) | Lieferquoten, Lagertage, Vertragspreise Server-DRAM | Lieferquote über etwa 90 %, Lager wieder mehrere Wochen, Vertragspreise fallen zum Vorquartal |
| 2 | **Anteil von SK hynix:** Samsung holt bei HBM auf (HBM-Weltanteil laut KB 21 % in Q1, 33 % in Q2, 40 % in Q3 2026) und erhält 2027 den höchsten HBM4-Preis der drei Hersteller | HBM-Anteil von SK hynix, Preis je Bit und operative Marge gegen Samsung | SK hynix' HBM-Anteil sinkt zwei Quartale in Folge, und seine operative Marge liegt unter der von Samsungs Speichersparte |
| 3 | **3D-DRAM nach 2030:** Die Dichte springt, dieselben Bits brauchen nur noch die Hälfte der Wafer (siehe [T1](t1_treppe_statt_welle.md), Rechnung 11) | Beschluss einer Pilotlinie mit Budget (DART), Bestellungen eigener Stapel- und Ätzmaschinen, erstes Produkt mit Kunde | Serienfertigung von 3D-DRAM angekündigt, während der HBM-Bitanteil nicht mehr wächst |
| 4 | **Kapazitätsdilemma der drei Hersteller:** SK hynix, Samsung und Micron bauen gleichzeitig stark aus, keiner will Anteile verlieren | Investitionspläne zum Jahresanfang (Calls im Januar und Februar), angekündigte DRAM-Waferkapazität je Hersteller | Die geplante DRAM-Waferkapazität der drei wächst in einem Jahr zusammen um mehr als 11,4 % (Schwelle aus Rechnung 02), oder ein Hersteller kündigt einen Ausbau weit über der Bitnachfrage an |

Kippt keiner der vier Punkte, bleibt SK hynix nach dieser These gut aufgestellt.

Laufend verfolgt (Stand 2026-12-03): [daten/beobachtungsliste.csv](../daten/beobachtungsliste.csv) mit Termin, Quelle und Schwelle je Zahl, Übersicht mit [Rechnung 14](../ergebnisse/14_beobachtung.txt). Dort steht auch das erste Glied der Kette, die Nachfrage: ob KI-Umsätze mit dem Capex der Hyperscaler Schritt halten.

## Nächste Prüfung

1. Lagerreichweite in Wochen je Hersteller aus den Q3-Berichten und Calls ablegen (SK hynix, Samsung, Micron FQ1 FY27 im Dez 2026).
2. Aus dem täglichen Wiki-Log `speicher_indikatoren_log.csv` eine Reihe Vertrag gegen Spot je Quartal bauen.
3. Werke mit Anlauf 2027 und ihre Waferzahl mit Quelle (Wiki-Prüfpunkt dram-wafer-capacity-by-fab). Damit wird die Schwelle von 11,4 % prüfbar.
