# -*- coding: utf-8 -*-
# Reiter "Beobachtung": welche Zahl wann kommt, was sie zeigt und ab welcher
# Schwelle sie die Kette bis zur Dividende bricht. Die Daten liegen in
# beobachtung.json im Repository, gebaut von
# speicher_analysen/rechnungen/14_beobachtung.py aus
# speicher_analysen/daten/beobachtungsliste.csv.
#
# Gleiches Muster wie aktionaere.py: Datenblock, Hilfsfunktion, Route,
# Navigationschip und Stil zwischen Marken, bei jedem Lauf ersetzt, damit der
# Tageslauf den Reiter nach jedem Upload der Pipeline wieder auftraegt.
# seite.eintragen ruft eintragen_in nach den Aktionaeren auf. Nur
# Definitionen, beim Import passiert nichts.

import json
import os
import re

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HILFE = r"""
let beobOffen = false;
const boEsc = (s)=> String(s==null?'':s).replace(/[&<>"]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const boDatum = (d)=> L==='en' ? d : `${d.slice(8,10)}.${d.slice(5,7)}.${d.slice(0,4)}`;
const boStatus = (st)=> `<span class="bo-st bo-${boEsc(st)}">${boEsc(T('bo_st_'+st))}</span>`;
const boQuelle = (r)=> r.link ? `<a href="${boEsc(r.link)}" target="_blank" rel="noopener">${boEsc(r.quelle)}</a>` : boEsc(r.quelle);
const boWert = (r)=> r.letzter_wert ? `<div class="bo-wert"><span>${T('bo_zuletzt')}</span>${boEsc(r.letzter_wert)}${r.stand_wert?` <i>(${boEsc(r.stand_wert)})</i>`:''}</div>` : '';
const boSchwelle = (r)=> `<div class="bo-schwelle"><span>${T('bo_kippt')}</span>${boEsc(r.schwelle)} <i>(${T('bo_art_'+r.schwelle_art)})</i></div>`;
const boZaehlung = (rs)=> ['gekippt','achtung','ok','offen'].map(st=>{
    const n = rs.filter(r=>r.status===st).length;
    return n ? `<span class="bo-zahl"><i class="bo-${st}"></i>${n} ${boEsc(T('bo_st_'+st))}</span>` : '';
  }).join('');
const beobachtungSeite = ()=>{
  const z = (BEOB && BEOB.zeilen) || [];
  const tag = (ms)=> new Date(ms).toISOString().slice(0,10);
  const heute = tag(Date.now()), bis = tag(Date.now()+45*864e5);
  const mitTermin = z.filter(r=>r.naechster_termin).sort((a,b)=>a.naechster_termin.localeCompare(b.naechster_termin));
  const kommend = mitTermin.filter(r=>r.naechster_termin>=heute && r.naechster_termin<=bis);
  const vorbei = mitTermin.filter(r=>r.naechster_termin<heute);
  const termin = (r)=> `<li><b>${boDatum(r.naechster_termin)}</b><span>${boEsc(r.kennzahl)}</span><em>${boEsc(r.termin_art)}</em></li>`;
  const karte = (r)=> `<article class="bo-karte">
      <div class="bo-kopf">${boStatus(r.status)}<span class="bo-nr">#${boEsc(r.nr)}</span></div>
      <h4>${boEsc(r.kennzahl)}</h4>
      <p>${boEsc(r.zeigt)}</p>
      ${boWert(r)}${boSchwelle(r)}
      <div class="bo-quelle">${boQuelle(r)} &middot; Tier ${boEsc(r.tier||'-')} &middot; ${boEsc(r.rhythmus)}</div>
    </article>`;
  const zeile = (r)=> `<li>
      <div class="bo-zk">${boStatus(r.status)}<b>${boEsc(r.kennzahl)}</b><span class="bo-nr">#${boEsc(r.nr)}</span></div>
      ${boSchwelle(r)}${boWert(r)}
      <div class="bo-quelle">${boEsc(r.rhythmus)}${r.naechster_termin?` &middot; ${T('bo_naechst')} ${boDatum(r.naechster_termin)} (${boEsc(r.termin_art)})`:''}
        &middot; ${boQuelle(r)} &middot; Tier ${boEsc(r.tier||'-')} &middot; ${T('bo_bezug')} ${boEsc(r.bezug)}</div>
    </li>`;
  const gruppen = ['vorlauf','gleichlauf','quartal','speicher_je_rechenleistung','anwendungen','binaer','graduell'].map(g=>{
    const rs = z.filter(r=>r.bereich===g);
    if(!rs.length) return '';
    return `<details class="bo-gruppe"><summary><b>${T('bo_g_'+g)}</b><span>${rs.length} ${T('bo_zahlen')}</span>
        <span class="bo-zaehlung">${boZaehlung(rs)}</span></summary>
      <p class="hinweis">${T('bo_gh_'+g)}</p><ul class="bo-liste">${rs.map(zeile).join('')}</ul></details>`;
  }).join('');
  return `<div class="beob">
  <div class="kopf">
    <div class="stand">${T('bo_stand')} ${boDatum(BEOB._stand||heute)} &middot; ${z.length} ${T('bo_zahlen')}</div>
    <h1>${T('bo_h1')}</h1>
    <p>${T('bo_intro')}</p>
    <p class="bo-kette">${T('bo_kette')}</p>
    <div class="bo-gesamt">${boZaehlung(z)}</div>
  </div>
  <section class="abschnitt">
    <h2>${T('bo_termine')}</h2>
    <ul class="bo-termine">${kommend.map(termin).join('') || `<li><span>${T('bo_keine')}</span></li>`}</ul>
    ${vorbei.length ? `<h3 class="bo-h3">${T('bo_vorbei')}</h3><ul class="bo-termine bo-alt">${vorbei.map(termin).join('')}</ul>` : ''}
  </section>
  <section class="abschnitt">
    <h2>${T('bo_prio')}</h2>
    <p class="hinweis">${T('bo_prio_h')}</p>
    <div class="bo-karten">${z.filter(r=>r.prio==='1').map(karte).join('')}</div>
  </section>
  <section class="abschnitt">
    <h2>${T('bo_alle')}</h2>
    <p class="hinweis">${T('bo_alle_h')}</p>
    ${gruppen}
    <p class="bo-fuss">${T('bo_fuss')}</p>
  </section>
  </div>`;
};
"""

