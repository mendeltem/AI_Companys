# Wechselkurse und Aktienkurse je Quartal aus Yahoo Finance (Tagesschluss), fuer das Ergebnismodell 16
# Schreibt daten/op_modell/kurse_quartal.csv: Quartalsmittel und Quartalsende
import csv
import datetime
import json
import urllib.request
from pathlib import Path

ZIEL = Path("/home/user/AI_Companys/speicher_analysen/daten/op_modell/kurse_quartal.csv")
REIHEN = {"KRW=X": "krw_usd", "JPY=X": "jpy_usd", "TWD=X": "twd_usd", "285A.T": "kioxia_jpy", "000660.KS": "skhynix_krw"}
bis = int(datetime.datetime.now(datetime.UTC).timestamp())

werte = {}
for symbol, spalte in REIHEN.items():
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?period1=1640995200&period2={bis}&interval=1d"
    r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
    r = r["chart"]["result"][0]
    for t, x in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]):
        if x is None:
            continue
        d = datetime.datetime.fromtimestamp(t, datetime.UTC).date()
        q = f"{d.year}Q{(d.month - 1) // 3 + 1}"
        werte.setdefault(q, {}).setdefault(spalte, []).append((d, x))
    print(symbol, "Tage:", sum(len(v.get(spalte, [])) for v in werte.values()))

kopf = ["quartal"] + [f"{s}_{a}" for s in REIHEN.values() for a in ("mittel", "ende")] + ["letzter_tag", "quelle", "tier", "link"]
with open(ZIEL, "w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n")
    w.writerow(kopf)
    for q in sorted(werte):
        zeile = [q]
        for s in REIHEN.values():
            tage = sorted(werte[q].get(s, []))
            zeile += [round(sum(x for _, x in tage) / len(tage), 4), round(tage[-1][1], 4)] if tage else ["", ""]
        letzter = max(d for v in werte[q].values() for d, _ in v)
        zeile += [letzter.isoformat(), "Yahoo Finance Tagesschluss (Chart-API)", "2", "https://finance.yahoo.com"]
        w.writerow(zeile)
print("geschrieben:", ZIEL)
