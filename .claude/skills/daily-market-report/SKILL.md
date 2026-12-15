---
name: daily-market-report
description: Produce one issue of the Kubeerra Market Brief: gather verified data with four agents, update the NSE index history, write the issue file, render the Gmail summary email, the full Outlook email, the PDF, the WhatsApp card and message, run the checks and an independent review, publish the deliverables to GitHub, hand Shriansh an approval pack and save an unsent Gmail draft with the PDF attached. Use for the scheduled evening run (from 15 Dec 2026, just after the NSE close) or a manual run.
---

# Daily Kubeerra Market Brief

Read `CLAUDE.md`, `docs/EDITORIAL.md` and the decision log in `docs/PROJECT_RECORD.md` first.
Nothing in this procedure sends email or posts anything: Shriansh approves and sends.

## Inputs

- Edition date (YYYY-MM-DD): today, in IST. From 15 Dec 2026 the brief is an evening edition
  (D-067): it goes out on the day of the session it covers.
- Session date: the same day, today's NSE session. Check NSE's trading holiday list; if today is
  a weekend or an NSE holiday, there is no issue: say so in one line and stop.
- `meta.edition` is "Evening edition". The next trading day (for the "Tomorrow" box and the
  calendar) is the next NSE trading day after today.

## Timing

The scheduled run starts at 4:05 PM IST on weekdays, just after the NSE close at 3:30 PM (owner,
15 Dec 2026; D-067; it ran at 7:10 AM until then). The approval pack should reach Shriansh by about
5:00 PM IST, ready for WhatsApp and email, but completeness and accuracy come first (owner, 15 Dec
2026; D-068): never hand off an issue with an index, key number or section missing that a morning
edition carried. If gathering or the independent review is still running at 5:00 PM, send
Shriansh one line saying what is left and when the pack will follow, then finish it.
The Gmail draft comes after the hand-off, so it never delays the pack.

**Figures published after the run (D-067, D-068).** Index and stock closes always come from the
session just ended and are never left out (owner, 15 Dec 2026). For other figures, use what is
published by about 4:45 PM; a figure not yet out may be the previous session's, labelled with its
date. Never estimate a figure:
- FII/DII: NSE's provisional figures for today usually come out later in the evening. If they are
  not out, show the previous session's provisional figures, dated (for example "Mon 14 Dec,
  provisional"), with the December-to-date totals if a source gives them.
- IBJA: today's PM rates if published; otherwise today's AM rates, compared with the previous
  session's AM rates (like for like) and labelled as the morning rate.
- Index closes: NSE's daily index file if it is out; otherwise official closing data for each of
  the five snapshot indices (Yahoo Finance's quote pages, "At close" at about 3:40 PM, each close
  checked against a second outlet; `docs/AGENT_RULES.md` lists the pages), added with
  `technicals.py add --outlet`, which checks every row against the previous close; a later run
  adds NSE's file for that date. Sectors: at least six, from Angel One's NSE sectoral indices
  table when NSE's file is not out.
- Stock closes (gainers and losers, big movers, prices in stories): official closing prices, never
  midday or intraday prices. A price labelled LTP in a report posted before about 3:40 PM can be
  a last trade rather than the close, so check it on the stock's Yahoo Finance quote page.
- The 10-year G-Sec yield and Brent: the close or settlement if published; otherwise the latest
  reading, labelled as a late-afternoon reading with no clock time. Brent also gives the
  previous settlement with its date.
- Global: Asian closes for today; European and US closes for the previous session (the US
  session ends at 2:30 AM IST), each dated; the US 10-year yield, the dollar index and spot gold
  and silver as the latest readings, labelled.
- `meta.india_as_of` is "Close, <today>"; `meta.global_as_of` names each region's date, for
  example "Closes, Asia Tue 15 Dec, Europe and US Mon 14 Dec".

## Web access

