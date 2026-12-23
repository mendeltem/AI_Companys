# -*- coding: utf-8 -*-
# Mietpreise fuer Nvidia-GPUs auf der Firmenseite NVDA: Dollar je GPU-Stunde,
# von A100 bis R100 (Vera Rubin). Die Daten liegen in mietpreise.json im
# Repository, gebaut von speicher_analysen/rechnungen/21_mietpreise_seite.py.
#
# Gleiches Muster wie cloud.py: Datenblock, Hilfsfunktion und Stil zwischen
# Marken, bei jedem Lauf ersetzt. seite.eintragen ruft eintragen_in nach der
# Cloud auf (die Zeichenhilfen clSvg, clTipp ... kommen von dort).
#
# Allein ausfuehren:  python werkzeuge/mietpreise.py   (nur dieser Block)

import json
import os
import re

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HILFE = r"""
let mpZeit = 'alle', mpRel = false;
const mpTag = (d)=> Date.parse(d+'T00:00:00Z');
const mpDatum = (t)=> new Date(t).toISOString().slice(0,10);
const mpGeld = (v)=> clZahl(v,2)+' $';
const mpBlock = (k)=>{
  if(k!=='NVDA') return '';
  setTimeout(mpZeichnen, 0);
  const G = MIETE.gpus;
  const knopf = (art, wert, txt, an)=> `<button data-mp="${art}" data-wert="${wert}" aria-pressed="${an}" class="${an?'aktiv':''}">${txt}</button>`;
  const zeilen = G.map(g=>{
    const w = g.woche, a = w[0], z = w[w.length-1];
    const alt = g.archiv.length ? g.archiv[0] : null;
    return `<tr><th><i style="background:${CL_FARBE[g.slot]}"></i>${clEsc(g.name)}</th>
      <td>${mpGeld(z[1])}</td><td>${g.vertrag ? T('mp_zu_kurz') : (z[1]>=a[1]?'+':'')+clZahl(100*(z[1]/a[1]-1),0)+' %'}</td>
      <td>${mpGeld(a[1])} <small>${a[0]}</small></td>
      <td>${alt ? `<a href="${clEsc(alt[2])}" target="_blank" rel="noopener">${mpGeld(alt[1])}</a> <small>${alt[0]}, ${clEsc(alt[3])}</small>` : '–'}</td>
      <td>${z[2]}</td></tr>`; }).join('');
  const arch = G.filter(g=>g.archiv.length).map(g=>`<p><b>${clEsc(g.kurz)}, ${clEsc(g.archiv[0][3])}:</b> ${g.archiv.map(p=>
      `<a href="${clEsc(p[2])}" target="_blank" rel="noopener">${p[0]}</a> ${clZahl(p[1],2)}`).join(' · ')}</p>`).join('');
  return `<section class="abschnitt miete">
    <h3 class="an-titel">${T('mp_titel')}</h3>
    <p class="hinweis">${T('mp_intro')}</p>
    <div class="schalter">
      ${knopf('zeit','alle',T('mp_alle'),mpZeit==='alle')}${knopf('zeit','jahr',T('mp_jahr'),mpZeit==='jahr')}
      ${knopf('rel','0',T('mp_dollar'),!mpRel)}${knopf('rel','1',T('mp_relativ'),mpRel)}
    </div>
    <div class="cl-legende" style="margin-top:12px">${G.map(g=>`<span${g.vertrag?' class="mp-vertrag"':''}><i style="background:${CL_FARBE[g.slot]}"></i>${clEsc(g.name)}${g.vertrag?' ('+T('mp_vertrag')+')':''}</span>`).join('')}</div>
    <div class="cl-plot cl-hoch" id="mp-plot" role="img" aria-label="${clEsc(T('mp_titel'))}"></div>
    <p class="cl-notiz">${T('mp_lesen')}</p>
    <div class="cl-tabwrap cloud"><table><thead><tr><th>GPU</th><th>${T('mp_jetzt')}</th><th>${T('mp_aenderung')}</th><th>${T('mp_vor')}</th><th>${T('mp_erster')}</th><th>${T('mp_anbieter')}</th></tr></thead><tbody>${zeilen}</tbody></table></div>
    <details class="cl-tab"><summary>${T('mp_belege')}</summary><div class="mp-belege">${arch}</div></details>
    <p class="cl-fuss">${T('mp_quelle').replace('{stand}', MIETE.stand)}</p>
  </section>`;
};
const mpZeichnen = ()=>{
  const box = document.getElementById('mp-plot'); if(!box) return;
  document.querySelectorAll('[data-mp]').forEach(b=>{
    const an = b.dataset.mp==='zeit' ? b.dataset.wert===mpZeit : (b.dataset.wert==='1')===mpRel;
    b.classList.toggle('aktiv', an); b.setAttribute('aria-pressed', an);
    b.onclick = ()=>{
      if(b.dataset.mp==='zeit'){ mpZeit = b.dataset.wert; if(mpZeit==='alle') mpRel = false; }
      else { mpRel = b.dataset.wert==='1'; if(mpRel) mpZeit = 'jahr'; }   // relativ nur innerhalb einer Quelle
      mpZeichnen();
    };
  });
  document.querySelectorAll('.mp-vertrag').forEach(e=>{ e.style.display = mpRel ? 'none' : ''; });
  box.textContent='';
  const alle = mpZeit==='alle';
  const reihen = MIETE.gpus.filter(g=>!(mpRel && g.vertrag)).map(g=>{
    const b = mpRel ? 100/g.woche[0][1] : 1;
    return {g, farbe:CL_FARBE[g.slot], w:g.woche.map(p=>({t:mpTag(p[0]), v:p[1]*b, n:p[2]})),
            a: alle ? g.archiv.map(p=>({t:mpTag(p[0]), v:p[1], von:p[3]})) : []}; });
  const pkt = reihen.flatMap(r=>[...r.w, ...r.a]);
  const t0 = Math.min(...pkt.map(p=>p.t)), t1 = Math.max(...pkt.map(p=>p.t));
  const B = box.clientWidth, schmal = B<560, H = schmal?300:380;
  const R = {l:schmal?34:44, r:schmal?10:112, o:26, u:26}, W = B-R.l-R.r, Hp = H-R.o-R.u;
  const oben = clRund(Math.max(...pkt.map(p=>p.v))), schritt = clSchritt(oben);
  const x = (t)=> R.l+(t-t0)/(t1-t0)*W, y = (v)=> R.o+Hp-v/oben*Hp;
  const svg = clSvg('svg', {width:B, height:H, viewBox:`0 0 ${B} ${H}`, class:'cl-svg'});
  const text = (a, s)=>{ const e = clSvg('text', a); e.textContent = s; svg.appendChild(e); };
  for(let v=0; v<=oben+1e-9; v+=schritt){
    svg.appendChild(clSvg('line', {x1:R.l, x2:R.l+W, y1:y(v), y2:y(v), class:v===0?'cl-null':'cl-raster'}));
    text({x:R.l-6, y:y(v)+3.5, 'text-anchor':'end', class:'cl-achse'}, clZahl(v, schritt%1?1:0));
  }
  text({x:1, y:11, class:'cl-achse'}, mpRel ? T('mp_achse_rel') : T('mp_achse'));
  const d0 = new Date(t0), d1 = new Date(t1);
  if(alle) for(let j=d0.getUTCFullYear()+1; j<=d1.getUTCFullYear(); j++){
    const t = Date.UTC(j,0,1); svg.appendChild(clSvg('line', {x1:x(t), x2:x(t), y1:R.o, y2:R.o+Hp, class:'cl-raster'}));
    text({x:x(t), y:H-8, 'text-anchor':'middle', class:'cl-achse'}, j);
  } else for(let m=0; m<=12; m+=schmal?3:2){
    const t = Date.UTC(d0.getUTCFullYear(), d0.getUTCMonth()+1+m, 1); if(t>t1) break;
    text({x:x(t), y:H-8, 'text-anchor':'middle', class:'cl-achse'}, mpDatum(t).slice(0,7));
  }
  reihen.forEach(r=>{
    const zug = (ps)=> ps.map((p,i)=>(i?'L':'M')+x(p.t).toFixed(1)+','+y(p.v).toFixed(1)).join('');
    if(r.a.length>1) svg.appendChild(clSvg('path', {d:zug(r.a), fill:'none', stroke:r.farbe, 'stroke-width':1.3, 'stroke-dasharray':'3 4', opacity:.75}));
    r.a.forEach(p=>svg.appendChild(clSvg('circle', {cx:x(p.t), cy:y(p.v), r:2.3, fill:'#FBFCFD', stroke:r.farbe, 'stroke-width':1.4})));
    svg.appendChild(clSvg('path', {d:zug(r.w), fill:'none', stroke:r.farbe, 'stroke-width':r.g.vertrag?3:2.2, 'stroke-linejoin':'round'}));
    const z = r.w[r.w.length-1]; svg.appendChild(clSvg('circle', {cx:x(z.t), cy:y(z.v), r:3.6, fill:r.farbe, stroke:'#FBFCFD', 'stroke-width':1.5}));
  });
  const wert = (v)=> mpRel ? clZahl(v,0) : mpGeld(v);
  if(!schmal){
    const lab = reihen.map(r=>{ const z=r.w[r.w.length-1]; return {t:r.g.kurz+'  '+wert(z.v), y:y(z.v)}; }).sort((a,b)=>a.y-b.y);
    for(let i=1;i<lab.length;i++) if(lab[i].y-lab[i-1].y<13) lab[i].y = lab[i-1].y+13;
    lab.forEach(l=>text({x:x(t1)+10, y:l.y+3.5, class:'cl-end'}, l.t));
  }
  const kreuz = clSvg('line', {y1:R.o, y2:R.o+Hp, class:'cl-kreuz', visibility:'hidden'}); svg.appendChild(kreuz);
  const flaeche = clSvg('rect', {x:R.l-8, y:0, width:W+16, height:H, fill:'transparent'}); svg.appendChild(flaeche);
  box.appendChild(svg);
  // naechster Zeitpunkt, den irgendeine Reihe wirklich hat; je Reihe nur Werte dieses Tages (keine Schaetzung)
  const zeiten = [...new Set(pkt.map(p=>p.t))].sort((a,b)=>a-b);
  const zeige = (ev)=>{
    const p = box.getBoundingClientRect(), t = t0+(ev.clientX-p.left-R.l)/W*(t1-t0);
    const n = zeiten.reduce((a,b)=>Math.abs(b-t)<Math.abs(a-t)?b:a);
    kreuz.setAttribute('x1',x(n)); kreuz.setAttribute('x2',x(n)); kreuz.setAttribute('visibility','visible');
    const zl = reihen.map(r=>{ const w = r.w.find(q=>q.t===n), a = w ? null : r.a.find(q=>q.t===n); const q = w||a;
      return q && {name:r.g.kurz+(a?' · '+q.von:` · ${q.n} ${T('mp_anb')}`), wert:wert(q.v), v:q.v, farbe:r.farbe}; }).filter(Boolean).sort((a,b)=>b.v-a.v);
    clTippZeigen(box, x(n), ev.clientY-p.top, mpDatum(n), zl);
  };
  flaeche.addEventListener('pointermove', zeige); flaeche.addEventListener('pointerdown', zeige);
  flaeche.addEventListener('pointerleave', ()=>{ kreuz.setAttribute('visibility','hidden'); clTippWeg(box); });
  mpZeichnen.b = B;
};
addEventListener('resize', ()=>{ const b = document.getElementById('mp-plot'); if(b && b.clientWidth!==mpZeichnen.b){ clearTimeout(mpZeichnen.t); mpZeichnen.t = setTimeout(mpZeichnen, 120); } });
"""

