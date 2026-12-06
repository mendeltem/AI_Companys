# -*- coding: utf-8 -*-
# Reiter "Cloud": wie stark die Cloud-Anbieter wachsen, wie viel Umsatz und
# Gewinn sie machen und wie viel sie in Rechenzentren stecken. Die Daten
# liegen in cloud.json im Repository, gebaut von
# speicher_analysen/rechnungen/18_cloud_seite.py aus
# speicher_analysen/daten/cloud/cloud_quartale.csv (SEC-Meldungen).
#
# Gleiches Muster wie beobachtung.py: Datenblock, Hilfsfunktion, Route,
# Navigationschip und Stil zwischen Marken, bei jedem Lauf ersetzt.
# seite.eintragen ruft eintragen_in nach der Beobachtung auf. Nur
# Definitionen, beim Import passiert nichts.
#
# Die Diagramme sind SVG, in echter Pixelbreite gezeichnet, sobald die Seite
# im DOM steht (clZeichnen), damit die Schrift auf dem Handy nicht schrumpft.
# Farben: feste Plaetze 1 bis 8, mit dem Palettenpruefer des dataviz-Skills
# geprueft (zusammenhaengend, heller Hintergrund #FBFCFD).

import json
import os
import re

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HILFE = r"""
let cloudOffen = false;
const CL_FARBE = ['', '#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2', '#ec4647'];
const clEsc = (s)=> String(s==null?'':s).replace(/[&<>"]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const clZahl = (x, n=1)=> x==null ? T('cl_leer') : Number(x).toLocaleString(L==='de'?'de-DE':'en-US', {minimumFractionDigits:n, maximumFractionDigits:n});
const clProz = (x)=> x==null ? T('cl_leer') : (x>=300 ? '×'+clZahl(1+x/100, x<900?1:0) : (x>0?'+':'')+clZahl(x,0)+' %');
const clQ = (q, kurz)=> kurz ? `Q${q.slice(5)}'${q.slice(2,4)}` : `Q${q.slice(5)} ${q.slice(0,4)}`;
const clSvg = (tag, a)=>{ const e=document.createElementNS('http://www.w3.org/2000/svg', tag); for(const k in a) e.setAttribute(k, a[k]); return e; };
const clName = (r)=> r.name ? r.name[L==='en'?'en':'de'] : r.firma;
const clRund = (m)=>{ // schoene Obergrenze fuer die y-Achse
  const s = Math.pow(10, Math.floor(Math.log10(m))); const f = m/s;
  return (f<=1.2?1.2:f<=1.5?1.5:f<=2?2:f<=2.5?2.5:f<=3?3:f<=4?4:f<=5?5:f<=6?6:f<=8?8:10)*s;
};
const clSchritt = (m)=>{ const s = m/4; const p = Math.pow(10, Math.floor(Math.log10(s))); const f = s/p;
  return (f<=1?1:f<=2?2:f<=2.5?2.5:f<=5?5:10)*p; };

const clLegende = (reihen)=> `<div class="cl-legende">${reihen.map(r=>
  `<span><i style="background:${CL_FARBE[r.slot]}"></i>${clEsc(clName(r))}</span>`).join('')}</div>`;

const clTabelle = (reihen, einheit, proz)=>{
  const Q = CLOUD.quartale;
  return `<details class="cl-tab"><summary>${T('cl_tabelle')}</summary><div class="cl-tabwrap"><table>
    <thead><tr><th>${einheit}</th>${Q.map(q=>`<th>${clQ(q,true)}</th>`).join('')}</tr></thead>
    <tbody>${reihen.map(r=>`<tr><th>${clEsc(clName(r))}</th>${r.werte.map(v=>`<td>${v==null?T('cl_leer'):(proz?clZahl(v,0):clZahl(v,1))}</td>`).join('')}</tr>`).join('')}</tbody>
  </table></div></details>`;
};

const cloudSeite = ()=>{
  const K = CLOUD.kopf, Q = CLOUD.quartale;
  const kachel = (zahl, txt, klein)=> `<div class="cl-kachel"><b>${zahl}</b><span>${txt}</span>${klein?`<em>${klein}</em>`:''}</div>`;
  const tc = CLOUD.tab_cloud.map(r=>`<tr>
      <th><i style="background:${CL_FARBE[r.slot]}"></i>${clEsc(clName(r))}</th>
      <td>${clZahl(r.umsatz,1)}</td><td>${clProz(r.wachstum)}</td>
      <td>${r.ergebnis==null?T('cl_leer'):clZahl(r.ergebnis,1)}</td><td>${r.marge==null?T('cl_leer'):clZahl(r.marge,0)+' %'}</td>
      <td class="cl-art">${T('cl_art_'+r.art)}</td></tr>`).join('');
  const tn = CLOUD.tab_neo.map(r=>`<tr>
      <th>${clEsc(r.firma)}</th>
      <td>${clZahl(r.cloud_umsatz,2)}</td><td>${clProz(r.cloud_wachstum)}</td>
      <td>${clZahl(r.op,2)}</td><td>${clZahl(r.netto,2)}</td>
      <td>${clZahl(r.capex,1)}</td><td>${r.capex_je_umsatz==null?T('cl_leer'):clZahl(r.capex_je_umsatz,1)+'×'}</td>
      <td>${clZahl(r.auftrag,0)}</td><td>${clZahl(r.schulden,1)}</td></tr>`).join('');
  const quellen = Object.entries(CLOUD.quellen).map(([f,u])=>`<a href="${clEsc(u)}" target="_blank" rel="noopener">${clEsc(f)}</a>`).join(' · ');
  const az = CLOUD.azure_q || {};
  return `<div class="cloud">
  <div class="kopf">
    <div class="stand">${T('cl_stand')} ${clQ(K.quartal)} &middot; ${T('cl_quelle_kurz')}</div>
    <h1>${T('cl_h1')}</h1>
    <p>${T('cl_intro')}</p>
    <div class="cl-kacheln">
      ${kachel(clZahl(K.cloud4_q,1)+' '+T('cl_mrd'), T('cl_k_umsatz'), clProz(K.cloud4_vj)+' '+T('cl_zum_vj'))}
      ${kachel(clZahl(K.capex_q,0)+' '+T('cl_mrd'), T('cl_k_capex').replace('{n}', K.anzahl_capex), clProz(K.capex_vj)+' '+T('cl_zum_vj')+' &middot; '+clQ(Q[0])+': '+clZahl(K.capex_q_alt,0))}
      ${kachel(clZahl(K.capex_je_umsatz,2)+' $', T('cl_k_quote'), T('cl_k_quote_h'))}
    </div>
  </div>
  <section class="abschnitt">
    <h2>${T('cl_wachstum')}</h2>
    <p class="hinweis">${T('cl_wachstum_h')}</p>
    ${clLegende(CLOUD.wachstum)}
    <div class="cl-plot" id="cl-p-wachstum" role="img" aria-label="${clEsc(T('cl_wachstum'))}"></div>
    <p class="cl-notiz">${T('cl_bruch')}</p>
    ${clTabelle(CLOUD.wachstum, T('cl_vj_proz'), true)}
  </section>
  <section class="abschnitt">
    <h2>${T('cl_umsatz')}</h2>
    <p class="hinweis">${T('cl_umsatz_h').replace('{az}', clZahl(az['2026Q3'],1)).replace('{azv}', clZahl(az['2025Q3'],1))}</p>
    ${clLegende(CLOUD.umsatz)}
    <div class="cl-plot" id="cl-p-umsatz" role="img" aria-label="${clEsc(T('cl_umsatz'))}"></div>
    ${clTabelle(CLOUD.umsatz, T('cl_mrd_usd'), false)}
  </section>
  <section class="abschnitt">
    <h2>${T('cl_gewinn')} ${clQ(K.quartal)}</h2>
    <p class="hinweis">${T('cl_gewinn_h')}</p>
    <div class="cl-tabwrap"><table class="cl-gross">
      <thead><tr><th>${T('cl_einheit')}</th><th>${T('cl_umsatz_k')}</th><th>${T('cl_zum_vj')}</th><th>${T('cl_ergebnis')}</th><th>${T('cl_marge')}</th><th>${T('cl_art')}</th></tr></thead>
      <tbody>${tc}</tbody></table></div>
  </section>
  <section class="abschnitt">
    <h2>${T('cl_capex')}</h2>
    <p class="hinweis">${T('cl_capex_h')}</p>
    ${clLegende(CLOUD.capex)}
    <div class="cl-plot cl-hoch" id="cl-p-capex" role="img" aria-label="${clEsc(T('cl_capex'))}"></div>
    ${clTabelle(CLOUD.capex, T('cl_mrd_usd'), false)}
  </section>
  <section class="abschnitt">
    <h2>${T('cl_neo')} ${clQ(K.quartal)}</h2>
    <p class="hinweis">${T('cl_neo_h')}</p>
    <div class="cl-tabwrap"><table class="cl-gross">
      <thead><tr><th></th><th>${T('cl_n_cloud')}</th><th>${T('cl_zum_vj')}</th><th>${T('cl_n_op')}</th><th>${T('cl_n_netto')}</th><th>${T('cl_n_capex')}</th><th>${T('cl_n_quote')}</th><th>${T('cl_n_auftrag')}</th><th>${T('cl_n_schuld')}</th></tr></thead>
      <tbody>${tn}</tbody></table></div>
    <p class="cl-notiz">${T('cl_neo_fuss')}</p>
  </section>
  <p class="cl-fuss">${T('cl_fuss').replace('{cny}', clZahl(CLOUD.cny_je_usd,2))}<br>${T('cl_quellen')}: ${quellen}</p>
  </div>`;
};

/* Tooltip: ein schwebendes Feld je Diagramm, Inhalt nur ueber textContent */
const clTipp = (box)=>{ let t = box.querySelector('.cl-tipp'); if(!t){ t=document.createElement('div'); t.className='cl-tipp'; box.appendChild(t); } return t; };
const clTippZeigen = (box, x, y, titel, zeilen)=>{
  const t = clTipp(box); t.textContent='';
  const h = document.createElement('b'); h.textContent = titel; t.appendChild(h);
  zeilen.forEach(z=>{
    const d = document.createElement('div'); if(z.fett) d.className='cl-fett';
    const i = document.createElement('i'); i.style.background = z.farbe || 'transparent'; d.appendChild(i);
    const n = document.createElement('span'); n.textContent = z.name; d.appendChild(n);
    const v = document.createElement('em'); v.textContent = z.wert; d.appendChild(v);
    t.appendChild(d);
  });
  t.style.display='block';
  const bw = box.clientWidth, tw = t.offsetWidth;
  t.style.left = Math.max(0, Math.min(bw - tw, x + 14 > bw - tw ? x - tw - 14 : x + 14)) + 'px';
  t.style.top = Math.max(0, Math.min(box.clientHeight - t.offsetHeight, y - 10)) + 'px';
};
const clTippWeg = (box)=>{ const t = box.querySelector('.cl-tipp'); if(t) t.style.display='none'; };

/* Gemeinsames Geruest: Achsen, Raster, x-Beschriftung; gibt Skalen zurueck */
const clGeruest = (box, maxY, einheit, rechts)=>{
  box.textContent='';
  const B = box.clientWidth, schmal = B < 560;
  const H = box.classList.contains('cl-hoch') ? (schmal?300:360) : (schmal?250:300);
  const R = {l: schmal?34:44, r: rechts && !schmal ? 150 : 10, o: 26, u: 26};
  const W = B - R.l - R.r, Hp = H - R.o - R.u;
  const Q = CLOUD.quartale, n = Q.length;
  const oben = clRund(maxY), schritt = clSchritt(oben);
  const svg = clSvg('svg', {width:B, height:H, viewBox:`0 0 ${B} ${H}`, class:'cl-svg'});
  const y = (v)=> R.o + Hp - v/oben*Hp;
  for(let v=0; v<=oben+1e-9; v+=schritt){
    svg.appendChild(clSvg('line', {x1:R.l, x2:R.l+W, y1:y(v), y2:y(v), class: v===0?'cl-null':'cl-raster'}));
    const t = clSvg('text', {x:R.l-6, y:y(v)+3.5, 'text-anchor':'end', class:'cl-achse'});
    t.textContent = clZahl(v, schritt<1?1:0); svg.appendChild(t);
  }
  const e = clSvg('text', {x:1, y:11, class:'cl-achse'}); e.textContent = einheit; svg.appendChild(e);
  return {svg, B, H, R, W, Hp, y, n, Q, schmal, oben};
};
const clXBeschriftung = (g, x)=>{
  const jede = g.W/g.n < 44 ? 2 : 1;
  g.Q.forEach((q,i)=>{ if((g.n-1-i)%jede) return;
    const t = clSvg('text', {x:x(i), y:g.H-8, 'text-anchor':'middle', class:'cl-achse'}); t.textContent = clQ(q,true); g.svg.appendChild(t); });
};

/* Liniendiagramm mit Fadenkreuz */
const clLinien = (id, reihen, einheit, fmt)=>{
  const box = document.getElementById(id); if(!box) return;
  const maxY = Math.max(...reihen.flatMap(r=>r.werte.filter(v=>v!=null)));
  const g = clGeruest(box, maxY, einheit, true);
  const x = (i)=> g.R.l + (g.n===1 ? g.W/2 : i*g.W/(g.n-1));
  clXBeschriftung(g, x);
  reihen.forEach(r=>{
    for(let i=1;i<g.n;i++){
      const a = r.werte[i-1], b = r.werte[i]; if(a==null||b==null) continue;
      const neu = r.bruch && g.Q[i] >= r.bruch;
      g.svg.appendChild(clSvg('line', {x1:x(i-1), y1:g.y(a), x2:x(i), y2:g.y(b), stroke:CL_FARBE[r.slot],
        'stroke-width':2, 'stroke-linecap':'round', 'stroke-dasharray': neu ? '5 4' : 'none'}));
    }
    const li = r.werte.length-1;
    g.svg.appendChild(clSvg('circle', {cx:x(li), cy:g.y(r.werte[li]), r:4, fill:CL_FARBE[r.slot], stroke:'#FBFCFD', 'stroke-width':2}));
  });
  // Endbeschriftung (nur breit), gegen Ueberlappung auseinandergeschoben
  if(!g.schmal){
    const li = g.n-1;
    const lab = reihen.map(r=>({t: clName(r).replace(/ \(.*\)$/,'')+'  '+fmt(r.werte[li]), y: g.y(r.werte[li])})).sort((a,b)=>a.y-b.y);
    for(let k=1;k<lab.length;k++) if(lab[k].y - lab[k-1].y < 13) lab[k].y = lab[k-1].y + 13;
    const ueber = lab.length ? lab[lab.length-1].y - (g.R.o+g.Hp) : 0;
    if(ueber>0) lab.forEach(l=>l.y-=ueber);
    lab.forEach(l=>{ const t = clSvg('text', {x:x(li)+10, y:l.y+3.5, class:'cl-end'}); t.textContent = l.t; g.svg.appendChild(t); });
  }
  // Fadenkreuz
  const kreuz = clSvg('line', {y1:g.R.o, y2:g.R.o+g.Hp, class:'cl-kreuz', visibility:'hidden'}); g.svg.appendChild(kreuz);
  const punkte = reihen.map(r=>{ const c = clSvg('circle', {r:4.5, fill:CL_FARBE[r.slot], stroke:'#FBFCFD', 'stroke-width':2, visibility:'hidden'}); g.svg.appendChild(c); return c; });
  const flaeche = clSvg('rect', {x:g.R.l-8, y:0, width:g.W+16, height:g.H, fill:'transparent'}); g.svg.appendChild(flaeche);
  box.appendChild(g.svg);
  const zeige = (ev)=>{
    const p = box.getBoundingClientRect(); const mx = ev.clientX - p.left;
    const i = Math.max(0, Math.min(g.n-1, Math.round((mx - g.R.l)/(g.W/(g.n-1)))));
    kreuz.setAttribute('x1', x(i)); kreuz.setAttribute('x2', x(i)); kreuz.setAttribute('visibility','visible');
    reihen.forEach((r,k)=>{ const v=r.werte[i]; if(v==null){ punkte[k].setAttribute('visibility','hidden'); return; }
      punkte[k].setAttribute('cx', x(i)); punkte[k].setAttribute('cy', g.y(v)); punkte[k].setAttribute('visibility','visible'); });
    const zeilen = reihen.map(r=>({name: clName(r), wert: fmt(r.werte[i]), v: r.werte[i]??-1, farbe: CL_FARBE[r.slot],
      neu: r.bruch && g.Q[i] >= r.bruch})).sort((a,b)=>b.v-a.v).map(z=>({...z, name: z.name + (z.neu?' *':'')}));
    clTippZeigen(box, x(i), ev.clientY - p.top, clQ(g.Q[i]), zeilen);
  };
  flaeche.addEventListener('pointermove', zeige);
  flaeche.addEventListener('pointerdown', zeige);
  flaeche.addEventListener('pointerleave', ()=>{ kreuz.setAttribute('visibility','hidden'); punkte.forEach(c=>c.setAttribute('visibility','hidden')); clTippWeg(box); });
};

/* Gestapelte Saeulen, Tooltip je Quartal mit dem beruehrten Teil hervorgehoben */
const clSaeulen = (id, reihen)=>{
  const box = document.getElementById(id); if(!box) return;
  const summe = (i)=> reihen.reduce((s,r)=> s + (r.werte[i]||0), 0);
  const g = clGeruest(box, Math.max(...CLOUD.quartale.map((_,i)=>summe(i))), T('cl_mrd_usd'), false);
  const slot = g.W/g.n, bw = Math.min(46, slot*0.64);
  const x = (i)=> g.R.l + slot*i + slot/2;
  clXBeschriftung(g, x);
  const teile = [];
  g.Q.forEach((q,i)=>{
    let unten = 0;
    const da = reihen.filter(r=>r.werte[i]);
    da.forEach((r,k)=>{
      const v = r.werte[i], y0 = g.y(unten), y1 = g.y(unten+v);
      const oberstes = k===da.length-1;
      const h = Math.max(0.5, y0 - y1 - (oberstes?0:2));
      const xl = x(i)-bw/2, rr = oberstes ? Math.min(4, h) : 0;
      const d = `M${xl},${y1+h} V${y1+rr} Q${xl},${y1} ${xl+rr},${y1} H${xl+bw-rr} Q${xl+bw},${y1} ${xl+bw},${y1+rr} V${y1+h} Z`;
      const p = clSvg('path', {d, fill:CL_FARBE[r.slot], class:'cl-teil'});
      g.svg.appendChild(p); teile.push({p, i, r, y1, y2:y1+h});
      unten += v;
    });
    const t = clSvg('text', {x:x(i), y:g.y(unten)-6, 'text-anchor':'middle', class:'cl-summe'});
    t.textContent = clZahl(unten,0); g.svg.appendChild(t);
  });
  const flaeche = clSvg('rect', {x:g.R.l, y:0, width:g.W, height:g.H, fill:'transparent'}); g.svg.appendChild(flaeche);
  box.appendChild(g.svg);
  const zeige = (ev)=>{
    const p = box.getBoundingClientRect(); const mx = ev.clientX - p.left, my = ev.clientY - p.top;
    const i = Math.max(0, Math.min(g.n-1, Math.floor((mx - g.R.l)/slot)));
    const treffer = teile.find(t=>t.i===i && my>=t.y1-1 && my<=t.y2+1);
    teile.forEach(t=>t.p.classList.toggle('cl-blass', t.i===i ? false : true));
    const s = summe(i);
    const zeilen = reihen.filter(r=>r.werte[i]!=null).slice().reverse().map(r=>({name:r.firma, farbe:CL_FARBE[r.slot],
      wert: clZahl(r.werte[i],1)+'  ('+clZahl(100*r.werte[i]/s,0)+' %)', fett: treffer && treffer.r===r}));
    zeilen.push({name:T('cl_summe'), wert: clZahl(s,1)+' '+T('cl_mrd'), fett: !treffer});
    clTippZeigen(box, x(i)+bw/2, my, clQ(g.Q[i]), zeilen);
  };
  flaeche.addEventListener('pointermove', zeige);
  flaeche.addEventListener('pointerdown', zeige);
  flaeche.addEventListener('pointerleave', ()=>{ teile.forEach(t=>t.p.classList.remove('cl-blass')); clTippWeg(box); });
};

const clZeichnen = ()=>{
  if(!cloudOffen) return;
  clLinien('cl-p-wachstum', CLOUD.wachstum, T('cl_vj_proz'), v=> v==null?T('cl_leer'):clProz(v));
  clLinien('cl-p-umsatz', CLOUD.umsatz, T('cl_mrd_usd'), v=> v==null?T('cl_leer'):clZahl(v,1));
  clSaeulen('cl-p-capex', CLOUD.capex);
};
let clBreite = 0;
addEventListener('resize', ()=>{
  if(!cloudOffen) return;
  const b = document.getElementById('cl-p-wachstum'); if(!b || b.clientWidth===clBreite) return;
  clBreite = b.clientWidth; clearTimeout(clZeichnen.t); clZeichnen.t = setTimeout(clZeichnen, 120);
});
"""