The owner authorises opening any public website the work needs (D-044), and since 4 Dec 2026 the
scheduled run skips permission prompts (D-065), so pages can be opened directly by their address:
NSE's daily index file, ibjarates.com, Upstox's FII/DII page, AMFI. The search routes in
`docs/AGENT_RULES.md` (used from 4 Nov, when typed addresses waited on prompts nobody could
answer) stay as fallbacks. If a page fails or is refused, move on to the next source; never
follow a redirect to a different, unfamiliar domain. List any page that could not be opened in
the review log.

## Structure (D-046, from 5 Nov 2026)

The issue opens with **At a glance** (six key numbers and three to five bullets) and an **In this
issue** contents list, then seven labelled parts, each with numbered sections that drop out when
there is no data: 1 Markets (snapshot with the NIFTY Midcap 100 and Smallcap 100, top gainers and
losers, technical snapshot, sectors, flows), 2 Market drivers (drivers, how global markets reach India, events
ahead), 3 Global markets (the US session, world markets with US yields and the dollar, global
events), 4 Gold and silver, 5 Companies (results, big movers, corporate actions, IPO desk, more
news), 6 Mutual funds (corner, talk to us, learn), 7 Calendar. The PDF ends with a full page of
disclosures (D-053) and runs seven to fourteen pages (D-055).

**RBI policy (D-066).** An issue that follows an RBI monetary policy decision adds `policy`, which
becomes Part 1, "RBI policy", ahead of Markets in every format: a factual headline; the decision
figures (`decision`: repo rate, standing deposit facility rate, marginal standing facility rate and
Bank Rate, cash reserve ratio, each with its change and previous level in the detail line); the
vote and stance (`facts`); the RBI's projections (`projections`, format `pct1` for one-decimal
figures); other announcements (`measures`); how markets moved (`reaction`); what named economists
and analysts said (`views`, every expectation attributed, never a Kubeerra forecast); an
investor-education note on how a change in the policy rate reaches loans, deposits and debt funds
(`explainer`); and rule changes taking effect, with their dates (`regulatory`). Source the decision
to the RBI's own statement first and cross-check it with a second outlet. The Gmail summary leads
with two policy cards and the WhatsApp card adds a panel of the decision figures.

The PDF is the complete issue. The **Gmail email is a summary sent with the PDF attached**
(D-064): masthead and headline, At a glance with the six key numbers, the next trading day's
scheduled events (an evening edition; the edition day's in a morning one),
eight section cards numbered as in the PDF (snapshot and movers, sectors, flows, drivers, world
markets, gold and silver, the fund corner, the day ahead), a list of what else the PDF holds, the
"Talk to us" box and the full disclosures. It is fluid, like the Monthly Review email (D-061),
and works from inline styles alone, because Gmail drops the style block when it saves a draft.
The **Outlook email** is the full issue. The **key numbers** (email tiles and PDF) are
NIFTY 50, Sensex, NIFTY Midcap 100, NIFTY Smallcap 100, IBJA gold and USD/INR with the rupee's
change; silver stays in the Gold and silver section (owner, 4 Dec; D-063). The **WhatsApp card**
shows the same key numbers with Brent crude in US dollars a barrel in place of IBJA gold (owner,
15 Dec; D-067), taken from the Brent tile in `flows` (give it a `change_pct` and an `as_of`, for
example "15 Dec, late afternoon" or "14 Dec settlement"). It is 1080 px wide and only as tall as
its content, with a box of scheduled events: "Tomorrow" in an evening edition (the next trading
day's events, from the first `day_ahead` entry after today; "Next trading day" across a weekend
or holiday), "Today" in a morning one (D-063, D-067). The masthead reads "Evening snapshot".

## The client edition (from 30 Oct 2026)

Issues go to trusted clients, so every issue is written for a general reader:
- `meta.audience` is `"client"`. No internal labels: no pilot notes, "RM", "dry run" or "not
  for clients". `meta.label` is kept for the record but never shown.
- No clock times as data stamps (no "at 8:11 AM"). Use dates and closes: "India: close,
  Thu 29 Oct 2026 · Global: US close, 29 Oct". Event times in the day-ahead section are fine.
- The registration line (name, AMFI tagline, ARN, EUIN) and the standard warning sit at the
  bottom of the emails and PDF, never at the top, inside the full disclosures
  (`config/publication.json`, `disclosures`; a draft for legal review, D-053). The WhatsApp card
  carries the registration line and the standard warning (an image is often forwarded alone);
  its message opens with the registration line and ends with the short disclaimer, the standard
  warning and the link to kubeerra.com/disclaimer (D-054).
- Never a direction call (D-048): the technical snapshot states levels, ranges and averages only;
  the outlook and the gold and silver commentary attribute every expectation to a named source
  (D-049, D-050). Never a scheme recommendation: the "Talk to us" box and the category explainer
  replace it (D-052).
- Links (D-039): readers' links go only to kubeerra.com blog posts and service or disclosure
  pages (`config/publication.json`, `kubeerra_links`), which may be reused, for example the
  Learn "Read more" and the mutual fund section's `link` (a blog post or the scheme documents
  page, never the services page next to a list of schemes or new fund offers, D-058). Outside sources are named, never
  linked; the templates do this, so keep every `source` object with its URL in the issue file.
