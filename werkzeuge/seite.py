# -*- coding: utf-8 -*-
"""Traegt den inneren Wert in die Seite ein - auf jede Firmenseite.

Der Eingriff ist bewusst klein und wiederholbar: ein eigener JSON-Block neben
den vorhandenen, eine Kennzahlkachel, ein Rechenweg hinter dem Klick, dazu die
Texte in drei Sprachen. Alles ueber Marker, damit derselbe Aufruf morgen
dieselbe Stelle findet und nichts doppelt einfuegt.

    python werkzeuge/seite.py            # eintragen und pruefen
    python werkzeuge/seite.py --pruefen  # nur sagen, was passieren wuerde
"""

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import berichte as b                                            # noqa: E402
import wert as W                                                # noqa: E402
import aktionaere as A                                          # noqa: E402
import beobachtung as BO                                        # noqa: E402
import cloud as CL                                              # noqa: E402
import mietpreise as MP                                         # noqa: E402

MARKE = "/* wertung: eingetragen */"

GRUPPEN_ALT = '  const kz=[\n    [T(\'kz_kurs\'), kursF(e.kurs,w), e.kursdatum, null],\n    [T(\'kz_marktkap\'), gross(e.marktkap_usd,\'USD\'), gross(e.marktkap,w), \'marktkap\'],\n    [T(\'kz_kgv_ttm\'), nf(e.kgv_ttm,1), T(\'kz_eps\')+\' \'+nf(inUsd(e.eps_ttm,w),2)+\' USD\', \'kgv_ttm\'],\n    [T(\'kz_kgv_q4x\'), nf(e.kgv_q4x,1), T(\'kz_letztes_q\')+\' \'+nf(inUsd(e.eps_q,w),2)+\' USD\', \'kgv_q4x\'],\n    [T(\'kz_kgv_q4x_op\'), nf(e.kgv_q4x_op,1), T(\'kz_op_q\')+\' \'+gross(e.op_q,w), \'kgv_q4x_op\'],\n    [T(\'kz_kuv\'), nf(e.kuv,1), T(\'kz_umsatz\')+\' \'+gross(e.umsatz_ttm_usd,\'USD\'), \'kuv\'],\n    [T(\'kz_umsatz_yoy\'), pf(e.umsatz_yoy), T(\'kz_letztes_q\'), null],\n    [T(\'kz_kurs3j\'), pf(e.rendite_3j,0), T(\'kz_kurs1j\')+\' \'+pf(e.rendite_1j,0), null],\n  ];\n  let kzh=\'\';\n  for(const [t,v,s,art] of kz){\n    const geht = art && erklaerung(art, k);\n    kzh += geht\n      ? `<div class="kz klickbar" tabindex="0" role="button" data-erkl="${art}"\n           title="${T(\'erkl_oeffnen\')}"><small>${t}</small><b>${v}</b><em>${s}</em></div>`\n      : `<div class="kz"><small>${t}</small><b>${v}</b><em>${s}</em></div>`;\n  }\n'

GRUPPEN_NEU = '  /* kennzahl-gruppen */\n  // Drei Gruppen statt einer Reihe. Rendite und KGV stehen in derselben\n  // Kachel, weil sie dieselbe Zahl sind - einmal als Prozentsatz im Jahr,\n  // einmal als Zahl der Jahre bis zur Amortisation. Der Kursverlauf ist keine\n  // eigene Kennzahl mehr, sondern liegt hinter dem Klick auf den Kurs.\n  const wv = WERT[k];\n  const ekWert = (wv && wv.wert!=null) ? wv.unternehmenswert - wv.nettoschulden : null;\n  const kgvText = (v)=> v==null ? \'\' : \' \\u00b7 \' + T(\'kz_kgv_kurz\') + \' \' + nf(v,1);\n  const opQ = opJeAktie(e,false), opV = opJeAktie(e,true);\n  const kgvOpV = (opV!=null && e.kurs) ? e.kurs/opV : null;\n\n  const kzGruppen=[\n    {titel:T(\'gr_preis\'), text:T(\'gr_preis_t\'), kacheln:[\n      [T(\'kz_kurs\'), kursF(e.kurs,w), e.kursdatum, \'kurs\'],\n      [T(\'kz_marktkap\'), gross(e.marktkap,w),\n       ekWert!=null\n         ? T(\'kz_wert\')+\' \'+gross(ekWert, wv.waehrung||w)+\' \\u00b7 \'+T(\'kz_wert_verh\')+\' \'+nf(e.marktkap_usd/inUsd(ekWert, wv.waehrung||w),2)\n         : (wv ? (wv.grund||\'\').split(\' - \')[0] : \'\'),\n       ekWert!=null ? \'wert\' : \'marktkap\'],\n      [T(\'kz_kuv\'), nf(e.kuv,1), T(\'kz_umsatz\')+\' \'+gross(e.umsatz_ttm_usd,\'USD\'), \'kuv\'],\n    ]},\n    {titel:T(\'gr_ertrag\'), text:T(\'gr_ertrag_t\'), kacheln:[\n      [T(\'kz_rendite_q\'),\n       e.eps_q!=null ? pf(rendite(e.eps_q*4, e.kurs),1) : \'\\u2013\',\n       (e.eps_q!=null ? nf(inUsd(e.eps_q,w),2)+\' USD \\u00d7 4\' : T(\'kz_rendite_verlust\'))\n         + kgvText(e.kgv_q4x), \'kgv_q4x\'],\n      [T(\'kz_rendite_ttm\'),\n       e.eps_ttm!=null ? pf(rendite(e.eps_ttm, e.kurs),1) : \'\\u2013\',\n       (e.eps_ttm!=null ? nf(inUsd(e.eps_ttm,w),2)+\' USD\' : T(\'kz_rendite_verlust\'))\n         + kgvText(e.kgv_ttm), \'kgv_ttm\'],\n    ], mehr:[\n      [T(\'kz_rendite_op_q\'),\n       opQ!=null ? pf(rendite(opQ*4, e.kurs),1) : \'\\u2013\',\n       (opQ!=null ? nf(inUsd(opQ,w),2)+\' USD \\u00d7 4\' : T(\'kz_rendite_verlust\'))\n         + kgvText(e.kgv_q4x_op), \'kgv_q4x_op\'],\n      [T(\'kz_rendite_op_ttm\'),\n       opV!=null ? pf(rendite(opV, e.kurs),1) : \'\\u2013\',\n       (opV!=null ? nf(inUsd(opV,w),2)+\' USD\' : T(\'kz_rendite_verlust\'))\n         + kgvText(kgvOpV), null],\n    ]},\n    {titel:T(\'gr_wachstum\'), text:T(\'gr_wachstum_t\'), kacheln:[\n      [T(\'kz_umsatz_yoy\'), pf(e.umsatz_yoy), T(\'kz_letztes_q\'), null],\n    ]},\n  ];\n\n  let kzh=\'\';\n  const baueKacheln = (liste)=>{\n    let h=\'\';\n    for(const [t,v,s,art] of liste){\n      const geht = art && erklaerung(art, k);\n      h += geht\n        ? `<div class="kz klickbar" tabindex="0" role="button" data-erkl="${art}"\n             title="${T(\'erkl_oeffnen\')}"><small>${t}</small><b>${v}</b><em>${s}</em></div>`\n        : `<div class="kz"><small>${t}</small><b>${v}</b><em>${s}</em></div>`;\n    }\n    return h;\n  };\n  for(const g of kzGruppen){\n    // Der Titel steht fuer sich, darunter die Kacheln, darunter erst der\n    // Schalter. So laeuft das Wort "mehr" nicht in die Ueberschrift, und was\n    // zusaetzlich erscheint, erscheint an der Stelle, an der man es erwartet.\n    const zusatz = g.mehr ? baueKacheln(g.mehr) : \'\';\n    kzh += `<section class="kzgruppe">\n      <h4>${g.titel}</h4>\n      <div class="kennzahlen">${baueKacheln(g.kacheln)}</div>\n      <details><summary><span class="mehr">${T(\'mehr\')}</span></summary>\n        <p>${g.text}</p>\n        ${zusatz ? `<div class="kennzahlen">${zusatz}</div>` : \'\'}\n      </details></section>`;\n  }\n  /* ende kennzahl-gruppen */\n'