CSS = """
.miete{margin-top:22px}
.miete small{color:var(--schwach);font-size:10.5px}
.mp-belege{font-size:12px;line-height:1.7;max-width:980px;color:var(--gedaempft)}
"""

TEXTE = {
    "mp_titel": {"de": "Was kostet eine Nvidia-GPU zur Miete?", "en": "What does it cost to rent an Nvidia GPU?"},
    "mp_intro": {"de": "Listenpreise in Dollar je GPU und Stunde. Steigen auch die Mieten alter Chips, ist Rechenleistung knapp; fallen sie, hat das Angebot aufgeholt.",
                 "en": "List prices in dollars per GPU and hour. When rents rise even for old chips, compute is scarce; when they fall, supply has caught up."},
    "mp_alle": {"de": "Gesamter Zeitraum", "en": "Full history"},
    "mp_jahr": {"de": "Letzte 12 Monate", "en": "Last 12 months"},
    "mp_dollar": {"de": "Dollar", "en": "Dollars"},
    "mp_relativ": {"de": "Relativ (Start = 100)", "en": "Relative (start = 100)"},
    "mp_achse": {"de": "$ je GPU-Stunde", "en": "$ per GPU-hour"},
    "mp_achse_rel": {"de": "Start = 100", "en": "start = 100"},
    "mp_vertrag": {"de": "36-Monats-Vertrag", "en": "36-month contract"},
    "mp_lesen": {"de": "Durchgezogen: Median über viele Anbieter, Miete auf Abruf, je Woche (jeder Anbieter zählt einmal). Gestrichelt mit Punkten: Listenpreis eines einzigen Anbieters aus archivierten Preisseiten (Lambda, bei H200 RunPod). Beide Quellen messen Verschiedenes, deshalb sind sie nicht verbunden. R100 (Vera Rubin) gibt es bisher nur mit langem Vertrag, 2 bis 3 Anbieter; der Preis liegt dadurch niedriger als auf Abruf.",
                 "en": "Solid: median over many providers, on-demand, weekly (every provider counts once). Dashed with dots: list price of one single provider from archived price pages (Lambda, for H200 RunPod). The two sources measure different things, so they are not joined. R100 (Vera Rubin) is so far only offered on long contracts, by 2 to 3 providers, which makes it cheaper than on-demand would be."},
    "mp_jetzt": {"de": "Jetzt", "en": "Now"},
    "mp_aenderung": {"de": "12 Monate", "en": "12 months"},
    "mp_vor": {"de": "Beginn der Marktreihe", "en": "Start of market series"},
    "mp_erster": {"de": "Ältester Archivpreis", "en": "Oldest archived price"},
    "mp_anbieter": {"de": "Anbieter", "en": "Providers"},
    "mp_anb": {"de": "Anbieter", "en": "providers"},
    "mp_zu_kurz": {"de": "zu kurz", "en": "too short"},
    "mp_belege": {"de": "Alle Archivpreise mit Beleg", "en": "All archived prices with evidence"},
    "mp_quelle": {"de": "Stand {stand}. Marktreihe: <a href=\"https://getdeploying.com/dataset/gpu-prices\" target=\"_blank\" rel=\"noopener\">GetDeploying, GPU rental price history</a>, <a href=\"https://creativecommons.org/licenses/by/4.0/\" target=\"_blank\" rel=\"noopener\">CC BY 4.0</a>, Auswahl. Angebotspreise, keine bezahlten Preise; der Median ändert sich auch, wenn Anbieter dazukommen. Ältere Preise: Preisseiten von Lambda und RunPod im Internet Archive. Keine Anlageberatung.",
                  "en": "As of {stand}. Market series: <a href=\"https://getdeploying.com/dataset/gpu-prices\" target=\"_blank\" rel=\"noopener\">GetDeploying, GPU rental price history</a>, <a href=\"https://creativecommons.org/licenses/by/4.0/\" target=\"_blank\" rel=\"noopener\">CC BY 4.0</a>, selection. Advertised, not paid prices; the median also moves when providers join. Older prices: Lambda and RunPod price pages in the Internet Archive. Not investment advice."},
}