ROUTE = r"""
  const warBeob = beobOffen; beobOffen = firma==='beobachtung';
  if(beobOffen){
    baueNav('beobachtung');
    app.innerHTML=beobachtungSeite();
    document.title=`${T('bo_titel')} · ${T('titel')}`;
    letzteSeite='beobachtung';
    window.scrollTo(0, warBeob ? yVorher : 0);
    return;
  }
"""

CHIP = ("  h+=`<a class=\"chip beob${aktiv==='beobachtung'?' aktiv':''}\" href=\"#/${L}/beobachtung\" "
        "data-kurz=\"${T('beob_kurz')}\"><span class=\"beob-lang\">${T('beob_chip')}</span></a>`;\n")

CSS = """
.chip.beob.aktiv{background:var(--tinte);color:var(--flaeche);border-color:var(--tinte)}
@media(max-width:560px){
  .chip.beob .beob-lang{display:none}
  .chip.beob::before{content:attr(data-kurz)}
}
.beob .bo-kette{font-family:var(--mono);font-size:12px;line-height:1.6;color:var(--gedaempft);margin:10px 0 0;max-width:92ch}
.bo-gesamt{display:flex;flex-wrap:wrap;gap:6px 16px;margin:14px 0 0}
.bo-zaehlung{display:flex;flex-wrap:wrap;gap:4px 12px}
.bo-zahl{font-family:var(--mono);font-size:11.5px;color:var(--gedaempft);white-space:nowrap}
.bo-zahl i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px;vertical-align:0}
.bo-st{display:inline-block;flex:0 0 auto;font-family:var(--mono);font-size:10px;font-weight:600;letter-spacing:.05em;
  text-transform:uppercase;padding:2px 6px;border-radius:2px;color:#fff;vertical-align:1px}
.bo-ok{background:var(--gut)}
.bo-achtung{background:#8A5A00}
.bo-gekippt{background:var(--schlecht)}
.bo-st.bo-offen{background:var(--flaeche2);color:var(--gedaempft);box-shadow:inset 0 0 0 1px var(--linie)}
.bo-zahl i.bo-offen{background:var(--neutral)}
.bo-termine{list-style:none;margin:0;padding:0;max-width:860px}
.bo-termine li{display:grid;grid-template-columns:96px 1fr auto;gap:2px 12px;padding:8px 0;
  border-bottom:1px solid var(--linie);font-size:14px;line-height:1.4;align-items:baseline}
.bo-termine b{font-family:var(--mono);font-size:12.5px;font-weight:500;color:var(--tinte)}
.bo-termine em{font-style:normal;font-family:var(--mono);font-size:11px;color:var(--schwach)}
.bo-alt li{color:var(--gedaempft)}
.bo-h3{font-family:var(--mono);font-size:10.5px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;
  color:var(--schwach);margin:20px 0 4px}
.bo-karten{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
.bo-karte{background:var(--flaeche);border:1px solid var(--linie);border-radius:2px;padding:14px 15px}
.bo-karte h4{font-family:var(--disp);font-size:16px;font-weight:600;line-height:1.25;color:var(--tinte);margin:9px 0 6px}
.bo-karte p{font-size:13.5px;line-height:1.45;color:var(--gedaempft);margin:0 0 10px}
.bo-kopf{display:flex;justify-content:space-between;align-items:center}
.bo-nr{font-family:var(--mono);font-size:11px;color:var(--schwach);margin-left:auto}
.bo-wert,.bo-schwelle{font-size:13.5px;line-height:1.45;color:var(--tinte);margin:0 0 6px}
.bo-wert span,.bo-schwelle span{font-family:var(--mono);font-size:10px;letter-spacing:.07em;text-transform:uppercase;
  color:var(--schwach);margin-right:6px}
.bo-wert i,.bo-schwelle i{font-style:normal;color:var(--schwach)}
.bo-quelle{font-family:var(--mono);font-size:11px;line-height:1.55;color:var(--schwach);overflow-wrap:anywhere}
.bo-quelle a{color:var(--gedaempft)}
.bo-gruppe{border-top:1px solid var(--linie-stark);max-width:920px}
.bo-gruppe:last-of-type{border-bottom:1px solid var(--linie-stark)}
.bo-gruppe summary{cursor:pointer;list-style:none;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;padding:13px 0}
.bo-gruppe summary::-webkit-details-marker{display:none}
.bo-gruppe summary::before{content:"+";font-family:var(--mono);color:var(--gedaempft);width:12px}
.bo-gruppe[open] summary::before{content:"\\2212"}
.bo-gruppe summary b{font-family:var(--disp);font-size:16.5px;font-weight:600;color:var(--tinte)}
.bo-gruppe summary > span{font-family:var(--mono);font-size:11.5px;color:var(--schwach)}
.bo-gruppe summary:focus-visible{outline:2px solid var(--akzent);outline-offset:2px}
.bo-liste{list-style:none;margin:0 0 16px;padding:0}
.bo-liste li{padding:11px 0;border-top:1px solid var(--linie)}
.bo-zk{display:flex;gap:8px;align-items:baseline;margin:0 0 5px}
.bo-zk b{font-size:14.5px;font-weight:600;line-height:1.35;color:var(--tinte)}
.bo-fuss{font-family:var(--mono);font-size:11.5px;line-height:1.55;color:var(--schwach);max-width:92ch;margin:16px 0 0}
@media(max-width:560px){
  .bo-termine li{grid-template-columns:86px 1fr}
  .bo-termine em{grid-column:2}
}
"""