RAHMEN_ALT = '  <div class="abschnitt"><div class="kennzahlen">${kzh}</div>'
RAHMEN_NEU = '  <div class="abschnitt"><div class="kzgruppen">${kzh}</div>'

CSS_MARKE = '/* kzgruppen */'
CSS = '\n/* kzgruppen */\n.kzgruppen{display:flex;flex-direction:column;gap:22px}\n.kzgruppe h4{font-family:var(--disp);font-size:15px;font-weight:600;letter-spacing:.01em;\n             margin:0 0 3px;color:var(--tinte)}\n.kzgruppe > p{margin:0 0 9px;font-size:12.5px;line-height:1.5;color:var(--gedaempft);\n              max-width:78ch}\n'



# --- Analysetexte -----------------------------------------------------------
# Je Firma ein Absatz und ein Satz "worauf zu achten ist", dazu ein Text ueber
# alle 66. Sie liegen als eigener Datenblock neben den Zahlen, damit ein Upload
# der erzeugenden Pipeline sie nicht mitnimmt und der Tageslauf sie ersetzen
# kann, ohne die Seite selbst anzufassen.
ANALYSE_HILFE = """
const analyseBlock = (k)=>{
  const a = ANALYSEN[k];
  if(!a) return '';
  return `<section class="abschnitt analyse">
    <details><summary><span class="an-titel">${T('an_titel')}</span><span class="mehr">${T('mehr')}</span></summary>
    <p class="analyse-text">${a.text}</p>
    ${a.achten ? `<p class="analyse-achten"><b>${T('an_achten')}</b> ${a.achten}</p>` : ''}
    <p class="analyse-fuss">${T('an_fuss')}</p></details>
  </section>`;
};
const gesamtBlock = ()=>{
  const g = ANALYSEN._gesamt;
  if(!g) return '';
  return `<section class="abschnitt analyse analyse-gesamt">
    <details><summary><span class="an-titel">${g.titel}</span><span class="mehr">${T('mehr')}</span></summary>
    ${g.text.split('\\n\\n').map(t=>`<p class="analyse-text">${t}</p>`).join('')}
    <p class="analyse-fuss">${T('an_fuss')}</p></details>
  </section>`;
};
"""

ANALYSE_CSS_MARKE = "/* analyse */"
ANALYSE_CSS = """
/* analyse */
.analyse h3{font-family:var(--disp);font-size:17px;font-weight:600;margin:0 0 8px}
.analyse .analyse-text{font-size:15px;line-height:1.62;margin:0 0 10px;max-width:74ch}
.analyse .analyse-achten{font-size:14px;line-height:1.55;margin:0 0 10px;max-width:74ch;
  padding:10px 13px;background:var(--flaeche2);border-left:2px solid var(--akzent)}
.analyse .analyse-fuss{font-size:11.5px;color:var(--schwach);font-family:var(--mono);margin:0}
.analyse-gesamt .analyse-text{max-width:78ch}

/* zuklappen */
.kzgruppe details, .analyse details{margin:0}
.kzgruppe summary, .analyse summary{list-style:none;cursor:pointer;display:flex;
  align-items:baseline;gap:9px;padding:6px 0 2px}
.kzgruppe details{margin-top:2px}
.kzgruppe summary::-webkit-details-marker, .analyse summary::-webkit-details-marker{display:none}
.gr-titel{font-family:var(--disp);font-size:15px;font-weight:600;color:var(--tinte)}
.an-titel{font-family:var(--disp);font-size:17px;font-weight:600;color:var(--tinte)}
.mehr{font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--schwach);border-bottom:1px solid var(--linie-stark);line-height:1.3}
summary:hover .mehr{color:var(--akzent);border-color:var(--akzent)}
summary:focus-visible{outline:2px solid var(--akzent);outline-offset:2px;border-radius:2px}
details[open] .mehr{color:var(--akzent);border-color:var(--akzent)}
details[open] summary{margin-bottom:8px}
"""

# Auf der Firmenseite hinter die Kennzahlen, auf der Uebersicht hinter das Intro.
ANALYSE_ANKER_FIRMA = '  <div class="abschnitt"><div class="kzgruppen">${kzh}</div>'
ANALYSE_ANKER_UEBER = "    <p>${T('intro')}</p>"

KOPF_STAND_ALT = ("    <div class=\"stand\">${T('stand')} ${D.stand} &middot; "
                  "${T('n_firmen')} &middot; ${T('kurse3j')}</div>")
KOPF_STAND_NEU = ("    <div class=\"stand\">${T('stand_zahlen')} ${D.stand}"
                  "${D.stand_kurse ? ` &middot; ${T('stand_kurse')} ${D.stand_kurse}` : ''}"
                  " &middot; ${T('n_firmen')} &middot; ${T('kurse3j')}</div>")