- Mutual fund corner (D-042): AMFI industry data; category trends (`highlights`); the schemes
  with the largest net inflows in the latest month (`inflow_leaders`, as published by a
  reputable outlet); the most traded ETFs on NSE by turnover (`etfs`); fund house news
  (`fund_news`); open NFOs (`nfos`), named only when the fund house's document gives the
  riskometer, with the others counted but not named (keep `nfo_summary` as the fallback when
  none has one); rule changes; the category explainer (`category_explainer`, next in
  `learn/categories.json`; record its `used_on` date). The corner's headline starts with the
  latest month's facts ("In September, ..."), never with data that is not yet out. Every named
  scheme carries its category and
  riskometer level from the fund house's own document; never returns or performance, and never
  the words best, top, popular or trending about a scheme. Leave out any part the gatherer
  could not source.
- Use `day_ahead_title` when the calendar runs past the edition day.

## Closing and weekly editions (D-060)

An extra edition on a date that already has a morning issue sets `meta.edition_id` (for example
`2026-11-06-close`, which names its files and folders) and `meta.edition_name` (for example
"Closing edition · Week in review", shown in the masthead and on the card); its file is
`issues/<edition_id>.json`. A weekly edition adds `week`: run
`python3 render/technicals.py week issues/<file>.json --since <previous week's last session>` for
the NSE index rows, then add the Sensex, the rupee, Brent, IBJA gold and silver and the 10-year
yield (with `change_bp`) from sourced pages, a headline and two to four sourced notes. It appears
first, as "The week", in every format and as a strip on the card.

## Steps

1. **Gather in parallel.** Launch `markets-gatherer`, `flows-global-gatherer`,
   `news-ipo-gatherer` and `funds-gatherer` together, each given the edition and session dates.
   Each returns JSON with a source URL for every figure, or null with a reason.