TEXTE = {
    "beob_chip": {"de": "Beobachtung", "en": "Watchlist"},
    "beob_kurz": {"de": "Beob.", "en": "Watch"},
    "bo_titel": {"de": "Beobachtung", "en": "Watchlist"},
    "bo_stand": {"de": "Liste vom", "en": "List as of"},
    "bo_h1": {"de": "Beobachtung: Hält die Kette bis zur Dividende?",
              "en": "Watchlist: does the chain hold up to the dividend?"},
    "bo_intro": {"de": "Zahlen, die früh zeigen, ob der Engpass beim Speicher trägt. Zu jeder Zahl steht, wann sie kommt, woher sie stammt und ab welcher Schwelle sie die These bricht.",
                 "en": "Numbers that show early whether the memory bottleneck holds. Each entry says when it is published, where it comes from and at which threshold it breaks the thesis."},
    "bo_kette": {"de": "Anwendungen wachsen → Bitnachfrage wächst schneller als Dichte und Fabriken → HBM braucht mehr Wafer → DRAM bleibt knapp → hohe Margen → freier Cashflow → Dividende und Rückkäufe",
                 "en": "Applications grow → bit demand grows faster than density and fabs → HBM needs more wafers → DRAM stays tight → high margins → free cash flow → dividends and buybacks"},
    "bo_termine": {"de": "Termine in den nächsten 45 Tagen", "en": "Dates in the next 45 days"},
    "bo_vorbei": {"de": "Termin vorbei, Wert noch nicht nachgetragen", "en": "Date passed, value not yet updated"},
    "bo_keine": {"de": "keine", "en": "none"},
    "bo_prio": {"de": "Zuerst ansehen", "en": "Look at first"},
    "bo_prio_h": {"de": "Die Zahlen mit dem meisten Vorlauf oder dem größten Hebel auf die These: ob der Ausbau weitergeht, ob die Kunden der Kunden zahlen, ob HBM fließt und ob es zu viel Rechenleistung gibt.",
                  "en": "The numbers with the most lead time or the biggest lever on the thesis: whether the build-out continues, whether the customers' customers pay, whether HBM keeps flowing and whether there is too much compute."},
    "bo_alle": {"de": "Alle Zahlen nach Gruppe", "en": "All numbers by group"},
    "bo_alle_h": {"de": "Bezug: Nachfrage = fließt das Geld bei den Abnehmern zurück; T2-B1 bis B4 = langfristige Bruchindikatoren (Angebot ab 2029, Anteil gegen Samsung, 3D-DRAM, Kapazitätsdilemma der drei Hersteller); T2-kurz = kurzfristige Bruchindikatoren; A2 = Dividende aus dem freien Cashflow.",
                  "en": "Relates to: Nachfrage = does money flow back from the buyers; T2-B1 to B4 = long-term break indicators (supply from 2029, share against Samsung, 3D DRAM, capacity dilemma of the three makers); T2-kurz = short-term break indicators; A2 = dividend from free cash flow."},
    "bo_g_vorlauf": {"de": "Vorlauf", "en": "Leading"},
    "bo_g_gleichlauf": {"de": "Gleichlauf, monatlich oder schneller", "en": "Coincident, monthly or faster"},
    "bo_g_quartal": {"de": "In den Quartalsberichten", "en": "In the quarterly reports"},
    "bo_g_speicher_je_rechenleistung": {"de": "Speicher je Rechenleistung", "en": "Memory per unit of compute"},
    "bo_g_anwendungen": {"de": "Anwendungen: Zwischenziele zum Simulator", "en": "Applications: milestones toward a simulator"},
    "bo_g_binaer": {"de": "Binäre Risiken", "en": "Binary risks"},
    "bo_g_graduell": {"de": "Graduelle Risiken", "en": "Gradual risks"},
    "bo_gh_vorlauf": {"de": "Zeigen Monate vor den Quartalszahlen, wohin es geht.",
                      "en": "Show months ahead of the quarterly figures where things are heading."},
    "bo_gh_gleichlauf": {"de": "Harte Daten, die Wochen vor den Berichten kommen.",
                         "en": "Hard data that arrive weeks before the reports."},
    "bo_gh_quartal": {"de": "Was in den Berichten über den Umsatz hinaus zählt.",
                      "en": "What counts in the reports beyond revenue."},
    "bo_gh_speicher_je_rechenleistung": {"de": "Ob jede Einheit Rechenleistung mehr oder weniger Speicher braucht.",
                                         "en": "Whether each unit of compute needs more or less memory."},
    "bo_gh_anwendungen": {"de": "Stufen vom Molekül über Wirkstoff und Zelle bis zum Patienten, dazu Klinik, Labor und geschlossene Schleife. Zeigen, ob Simulation in Chemie, Biologie und Medizin Experimente ersetzt; jede erreichte Stufe ist ein neuer Abnehmer von Rechenleistung und Speicher. Bewegen sich in Jahren, nicht in Quartalen.",
                          "en": "Steps from molecule via drug and cell to patient, plus clinic, lab and closed loop. Show whether simulation replaces experiments in chemistry, biology and medicine; each step reached is a new buyer of compute and memory. They move in years, not quarters."},
    "bo_gh_binaer": {"de": "Ereignisse, die die These auf einen Schlag ändern. Getrennt von den graduellen Risiken.",
                     "en": "Events that change the thesis at a stroke. Kept apart from the gradual risks."},
    "bo_gh_graduell": {"de": "Wirken langsam, vor allem auf die Dividende in Euro.",
                       "en": "Act slowly, mainly on the dividend in euros."},
    "bo_zahlen": {"de": "Zahlen", "en": "numbers"},
    "bo_kippt": {"de": "Kippt, wenn", "en": "Breaks if"},
    "bo_zuletzt": {"de": "Zuletzt", "en": "Latest"},
    "bo_naechst": {"de": "nächster Termin", "en": "next date"},
    "bo_bezug": {"de": "Bezug", "en": "relates to"},
    "bo_art_these": {"de": "Schwelle aus These oder Zusage", "en": "threshold from thesis or commitment"},
    "bo_art_setzung": {"de": "eigene Setzung, ungeprüft", "en": "own assumption, unverified"},
    "bo_art_hinweis": {"de": "keine feste Schwelle", "en": "no fixed threshold"},
    "bo_art_ereignis": {"de": "Ereignis", "en": "event"},
    "bo_st_ok": {"de": "ok", "en": "ok"},
    "bo_st_achtung": {"de": "Achtung", "en": "watch"},
    "bo_st_gekippt": {"de": "gekippt", "en": "broken"},
    "bo_st_offen": {"de": "offen", "en": "open"},
    "bo_fuss": {"de": "Status von Hand gesetzt nach dem letzten Wert. Termine mit „geschätzt“ sind nicht bestätigt. Eine einzelne Schwelle bricht die These nicht; es zählt, ob mehrere Zahlen derselben Gruppe gleichzeitig kippen. Quelle der Liste: speicher_analysen/daten/beobachtungsliste.csv, Rechnung 14.",
                "en": "Status set by hand from the latest value. Dates marked „geschätzt“ (estimated) are not confirmed. A single threshold does not break the thesis; what counts is whether several numbers in the same group break at once. Source of the list: speicher_analysen/daten/beobachtungsliste.csv, script 14."},
}