TEXTE = {
    "stand_zahlen": {
        "de": "Zahlen",
        "en": "Figures",
        "mn": "Тооны байдал",
    },
    "stand_kurse": {
        "de": "Kurse",
        "en": "Prices",
        "mn": "Ханш",
    },
    "mehr": {
        "de": "mehr",
        "en": "more",
        "mn": "дэлгэрэнгүй",
    },
    "an_titel": {
        "de": "Einordnung",
        "en": "Assessment",
        "mn": "Дүгнэлт",
    },
    "an_achten": {
        "de": "Worauf zu achten ist:",
        "en": "What to watch:",
        "mn": "Юуг анхаарах вэ:",
    },
    "an_fuss": {
        "de": "Maschinell erzeugt aus den Quartalszahlen, den rechnerisch gefundenen "
              "Auffaelligkeiten und der Bewertungsrechnung dieser Seite. Keine Anlageberatung.",
        "en": "Generated from the quarterly figures, the computed anomalies and the "
              "valuation calculation on this page. Not investment advice.",
        "mn": "Улирлын тоо, тооцоолсон онцлох зүйлс дээр үндэслэн машинаар үүсгэсэн. "
              "Хөрөнгө оруулалтын зөвлөгөө биш.",
    },
    "gr_preis": {
        "de": "Preis und Wert",
        "en": "Price and value",
        "mn": "Үнэ ба үнэ цэнэ",
    },
    "gr_preis_t": {
        "de": "Was der Markt fuer die Firma verlangt \u2014 und was dieselbe Firma wert ist, "
              "wenn man sie aus Cashflow und Investitionen rechnet statt aus dem Kurs.",
        "en": "What the market charges for the company \u2014 and what the same company is "
              "worth when calculated from cash flow and capital expenditure rather than "
              "from the share price.",
        "mn": "Зах зээл компанид ямар үнэ тавьж байгаа, мөн мөнгөн урсгалаас тооцвол "
              "ямар үнэ цэнэтэй болох.",
    },
    "gr_ertrag": {
        "de": "Was die Firma verdient",
        "en": "What the company earns",
        "mn": "Компани юу олж байна",
    },
    "gr_ertrag_t": {
        "de": "Als Rendite auf den Kaufpreis gelesen, unabhaengig von der Stueckzahl: "
              "bei einer Aktie dieselbe Zahl wie bei hundert. Daneben dieselbe Aussage als "
              "KGV, also die Zahl der Jahre. Netto enthaelt Beteiligungen, Waehrungseffekte "
              "und Einmaliges; operativ nur das Geschaeft selbst.",
        "en": "Read as a yield on the purchase price, independent of the number of shares: "
              "the same figure for one share as for a hundred. Beside it the same statement "
              "as a P/E, that is the number of years. Net includes investments, currency "
              "effects and one-offs; operating only the business itself.",
        "mn": "Худалдан авсан үнэ дээрх өгөөж болгон уншина. Хажууд нь ижил утгыг P/E "
              "буюу жилийн тоогоор. Цэвэр нь нэг удаагийн зүйлсийг агуулна, үйл "
              "ажиллагааны нь зөвхөн бизнесийг.",
    },
    "gr_wachstum": {
        "de": "Wie schnell es waechst",
        "en": "How fast it grows",
        "mn": "Хэр хурдан өсч байна",
    },
    "gr_wachstum_t": {
        "de": "Der Umsatz des letzten Quartals gegen das gleiche Quartal des Vorjahres. "
              "Er entscheidet, ob die Rendite oben in einem Jahr hoeher oder niedriger steht.",
        "en": "Revenue of the latest quarter against the same quarter a year earlier. It "
              "decides whether the yield above will be higher or lower a year from now.",
        "mn": "Сүүлийн улирлын орлого өмнөх оны мөн үетэй харьцуулбал.",
    },
    "kz_kgv_kurz": {
        "de": "KGV",
        "en": "P/E",
        "mn": "P/E",
    },
    "kurs_frage": {
        "de": "Was hat die Aktie gekostet, und wie hat sie sich bewegt?",
        "en": "What does the share cost, and how has it moved?",
        "mn": "Хувьцаа хэдэн төгрөг байсан, хэрхэн хөдөлсөн бэ?",
    },
    "kurs_s1": {
        "de": "Schlusskurs am Datenstand, von der Heimatboerse",
        "en": "Closing price at the data date, from the home exchange",
        "mn": "Өгөгдлийн огнооны хаалтын ханш",
    },
    "kurs_s2": {
        "de": "Veraenderung ueber ein Jahr",
        "en": "Change over one year",
        "mn": "Нэг жилийн өөрчлөлт",
    },
    "kurs_s3": {
        "de": "Veraenderung ueber drei Jahre",
        "en": "Change over three years",
        "mn": "Гурван жилийн өөрчлөлт",
    },
    "kurs_bedeutet": {
        "de": "Der Kurs sagt, was andere zuletzt gezahlt haben, nicht was die Firma wert "
              "ist. Die beiden Zahlen daneben sind Vergangenheit und keine Fortschreibung.",
        "en": "The price says what others last paid, not what the company is worth. The two "
              "figures beside it are the past, not a projection.",
        "mn": "Ханш нь бусад хүмүүс сүүлд хэд төлснийг хэлнэ, компанийн үнэ цэнийг биш.",
    },
    "kurs_nicht": {
        "de": "Kein Einstiegssignal. Ein Kurs, der drei Jahre gestiegen ist, sagt nichts "
              "darueber, was er im vierten tut.",
        "en": "Not an entry signal. A price that has risen for three years says nothing "
              "about what it does in the fourth.",
        "mn": "Худалдан авах дохио биш.",
    },
    "kz_wert": {
        "de": "Innerer Wert",
        "en": "Intrinsic value",
        "mn": "\u0411\u043e\u0434\u0438\u0442 \u04af\u043d\u044d \u0446\u044d\u043d\u044d",
    },
    "kz_wert_verh": {
        "de": "Kurs \u00f7 Wert",
        "en": "price \u00f7 value",
        "mn": "\u0425\u0430\u043d\u0448 \u00f7 \u04af\u043d\u044d \u0446\u044d\u043d\u044d",
    },
    "wert_frage": {
        "de": "Was ist die Firma wert, wenn man den Kurs nicht kennt?",
        "en": "What is the company worth if you do not look at the share price?",
        "mn": "\u0425\u0430\u043d\u0448\u044b\u0433 \u0445\u0430\u0440\u0430\u0445\u0433\u04af\u0439\u0433\u044d\u044d\u0440 "
              "\u043a\u043e\u043c\u043f\u0430\u043d\u0438 \u044f\u043c\u0430\u0440 \u04af\u043d\u044d\u0442\u044d\u0439 \u0432\u044d?",
    },
    "wert_s1": {
        "de": "Freier Cashflow als Ausgangspunkt: operativer Cashflow minus Investitionen, "
              "aus den Jahresabschluessen",
        "en": "Free cash flow as the starting point: operating cash flow minus capital "
              "expenditure, from the annual filings",
        "mn": "\u0427\u04e9\u043b\u04e9\u04e9\u0442 \u043c\u04e9\u043d\u0433\u04e9\u043d \u0443\u0440\u0441\u0433\u0430\u043b: "
              "\u04af\u0439\u043b \u0430\u0436\u0438\u043b\u043b\u0430\u0433\u0430\u0430\u043d\u044b \u0443\u0440\u0441\u0433\u0430\u043b "
              "\u0445\u0430\u0441\u0430\u0445 \u043a\u0430\u043f\u0438\u0442\u0430\u043b \u0437\u0430\u0440\u0434\u0430\u043b",
    },
    "wert_s2": {
        "de": "Zehn Jahre fortgeschrieben, das Anfangswachstum klingt auf drei Prozent ab",
        "en": "Projected ten years, the initial growth fading to three per cent",
        "mn": "\u0410\u0440\u0432\u0430\u043d \u0436\u0438\u043b\u044d\u044d\u0440 \u0442\u04e9\u0441\u04e9\u04e9\u043b\u0436, "
              "\u04e9\u0441\u04e9\u043b\u0442 \u0433\u0443\u0440\u0432\u0430\u043d \u0445\u0443\u0432\u044c \u0440\u0443\u0443 \u0431\u0443\u0443\u0440\u043d\u0430",
    },
    "wert_s3": {
        "de": "Abgezinst mit zehn Prozent, dazu der Endwert fuer die Zeit danach",
        "en": "Discounted at ten per cent, plus the terminal value for everything after",
        "mn": "\u0410\u0440\u0432\u0430\u043d \u0445\u0443\u0432\u0438\u0430\u0440 \u0445\u04af\u04af\u0433\u044d\u044d\u0440 "
              "\u0445\u04e9\u0440\u0432\u04af\u04af\u043b\u0436, \u0434\u044d\u044d\u0440 \u043d\u044c \u044d\u0446\u0441\u0438\u0439\u043d \u04af\u043d\u044d \u0446\u044d\u043d\u044d",
    },
    "wert_s4": {
        "de": "Nettoschulden abgezogen, durch die Aktienzahl geteilt",
        "en": "Net debt deducted, divided by the share count",
        "mn": "\u0426\u044d\u0432\u044d\u0440 \u04e9\u0440\u0438\u0439\u0433 \u0445\u0430\u0441\u0430\u0436, "
              "\u0445\u0443\u0432\u044c\u0446\u0430\u0430\u043d\u044b \u0442\u043e\u043e\u043d\u0434 \u0445\u0443\u0432\u0430\u0430\u043d\u0430",
    },
    "wert_bedeutet": {
        "de": "Der Markt zahlt das {x}-fache dessen, was diese Rechnung ergibt. Ueber "
              "eins heisst: teurer als die Rechnung, unter eins: billiger. {y} Prozent "
              "des Ergebnisses stecken im Endwert, also in der Annahme ueber Jahr elf "
              "und danach.",
        "en": "The market pays {x} times what this calculation produces. Above one means "
              "dearer than the calculation, below one cheaper. {y} per cent of the result "
              "sits in the terminal value, that is in the assumption about year eleven "
              "and beyond.",
        "mn": "\u0417\u0430\u0445 \u0437\u044d\u044d\u043b \u044d\u043d\u044d \u0442\u043e\u043e\u0446\u043e\u043e\u043d\u043e\u043e\u0441 "
              "{x} \u0434\u0430\u0445\u0438\u043d \u0438\u0445 \u0442\u04e9\u043b\u0436 \u0431\u0430\u0439\u043d\u0430. "
              "\u04ae\u0440 \u0434\u04af\u043d\u0433\u0438\u0439\u043d {y} \u0445\u0443\u0432\u044c \u043d\u044c "
              "\u044d\u0446\u0441\u0438\u0439\u043d \u04af\u043d\u044d \u0446\u044d\u043d\u044d\u0434 \u0431\u0430\u0439\u043d\u0430.",
    },
    "wert_nicht": {
        "de": "Keine Prognose und kein Kursziel. Der Abzinssatz ist gesetzt, nicht "
              "gemessen: Ein Lehrbuch-WACC zoege sein Beta aus der Kursreihe, dann haenge "
              "der angeblich kursunabhaengige Wert wieder am Kurs. Wer die Huerde auf acht "
              "oder zwoelf Prozent stellt, bekommt eine deutlich andere Zahl.",
        "en": "Not a forecast and not a price target. The discount rate is set, not "
              "measured: a textbook WACC would take its beta from the price series, and "
              "then the supposedly price-independent value would hang on the price again. "
              "Set the hurdle at eight or twelve per cent and the number changes markedly.",
        "mn": "\u0422\u0430\u0430\u043c\u0430\u0433\u043b\u0430\u043b \u0431\u0438\u0448, "
              "\u0437\u043e\u0440\u0438\u043b\u0442\u043e\u0442 \u0445\u0430\u043d\u0448 \u0431\u0438\u0448. "
              "\u0425\u04af\u04af\u0433\u0438\u0439\u043d \u0442\u04af\u0432\u0448\u0438\u043d \u043d\u044c "
              "\u0445\u044d\u043c\u0436\u0438\u0433\u0434\u0441\u044d\u043d \u0431\u0438\u0448, \u0442\u043e\u0433\u0442\u043e\u043e\u0441\u043e\u043d.",
    },
    "wert_guthaben": {
        "de": "Nettoguthaben: mehr Geld als Schulden, deshalb addiert",
        "en": "Net cash: more money than debt, therefore added",
        "mn": "Цэвэр бэлэн мөнгө: өрөөс их тул нэмнэ",
    },
    "wert_schulden": {
        "de": "Nettoschulden: mehr Schulden als Geld, deshalb abgezogen",
        "en": "Net debt: more debt than money, therefore deducted",
        "mn": "Цэвэр өр: бэлэн мөнгөнөөс их тул хасна",
    },
    "kz_rendite_q": {
        "de": "Gewinnrendite netto, letztes Quartal",
        "en": "Earnings yield, net, latest quarter",
        "mn": "Цэвэр ашгийн өгөөж, сүүлийн улирал",
    },
    "kz_rendite_ttm": {
        "de": "Gewinnrendite netto, vier Quartale",
        "en": "Earnings yield, net, four quarters",
        "mn": "Цэвэр ашгийн өгөөж, дөрвөн улирал",
    },
    "kz_rendite_op_q": {
        "de": "Gewinnrendite operativ, letztes Quartal",
        "en": "Earnings yield, operating, latest quarter",
        "mn": "Үйл ажиллагааны өгөөж, сүүлийн улирал",
    },
    "kz_rendite_op_ttm": {
        "de": "Gewinnrendite operativ, vier Quartale",
        "en": "Earnings yield, operating, four quarters",
        "mn": "Үйл ажиллагааны өгөөж, дөрвөн улирал",
    },
    "kz_rendite_q_sub": {
        "de": "Nettogewinn je Aktie {x} × 4, geteilt durch den Kurs",
        "en": "net profit per share {x} × 4, divided by the price",
        "mn": "нэгж хувьцааны цэвэр ашиг {x} × 4, ханшид хуваасан",
    },
    "kz_rendite_ttm_sub": {
        "de": "Nettogewinn je Aktie {x}, geteilt durch den Kurs",
        "en": "net profit per share {x}, divided by the price",
        "mn": "нэгж хувьцааны цэвэр ашиг {x}, ханшид хуваасан",
    },
    "kz_rendite_op_q_sub": {
        "de": "operatives Ergebnis je Aktie {x} × 4, geteilt durch den Kurs",
        "en": "operating profit per share {x} × 4, divided by the price",
        "mn": "нэгж хувьцааны үйл ажиллагааны ашиг {x} × 4, ханшид хуваасан",
    },
    "kz_rendite_op_ttm_sub": {
        "de": "operatives Ergebnis je Aktie {x}, geteilt durch den Kurs",
        "en": "operating profit per share {x}, divided by the price",
        "mn": "нэгж хувьцааны үйл ажиллагааны ашиг {x}, ханшид хуваасан",
    },
    "kz_rendite_verlust": {
        "de": "Verlust, keine Rendite",
        "en": "loss, no yield",
        "mn": "алдагдалтай тул өгөөжгүй",
    },
    "wert_leer": {
        "de": "nicht berechenbar",
        "en": "not calculable",
        "mn": "\u0442\u043e\u043e\u0446\u043e\u043e\u043b\u043e\u0445 \u0431\u043e\u043b\u043e\u043c\u0436\u0433\u04af\u0439",
    },
}