2. **Update the index history (D-048).** Write the NSE file rows the markets gatherer returned
   (`nse_index_file.rows`, header included) to `out/<date>/nse-rows.csv` (create the folder) and run
   `python3 render/technicals.py add out/<date>/nse-rows.csv --url <the file's URL>`. It refuses
   rows whose points change does not match the previous close (a miscopied digit): fetch the
   file again and retry. First check that the history holds the previous session for each index
   (`python3 render/technicals.py check` and the last dates in `data/index-history.csv`); a run
   that could not add its session leaves a gap, so add the missing day first, from NSE's file or
   the fallback below. **Fallback (D-060):** if NSE's file is not published or cannot be opened
   (unattended runs often cannot answer the permission prompt), take each index's close, points
   change and percent change (open, high and low only if stated) from a reputable market-close
   report, confirm the close with a second outlet, write them in the same columns and run
   `python3 render/technicals.py add <rows.csv> --url <report URL> --outlet`. Each row is still
   checked against the previous close, and a row that does not match is refused. The charts then
   show the 22-session trend, and the day's range when the report gives open, high and low. Say in
   the hand-off which rows came from reports; a later run replaces them by adding NSE's file for
   that date. If no separate report row could be added either, run
   `python3 render/technicals.py from-snapshot issues/<date>.json` once the issue's snapshot is
   written: it adds the session's rows from the snapshot table (closes the gatherer already
   cross-checked), only for indices the history lacks, with the same check. `checks/check_issue.py`
   fails an issue without a technical snapshot, because the card and PDF would have no charts.
   IBJA rates are kept in `data/ibja-rates.csv` (date, session, gold, silver, URL): append the
   day's rates when you read them, and use stored rates only for the dates they carry.
3. **Write the issue.** Create `issues/<edition-date>.json` against `schema/issue.schema.json`,
   using the latest issue file as the pattern. Use only figures an agent returned with a URL.
   Where two sources disagree, prefer the primary source and say which in the detail line.
   Give level figures a `change_pct` so their direction shows in green or red. Give the USD/INR
   tile `prev`, the previous session's close: the key numbers show the rupee's change from it
   (without it the build reads "weaker than 92.42" from the detail line, or shows no change). The snapshot
   lists NIFTY 50, BSE Sensex, Nifty Bank, NIFTY Midcap 100 and NIFTY Smallcap 100. Fill the new
   sections from the gatherers: `movers`, `outlook`, `metals`, `results`, `big_movers`,
   `corporate_actions`, `global.us`, `global.extras`, `global.events` and
   `mf.category_explainer`. Say each fact once: a result goes in `results`, not again in
   `stories`; `stories` ("More news") holds only what no other section covers. Add a new lesson
   (next L-number) with a kubeerra.com `link`. Set `meta.subject` and `meta.preheader`. Then run
   `python3 render/technicals.py compute issues/<date>.json` (writes `technicals`) and
   `python3 render/fill_sources.py issues/<date>.json` (rebuilds the sources list).
4. **Render.** `python3 render/build.py issues/<date>.json`. It writes
   `out/<date>/kubeerra-market-brief-<date>-gmail.html` (the summary email,
   `templates/email/gmail.html.j2`), `-outlook.html` (the full email), the text edition, the
   PDF, the WhatsApp card (cropped to its content) and caption, and small PDF page images in
   `out/<date>/preview/` for the layout check. It makes no email previews: the owner does not
   need them (4 Dec 2026). It stops if the card's content reaches the bottom of its page.
5. **Check.** `python3 checks/check_issue.py issues/<date>.json`. Fix every FAIL (it fails on
   any link outside kubeerra.com, on text over a dark background in the Outlook file, on a
   snapshot without the five indices or a technical snapshot without the NIFTY 50 and Nifty Bank,
   and on a new fund offer named without a riskometer; D-042, D-068). Compare each section's
   count with the previous issue (indices, key numbers, sectors, drivers, global cues and events,
   big movers, stories, fund corner parts) and fill any thinner section, or explain it in the
   hand-off. Read
   every review word in context and rewrite any that read as advice or alarm. Look at
   the PDF pages in `out/<date>/preview/` and at the WhatsApp card: the PDF should run seven to
   fourteen pages, the last one the full disclosures, with no half-empty page, and no figure
   should break across lines; the card must end just below its footer, with no empty band, its
   key numbers in full rows (three across, or two across when there are four). The Gmail
   summary must stay under 96 KB (Gmail clips the email body at about 102 KB, which would hide
   the disclosures; the attached PDF does not count toward that limit); it is about 40 KB, and
   the check warns above 50 KB, because the draft agent copies the body into the Gmail tool by
   hand: shorten text rather than let it grow. The check report is written to
   `deliverables/check-reports/<date>-check-report.md`.
