# Speicher-Analysen

Arbeitsordner zu Mendels fünf Thesen über HBM, DRAM und die Treppe der Waferkannibalisierung. Stand 2026-12-18.

Übergabe aus dem claude.ai-Projekt DATACENTER RESEARCH. Grundlage im Wiki ([blackbeard_wikki](https://github.com/mendeltem/blackbeard_wikki), Commit c563194): `knowledge/memory_supply`, `knowledge/ai_demand_drivers`, `knowledge/memory_earnings`.

**Arbeitsteilung mit dem Wiki.** Das Wiki hält das Wissen. Dieser Ordner hält die Rechnungen, die Eingabedaten mit Quelle und den Stand der Prüfungen. Was hier trägt, wandert als Eintrag ins Wiki. Wiki-Inhalte werden verlinkt, nicht kopiert.

## Stand auf einen Blick

| | Frage | Ergebnis bisher | Status |
|---|---|---|---|
| [T1](thesen/t1_treppe_statt_welle.md) | Treppe statt Welle | Schritt 2026 → 2027: 84 % Menge, 16 % Mix. Nvidia-Zuwächse bilden eine Treppe (4,4 → 12,4 → 19,6 Mrd je Quartal). Nach 2030 mit 3D-DRAM: Waferanteil kann steigen, während die Knappheit sinkt; zweiter Messwert nötig | vorschlag |
| [T2](thesen/t2_engpass_beim_angebot.md) | Engpass beim Angebot | Konv. DRAM verliert Wafer, wenn die Zufuhr 2027 nicht um mehr als 11,4 % wächst; Lage geteilt: Server/HBM angebotsbegrenzt, Konsum preisbegrenzt; knapp bleibt es, solange die Bitnachfrage über etwa 16,5 bis 20 % im Jahr wächst; Gefangenendilemma: Kunden-Branchen geben die KI-Ersparnis weiter, der Speicher als Engpass behält sie; vier langfristige Bruchindikatoren (Angebot ab 2029, Anteil gegen Samsung, 3D-DRAM, Kapazitätsdilemma der drei Hersteller); 2028: HBM nimmt alle neuen Wafer, wenn die HBM-Bits um mehr als 30 bis 61 % wachsen, fast alle Wafer erst bei etwa Verdreifachung; nach CoWoS wird HBM 2027 kein Engpass (+76 % Angebot gegen +41 bis 54 % CoWoS), 2028 nur bei Rubin Ultra mit 768 GB oder mehr; der Ausbau folgt dem Angebot | vorschlag |
| [T3](thesen/t3_hbm4_vorrang.md) | 2027 mehr HBM4 als HBM3E | Samsungs 60 % Umsatz entsprechen 33 bis 50 % der Bits; Jahresmittel 2027 etwa 55 %, Q4 2027 etwa 80 % | vorschlag |
| [T4](thesen/t4_bandbreite_tokens_je_watt.md) | Bandbreite → Tokens/W → Aufrüsten | Bandbreite je W erklärt 27 bis 45 % des Gewinns je MW; HBM-Wafer je MW bleiben beim Tausch fast gleich (+3,7 %) | vorschlag |
| [T5](thesen/t5_server_dram_agenten.md) | Server-DRAM wegen Agenten | Eine Messgröße reicht für das Rack (CPU-DRAM je GPU), dazu eine zweite für Agenten-Server; Kippwerte gerechnet | vorschlag |
| [P1](pruefungen/p1_tauschverhaeltnis.md) | 2,9:1 gegen 4:1 | Rundung verworfen; Bezugsbasis plausibel; TrendForce' 30 % enthalten wohl keinen HBM4-Aufschlag | offen, eingegrenzt |
| [P2](pruefungen/p2_stueckanteile_hbm4_hbm3e.md) | Stückanteile HBM4/HBM3E | Umrechnung Umsatz → Bits steht, Quelle fehlt | offen |
| [P3](pruefungen/p3_nvidia_treppe.md) | Nvidia-Treppe seit 2023 | beschreibend bestätigt; „angekündigt“ ungeprüft; Bruchkante 12,4 Mrd | teilweise |
| [P4](pruefungen/p4_agenten_server_dram.md) | Agentenanteil Server-DRAM | Messgrößen und Kippwerte festgelegt | offen |
| [P5](pruefungen/p5_skhynix_q3_gegen_bericht.md) | SK hynix Q3 gegen Bericht | gegen den Quartalsbericht bei DART geprüft (16.11.2026): Umsatz, operatives Ergebnis, Netto, EPS stimmen | erledigt |
| [A2](ergebnisse/12_dividende_aus_fcf.txt) | Wie viel Dividende ist 2031 aus dem freien Cashflow möglich? | Je Aktie bei 50 % des FCF: A (+20 Mrd USD je Quartal, Marge 80 %) 364 €, B (+15 % im Jahr, Marge 70 %) 91 €, heutiges Niveau 51 €, C (Marge 50 %) 8 €; freier Cashflow erst ab 44,6 % Marge; A verlangt +42 % Wachstum im Jahr, davon +18 % über Preis und Mischung | Szenario, eigen aus 1a/1b |
| [A3](ergebnisse/13_rechenzentren_hbm.txt) | Wie schnell wird ausgebaut (Strom, Kraftwerke, Rechenzentren, Kapital, Server)? | USA: Rechenzentren im Bau 44 → 80 GW von Q1 zu Q2 2026 (Wood Mackenzie); GE-Vernova-Gasturbinen 83 → 116 GW in einem Halbjahr, Lieferung ab 2031; 1 GW ≈ 400.000 GPUs ≈ 115 PB HBM | Beobachtungsliste, 1b/2 |
| [A4](ergebnisse/14_beobachtung.txt) | Welche Zahlen zeigen früh, ob die Kette bis zur Dividende hält? | 56 Zahlen in sieben Gruppen (Vorlauf, Gleichlauf, Quartal, Speicher je Rechenleistung, Anwendungen, binäre und graduelle Risiken), je mit Termin, Quelle, Schwelle und Bezug zu T2 und A2; zuerst ansehen: Capex-Ausblick der Hyperscaler, KI-Umsatz gegen Capex, Koreas Speicherexporte nach Taiwan, GPU-Mietpreise; dazu die Kette Use Cases → Training und Inferenz → Speicher (Nr. 33 und 42 bis 45: Speicher je Sitzung = Kontext × KV-Cache je Token gegen Sitzungen × Kontext; Nr. 55: KV-Cache auf SSD statt HBM und CPU-DRAM; Nr. 56: Nvidia-Ausblick je Woche als Tempo des Rubin-Anlaufs); Zwischenziele zum Simulator (Nr. 46 bis 52: Molekül, Wirkstoff am Protein, Zelle, Organ und Patient, Klinik, Materialien, geschlossene Schleife); 34 der Schwellen sind eigene Setzungen; auf der Seite als Reiter [Beobachtung](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/beobachtung) mit Status je Zahl | Beobachtungsliste, 1a/2 |
| [A5](ergebnisse/16_ergebnis_modelle.txt) | Wie gut lässt sich das SK-hynix-Quartal vor dem Bericht vorhersagen (operatives Ergebnis, netto, FCF)? | Test 2024 Q1 bis 2026 Q3, je Quartal ein Schritt voraus, nur Daten vor dem Berichtstag. OP: A Micron-Brücke 9,9 %, B Samsung-Vorabzahl 17,5 %, C gleicher Zuwachs 13,9 %, Mittel 10,0 %, FnGuide-Konsens 8,3 % mittlerer Fehler; Q3 2026: Mittel 76,1 gegen Ist 83,3. Seit Q3 2025 Grenzmarge rund 0,9, Kosten fast fest. Netto hängt neben dem OP am Kioxia-Kurs (ohne ihn dreifacher Fehler); FCF am Umlaufvermögen und am Steuerkalender. Q4 2026 nach Stand 4.12.: OP etwa 102, netto etwa 69 (Kioxia -14), FCF etwa 78. Exporte, TrendForce und Call-Daten lückenhaft (gesperrte Seiten, Suchbudget) | eigen aus 1a/2 |
| [A6](ergebnisse/17_cloud_vergleich.txt) | Wie stark wachsen die Cloud-Anbieter, was verdienen sie, wie viel investieren sie? | Q3 2026 zum Vorjahr: AWS +39 %, Azure +48 %, Google Cloud +103 % (mit TPU-Verkäufen), Oracle OCI +121 %, Alibaba +53 %; AWS, Azure, Google Cloud und Oracle Cloud zusammen 121,5 Mrd USD (+56 %). Marge AWS 39 %, Google Cloud 36 %. Investitionen von acht Firmen 259,6 Mrd USD im Quartal (+126 %), 1,62 USD je Dollar Cloud-Umsatz bei den vier Verkäufern. Neoclouds wachsen am schnellsten (CoreWeave +168 %) und verdienen netto noch nichts. Reiter „Cloud“ auf der Seite | eigen aus 1a |
| [A1](ergebnisse/10_aktionaere_seite.txt) | Wem gehört SK hynix, wer kam neu? | Kleinaktionäre 0,59 Mio (Dez 2023) → 3,46 Mio (Jun 2026); Privatanleger kauften Dez 2025 bis Jun 2026 netto 19,4 Mio Aktien zu Ø 1.410 USD, Ausländer verkauften netto 33,1 Mio; Kurs 20.11.: 815 USD. Als Barplot auf der [SK-hynix-Seite](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/SKHYNIX) | Daten 1a (DART) und 2 (Naver/KRX) |

## Wo die Rechnung von der Übergabe abweicht

1. **SK hynix bereinigt netto: 47,2 bis 49,5 Mrd USD, nicht „ca. 48 als obere Grenze“.** Im nicht-operativen Ergebnis steckt ein Rest von +1,4 Mrd USD (wohl Zinsen). 60 Mrd bleiben ausgeschlossen. ([05](ergebnisse/05_skhynix_q3_bruecke.txt))
2. **Die Treppe besteht vor allem aus Menge, und Menge kann zurückfallen.** Nur der strukturelle Teil, rund ein Sechstel, rastet ein. ([01](ergebnisse/01_wafer_mix_menge.txt))
3. **TrendForce' 30 % für 2027 enthalten keinen Mix-Aufschlag**, das implizite Verhältnis bleibt bei 2,85/2,87. Mit Aufschlag wären es 31,5 %, und die Schwelle für konventionelles DRAM stiege auf 13,9 %. ([01](ergebnisse/01_wafer_mix_menge.txt), [02](ergebnisse/02_schwelle_standard_dram.txt))
4. **Micron FQ4 2026 hatte 14 Wochen.** Auf 13 Wochen gerechnet sind es +21,5 % statt +30,8 % zum Vorquartal. Den Wiki-Kurzstand memory_earnings betrifft das. ([06](ergebnisse/06_treppe_in_quartalen.txt))
5. **SK hynix Aktienzahl:** Das EPS impliziert 726 Mio Aktien, die Seite rechnet mit 709,85 Mio. Die Marktkapitalisierung läge dann bei rund 590 statt 577 Mrd USD. Nicht geprüft.

Kurz:
- Mix 1,8 (feste Wafer) gegen 1,5 (feste Bitanteile) ist eine Frage der Rahmung, kein Fehler.
- Die Schwelle von 11,4 % bestätigt sich.
- Die Q1- bis Q3-Zeilen in USD stimmen mit der Seite.

## Aufbau

    speicher_analysen/
      README.md                 dieser Überblick
      thesen/                   t1 bis t5: Aussage, Rechnung, trägt / trägt nicht, Bruchindikator, nächste Prüfung
      pruefungen/               p1 bis p5: offene Punkte mit Methode und Abschlusskriterium
      daten/
        parameter.csv           jede Annahme mit Wert, Stand, Quelle, Tier, Link
        quartale.csv            aus der Seite gezogen (Skript 00), mit Quelle und Prüfstatus je Zeile
        skhynix_q3_2026_bruecke.csv
        skhynix_dart_aktionaere.csv   Aktienzahl, eigene Aktien, SK Square, NPS, Kleinaktionäre aus 13 DART-Berichten (1a)
        skhynix_naver_handel.csv      täglicher Ausländeranteil und Nettokäufe je Gruppe, Sep 2023 bis Nov 2026 (Naver/KRX, 2)
        rechenzentren_ausbau.csv      Beobachtungsliste Ausbau: Strom, Kraftwerke, Rechenzentren, Kapital, Server, je Zeile mit Stand, Quelle, Tier
        beobachtungsliste.csv         Zahlen mit Vorlauf und Bruchschwellen: nächster Termin, Quelle, Tier, Schwelle, Herkunft der Schwelle, Bezug zu T2 und A2, letzter Wert
        cloud/                        Eingaben für 17 und 18: Quartale der Cloud-Firmen und Neoclouds (SEC, 1a), Notizen zu Definitionswechseln
        op_modell/                    Eingaben für 16: SK-hynix-Finanzen je Quartal (DART), Micron-Ausblick (SEC), Samsung-Vorabzahlen, Konsens, Kurse (Yahoo),
                                      Nanya, dazu lückenhafte Reihen (Exporte Korea, TrendForce, Call-Angaben, Spotpreise); je Datei Notizen zu Quelle und Lücken
      rechnungen/               00 bis 18, linear, ohne main(), jede Zeile druckbar
      ergebnisse/               Ausgabe jedes Skripts als .txt, mit eingecheckt

| Skript | rechnet |
|---|---|
| 00_quartale_aus_seite | Quartale Nvidia, SK hynix, Samsung, Micron aus `nvidia-oekosystem.html` nach `daten/quartale.csv` |
| 01_wafer_mix_menge | Mix gegen Menge im HBM-Waferanteil, zwei Rahmungen, Shapley-Zerlegung |
| 02_schwelle_standard_dram | Waferschwelle 11,4 % und Bitschwelle 4,6 % für konventionelles DRAM |
| 03_tauschverhaeltnis_implizit | TrendForce-implizites Verhältnis, Rundungsband, nötiger Dichteabstand |
| 04_umsatz_zu_bitanteil | Umsatzanteil HBM4 → Bitanteil je Preisverhältnis, Kipppunkt |
| 05_skhynix_q3_bruecke | operativ → netto, bereinigter Gewinn, KGV-Varianten, Aktienzahl |
| 06_treppe_in_quartalen | Zuwächse je Quartal, Stufen, 14-Wochen-Quartale |
| 07_bandbreite_je_watt | Bandbreite je W gegen Leistung je MW, HBM-GB und Wafer je MW |
| 08_cpu_dram_je_gpu | Waferäquivalent je GPU mit CPU-DRAM und Agenten-Servern |
| 09_aktionaere_holen | holt den täglichen Handel nach Anlegergruppe für SK hynix von Naver (braucht Netz) nach `daten/skhynix_naver_handel.csv` |
| 10_aktionaere_seite | Aktionärsgruppen alle zwei Monate, Nettokäufe, Einstand; schreibt `aktionaere.json` im Repository, das `werkzeuge/aktionaere.py` auf die Firmenseite setzt |
| 11_3d_dram_wafer | 3D-DRAM nach 2030: HBM-Waferanteil gegen Wafer für dieselben Bits bei 100, 200, 300 Lagen |
| 12_dividende_aus_fcf | SK hynix 2031 in vier Szenarien: Gewinn, Investitionen (35 % des Dreijahresumsatzes), freier Cashflow, Dividende je Aktie bei 25, 50, 100 % des FCF, brutto und netto für Anleger in Deutschland; Szenarien und eigene Stückzahl oben im Skript änderbar |
| 13_rechenzentren_hbm | zeigt die Beobachtungsliste `rechenzentren_ausbau.csv` je Seite, rechnet GW Rechenzentrum in GPUs und HBM um und zeigt den Verlauf gleicher Kennzahlen aus derselben Quelle. Neue Berichte als Zeile anhängen und neu laufen lassen |
| 14_beobachtung | zeigt die Termine der nächsten 45 Tage, verpasste Termine, die vier Zahlen mit Priorität 1 und alle Zahlen je Gruppe mit Schwelle und letztem Wert; zählt, wie viele Schwellen aus These oder eigener Setzung stammen. Neue Werte, Termine und Status (ok, achtung, gekippt, offen) in `beobachtungsliste.csv` eintragen und neu laufen lassen; schreibt `beobachtung.json` im Repository, das `werkzeuge/beobachtung.py` als Reiter „Beobachtung“ auf die Seite setzt |
| 15_kurse_holen | holt Wechselkurse (KRW, JPY, TWD je USD) und Kurse von Kioxia und SK hynix aus Yahoo (braucht Netz) nach `daten/op_modell/kurse_quartal.csv`, Quartalsmittel und Quartalsende |
| 16_ergebnis_modelle | Rückwärtsrechnung des OP-Zuwachses (USD-Umsatz, Wechselkurs, Kosten); drei Modelle für das operative Ergebnis (Micron-Brücke, Samsung-Vorabzahl, gleicher Zuwachs) gegen Konsens und naive Vorhersage; Nettoergebnis mit Kioxia-, Währungs- und Restbaustein; FCF über Forderungen, Steuerkalender und Investitionen; Vorhersage Q4 2026. Nach neuen Zahlen 15 und 16 neu laufen lassen |
| 17_cloud_vergleich | Cloud-Umsatz, Wachstum, Segmentergebnis je Quartal; Konzern-Capex gegen operativen Cashflow; Summe der Investitionen je Quartal. Alibaba mit 6,66 CNY je USD |
| 18_cloud_seite | schreibt `cloud.json` im Repository für den Reiter „Cloud“ (Wachstum, Umsatz, Investitionen, Gewinntabellen); `werkzeuge/cloud.py` trägt ihn auf die Seite |
| 19_austausch_hbm | Ergänzung zu 13 und T4: HBM je kW von A100 bis Rubin; Neukauf je getauschtem MW; Nachfrage je Jahr als Bestand · (g + 1/L) für Nutzungsdauern 4 bis 6 Jahre |

## Rechnen

Alle Skripte finden ihre Dateien über den eigenen Pfad, das Arbeitsverzeichnis ist egal. Nur Standardbibliothek.

```bash
P=/home/user/AI_Companys/speicher_analysen
for f in $P/rechnungen/*.py; do python3 "$f" > "$P/ergebnisse/$(basename "$f" .py).txt"; done
```

Einzeln:

```bash
python3 /home/user/AI_Companys/speicher_analysen/rechnungen/01_wafer_mix_menge.py
```

Eine Annahme ändern: den Wert in `daten/parameter.csv` ersetzen, Quelle und Tier mitziehen, alles neu laufen lassen. Neue Quartale: zuerst die Seite aktualisieren, dann `00`.

## Quellenstufen

Wie im Wiki (`memory_earnings/data/README.md`):

| Tier | Bedeutung |
|---|---|
| 1a | Einreichungen, Berichte, Investor Relations, Calls |
| 1b | Newsroom und Datenblätter der Firma |
| 2 | Branchendienste (TrendForce) und etablierte Presse |
| 3 | Blogs, Aggregatoren: Spur, kein Befund |
| „1b über 2“ | Firmenaussage, nur über Presse gelesen |
| eigen | eigene Rechnung; trägt nur so weit wie ihre Eingaben |
| offen | Wert aus dem Chat ohne vermerkte Herkunft |

Die eigene Seite ist keine Quelle (Wiki-Regel own-visualisation-is-not-a-source). `quartale.csv` übernimmt deshalb Quelle und Prüfstatus jeder Zeile aus der Seite. Handzeilen gelten bis zur Gegenprüfung als ungeprüft.

## Umrechnung

KRW zu festem Kurs 1.350 je USD (Setzung). Damit bleiben Wachstumsraten in USD dieselben wie in KRW. Die Seite selbst rechnet zum Tageskurs (1.335).

## Ins Wiki zu übertragen

Das muss jemand mit Schreibrecht auf das Wiki eintragen:
- `hbm-generation-change-ratchets-cannibalisation`: Mix 1,5 / Menge 8,0 nach Shapley. TrendForce ohne Mix-Aufschlag. Gegenargument „Menge ist der umkehrbare Teil“.
- `memory_earnings/SUMMARY.md`: Micron FQ4 hatte 14 Wochen, auf 13 Wochen +21,5 %.
- `memory_earnings`: SK hynix Q3 bereinigt 47,2 bis 49,5 Mrd USD, Brücke mit Zinsrest.
- `ai_demand_drivers`: Nvidia-Treppe in den Zuwächsen als Befund, mit Bruchkante 12,4 Mrd.

Keine Anlageberatung.