# --- 0. Rechenhilfe fuer die Gewinnrendite ---------------------------------
# Der Kehrwert des KGV, aber als Rendite gelesen: Wieviel Prozent des
# eingesetzten Kurses verdient die Firma im Jahr? Das laesst sich unmittelbar
# gegen eine Anleiherendite halten und gegen die zehn Prozent, mit denen der
# innere Wert abgezinst wird. Ein Verlust ergibt eine negative Rendite - die
# wird gezeigt, nicht versteckt, denn sie ist eine richtige Aussage.
HILFEN = """
const rendite = (eps, kurs)=> (eps==null || !kurs) ? null : eps/kurs*100;
// Operatives Ergebnis je Aktie. Der Nettogewinn traegt Beteiligungs-
// bewertungen, Waehrungseffekte und Einmaliges mit; das operative Ergebnis
// ist das, was das Geschaeft selbst abwirft. Beide Renditen nebeneinander
// zeigen, wie viel davon aus dem laufenden Betrieb kommt.
const opJeAktie = (e, vier)=>{
  const q=e.quartale, n=e.aktien_zahl;
  if(!n || !q || !q.length) return null;
  if(!vier) return q[0].operativ==null ? null : q[0].operativ/n;
  if(q.length<4) return null;
  let s=0;
  for(const z of q.slice(0,4)){ if(z.operativ==null) return null; s+=z.operativ; }
  return s/n;
};
"""

# --- 1. Kennzahlkachel ------------------------------------------------------
UMSATZ_ALT = "    [T('kz_umsatz_yoy'), pf(e.umsatz_yoy), T('kz_letztes_q'), null],\n"
UMSATZ_NEU = ("    [T('kz_rendite_q'),\n"
              "     e.eps_q!=null ? pf(rendite(e.eps_q*4, e.kurs),1) : '\\u2013',\n"
              "     e.eps_q!=null\n"
              "       ? T('kz_rendite_q_sub').split('{x}').join(nf(e.eps_q,2)+' '+w)\n"
              "       : T('kz_rendite_verlust'), null],\n"
              "    [T('kz_rendite_ttm'),\n"
              "     e.eps_ttm!=null ? pf(rendite(e.eps_ttm, e.kurs),1) : '\\u2013',\n"
              "     e.eps_ttm!=null\n"
              "       ? T('kz_rendite_ttm_sub').split('{x}').join(nf(e.eps_ttm,2)+' '+w)\n"
              "       : T('kz_rendite_verlust'), null],\n"
              "    [T('kz_rendite_op_q'),\n"
              "     opJeAktie(e,false)!=null ? pf(rendite(opJeAktie(e,false)*4, e.kurs),1) : '\\u2013',\n"
              "     opJeAktie(e,false)!=null\n"
              "       ? T('kz_rendite_op_q_sub').split('{x}').join(nf(opJeAktie(e,false),2)+' '+w)\n"
              "       : T('kz_rendite_verlust'), null],\n"
              "    [T('kz_rendite_op_ttm'),\n"
              "     opJeAktie(e,true)!=null ? pf(rendite(opJeAktie(e,true), e.kurs),1) : '\\u2013',\n"
              "     opJeAktie(e,true)!=null\n"
              "       ? T('kz_rendite_op_ttm_sub').split('{x}').join(nf(opJeAktie(e,true),2)+' '+w)\n"
              "       : T('kz_rendite_verlust'), null],\n")

KACHEL_ALT = "    [T('kz_kurs'), kursF(e.kurs,w), e.kursdatum, null],\n"
KACHEL_NEU = ("    [T('kz_wert'),\n"
              "     WERT[k] && WERT[k].wert!=null ? kursF(WERT[k].wert, WERT[k].waehrung||w) : '\\u2013',\n"
              "     WERT[k] && WERT[k].wert!=null\n"
              "       ? T('kz_wert_verh')+' '+nf(e.kurs/WERT[k].wert,2)\n"
              "       : (WERT[k] ? (WERT[k].grund||'').split(' - ')[0] : T('wert_leer')),\n"
              "     WERT[k] && WERT[k].wert!=null ? 'wert' : null],\n")