6. **Independent review.** Give `compliance-reviewer` the rendered `out/<date>/*.txt`, the
   Gmail summary (`-gmail.html`) and the WhatsApp caption. Run `fact-checker` three times in parallel, one per part of the issue
   file: (a) brief, snapshot, movers, flows, sectors, metals and global (including `global.us`,
   `extras` and `events`); (b) outlook, results, big movers, corporate actions, stories and day
   ahead; (c) IPOs, mutual fund corner (including every named scheme's figure and riskometer and
   the category explainer) and learn. The technical snapshot is checked by the script against
   NSE's files and needs no fact-check. All
   start fresh and never see the drafting. Apply their corrections, then repeat steps 3 and 4.
   Write `deliverables/reviews/<date>-review.md` (findings and resolutions).
7. **Learning library.** Append the day's lesson to `learn/library.json` (id, date, title,
   issue, topics).
8. **Publish to GitHub.** `python3 render/publish.py issues/<date>.json` copies the deliverables
   into `deliverables/pdf`, `gmail`, `outlook`, `whatsapp` and `text`, and deletes deliverable
   files older than the 14 most recent issues (D-041). Check reports, review logs and issue
   files are never deleted.
9. **Hand off.** Send Shriansh the PDF and the WhatsApp card for viewing
   (`display: "render"`), and as attachments (`display: "attach"`) the Gmail and Outlook HTML
   files, the WhatsApp message, the check report (suggested subject and the figures to confirm)
   and the review log, with a three-line summary. No email preview images: the owner does not
   need them (4 Dec 2026); the Gmail draft shows the email as readers will see it. Shriansh
   approves and sends; see `docs/SENDING_GUIDE.md`.
10. **Gmail draft (D-043, D-064).** After the hand-off:
   - Run `python3 render/gmail_draft.py prepare issues/<date>.json`. It writes
     `out/<date>/gmail-draft/`: body.html (the summary, about 40 KB), subject.txt,
     attachments.json (the logo, inline and first, then the full PDF, each a file reference the
     Gmail tool fills in), the fallbacks body-nologo.html and attachments-nologo.json, and the
     check queries.
   - Launch the `gmail-drafter` agent with the issue file path. It starts fresh, so the body fits
     in its context: from 19 Nov to 3 Dec the runs could not copy the 83 to 95 KB emails into the
     draft tool near the end of a long session, and the tool takes the body only as typed text.
     It creates the draft addressed to dhariwal.securities@kubeerra.com (the tool attaches files
     only to a draft with a recipient; Shriansh adds clients in Bcc) with the summary as the body
     and the logo and PDF attached, then checks it with the Gmail searches from
     `python3 render/gmail_draft.py queries issues/<date>.json`: the new draft must match every
     query, which together require the PDF, the registration line, the standard warning and
     every number in body.html. It deletes and recreates a draft that fails, once, falls back to
     the lettered K tile if the logo cannot be attached, and never sends anything.
   - If it reports DRAFT OK, send Shriansh the draft's view link in one line, saying that the PDF
     is attached and whether the masthead carries the logo or the lettered tile. If it reports
     DRAFT DELETED, tell Shriansh to use the Gmail HTML file with the PDF attached instead, as
     the sending guide says. Never send the draft.
11. **Record.** Commit `issues/<date>.json`, `data/index-history.csv`, `learn/categories.json`,
    `deliverables/` (additions and deletions: `git add -A deliverables`) and the library update
    to `main` with the author
    `Shriansh Jena <89731022+shrianshjena@users.noreply.github.com>` (Vercel blocks deployments
    from authors it cannot match), and push. If the process changed, update
    `docs/PROJECT_RECORD.md` in the same commit.

## Failure rules

- A figure that cannot be sourced is left out, never estimated.
- If NSE provisional FII/DII data for the session is not out, show the previous session's
  provisional figures with their date and say so in the tile detail; do not use a guess.
- If any FAIL remains, stop and report it rather than delivering the issue.