ROUTE = r"""
  const warCloud = cloudOffen; cloudOffen = firma==='cloud';
  if(cloudOffen){
    baueNav('cloud');
    app.innerHTML=cloudSeite();
    clZeichnen();
    document.title=`${T('cl_titel')} · ${T('titel')}`;
    letzteSeite='cloud';
    window.scrollTo(0, warCloud ? yVorher : 0);
    return;
  }
"""

CHIP = ("  h+=`<a class=\"chip cloud${aktiv==='cloud'?' aktiv':''}\" href=\"#/${L}/cloud\">${T('cl_chip')}</a>`;\n")

CSS = """
.chip.cloud.aktiv{background:var(--tinte);color:var(--flaeche);border-color:var(--tinte)}
.cl-kacheln{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:20px 0 0;max-width:980px}
.cl-kachel{background:var(--flaeche);border:1px solid var(--linie);border-radius:2px;padding:13px 15px}
.cl-kachel b{display:block;font-family:var(--disp);font-size:28px;font-weight:700;line-height:1.1;color:var(--tinte)}
.cl-kachel span{display:block;font-size:13.5px;line-height:1.4;color:var(--gedaempft);margin:5px 0 0}
.cl-kachel em{display:block;font-style:normal;font-family:var(--mono);font-size:11.5px;color:var(--schwach);margin:6px 0 0}
.cl-legende{display:flex;flex-wrap:wrap;gap:4px 16px;margin:0 0 8px;font-family:var(--mono);font-size:11.5px;color:var(--gedaempft)}
.cl-legende span{white-space:nowrap}
.cl-legende i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.cl-plot{position:relative;max-width:980px;min-height:250px;touch-action:pan-y}
.cl-svg{display:block;overflow:visible}
.cl-raster{stroke:var(--linie);stroke-width:1;stroke-dasharray:2 3}
.cl-null{stroke:var(--linie-stark);stroke-width:1}
.cl-achse{font-family:var(--mono);font-size:10.5px;fill:var(--schwach)}
.cl-end{font-family:var(--mono);font-size:11px;fill:var(--tinte)}
.cl-summe{font-family:var(--mono);font-size:10.5px;font-weight:500;fill:var(--gedaempft)}
.cl-kreuz{stroke:var(--linie-stark);stroke-width:1}
.cl-teil{transition:opacity .12s}
.cl-teil.cl-blass{opacity:.35}
.cl-tipp{position:absolute;display:none;pointer-events:none;z-index:3;background:var(--flaeche);border:1px solid var(--linie-stark);
  border-radius:2px;padding:8px 10px;box-shadow:0 2px 8px rgba(14,18,24,.12);font-size:12.5px;line-height:1.5;min-width:170px;color:var(--tinte)}
.cl-tipp b{display:block;font-family:var(--mono);font-size:11px;font-weight:600;letter-spacing:.04em;margin:0 0 3px}
.cl-tipp div{display:flex;align-items:center;gap:7px;white-space:nowrap}
.cl-tipp div i{flex:0 0 auto;width:9px;height:9px;border-radius:2px}
.cl-tipp div span{flex:1 1 auto;color:var(--gedaempft)}
.cl-tipp div em{font-style:normal;font-family:var(--mono);font-size:11.5px;color:var(--tinte)}
.cl-tipp div.cl-fett span,.cl-tipp div.cl-fett em{color:var(--tinte);font-weight:600}
.cl-notiz{font-family:var(--mono);font-size:11.5px;line-height:1.55;color:var(--schwach);max-width:92ch;margin:8px 0 0}
.cl-tab{margin:10px 0 0;max-width:980px}
.cl-tab summary{cursor:pointer;font-family:var(--mono);font-size:11.5px;color:var(--gedaempft)}
.cl-tab summary:focus-visible{outline:2px solid var(--akzent);outline-offset:2px}
.cl-tabwrap{overflow-x:auto;max-width:980px}
.cloud table{border-collapse:collapse;font-size:13px;margin:8px 0 0;white-space:nowrap}
.cloud th,.cloud td{padding:6px 10px;border-bottom:1px solid var(--linie);text-align:right}
.cloud thead th{font-family:var(--mono);font-size:10.5px;font-weight:500;letter-spacing:.05em;color:var(--schwach);text-transform:uppercase}
.cloud thead th:first-child{text-align:left}
.cloud tbody th{text-align:left;font-weight:500;color:var(--tinte);white-space:normal;min-width:120px;max-width:260px}
.cloud td{font-family:var(--mono);font-size:12.5px;color:var(--tinte)}
.cloud tbody th i{display:inline-block;width:9px;height:9px;border-radius:2px;margin-right:7px;vertical-align:0}
.cloud td.cl-art{font-family:inherit;font-size:12px;color:var(--gedaempft);text-align:left;white-space:normal;min-width:160px}
.cl-fuss{font-family:var(--mono);font-size:11.5px;line-height:1.6;color:var(--schwach);max-width:92ch;margin:6px 0 30px;overflow-wrap:anywhere}
.cl-fuss a{color:var(--gedaempft)}
@media(max-width:560px){
  .cl-kachel b{font-size:24px}
  .cloud th,.cloud td{padding:5px 7px}
}
"""

