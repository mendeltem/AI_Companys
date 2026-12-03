# Holt die Ausbau-Daten aus den beiden Schwesterseiten und legt sie als Schnappschuss ab:
#
#   Supply Atlas 3D     -> Standorte von Rechenzentren, Kraftwerken, Speicher- und Chipfabriken (mit Status)
#   AI Use Cases Board  -> Nachfrage: Zahl der Anwendungen nach Reife, Wachstum und Rechenart,
#                          dazu der Cluster "Compute- und Energie-Substrat" und die Einsatzorte
#
# Ergebnis: speicher_analysen/daten/ausbau_quellen.json, gelesen von werkzeuge/ausbau_seite.py.
# Die Seiten werden nur gelesen und zerlegt, nichts davon wird ausgefuehrt.
#
# Beide Quellen sind zweisprachig; die englischen Texte kommen als Felder mit _en mit.
#
#   python werkzeuge/ausbau_quellen.py

import collections
import json
import re
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "speicher_analysen" / "daten" / "ausbau_quellen.json"
ATLAS = "https://mendeltem.github.io/Supply_Atlas3D/"
BOARD = "https://mendeltem.github.io/ai_use_cases_overview/"


def holen(url):
    anfrage = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (AI_Companys ausbau_quellen)"})
    return urllib.request.urlopen(anfrage, timeout=60).read().decode("utf-8")


def js_nach_json(t):
    # Datenliteral aus JavaScript in JSON: Kommentare weg, nackte Schluessel in Anfuehrungszeichen,
    # Aufrufe wie U(...) und E(...) werden zu Listen, haengende Kommas weg.
    aus, i, n = [], 0, len(t)
    while i < n:
        c = t[i]
        if c in "\"'":
            j, teile = i + 1, []
            while t[j] != c:
                if t[j] == "\\":
                    teile.append(t[j:j + 2])
                    j += 2
                    continue
                teile.append(t[j])
                j += 1
            s = "".join(teile)
            if c == "'":
                s = s.replace("\\'", "'").replace('"', '\\"')
            aus.append('"' + s + '"')
            i = j + 1
            continue
        if t.startswith("/*", i):
            i = t.index("*/", i) + 2
            continue
        if t.startswith("//", i):
            i = t.find("\n", i)
            i = n if i < 0 else i
            continue
        m = re.match(r"[A-Za-z_$][A-Za-z0-9_$]*", t[i:])
        if m:
            w = m.group(0)
            k = i + len(w)
            while k < n and t[k] in " \t\r\n":
                k += 1
            if k < n and t[k] == ":" and w not in ("true", "false", "null"):
                aus.append('"' + w + '"')
            elif k < n and t[k] == "(":
                aus.append("[")
                i = k + 1
                continue
            else:
                aus.append(w)
            i += len(w)
            continue
        aus.append({"(": "[", ")": "]"}.get(c, c))
        i += 1
    return json.loads(re.sub(r",(\s*[\]}])", r"\1", "".join(aus)))


def konstante(html, name):
    # Den Wert von "const NAME = [...]" oder "{...}" ausschneiden, Klammern zaehlen, Strings ueberspringen.
    a = html.index(f"const {name} = ") + len(f"const {name} = ")
    tiefe, i, in_str = 0, a, None
    while True:
        c = html[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == in_str:
                in_str = None
        elif c in "\"'":
            in_str = c
        elif c in "[{":
            tiefe += 1
        elif c in "]}":
            tiefe -= 1
            if tiefe == 0:
                return js_nach_json(html[a:i + 1])
        i += 1


# Supply Atlas: Standorte
atlas = holen(ATLAS)
STATUS = konstante(atlas, "SITE_STATUS")
schichten = {
    "rechenzentren": (konstante(atlas, "DCS"), konstante(atlas, "DC_META")),
    "kraftwerke": (konstante(atlas, "POWER"), konstante(atlas, "POWER_META")),
    "speicher": (konstante(atlas, "MEM"), konstante(atlas, "MEM_META")),
    "fabs": ([x for x in konstante(atlas, "PLANTS") if x.get("t") in ("fab", "pack")], konstante(atlas, "PLANT_META")),
}
standorte = []
for schicht, (liste, meta) in schichten.items():
    for x in liste:
        m = meta.get(x.get("t"), {})
        standorte.append({
            "schicht": schicht, "name": x["n"], "land": x.get("c"), "lat": x["la"], "lon": x["lo"],
            "art": m.get("de", x.get("t")), "art_en": m.get("en"), "status": x.get("st"), "betreiber": x.get("ow"),
            # pv = heutige Groesse (bei Rechenzentren MW IT-Last), cp = Ausbauziel, beides in der Einheit ud
            "jahr": x.get("yr"), "wert": x.get("pv"), "ziel": x.get("cp"), "einheit": m.get("ud"), "einheit_en": m.get("ue"),
            "notiz": x.get("nd"), "notiz_en": x.get("ne"), "quelle": "Supply Atlas 3D", "link": ATLAS,
        })
print("Supply Atlas:", collections.Counter(s["schicht"] for s in standorte))

# Use-Case-Board: Nachfrage
board = holen(BOARD)
UC = konstante(board, "UC")
COMPUTE = konstante(board, "COMPUTE")
CLUSTER = {c["n"]: c["title"] for c in konstante(board, "CLUSTERS")}
einsatz = json.loads(holen(BOARD + "deployments.json"))["use_cases"]

# Aufbau eines Eintrags: U(cluster, anbieter, reife, stufe, wachstum, E(name), E(kennzahl), ...); E = [en, de]
nachfrage = {
    "anzahl": len(UC),
    "reife": dict(collections.Counter(u[2] for u in UC)),
    "wachstum": dict(collections.Counter(u[4] for u in UC)),
    "rechenart": dict(collections.Counter(v[1] for v in COMPUTE.values())),
    "rechenstufe": dict(collections.Counter(str(v[0]) for v in COMPUTE.values())),
    "einsatzorte": sum(len(v.get("places", [])) for v in einsatz.values()),
    "substrat": [{"name": u[5][1], "name_en": u[5][0], "anbieter": u[1], "reife": u[2], "wachstum": u[4],
                  "kennzahl": u[6][1], "kennzahl_en": u[6][0]}
                 for u in UC if u[0] == 13],
    "cluster": [{"name": CLUSTER[n]["de"], "name_en": CLUSTER[n].get("en"), "anzahl": k,
                 "explosiv_stark": sum(1 for u in UC if u[0] == n and u[4] in ("explosive", "strong"))}
                for n, k in collections.Counter(u[0] for u in UC).most_common()],
    "orte": [{"name": v["name"]["de"], "name_en": v["name"].get("en"), "ort": p["n"], "lat": p["la"], "lon": p["lo"],
              "notiz": p.get("de"), "notiz_en": p.get("en"), "link": p.get("src")}
             for v in einsatz.values() for p in v.get("places", []) if "la" in p],
}
print("Use Cases:", nachfrage["anzahl"], nachfrage["reife"], nachfrage["wachstum"], "Orte", len(nachfrage["orte"]))

json.dump({"_stand": date.today().isoformat(), "_quellen": {"atlas": ATLAS, "board": BOARD},
           "status": {k: v["de"] for k, v in STATUS.items()}, "status_en": {k: v["en"] for k, v in STATUS.items()},
           "standorte": standorte, "nachfrage": nachfrage},
          open(ZIEL, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("->", ZIEL.relative_to(ROOT))
