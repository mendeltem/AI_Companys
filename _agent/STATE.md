# Working state of this page (nvidia-oekosystem.html, Nvidia ecosystem valuation page)

This file is the update log for the automated nightly maintenance of this site. It is not linked from the page and,
because it sits in a folder that starts with an underscore, GitHub Pages (Jekyll) does not publish it.

- Last nightly check: 2026-12-17
- Last change to the page: 2026-12-17
- Sections checked in the last run: NVDA assessment: Meldungen

## What this page covers

One generated HTML page (German/English/Mongolian interface) with valuation and quarterly figures for listed companies along Nvidia's supply chain. Data blocks are embedded JSON (`analysen.json` -> `<script id="analysen">`, quarters, segments, factories). The nightly job only touches the NVDA assessment: a dated list of Nvidia news (`meldungen` in `analysen.json`, shown under 'Meldungen' in the assessment), each line marked announced or released and linked to the primary source. Financial figures are not touched by this job.

## Per-company checklist

One row per company tab (#/de/<KEY>). A company is checked again when its next expected report date has passed (estimated: quarter end + 91 days + the filing lag of the last quarter).

| Company | Status | Checked | Latest quarter | Next report expected | Note |
|---|---|---|---|---|---|
| AAPL | already current | 2026-12-06 | 2026-09-26 | 2027-02-02 | no new quarter in the primary sources yet |
| ABB | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| AEVA | already current | 2026-12-06 | 2026-09-30 | 2027-02-05 | no new quarter in the primary sources yet |
| ALAB | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| AMAT | already current | 2026-12-06 | 2026-10-25 | 2027-03-10 | no new quarter in the primary sources yet |
| AMBA | updated (figures only) | 2026-12-06 | 2026-10-31 | 2027-03-05 | new quarter 2026-10-31; assessment draft waits for review: Neuestes Quartal (31.10.2026): Umsatzwachstum von 13 auf 6 Pr |
| AMD | already current | 2026-12-06 | 2026-09-26 | 2027-02-03 | no new quarter in the primary sources yet |
| AMKR | already current | 2026-12-06 | 2026-09-30 | 2027-01-26 | no new quarter in the primary sources yet |
| AMSOSR | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| AMZN | already current | 2026-12-06 | 2026-09-30 | 2027-01-29 | no new quarter in the primary sources yet |
| ANET | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| APP | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| ARM | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| ASE | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| ASML | already current | 2026-12-06 | 2026-09-27 | 2027-01-13 | no new quarter in the primary sources yet |
| AVGO | updated (figures only) | 2026-12-17 | 2026-11-01 | 2027-03-17 | new quarter 2026-11-01; assessment draft waits for review: Neues Quartal (35,4 Mrd, 97 Prozent Wachstum nach 86), Kurs 3 |
| CERT | already current | 2026-12-06 | 2026-09-30 | 2027-02-04 | no new quarter in the primary sources yet |
| COHR | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| CRDO | updated (figures only) | 2026-12-06 | 2026-10-31 | 2027-03-03 | new quarter 2026-10-31; assessment held: numbers not in data ['63,9'] |
| CRM | updated (figures only) | 2026-12-06 | 2026-10-31 | 2027-03-04 | new quarter 2026-10-31; assessment draft waits for review: Neues Quartal (Umsatzwachstum 13 statt 11 Prozent, operative  |
| CRWV | already current | 2026-12-06 | 2026-09-30 | 2027-02-11 | no new quarter in the primary sources yet |
| DELL | updated (figures only) | 2026-12-09 | 2026-10-30 | 2027-03-09 | new quarter 2026-10-30; assessment draft waits for review: Neuestes Quartal (Umsatzwachstum 103 statt 58 Prozent, operat |
| DUOL | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| GEV | already current | 2026-12-06 | 2026-09-30 | 2027-01-27 | no new quarter in the primary sources yet |
| GFS | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| GOOGL | already current | 2026-12-06 | 2026-09-30 | 2027-01-28 | no new quarter in the primary sources yet |
| HONHAI | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| HPE | updated (figures only) | 2026-12-15 | 2026-10-31 | 2027-03-15 | new quarter 2026-10-31; assessment draft waits for review: Neues Quartal (31.10.2026): Wachstum 50 statt 34 Prozent, ope |
| HSAI | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| INTC | already current | 2026-12-06 | 2026-09-26 | 2027-01-29 | no new quarter in the primary sources yet |
| INTU | updated (figures only) | 2026-12-06 | 2026-10-31 | 2027-02-18 | new quarter 2026-10-31; assessment draft waits for review: Neuer Kurs 276,65 vom 2026-12-04; KGV 15,8 (Vierquartale) und |
| INVZ | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| ISRG | already current | 2026-12-06 | 2026-09-30 | 2027-01-20 | no new quarter in the primary sources yet |
| KIOXIA | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| KLAC | already current | 2026-12-06 | 2026-09-30 | 2027-01-28 | no new quarter in the primary sources yet |
| LITE | already current | 2026-12-06 | 2026-09-26 | 2027-02-02 | no new quarter in the primary sources yet |
| LLY | already current | 2026-12-06 | 2026-09-30 | 2027-01-28 | no new quarter in the primary sources yet |
| LRCX | already current | 2026-12-06 | 2026-09-27 | 2027-01-21 | no new quarter in the primary sources yet |
| MBLY | already current | 2026-12-06 | 2026-09-26 | 2027-01-28 | no new quarter in the primary sources yet |
| META | already current | 2026-12-06 | 2026-09-30 | 2027-01-21 | no new quarter in the primary sources yet |
| MPWR | already current | 2026-12-06 | 2026-09-30 | 2027-02-02 | no new quarter in the primary sources yet |
| MRVL | updated (figures only) | 2026-12-06 | 2026-10-31 | 2027-03-02 | new quarter 2026-10-31; assessment draft waits for review: Neues Quartal (31.10.2026): KGV 51 statt 149, Netto 8 Prozent |
| MSFT | already current | 2026-12-06 | 2026-09-30 | 2027-01-27 | no new quarter in the primary sources yet |
| MU | updated (figures + assessment, by hand) | 2026-12-17 | 2026-12-03 | 2027-03-18 | Q1 FY27 from the press release of 17.12. (quartale_hand.json until the 10-Q is in XBRL); assessment re-written 17.12. |
| NBIS | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| NOW | already current | 2026-12-06 | 2026-09-30 | 2027-01-27 | no new quarter in the primary sources yet |
| NVDA | already current | 2026-12-06 | 2026-10-25 | 2027-03-10 | no new quarter in the primary sources yet |
| ON | already current | 2026-12-06 | 2026-10-02 | 2027-02-01 | no new quarter in the primary sources yet |
| ORCL | updated (figures only) | 2026-12-16 | 2026-11-30 | 2027-03-16 | new quarter 2026-11-30; assessment draft waits for review: Neuestes Quartal (38 Prozent Wachstum nach 30, 34 Prozent Mar |
| OUST | already current | 2026-12-06 | 2026-09-30 | 2027-02-02 | no new quarter in the primary sources yet |
| PLTR | already current | 2026-12-06 | 2026-09-30 | 2027-02-02 | no new quarter in the primary sources yet |
| QCOM | already current | 2026-12-06 | 2026-09-27 | 2027-02-03 | no new quarter in the primary sources yet |
| ROBOSENSE | already current | 2026-12-17 | 2026-06-30 | 2026-11-13 | no new quarter in the primary sources yet |
| RXRX | already current | 2026-12-06 | 2026-09-30 | 2027-02-01 | no new quarter in the primary sources yet |
| SAMSUNG | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| SDGR | already current | 2026-12-06 | 2026-09-30 | 2027-02-03 | no new quarter in the primary sources yet |
| SKHYNIX | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| SLP | already current | 2026-12-17 | 2026-05-31 | 2026-10-08 | no new quarter in the primary sources yet |
| SMCI | already current | 2026-12-06 | 2026-09-30 | 2027-02-05 | no new quarter in the primary sources yet |
| SNDK | already current | 2026-12-06 | 2026-10-02 | 2027-01-29 | no new quarter in the primary sources yet |
| SONY | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| STM | already current | 2026-12-06 | 2026-09-26 | 2027-01-04 | no new quarter in the primary sources yet |
| TEM | already current | 2026-12-06 | 2026-09-30 | 2027-02-01 | no new quarter in the primary sources yet |
| TSM | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| UMC | already current | 2026-12-06 | 2026-09-30 | 2027-02-13 | no new quarter in the primary sources yet |
| VRT | already current | 2026-12-06 | 2026-09-30 | 2027-01-27 | no new quarter in the primary sources yet |

## Sources used (newest last, with date)

- 2026-12-06 [MRVL: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/MRVL) ()
- 2026-12-06 [CRDO: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/CRDO) ()
- 2026-12-06 [AMBA: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/AMBA) ()
- 2026-12-06 [CRM: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/CRM) ()
- 2026-12-06 [INTU: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/INTU) ()
- 2026-12-07 [American Manufacturing Needs You, NVIDIA’s Suppliers Say](https://blogs.nvidia.com/blog/reindustrializing-america-advanced-semiconductors-supply-chains/) (Nvidia-Blog)
- 2026-12-07 [NVIDIA Open Models Invite Researchers to Break Ground Across Fields](https://blogs.nvidia.com/blog/neurips-open-models-research/) (Nvidia-Blog)
- 2026-12-08 [Perplexity Computer Runs on NVIDIA Accelerated Computing, Speeding Productivity at NVIDIA](https://blogs.nvidia.com/blog/perplexity-computer-accelerated-computing-productivity/) (Nvidia-Blog)
- 2026-12-09 [DELL: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/DELL) ()
- 2026-12-15 [HPE: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/HPE) ()
- 2026-12-16 [ORCL: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/ORCL) ()
- 2026-12-17 [AVGO: updated (figures only)](https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/AVGO) ()

## Open items: candidate news not yet added

- none

## Update procedure

1. Pull the repository (git pull --rebase).
2. Collect news since the last run from the primary-source feeds below (company newsrooms, research blogs, journals).
3. Triage: keep only items that are (board) a concrete AI use case with a named organisation and a measurable
   outcome, or (Nvidia page) Nvidia product, model, partnership or financial news. Fetch each primary page; it must
   answer HTTP 200.
4. Extract the key facts from the primary page; mark each item announced / early access / released / pilot / production.
5. Check against the current page text; skip what the page already says.
6. Draft one short dated sentence in the page's own style and language(s), with the source link. Every number must
   appear in the source. Nvidia page: observed facts only, no what-if.
7. Apply at most 3 edits per night; everything else goes to the candidate list below.
8. Gates: every new link answers HTTP 200; the page loads headless with 0 console errors; no internal or personal
   data in the diff; author mendeltem without co-author lines. Then one commit, pull --rebase, push.
   Any failed gate: no push. Undo a published update with `git revert <commit>`.
9. Date rule (user, 01.12.2026): whenever something is updated, also update every date on the page that refers to
   it -- "Stand"/"as of"/last-updated stamps, per-section and per-company dates, "Quartal bis" rows. Never touch a
   date whose content was not re-checked. In this job: a news line carries its own date; a card update moves the
   board's "As of" date; quarter and price refreshes (repo tools quartale.py, kurse.py) set their own stamps; a
   company's assessment date ("Einordnung", analysen.json "stand") changes only when its whole text was re-checked.

## Primary-source feeds

- NVIDIA Newsroom: https://nvidianews.nvidia.com/releases.xml

<!-- state-json
{
 "last_run": "2026-12-17",
 "last_update": "2026-12-17",
 "sections_checked": [
  "NVDA assessment: Meldungen"
 ],
 "sources": [
  {
   "date": "2026-12-06",
   "title": "MRVL: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/MRVL",
   "feed": ""
  },
  {
   "date": "2026-12-06",
   "title": "CRDO: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/CRDO",
   "feed": ""
  },
  {
   "date": "2026-12-06",
   "title": "AMBA: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/AMBA",
   "feed": ""
  },
  {
   "date": "2026-12-06",
   "title": "CRM: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/CRM",
   "feed": ""
  },
  {
   "date": "2026-12-06",
   "title": "INTU: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/INTU",
   "feed": ""
  },
  {
   "date": "2026-12-07",
   "title": "American Manufacturing Needs You, NVIDIA’s Suppliers Say",
   "url": "https://blogs.nvidia.com/blog/reindustrializing-america-advanced-semiconductors-supply-chains/",
   "feed": "Nvidia-Blog"
  },
  {
   "date": "2026-12-07",
   "title": "NVIDIA Open Models Invite Researchers to Break Ground Across Fields",
   "url": "https://blogs.nvidia.com/blog/neurips-open-models-research/",
   "feed": "Nvidia-Blog"
  },
  {
   "date": "2026-12-08",
   "title": "Perplexity Computer Runs on NVIDIA Accelerated Computing, Speeding Productivity at NVIDIA",
   "url": "https://blogs.nvidia.com/blog/perplexity-computer-accelerated-computing-productivity/",
   "feed": "Nvidia-Blog"
  },
  {
   "date": "2026-12-09",
   "title": "DELL: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/DELL",
   "feed": ""
  },
  {
   "date": "2026-12-15",
   "title": "HPE: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/HPE",
   "feed": ""
  },
  {
   "date": "2026-12-16",
   "title": "ORCL: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/ORCL",
   "feed": ""
  },
  {
   "date": "2026-12-17",
   "title": "AVGO: updated (figures only)",
   "url": "https://mendeltem.github.io/AI_Companys/nvidia-oekosystem.html#/de/AVGO",
   "feed": ""
  }
 ],
 "candidates": [],
 "firmen": {
  "NVDA": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-25",
   "next_report": "2027-03-10",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AVGO": {
   "checked": "2026-12-17",
   "latest_quarter": "2026-11-01",
   "next_report": "2027-03-17",
   "note": "new quarter 2026-11-01; assessment draft waits for review: Neues Quartal (35,4 Mrd, 97 Prozent Wachstum nach 86), Kurs 349,95, KGV 37,6/27,",
   "status": "updated (figures only)"
  },
  "AMD": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-26",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ARM": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "MRVL": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-31",
   "next_report": "2027-03-02",
   "note": "new quarter 2026-10-31; assessment draft waits for review: Neues Quartal (31.10.2026): KGV 51 statt 149, Netto 8 Prozent ueber operativ sta",
   "status": "updated (figures only)"
  },
  "TSM": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "INTC": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-26",
   "next_report": "2027-01-29",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "UMC": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "GFS": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ASML": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-27",
   "next_report": "2027-01-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AMAT": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-25",
   "next_report": "2027-03-10",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "LRCX": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-27",
   "next_report": "2027-01-21",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "KLAC": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-28",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "SKHYNIX": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "SAMSUNG": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "MU": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-03",
   "next_report": "2027-01-08",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "SNDK": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-02",
   "next_report": "2027-01-29",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "KIOXIA": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ASE": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AMKR": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-26",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ANET": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "COHR": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ALAB": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "CRDO": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-31",
   "next_report": "2027-03-03",
   "note": "new quarter 2026-10-31; assessment held: numbers not in data ['63,9']",
   "status": "updated (figures only)"
  },
  "DELL": {
   "checked": "2026-12-09",
   "latest_quarter": "2026-10-30",
   "next_report": "2027-03-09",
   "note": "new quarter 2026-10-30; assessment draft waits for review: Neuestes Quartal (Umsatzwachstum 103 statt 58 Prozent, operative Marge 14 statt ",
   "status": "updated (figures only)"
  },
  "SMCI": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-05",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "HONHAI": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "VRT": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-27",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "GEV": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-27",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "MPWR": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-02",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "MSFT": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-27",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "GOOGL": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-28",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AMZN": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-29",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "META": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-21",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ORCL": {
   "checked": "2026-12-16",
   "latest_quarter": "2026-11-30",
   "next_report": "2027-03-16",
   "note": "new quarter 2026-11-30; assessment draft waits for review: Neuestes Quartal (38 Prozent Wachstum nach 30, 34 Prozent Marge) und KGV 16,7 au",
   "status": "updated (figures only)"
  },
  "CRWV": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-11",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "NBIS": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "SONY": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AMSOSR": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "LITE": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-26",
   "next_report": "2027-02-02",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "STM": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-26",
   "next_report": "2027-01-04",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ON": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-02",
   "next_report": "2027-02-01",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "HSAI": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ROBOSENSE": {
   "checked": "2026-12-17",
   "latest_quarter": "2026-06-30",
   "next_report": "2026-11-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "OUST": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-02",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AEVA": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-05",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "INVZ": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "MBLY": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-26",
   "next_report": "2027-01-28",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AMBA": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-31",
   "next_report": "2027-03-05",
   "note": "new quarter 2026-10-31; assessment draft waits for review: Neuestes Quartal (31.10.2026): Umsatzwachstum von 13 auf 6 Prozent, operative Ma",
   "status": "updated (figures only)"
  },
  "QCOM": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-27",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ABB": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-13",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "ISRG": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-20",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "AAPL": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-26",
   "next_report": "2027-02-02",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "SDGR": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "CERT": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-04",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "SLP": {
   "checked": "2026-12-17",
   "latest_quarter": "2026-05-31",
   "next_report": "2026-10-08",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "TEM": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-01",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "RXRX": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-01",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "LLY": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-28",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "PLTR": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-02",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "APP": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "NOW": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-01-27",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "CRM": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-31",
   "next_report": "2027-03-04",
   "note": "new quarter 2026-10-31; assessment draft waits for review: Neues Quartal (Umsatzwachstum 13 statt 11 Prozent, operative Marge 23 statt 21 P",
   "status": "updated (figures only)"
  },
  "INTU": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-10-31",
   "next_report": "2027-02-18",
   "note": "new quarter 2026-10-31; assessment draft waits for review: Neuer Kurs 276,65 vom 2026-12-04; KGV 15,8 (Vierquartale) und 26,7 (Quartal mal ",
   "status": "updated (figures only)"
  },
  "DUOL": {
   "checked": "2026-12-06",
   "latest_quarter": "2026-09-30",
   "next_report": "2027-02-03",
   "note": "no new quarter in the primary sources yet",
   "status": "already current"
  },
  "HPE": {
   "checked": "2026-12-15",
   "latest_quarter": "2026-10-31",
   "next_report": "2027-03-15",
   "note": "new quarter 2026-10-31; assessment draft waits for review: Neues Quartal (31.10.2026): Wachstum 50 statt 34 Prozent, operative Marge 13 sta",
   "status": "updated (figures only)"
  }
 }
}
-->