TEXTE = {
    "cl_chip": {"de": "Cloud", "en": "Cloud"},
    "cl_titel": {"de": "Cloud", "en": "Cloud"},
    "cl_stand": {"de": "Zahlen bis", "en": "Figures through"},
    "cl_quelle_kurz": {"de": "Quartalsberichte bei der SEC", "en": "Quarterly reports filed with the SEC"},
    "cl_h1": {"de": "Cloud: Wie stark wachsen die Anbieter?", "en": "Cloud: how fast are the providers growing?"},
    "cl_intro": {"de": "Umsatz, Wachstum und Gewinn der großen Cloud-Anbieter je Quartal, dazu was sie und die Neoclouds in Rechenzentren investieren. Ein großer Teil dieses Geldes ist der Umsatz der Chip- und Speicherhersteller weiter oben in der Kette.",
                "en": "Revenue, growth and profit of the large cloud providers by quarter, plus what they and the neoclouds invest in data centres. Much of this money is the revenue of the chip and memory makers further up the chain."},
    "cl_mrd": {"de": "Mrd $", "en": "bn $"},
    "cl_mrd_usd": {"de": "Mrd USD", "en": "USD bn"},
    "cl_zum_vj": {"de": "z. Vj.", "en": "YoY"},
    "cl_vj_proz": {"de": "% z. Vj.", "en": "% YoY"},
    "cl_k_umsatz": {"de": "Cloud-Umsatz im Quartal: AWS, Azure, Google Cloud und Oracle Cloud zusammen",
                    "en": "Cloud revenue in the quarter: AWS, Azure, Google Cloud and Oracle Cloud combined"},
    "cl_k_capex": {"de": "Investitionen im Quartal ({n} Firmen, ohne Leasing)", "en": "Capital spending in the quarter ({n} companies, excluding leases)"},
    "cl_k_quote": {"de": "Investiert je Dollar Cloud-Umsatz (Amazon, Microsoft, Alphabet, Oracle)",
                   "en": "Invested per dollar of cloud revenue (Amazon, Microsoft, Alphabet, Oracle)"},
    "cl_k_quote_h": {"de": "Konzern-Capex enthält auch Logistik und eigene KI", "en": "Group capex also covers logistics and in-house AI"},
    "cl_wachstum": {"de": "Wachstum zum Vorjahresquartal", "en": "Growth over the year-ago quarter"},
    "cl_wachstum_h": {"de": "Wie von den Firmen gemeldet. Alle fünf wachsen seit Mitte 2025 schneller; Oracle OCI und Google Cloud haben sich mehr als verdoppelt, Google zum Teil durch den neu eingerechneten Verkauf von TPU-Systemen.",
                      "en": "As reported by the companies. All five have been accelerating since mid-2025; Oracle OCI and Google Cloud have more than doubled, Google partly through newly included TPU system sales."},
    "cl_bruch": {"de": "Gestrichelt (* im Tooltip) = neue Abgrenzung: Google Cloud mit TPU-Systemverkäufen ab Q2 2026, Alibaba mit T-Head ab Q2 2026, Azure nach Microsofts neuer Definition ab Q3 2026 (vorher „Azure and other cloud services“).",
                 "en": "Dashed (* in the tooltip) = new definition: Google Cloud incl. TPU system sales from Q2 2026, Alibaba incl. T-Head from Q2 2026, Azure under Microsoft's new definition from Q3 2026 (before: \"Azure and other cloud services\")."},
    "cl_umsatz": {"de": "Cloud-Umsatz je Quartal", "en": "Cloud revenue by quarter"},
    "cl_umsatz_h": {"de": "Microsoft meldet Azure erst seit Q3 2026 in Dollar: {az} Mrd USD (Vorjahr {azv}). Die Reihe hier ist „Microsoft Cloud“ mit Microsoft 365 und deshalb nicht mit AWS vergleichbar.",
                    "en": "Microsoft has reported Azure in dollars only since Q3 2026: USD {az} bn (year ago {azv}). The series here is \"Microsoft Cloud\" including Microsoft 365 and therefore not comparable with AWS."},
    "cl_gewinn": {"de": "Gewinn der Cloud-Einheiten im", "en": "Cloud unit profit in"},
    "cl_gewinn_h": {"de": "Umsatz und Ergebnis in Mrd USD. Microsoft und Oracle melden keinen Gewinn für die reine Cloud.",
                    "en": "Revenue and profit in USD bn. Microsoft and Oracle do not report profit for the pure cloud business."},
    "cl_einheit": {"de": "Einheit", "en": "Unit"},
    "cl_umsatz_k": {"de": "Umsatz", "en": "Revenue"},
    "cl_ergebnis": {"de": "Ergebnis", "en": "Profit"},
    "cl_marge": {"de": "Marge", "en": "Margin"},
    "cl_art": {"de": "Art des Ergebnisses", "en": "Profit measure"},
    "cl_art_op": {"de": "Betriebsergebnis des Segments", "en": "Segment operating income"},
    "cl_art_ebita": {"de": "bereinigtes EBITA (non-GAAP)", "en": "adjusted EBITA (non-GAAP)"},
    "cl_art_keins": {"de": "nicht gemeldet", "en": "not reported"},
    "cl_art_lizenz": {"de": "Segmentmarge enthält Lizenzen, daher nicht gezeigt", "en": "segment margin includes licences, so not shown"},
    "cl_capex": {"de": "Investitionen je Quartal", "en": "Capital spending by quarter"},
    "cl_capex_h": {"de": "Ausgaben für Sachanlagen laut Kapitalflussrechnung, ganzer Konzern, ohne Finanzierungsleasing. Meta verkauft keine Cloud, baut aber Rechenzentren für die eigene KI.",
                   "en": "Purchases of property and equipment from the cash flow statement, whole group, excluding finance leases. Meta sells no cloud but builds data centres for its own AI."},
    "cl_summe": {"de": "Summe", "en": "Total"},
    "cl_tabelle": {"de": "Als Tabelle", "en": "As a table"},
    "cl_neo": {"de": "Neoclouds im", "en": "Neoclouds in"},
    "cl_neo_h": {"de": "Reine Anbieter von KI-Rechenleistung. Der Umsatz wächst am schnellsten, unter dem Strich verdient noch keiner Geld, und die Investitionen liegen beim Mehrfachen des Umsatzes. Beträge in Mrd USD.",
                 "en": "Pure providers of AI compute. Revenue grows fastest, none of them makes a net profit yet, and capital spending is several times revenue. Amounts in USD bn."},
    "cl_n_cloud": {"de": "Cloud-Umsatz", "en": "Cloud revenue"},
    "cl_n_op": {"de": "Betriebserg.", "en": "Op. income"},
    "cl_n_netto": {"de": "Netto", "en": "Net"},
    "cl_n_capex": {"de": "Capex", "en": "Capex"},
    "cl_n_quote": {"de": "Capex/Umsatz", "en": "Capex/rev."},
    "cl_n_auftrag": {"de": "Auftragsbest.", "en": "Backlog"},
    "cl_n_schuld": {"de": "Schulden", "en": "Debt"},
    "cl_neo_fuss": {"de": "Ergebnisse, Capex und Schulden für den ganzen Konzern; Cloud-Umsatz bei Nebius und IREN nur das Segment AI Cloud (IREN mit 0,065 Mrd USD Leasing). Über +300 % als Faktor (×). Schulden ohne Leasing. Weitere Neoclouds (Lambda, Crusoe, Nscale) sind nicht börsennotiert.",
                    "en": "Profit, capex and debt for the whole group; cloud revenue for Nebius and IREN is the AI Cloud segment only (IREN incl. USD 0.065 bn of leases). Above +300 % shown as a multiple (×). Debt excludes leases. Other neoclouds (Lambda, Crusoe, Nscale) are not listed."},
    "cl_fuss": {"de": "Kalenderquartale; Oracles Quartal endet einen Monat früher (Ende August für Q3). Alibaba in CNY gemeldet, umgerechnet mit {cny} CNY je USD für alle Quartale. Microsofts Capex hier ohne Finanzierungsleasing, obwohl Microsoft selbst es mitzählt. Daten: speicher_analysen/daten/cloud/cloud_quartale.csv, Rechnungen 17 und 18.",
                "en": "Calendar quarters; Oracle's quarter ends one month earlier (end of August for Q3). Alibaba reports in CNY, converted at {cny} CNY per USD for all quarters. Microsoft capex excludes finance leases, although Microsoft itself counts them. Data: speicher_analysen/daten/cloud/cloud_quartale.csv, scripts 17 and 18."},
    "cl_quellen": {"de": "Letzte Mitteilungen", "en": "Latest releases"},
    "cl_leer": {"de": "k. A.", "en": "n/a"},
}


