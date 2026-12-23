# -*- coding: utf-8 -*-
# Alte Listenpreise fuer GPU-Miete aus archivierten Preisseiten (Internet Archive).
# Eine Kopie je Monat. Damit die Reihe vergleichbar bleibt, zaehlt je GPU immer dieselbe Bauform:
#   A100 40 GB (Lambda), H100 SXM im 8er-Server (Lambda), B200 SXM im 8er-Server (Lambda),
#   H200 SXM "Secure Cloud" (RunPod; Lambda bietet H200 nicht auf Abruf an).
# Aufruf:  python 20_mietpreise_archiv.py <Ordner fuer die HTML-Kopien>
# Schon geladene Kopien werden wiederverwendet. Ausgabe: daten/mietpreise/archivpreise.csv
import csv, html, os, re, subprocess, sys, time

HIER = os.path.dirname(os.path.abspath(__file__))
ZIEL = os.path.join(HIER, "..", "daten", "mietpreise", "archivpreise.csv")
ORDNER = sys.argv[1]
SEITEN = [("lambda", "lambdalabs.com/service/gpu-cloud", "202207", "202503"),
          ("lambda", "lambda.ai/service/gpu-cloud", "202503", "202506"),
          ("lambda", "lambda.ai/pricing", "202506", "202612"),
          ("runpod", "runpod.io/pricing", "202411", "202506")]


def laden(adresse, mindestens):
    for versuch in range(5):
        r = subprocess.run(["curl", "-s", "-L", "-m", "90", "--compressed", adresse], capture_output=True).stdout
        if len(r) >= mindestens and b"Temporarily Offline" not in r:
            return r
        time.sleep(6)
    return b""


def text(roh):
    roh = re.sub(r"<(script|style|noscript).*?</\1>", "", roh, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", roh)))


# 1. Kopien holen
kopien = []
for name, seite, von, bis in SEITEN:
    liste = laden("http://web.archive.org/cdx/search/cdx?url=%s&output=text&fl=timestamp&filter=statuscode:200"
                  "&collapse=timestamp:6&from=%s&to=%s" % (seite, von, bis), 14).decode().split()
    for ts in liste:
        datei = os.path.join(ORDNER, "%s_%s.html" % (name, ts))
        if not os.path.exists(datei):
            inhalt = laden("http://web.archive.org/web/%sid_/https://%s" % (ts, seite), 3000)
            if not inhalt:
                print("nicht ladbar:", name, ts)
                continue
            open(datei, "wb").write(inhalt)
            time.sleep(1.5)
        kopien.append((name, ts, seite, datei))

# 2. Preise lesen
MUSTER = {
    "A100": r"NVIDIA A100(?: SXM| PCIe)?(?: VRAM/GPU)? 40 GB .{0,75}?\$([\d.]+)( / hr| /hr)?",
    "H100": r"NVIDIA H100 SXM(?: New)?(?: Price)?(?: VRAM/GPU)? 80 GB (?:vCPUs )?(?:208|224) .{0,75}?\$([\d.]+)( / hr)?",
    "B200": r"NVIDIA B200 SXM6(?: VRAM/GPU)? 180 GB (?:vCPUs )?208 .{0,75}?\$([\d.]+)( / hr)?",
}
zeilen = []
for name, ts, seite, datei in kopien:
    t = text(open(datei, encoding="utf-8", errors="ignore").read())
    tag = "%s-%s-%s" % (ts[:4], ts[4:6], ts[6:8])
    beleg = "https://web.archive.org/web/%s/https://%s" % (ts, seite)
    if name == "runpod":
        m = re.search(r"H200 SXM .{0,60}?\$ ([\d.]+) /hr Secure Cloud", t)
        if m:
            zeilen.append(["H200", tag, "%.2f" % float(m.group(1)), "RunPod", beleg])
        continue
    for gpu, muster in MUSTER.items():
        m = re.search(muster, t)
        if not m:
            continue
        preis = float(m.group(1))
        # "$20.72 / hr" ohne "/ GPU" ist der Preis des ganzen Servers: durch die GPU-Zahl davor teilen
        if m.group(2):
            anzahl = re.search(r"(\d)x $", t[:m.start()])
            # Januar 2024: zwei Spalten, "2023 Price" und "2024 Price (effective 1/1/2024)"
            neu = re.match(r" ?\$([\d.]+) / hr", t[m.end():])
            if neu and "2024 Price" in t:
                preis = float(neu.group(1))
            preis = preis / int(anzahl.group(1))
        zeilen.append([gpu, tag, "%.2f" % preis, "Lambda", beleg])

zeilen = [z for z in {(z[0], z[1]): z for z in zeilen}.values()]
zeilen.sort()
with open(ZIEL, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["gpu", "datum", "usd_je_gpu_stunde", "anbieter", "beleg"])
    w.writerows(zeilen)
print(len(zeilen), "Preise ->", os.path.normpath(ZIEL))