def _zwischen(s, auf, zu, neu, anker_vor):
    block = auf + neu.strip("\n") + "\n" + zu
    if auf in s:
        return re.sub(re.escape(auf) + ".*?" + re.escape(zu), lambda _: block, s, count=1, flags=re.S), "ersetzt"
    return s.replace(anker_vor, block + anker_vor, 1), "eingefuegt"


def eintragen_in(s):
    pfad = os.path.join(WURZEL, "mietpreise.json")
    anker = "${kzh}</div>"
    if not os.path.exists(pfad) or anker not in s or "/* ende cloud-hilfe */\n" not in s:
        return s, ["Mietpreise: keine Daten oder kein Anker, uebersprungen"]
    schritte = []
    daten = json.load(open(pfad, encoding="utf-8"))
    roh = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = '<script id="miete" type="application/json">%s</script>' % roh
    if '<script id="miete"' in s:
        s = re.sub(r'<script id="miete" type="application/json">.*?</script>', lambda _: block, s, count=1, flags=re.S)
    else:
        m = re.search(r'(<script id="cloud" type="application/json">.*?</script>\n?)', s, re.S)
        s = s[:m.end()] + block + "\n" + s[m.end():]
    if "const MIETE" not in s:
        zeile = "const CLOUD = JSON.parse(document.getElementById('cloud').textContent);"
        s = s.replace(zeile, zeile + "\nconst MIETE = JSON.parse(document.getElementById('miete').textContent);", 1)
    s, wie = _zwischen(s, "/* miete-hilfe */\n", "/* ende miete-hilfe */\n", HILFE, "const rendite = ")
    schritte.append("Mietpreise " + wie)
    if "${mpBlock(k)}" not in s:
        s = s.replace(anker, anker + "${mpBlock(k)}", 1)
        schritte.append("Mietpreise auf der Firmenseite verdrahtet")
    s, wie = _zwischen(s, "/* miete: anfang */\n", "/* miete: ende */\n", CSS, "/* cloud: anfang */\n")
    m = re.search(r'(<script[^>]*id="texte"[^>]*>)(.*?)(</script>)', s, re.S)
    TX = json.loads(m.group(2))
    TX["t"].update(TEXTE)
    s = s[:m.start(2)] + json.dumps(TX, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]
    return s, schritte


if __name__ == "__main__":
    seite = os.path.join(WURZEL, "nvidia-oekosystem.html")
    alt = open(seite, encoding="utf-8", newline="").read()
    neu, was = eintragen_in(alt)
    open(seite, "w", encoding="utf-8", newline="").write(neu)
    print("\n".join(was))