# --- 2. Rechenweg hinter dem Klick -----------------------------------------
ERKL = """  else if(art==='kurs'){
    // Der Kursverlauf war eine eigene Kachel und hat dort Platz beansprucht,
    // ohne eine Kennzahl zu sein. Er gehoert zum Kurs, also hierher.
    titel=T('kz_kurs'); frage=T('kurs_frage');
    schritte=[
      {text:T('kurs_s1'), rechnung:kursF(e.kurs,w), zusatz:e.kursdatum+' \\u00b7 '+e.symbol+' \\u00b7 '+e.boerse},
      {text:T('kurs_s2'), rechnung:pf(e.rendite_1j,0)},
      {text:T('kurs_s3'), rechnung:pf(e.rendite_3j,0)}];
    ergebnis=kursF(e.kurs,w);
    bedeutet=T('kurs_bedeutet');
    nicht=T('kurs_nicht');
  }
  else if(art==='wert'){
    const v=WERT[k];
    if(!v || v.wert==null) return null;
    const wv=v.waehrung||w;
    titel=T('kz_wert'); frage=T('wert_frage');
    schritte=[
      {text:T('wert_s1'), rechnung:`${gross(v.fcf_basis,wv)}`,
       zusatz:Object.keys(v.fcf||{}).sort().map(j=>j+': '+gross(v.fcf[j],wv)).join('   ')},
      {text:T('wert_s2'), rechnung:`${pf(100*v.wachstum,1)}  \\u2192  ${pf(3,0)}`},
      {text:T('wert_s3'), rechnung:`${gross(v.unternehmenswert,wv)}`},
      {text:T('wert_s4'),
       // Klammern, weil ohne sie Punkt vor Strich gilt und die Zeile etwas
       // anderes behauptet als die Rechnung. Und bei Nettoguthaben wird
       // addiert statt zweimal minus zu schreiben.
       rechnung:`(${gross(v.unternehmenswert,wv)}  ${v.nettoschulden<0?'+':'\\u2212'}  ${gross(Math.abs(v.nettoschulden),wv)})  \\u00f7  ${nf(v.aktien/1e6,0)} Mio  =  ${kursF(v.wert,wv)}`,
       zusatz:v.nettoschulden<0?T('wert_guthaben'):T('wert_schulden')}];
    ergebnis=kursF(v.wert,wv);
    bedeutet=T('wert_bedeutet').split('{x}').join(nf(e.kurs/v.wert,2))
             .split('{y}').join(nf(100*v.endwertanteil,0));
    nicht=T('wert_nicht');
  }
"""


# --- Werke der Speicherhersteller -------------------------------------------
# Bei SK hynix, Samsung und Micron steht unter der Einordnung eine Liste der
# Fabriken: jede Zeile aufklappbar, darin Stand, Einordnung und Herkunft der
# Zahl. Die Daten liegen in fabriken.json im Repository, wie die Analysetexte,
# damit der Tageslauf sie jedes Mal neu eintraegt und sie nicht mit einem
# Upload der erzeugenden Pipeline verschwinden.
FABRIK_HILFE = """
const fabrikBlock = (k)=>{
  const f = FABRIKEN[k];
  if(!f || !f.werke) return '';
  const werke = f.werke.map(w=>`<details class="fab fab-${w.status}">
      <summary title="${T('fab_st_'+w.status)}">
        <span class="fab-name">${w.name}</span>
        <span class="fab-ort">${w.ort}</span>
        <span class="fab-prod">${w.produkt.map(p=>`<i class="fab-pill fp-${p[0]}">${p[1]}</i>`).join('')}</span>
        <span class="fab-zahl">${w.wafer}</span>
        <span class="fab-termin">${w.termin}</span>
      </summary>
      <div class="fab-mehr">
        <p class="fab-stand">${T('fab_st_'+w.status)} &middot; ${w.stand}</p>
        <p>${w.text}</p>
        ${w.link ? `<p><a href="${w.link[1]}" target="_blank" rel="noopener">${w.link[0]} &rarr;</a></p>` : ''}
        <p class="fab-herkunft">${T('fab_herkunft')}: ${w.herkunft}</p>
      </div>
    </details>`).join('');
  const nachbarn = (f.nachbarn||[]).filter(n=>F[n])
    .map(n=>`<a href="#/${L}/${n}">${F[n].name}</a>`).join(' &middot; ');
  return `<section class="abschnitt fabriken">
    <h3 class="an-titel">${T('fab_titel')}</h3>
    <p class="fab-kopf">${f.kopf}</p>
    <p class="fab-these">${f.these}</p>
    <div class="fab-legende"><span>${T('fab_werk')}</span><span>${T('fab_ort')}</span>
      <span>${T('fab_produkt')}</span><span class="fab-zahl">${T('fab_wafer')}</span><span>${T('fab_termin')}</span></div>
    <div class="fab-liste">${werke}</div>
    <p class="fab-zeichen"><i class="fab-p fab-lauft"></i>${T('fab_st_lauft')}
      <i class="fab-p fab-bau"></i>${T('fab_st_bau')}
      <i class="fab-p fab-plan"></i>${T('fab_st_plan')}
      <span>&middot; ${T('fab_hinweis')}</span></p>
    <p class="fab-fuss">${nachbarn ? T('fab_nachbarn')+' '+nachbarn+' &middot; ' : ''}<a
      href="${FABRIKEN._seite}" target="_blank" rel="noopener">${T('fab_ganze')} &rarr;</a>
      &middot; ${T('fab_stand_am')} ${FABRIKEN._stand}</p>
  </section>`;
};
"""

FABRIK_CSS = """
.fabriken .an-titel{margin:0 0 6px}
.fabriken .fab-kopf{font-family:var(--mono);font-size:12.5px;color:var(--tinte);margin:0 0 6px}
.fabriken .fab-these{font-size:14.5px;line-height:1.55;color:var(--gedaempft);margin:0 0 14px;max-width:74ch}
.fab-legende, .fab summary{display:grid;gap:10px;align-items:baseline;
  grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) minmax(0,1.4fr) minmax(0,1fr) minmax(0,1.2fr)}
.fab-legende{font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--schwach);padding:0 12px 6px;border-bottom:1px solid var(--linie-stark)}
.fab{border-bottom:1px solid var(--linie)}
.fab summary{list-style:none;cursor:pointer;padding:10px 12px}
.fab summary::-webkit-details-marker{display:none}
.fab summary:hover, .fab[open] summary{background:var(--flaeche2)}
.fab summary:focus-visible{outline:2px solid var(--akzent);outline-offset:-2px}
.fab-name{font-family:var(--disp);font-weight:600;font-size:15px;color:var(--tinte);
  position:relative;padding-left:15px}
.fab-name::before, .fab-p{content:"";position:absolute;left:0;top:.42em;width:8px;height:8px;
  border-radius:50%;box-sizing:border-box;background:var(--neutral)}
.fab-p{position:static;display:inline-block;margin:0 5px 0 12px;vertical-align:baseline}
.fab-p:first-child{margin-left:0}
.fab-lauft .fab-name::before, .fab-p.fab-lauft{background:var(--gut)}
.fab-bau .fab-name::before, .fab-p.fab-bau{background:var(--bin4)}
.fab-plan .fab-name::before, .fab-p.fab-plan{background:transparent;border:1.5px solid var(--gedaempft)}
.fab-ort, .fab-termin{font-size:13px;color:var(--gedaempft)}
.fab-zahl{font-family:var(--mono);font-size:13px;color:var(--tinte);text-align:right}
.fab-legende .fab-zahl{font-size:10.5px;color:var(--schwach)}
.fab-pill{font-style:normal;font-family:var(--mono);font-size:10.5px;padding:1px 6px;
  margin:0 4px 2px 0;display:inline-block;border:1px solid var(--linie-stark);color:var(--gedaempft)}
.fp-hbm{border-color:var(--akzent);color:var(--akzent)}
.fp-dram{border-color:var(--bin1);color:var(--bin1)}
.fp-logik{border-style:dashed}
.fab-mehr{padding:4px 12px 14px 27px;max-width:80ch}
.fab-mehr p{font-size:14px;line-height:1.55;margin:0 0 8px}
.fab-mehr .fab-stand{font-family:var(--mono);font-size:12px;color:var(--gedaempft)}
.fab-mehr .fab-herkunft{font-family:var(--mono);font-size:11.5px;color:var(--schwach);margin:0}
.fab-mehr a, .fab-fuss a{color:var(--akzent)}
.fab-zeichen{font-size:12px;color:var(--gedaempft);margin:10px 0 0}
.fab-fuss{font-size:12.5px;color:var(--gedaempft);margin:6px 0 0}
@media (max-width:700px){
  .fab-legende{display:none}
  .fab summary{grid-template-columns:minmax(0,1fr) auto;row-gap:3px}
  .fab-zahl{grid-row:1;grid-column:2}
  .fab-ort, .fab-prod, .fab-termin{grid-column:1 / -1;padding-left:15px}
  .fab-mehr{padding-left:15px}
}
"""