def _zwischen(s, auf, zu, neu, anker_vor):
    block = auf + neu.strip("\n") + "\n" + zu
    if auf in s:
        return re.sub(re.escape(auf) + ".*?" + re.escape(zu), lambda _: block, s, count=1, flags=re.S), "ersetzt"
    return s.replace(anker_vor, block + anker_vor, 1), "eingefuegt"


def eintragen_in(s):
    pfad = os.path.join(WURZEL, "cloud.json")
    anker_route = "  if(firma && F[firma]){\n    app.innerHTML=firmenseite(firma);"
    anker_chip = "h+=`<a class=\"chip uebersicht${aktiv?'':' aktiv'}\" href=\"#/${L}/\">&#9632; ${T('uebersicht')}</a>`;\n"
    if not os.path.exists(pfad) or anker_route not in s or anker_chip not in s or "const rendite = " not in s:
        return s, ["Cloud: keine Daten oder kein Anker, uebersprungen"]
    schritte = []
    daten = json.load(open(pfad, encoding="utf-8"))
    roh = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    block = '<script id="cloud" type="application/json">%s</script>' % roh
    if 'id="cloud" type="application/json"' in s:
        s = re.sub(r'<script id="cloud" type="application/json">.*?</script>', lambda _: block, s, count=1, flags=re.S)
        schritte.append("Cloudblock ersetzt")
    else:
        m = (re.search(r'(<script id="beobachtung" type="application/json">.*?</script>\n?)', s, re.S)
             or re.search(r'(<script id="wertung" type="application/json">.*?</script>\n?)', s, re.S))
        s = s[:m.end()] + block + "\n" + s[m.end():]
        schritte.append("Cloudblock eingefuegt")
    if "const CLOUD" not in s:
        zeile = "const WERT = JSON.parse(document.getElementById('wertung').textContent);"
        s = s.replace(zeile, zeile + "\nconst CLOUD = JSON.parse(document.getElementById('cloud').textContent);", 1)
    s, wie = _zwischen(s, "/* cloud-hilfe */\n", "/* ende cloud-hilfe */\n", HILFE, "const rendite = ")
    schritte.append("Cloudhilfe " + wie)
    s, wie = _zwischen(s, "  /* cloud-route */\n", "  /* ende cloud-route */\n", ROUTE, anker_route)
    schritte.append("Cloudroute " + wie)
    # Chip hinter dem Beobachtungschip, sonst hinter dem Uebersichtschip
    if "  /* cloud-chip */\n" in s:
        s, wie = _zwischen(s, "  /* cloud-chip */\n", "  /* ende cloud-chip */\n", CHIP, "")
    else:
        m = re.search(r"  h\+=`<a class=\"chip beob[^\n]*\n", s)
        stelle = m.end() if m else s.index(anker_chip) + len(anker_chip)
        s = s[:stelle] + "  /* cloud-chip */\n" + CHIP + "  /* ende cloud-chip */\n" + s[stelle:]
        wie = "eingefuegt"
    schritte.append("Cloudchip " + wie)
    s, wie = _zwischen(s, "/* cloud: anfang */\n", "/* cloud: ende */\n", CSS,
                       "/* beobachtung: anfang */\n" if "/* beobachtung: anfang */\n" in s else ".kz{background:var(--flaeche)")
    schritte.append("Cloud-CSS " + wie)
    m = re.search(r'(<script[^>]*id="texte"[^>]*>)(.*?)(</script>)', s, re.S)
    TX = json.loads(m.group(2))
    TX["t"].update(TEXTE)
    s = s[:m.start(2)] + json.dumps(TX, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]
    schritte.append("Cloud-Texte aktualisiert")
    return s, schritte