def _zwischen(s, auf, zu, neu, anker_vor):
    block = auf + neu.strip("\n") + "\n" + zu
    if auf in s:
        return re.sub(re.escape(auf) + ".*?" + re.escape(zu), lambda _: block, s, count=1, flags=re.S), "ersetzt"
    return s.replace(anker_vor, block + anker_vor, 1), "eingefuegt"


def eintragen_in(s):
    pfad = os.path.join(WURZEL, "beobachtung.json")
    anker_route = "  if(firma && F[firma]){\n    app.innerHTML=firmenseite(firma);"
    anker_chip = "h+=`<a class=\"chip uebersicht${aktiv?'':' aktiv'}\" href=\"#/${L}/\">&#9632; ${T('uebersicht')}</a>`;\n"
    if not os.path.exists(pfad) or anker_route not in s or anker_chip not in s or "const rendite = " not in s:
        return s, ["Beobachtung: keine Daten oder kein Anker, uebersprungen"]
    schritte = []
    daten = json.load(open(pfad, encoding="utf-8"))
    roh = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = '<script id="beobachtung" type="application/json">%s</script>' % roh
    if 'id="beobachtung"' in s:
        s = re.sub(r'<script id="beobachtung" type="application/json">.*?</script>', lambda _: block, s, count=1, flags=re.S)
        schritte.append("Beobachtungsblock ersetzt")
    else:
        m = (re.search(r'(<script id="aktionaere" type="application/json">.*?</script>\n?)', s, re.S)
             or re.search(r'(<script id="wertung" type="application/json">.*?</script>\n?)', s, re.S))
        s = s[:m.end()] + block + "\n" + s[m.end():]
        schritte.append("Beobachtungsblock eingefuegt")
    if "const BEOB" not in s:
        zeile = "const WERT = JSON.parse(document.getElementById('wertung').textContent);"
        s = s.replace(zeile, zeile + "\nconst BEOB = JSON.parse(document.getElementById('beobachtung').textContent);", 1)
    s, wie = _zwischen(s, "/* beobachtung-hilfe */\n", "/* ende beobachtung-hilfe */\n", HILFE, "const rendite = ")
    schritte.append("Beobachtungshilfe " + wie)
    s, wie = _zwischen(s, "  /* beobachtung-route */\n", "  /* ende beobachtung-route */\n", ROUTE, anker_route)
    schritte.append("Beobachtungsroute " + wie)
    if "/* beobachtung-chip */" not in s:
        s = s.replace(anker_chip, anker_chip + "  /* beobachtung-chip */\n" + CHIP, 1)
        schritte.append("Beobachtungschip eingefuegt")
    s, wie = _zwischen(s, "/* beobachtung: anfang */\n", "/* beobachtung: ende */\n", CSS,
                       "/* aktionaere: anfang */\n" if "/* aktionaere: anfang */\n" in s else ".kz{background:var(--flaeche)")
    schritte.append("Beobachtungs-CSS " + wie)
    m = re.search(r'(<script[^>]*id="texte"[^>]*>)(.*?)(</script>)', s, re.S)
    TX = json.loads(m.group(2))
    TX["t"].update(TEXTE)
    s = s[:m.start(2)] + json.dumps(TX, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]
    schritte.append("Beobachtungs-Texte aktualisiert")
    return s, schritte