FAB_TEXTE = {
    "fab_titel": {"de": "Die Fabriken", "en": "The fabs"},
    "fab_werk": {"de": "Werk", "en": "Fab"},
    "fab_ort": {"de": "Ort", "en": "Location"},
    "fab_produkt": {"de": "Produkt", "en": "Product"},
    "fab_wafer": {"de": "Wafer/Monat", "en": "Wafers/month"},
    "fab_termin": {"de": "Termin", "en": "Timing"},
    "fab_st_lauft": {"de": "laeuft", "en": "running"},
    "fab_st_bau": {"de": "im Bau oder Umbau", "en": "under construction or conversion"},
    "fab_st_plan": {"de": "geplant", "en": "planned"},
    "fab_hinweis": {"de": "Werk anklicken fuer Einzelheiten", "en": "click a fab for details"},
    "fab_herkunft": {"de": "Herkunft der Zahl", "en": "Source of the figure"},
    "fab_nachbarn": {"de": "Konkurrenz:", "en": "Competitors:"},
    "fab_ganze": {"de": "Alle Werke und die Hochrechnung", "en": "All fabs and the projection"},
    "fab_stand_am": {"de": "Stand", "en": "as of"},
}


# Verbund mit den beiden Schwesterseiten: Use-Case-Board und Supply Atlas.
# Die Zuordnung Firma -> Use Cases und Firma -> Betreiber im Atlas steht an
# einer Stelle, in deployments.json des Use-Case-Boards. Die Seite holt sie
# zur Laufzeit; faellt der Abruf aus, verschwindet der Block still.
VERBUND_HILFE = """
const VERBUND_URL = 'https://mendeltem.github.io/ai_use_cases_overview/deployments.json';
const VERBUND_BOARD = 'https://mendeltem.github.io/ai_use_cases_overview/';
const VERBUND_ATLAS = 'https://mendeltem.github.io/Supply_Atlas3D/';
let verbundDaten = null, verbundWiki = null, verbundLauf = null;
const verbundFuellen = ()=>{
  if(!verbundLauf) verbundLauf = fetch(VERBUND_URL).then(r=>r.ok?r.json():null)
    .then(d=>{ verbundDaten = d && d.companies; verbundWiki = d && d.wiki; }).catch(()=>{});
  verbundLauf.then(()=>{
    document.querySelectorAll('.verbund[data-k]').forEach(el=>{
      const k = el.dataset.k, c = verbundDaten;
      if(!c){ el.remove(); return; }
      const ucs = Object.keys(c.use_cases||{}).filter(s=>c.use_cases[s].includes(k));
      const atlas = !!((c.operators && c.operators[k]) || (c.relations && c.relations[k]));
      const w = verbundWiki, wps = (w && w.companies && w.companies[k]) || [];
      if(!ucs.length && !atlas && !wps.length){ el.remove(); return; }
      const sp = L==='de' ? 'de' : 'en';
      const name = (s)=> (c.cards && c.cards[s] && c.cards[s][sp]) || s;
      el.innerHTML = `<h4>${T('vb_titel')}</h4>`
        + (atlas ? `<a class="vb-globus" href="${VERBUND_ATLAS}?company=${k}" target="_blank" rel="noopener">&#127757; ${T('vb_atlas')}</a>` : '')
        + (ucs.length ? `<p class="vb-uc"><span>${T('vb_uc')}</span>${ucs.map(s=>`<a href="${VERBUND_BOARD}#uc=${s}" target="_blank" rel="noopener">${name(s)}</a>`).join('')}</p>` : '')
        + (wps.length ? `<p class="vb-uc"><span>${T('vb_wiki')}</span>${wps.map(p=>{ const e = (w.entries||{})[p]; return `<a href="${w.base}${p}" target="_blank" rel="noopener">${e ? (sp==='de' ? e.de : e.en) : p}</a>`; }).join('')}</p>` : '');
      el.removeAttribute('data-k');
    });
  });
};
const verbundBlock = (k)=>{ setTimeout(verbundFuellen, 0); return `<section class="verbund" data-k="${k}"></section>`; };
"""

VERBUND_CSS = """
.verbund{margin:18px 0 6px;padding:12px 14px;border:1px solid var(--linie,#d9dde3);border-radius:10px}
.verbund:empty{display:none}
.verbund h4{margin:0 0 8px;font-size:13px;letter-spacing:.04em}
.verbund .vb-globus{display:inline-block;margin:0 0 8px;padding:5px 10px;border-radius:7px;font-weight:600;text-decoration:none;border:1px solid currentColor}
.verbund .vb-uc{margin:0;line-height:2}
.verbund .vb-uc span{margin-right:6px;opacity:.75}
.verbund .vb-uc a{display:inline-block;margin:0 6px 4px 0;padding:2px 9px;border-radius:12px;border:1px solid var(--linie,#d9dde3);text-decoration:none;font-size:12.5px}
.verbund a{color:var(--akzent,#A81E62)}
.verbund a:hover{border-color:var(--akzent,#A81E62)}
"""

# Auf der Uebersicht: neben der Bruecken-Karte zum Use-Case-Board auch die
# Ausbau-Seite (ausbau.html, in der Sprache der Seite), der Globus und das Wiki. Steht zwischen Marken und wird bei jedem Lauf ersetzt.
SCHWESTER_ANKER = """      <span class="g">${T('br_g')}</span>
    </a>
"""
SCHWESTER_AUF, SCHWESTER_ZU = "    <!-- schwester -->\n", "    <!-- ende schwester -->\n"
SCHWESTER = """    <p class="vb-schwester">
      <a href="https://mendeltem.github.io/nvidia-roadmap/ki-ziele.html" target="_blank" rel="noopener">&#127919; ${T('vb_s_ziele')}</a>
      <a href="ausbau.html#${L==='de'?'de':'en'}">&#127959; ${T('vb_s_ausbau')}</a>
      <a href="roboter.html#${L==='de'?'de':'en'}">&#129302; ${T('vb_s_roboter')}</a>
      <a href="https://mendeltem.github.io/Supply_Atlas3D/" target="_blank" rel="noopener">&#127757; ${T('vb_s_atlas')}</a>
      <a href="https://github.com/mendeltem/blackbeard_wikki" target="_blank" rel="noopener">&#128218; ${T('vb_s_wiki')}</a>
    </p>
"""
SCHWESTER_CSS = """
.vb-schwester{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px;margin:2px 0 0}
.vb-schwester a{padding:5px 11px;border:1px solid var(--linie,#d9dde3);border-radius:8px;text-decoration:none;font-size:13px;font-weight:600;color:var(--akzent,#A81E62);background:var(--flaeche,#fff)}
.vb-schwester a:hover{border-color:var(--akzent,#A81E62)}
"""

VB_TEXTE = {
    "vb_titel": {"de": "Verbunden mit", "en": "Connected to", "mn": "Холбогдсон"},
    "vb_atlas": {"de": "Standorte auf dem Globus (Supply Atlas)", "en": "Sites on the globe (Supply Atlas)", "mn": "Бөмбөрцөг дээрх байршил (Supply Atlas)"},
    "vb_uc": {"de": "Use Cases:", "en": "Use cases:", "mn": "Хэрэглээ:"},
    "vb_wiki": {"de": "Hintergrund im Wiki:", "en": "Background in the wiki:", "mn": "Вики:"},
    "vb_s_atlas": {"de": "Standorte auf dem Globus (Supply Atlas)", "en": "Sites on the globe (Supply Atlas)", "mn": "Бөмбөрцөг дээрх байршил (Supply Atlas)"},
    "vb_s_wiki": {"de": "Hintergrund-Wiki (Mechanismen, Befunde)", "en": "Background wiki (mechanisms, findings)", "mn": "Суурь вики"},
    "vb_s_ausbau": {"de": "KI-Ausbau nach Sektoren (mit Weltkugel)", "en": "AI buildout by sector (with globe)", "mn": "AI бүтээн байгуулалт салбараар"},
    "vb_s_roboter": {"de": "Was Roboter können (3D-Pyramide)", "en": "What robots can do (3D pyramid)", "mn": "Роботууд юу хийж чадах вэ (3D пирамид)"},
    "vb_s_ziele": {"de": "KI-Ziele: Technologiebaum", "en": "AI goals: tech tree (in German)", "mn": "AI-ийн зорилтууд: технологийн мод (герман хэлээр)"},
}


def _stil(s, kennung, css):
    """Einen Stilblock setzen oder ersetzen.

    Wie bei den Kacheln und der Analysehilfe: Nur einfuegen heisst, dass eine
    einmal veroeffentlichte Fassung nie wieder korrigiert wird. Genau daran
    fehlte auf der Seite das Zuklapp-CSS - der Browser zeigte weiter sein
    eigenes Dreieck und das Wort "mehr" klebte am Titel.
    """
    auf, zu = "/* %s: anfang */\n" % kennung, "/* %s: ende */\n" % kennung
    neu = auf + css.strip() + "\n" + zu
    if auf in s:
        return re.sub(re.escape(auf) + ".*?" + re.escape(zu), lambda _: neu, s,
                      count=1, flags=re.S), "ersetzt"
    anker = ".kz{background:var(--flaeche);padding:12px 13px}"
    return s.replace(anker, anker + "\n" + neu, 1), "eingefuegt"


def _block(s, name, anker, inhalt):
    """Einen Abschnitt zwischen zwei Marken setzen oder ersetzen.

    Beim ersten Lauf wird er hinter den Anker gesetzt, bei jedem weiteren
    ersetzt. Ohne das Ersetzen bleibt eine alte Fassung stehen, sobald sie
    einmal im Repository liegt - genau der Fall, in dem auf der Seite ein
    Platzhalter statt einer Zahl erscheint.
    """
    auf, zu = "    /* %s */\n" % name, "    /* ende %s */\n" % name
    neu = auf + inhalt + zu
    if auf in s:
        return re.sub(re.escape(auf) + ".*?" + re.escape(zu), lambda _: neu, s,
                      count=1, flags=re.S), "ersetzt"
    if anker not in s:
        sys.exit("Ankerstelle fuer %s nicht gefunden - die Seite hat sich geaendert." % name)
    return s.replace(anker, anker + neu, 1), "eingefuegt"


def eintragen(pruefen=False):
    pfad = os.path.join(b.WURZEL, "nvidia-oekosystem.html")
    s = open(pfad, encoding="utf-8").read()
    daten = json.load(open(b._pfad("wert.json"), encoding="utf-8"))
    mit = sum(1 for v in daten.values() if v.get("wert") is not None)
    schritte = []

    # Datenblock: ersetzen wenn da, sonst hinter den letzten JSON-Block setzen.
    block = '<script id="wertung" type="application/json">%s</script>' % json.dumps(
        daten, ensure_ascii=False, separators=(",", ":"))
    if 'id="wertung"' in s:
        s = re.sub(r'<script id="wertung" type="application/json">.*?</script>',
                   lambda _: block, s, count=1, flags=re.S)
        schritte.append("Datenblock ersetzt")
    else:
        anker = re.search(r'(<script id="operativ" type="application/json">.*?</script>\n)', s, re.S)
        s = s[:anker.end()] + block + "\n" + s[anker.end():]
        schritte.append("Datenblock eingefuegt")

    if "const WERT" not in s:
        s = s.replace("const OP = JSON.parse(document.getElementById('operativ').textContent);",
                      "const OP = JSON.parse(document.getElementById('operativ').textContent);\n"
                      "const WERT = JSON.parse(document.getElementById('wertung').textContent);", 1)
        schritte.append("WERT verdrahtet")

    # Analysetexte als eigener Datenblock, bei jedem Lauf ersetzt.
    import io
    # Erst im Repository nachsehen, dann im Datenordner. Die Texte sind
    # geschriebene Arbeit und sollen nicht verloren gehen, wenn der
    # Datenordner geleert wird.
    pfad_an = os.path.join(b.WURZEL, "analysen.json")
    if not os.path.exists(pfad_an):
        pfad_an = b._pfad("analysen.json")
    if os.path.exists(pfad_an):
        an = json.load(open(pfad_an, encoding="utf-8"))
        block_an = ('<script id="analysen" type="application/json">%s</script>'
                    % json.dumps(an, ensure_ascii=False, separators=(",", ":")))
        if 'id="analysen"' in s:
            s = re.sub(r'<script id="analysen" type="application/json">.*?</script>',
                       lambda _: block_an, s, count=1, flags=re.S)
            schritte.append("Analyseblock ersetzt (%d Firmen)" % (len(an) - 1))
        else:
            m2 = re.search(r'(<script id="wertung" type="application/json">.*?</script>\n?)', s, re.S)
            s = s[:m2.end()] + block_an + "\n" + s[m2.end():]
            schritte.append("Analyseblock eingefuegt (%d Firmen)" % (len(an) - 1))
        if "const ANALYSEN" not in s:
            s = s.replace("const WERT = JSON.parse(document.getElementById('wertung').textContent);",
                          "const WERT = JSON.parse(document.getElementById('wertung').textContent);\n"
                          "const ANALYSEN = JSON.parse(document.getElementById('analysen').textContent);", 1)
        # Zwischen Marken und bei jedem Lauf ersetzt. Nur einfuegen hiesse,
        # dass eine einmal veroeffentlichte Fassung nie wieder korrigiert wird -
        # derselbe Fehler wie zuvor bei den Kacheln.
        h_auf, h_zu = "/* analyse-hilfe */\n", "/* ende analyse-hilfe */\n"
        neu_hilfe = h_auf + ANALYSE_HILFE.strip() + "\n" + h_zu
        if h_auf in s:
            s = re.sub(re.escape(h_auf) + ".*?" + re.escape(h_zu),
                       lambda _: neu_hilfe, s, count=1, flags=re.S)
            schritte.append("Analysehilfe ersetzt")
        else:
            # Eine aeltere, noch unmarkierte Fassung zuerst entfernen. Bleibt sie
            # stehen, ist analyseBlock zweimal deklariert - und Javascript bricht
            # bei einer doppelten Deklaration die ganze Datei ab, die Seite bleibt
            # leer. Ein Fehler, den man nur im Browser sieht, nicht im Diff.
            vorher = s
            s = re.sub(r"const analyseBlock = \(k\)=>\{.*?\n\};\n"
                       r"const gesamtBlock = \(\)=>\{.*?\n\};\n",
                       "", s, count=1, flags=re.S)
            if s != vorher:
                schritte.append("alte Analysehilfe entfernt")
            s = s.replace("const rendite = ", neu_hilfe + "const rendite = ", 1)
            schritte.append("Analysehilfe eingefuegt")
        if "${analyseBlock(k)}" not in s and ANALYSE_ANKER_FIRMA in s:
            s = s.replace(ANALYSE_ANKER_FIRMA, ANALYSE_ANKER_FIRMA + "${analyseBlock(k)}", 1)
            schritte.append("Analyse auf der Firmenseite verdrahtet")
        if "${gesamtBlock()}" not in s and ANALYSE_ANKER_UEBER in s:
            s = s.replace(ANALYSE_ANKER_UEBER, ANALYSE_ANKER_UEBER + "\n    ${gesamtBlock()}", 1)
            schritte.append("Gesamttext auf der Uebersicht verdrahtet")
        s, meldung = _stil(s, "analyse", ANALYSE_CSS)
        schritte.append("Analyse-CSS " + meldung)

    # Werke der Speicherhersteller: gleiches Muster wie die Analysetexte -
    # Datenblock, Hilfsfunktion und Stil zwischen Marken, bei jedem Lauf ersetzt.
    pfad_fab = os.path.join(b.WURZEL, "fabriken.json")
    if os.path.exists(pfad_fab) and "${analyseBlock(k)}" in s:
        fab = json.load(open(pfad_fab, encoding="utf-8"))
        block_fab = ('<script id="fabriken" type="application/json">%s</script>'
                     % json.dumps(fab, ensure_ascii=False, separators=(",", ":")))
        if 'id="fabriken"' in s:
            s = re.sub(r'<script id="fabriken" type="application/json">.*?</script>',
                       lambda _: block_fab, s, count=1, flags=re.S)
            schritte.append("Fabrikblock ersetzt")
        else:
            m3 = re.search(r'(<script id="wertung" type="application/json">.*?</script>\n?)', s, re.S)
            s = s[:m3.end()] + block_fab + "\n" + s[m3.end():]
            schritte.append("Fabrikblock eingefuegt")
        if "const FABRIKEN" not in s:
            s = s.replace("const WERT = JSON.parse(document.getElementById('wertung').textContent);",
                          "const WERT = JSON.parse(document.getElementById('wertung').textContent);\n"
                          "const FABRIKEN = JSON.parse(document.getElementById('fabriken').textContent);", 1)
        f_auf, f_zu = "/* fabrik-hilfe */\n", "/* ende fabrik-hilfe */\n"
        neu_fab = f_auf + FABRIK_HILFE.strip() + "\n" + f_zu
        if f_auf in s:
            s = re.sub(re.escape(f_auf) + ".*?" + re.escape(f_zu),
                       lambda _: neu_fab, s, count=1, flags=re.S)
        else:
            s = s.replace("const rendite = ", neu_fab + "const rendite = ", 1)
        if "${fabrikBlock(k)}" not in s:
            s = s.replace("${analyseBlock(k)}", "${analyseBlock(k)}${fabrikBlock(k)}", 1)
            schritte.append("Fabriken auf der Firmenseite verdrahtet")
        s, meldung = _stil(s, "fabriken", FABRIK_CSS)
        schritte.append("Fabrik-CSS " + meldung)

    # Verbund mit Use-Case-Board und Supply Atlas: Hilfsfunktion und Stil
    # zwischen Marken, bei jedem Lauf ersetzt; eingehaengt hinter den Werken
    # (oder hinter der Analyse, wenn es keine Werke gibt).
    v_auf, v_zu = "/* verbund-hilfe */\n", "/* ende verbund-hilfe */\n"
    neu_v = v_auf + VERBUND_HILFE.strip() + "\n" + v_zu
    if v_auf in s:
        s = re.sub(re.escape(v_auf) + ".*?" + re.escape(v_zu), lambda _: neu_v, s, count=1, flags=re.S)
        schritte.append("Verbundhilfe ersetzt")
    else:
        s = s.replace("const rendite = ", neu_v + "const rendite = ", 1)
        schritte.append("Verbundhilfe eingefuegt")
    if "${verbundBlock(k)}" not in s:
        if "${fabrikBlock(k)}" in s:
            s = s.replace("${fabrikBlock(k)}", "${fabrikBlock(k)}${verbundBlock(k)}", 1)
        elif "${analyseBlock(k)}" in s:
            s = s.replace("${analyseBlock(k)}", "${analyseBlock(k)}${verbundBlock(k)}", 1)
        else:
            sys.exit("Ankerstelle fuer den Verbund nicht gefunden - die Seite hat sich geaendert.")
        schritte.append("Verbund auf der Firmenseite verdrahtet")
    s, meldung = _stil(s, "verbund", VERBUND_CSS)
    schritte.append("Verbund-CSS " + meldung)
    neu_s = SCHWESTER_AUF + SCHWESTER + SCHWESTER_ZU
    if SCHWESTER_AUF in s:
        s = re.sub(re.escape(SCHWESTER_AUF) + ".*?" + re.escape(SCHWESTER_ZU), lambda _: neu_s, s, count=1, flags=re.S)
        schritte.append("Schwesterlinks ersetzt")
    elif SCHWESTER_ANKER in s:
        s = s.replace(SCHWESTER_ANKER, SCHWESTER_ANKER + neu_s, 1)
        schritte.append("Schwesterlinks eingefuegt")
    else:
        schritte.append("Schwesterlinks: Anker fehlt, uebersprungen")
    s, meldung = _stil(s, "schwester", SCHWESTER_CSS)
    schritte.append("Schwester-CSS " + meldung)

    # Der Kopf nennt beide Daten: die Berichtszahlen kommen aus der Pipeline,
    # die Kurse taeglich von der Boerse. Sie stimmen nur selten ueberein.
    if KOPF_STAND_ALT in s:
        s = s.replace(KOPF_STAND_ALT, KOPF_STAND_NEU, 1)
        schritte.append("Kopf nennt Zahlen- und Kursdatum")

    if "const rendite" not in s:
        s = s.replace("const WERT = JSON.parse(document.getElementById('wertung').textContent);",
                      "const WERT = JSON.parse(document.getElementById('wertung').textContent);"
                      + HILFEN, 1)
        schritte.append("Renditehilfe eingefuegt")

    # Beide Kachelbloecke stehen zwischen Marken und werden bei jedem Lauf
    # ersetzt, nicht nur beim ersten. Sonst bleibt eine einmal eingetragene
    # Fassung fuer immer stehen, waehrend die Texte daneben schon die neuen
    # sind - dann steht ein Platzhalter auf der Seite statt einer Zahl.
    # Kennzahlen als Gruppen statt als flache Reihe. Ersetzt Liste und
    # Ausgabeschleife der erzeugten Seite in einem Stueck; wiederholbar, weil
    # der eingesetzte Block seine eigenen Marken traegt.
    if "/* kennzahl-gruppen */" in s:
        s = re.sub(r"  /\* kennzahl-gruppen \*/.*?  /\* ende kennzahl-gruppen \*/\n",
                   lambda _: GRUPPEN_NEU, s, count=1, flags=re.S)
        schritte.append("Kennzahl-Gruppen ersetzt")
    elif GRUPPEN_ALT in s:
        s = s.replace(GRUPPEN_ALT, GRUPPEN_NEU, 1)
        schritte.append("Kennzahl-Gruppen eingefuegt")
    else:
        sys.exit("Kennzahlliste nicht gefunden - die erzeugte Seite hat sich geaendert.")

    if RAHMEN_ALT in s:
        s = s.replace(RAHMEN_ALT, RAHMEN_NEU, 1)
        schritte.append("Rahmen umgestellt")

    s, meldung = _stil(s, "kzgruppen", CSS)
    schritte.append("Gruppen-CSS " + meldung)

    # Der Rechenweg wird bei jedem Lauf ersetzt, nicht nur beim ersten - sonst
    # kommt eine Korrektur an der Darstellung nie auf der Seite an. Deshalb
    # steht er zwischen zwei Marken.
    block_auf, block_zu = "  /* wert-rechenweg */\n", "  /* ende wert-rechenweg */\n"
    neu = block_auf + ERKL + block_zu
    if block_auf in s:
        s = re.sub(re.escape(block_auf) + ".*?" + re.escape(block_zu),
                   lambda _: neu, s, count=1, flags=re.S)
        schritte.append("Rechenweg ersetzt")
    else:
        # In die *aktive* Erklaerung, also die letzte im Text definierte.
        stelle = s.rfind("  else return null;")
        if stelle < 0:
            sys.exit("Erklaerungskette nicht gefunden.")
        s = s[:stelle] + neu + s[stelle:]
        schritte.append("Rechenweg eingefuegt")

    # Texte: immer neu schreiben, damit Formulierungsaenderungen ankommen.
    m = re.search(r'(<script[^>]*id="texte"[^>]*>)(.*?)(</script>)', s, re.S)
    TX = json.loads(m.group(2))
    TX["t"].update(TEXTE)
    TX["t"].update(FAB_TEXTE)
    TX["t"].update(VB_TEXTE)
    s = s[:m.start(2)] + json.dumps(TX, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]
    schritte.append("Texte aktualisiert (%d Schluessel)" % len(TEXTE))

    # Aktionaersstruktur (aktionaere.json): als letzter Schritt, damit ihre
    # Texte nach dem Neuschreiben des Textblocks noch drinstehen.
    s, schritte_a = A.eintragen_in(s)
    schritte += schritte_a
    # Reiter Beobachtung (beobachtung.json), aus demselben Grund am Ende.
    s, schritte_bo = BO.eintragen_in(s)
    schritte += schritte_bo
    # Reiter Cloud (cloud.json), ebenfalls am Ende.
    s, schritte_cl = CL.eintragen_in(s)
    schritte += schritte_cl
    # GPU-Mietpreise auf der NVDA-Seite (mietpreise.json), nutzt die Zeichenhilfen der Cloud.
    s, schritte_mp = MP.eintragen_in(s)
    schritte += schritte_mp

    print("Innerer Wert fuer %d von %d Firmen, %d ohne Zahl."
          % (mit, len(daten), len(daten) - mit))
    for x in schritte:
        print("   " + x)
    if pruefen:
        print("\n--pruefen: nichts geschrieben.")
        return
    open(pfad, "w", encoding="utf-8", newline="").write(s)
    print("\n-> %s" % pfad)


if __name__ == "__main__":
    eintragen("--pruefen" in sys.argv)
