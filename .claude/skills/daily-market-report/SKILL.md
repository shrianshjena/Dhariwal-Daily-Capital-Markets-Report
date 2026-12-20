---
name: daily-market-report
description: Produce one issue of the Kubeerra Market Brief: gather verified data with four agents, update the NSE index history, write the issue file, render the Gmail summary email, the full Outlook email, the PDF, the WhatsApp card and message, run the checks and an independent review, publish the deliverables to GitHub, hand Shriansh the pack and stage the issue for the 7:00 AM email send. Use for the scheduled 8 PM run (from 21 Dec 2026, after the NSE close) or a manual run.
---

# Daily Kubeerra Market Brief

Read `CLAUDE.md`, `docs/EDITORIAL.md` and the decision log in `docs/PROJECT_RECORD.md` first.
Nothing in this procedure sends email or posts anything, and it never creates a Gmail draft. The
run stages the issue (step 9); the Kubeerra Apps Script emails it at 7:00 AM on the edition date
to the clients under the Google Contacts label "Kubeerra Market Brief", only if it is marked
ready, and Shriansh can stop a send with a HOLD email (owner, 20 Dec 2026; D-070).

## Inputs

- Edition date (YYYY-MM-DD): the next NSE trading day after today, the morning clients receive
  the issue at 7:00 AM (D-070, from 21 Dec 2026; the evening editions of 15 to 18 Dec went out on
  the session day). Friday's issue is for Monday; before a trading holiday, it is for the next
  trading day.
- Session date: today, the NSE session that closed at 3:30 PM. Check NSE's trading holiday list;
  if today is a weekend or an NSE holiday, there is no issue: say so in one line and stop.
- `meta.edition` is "Morning edition": the masthead reads "Morning snapshot" and the events box
  "Today", with the edition date's events. The first `day_ahead` entry is the edition date.

## Timing

The scheduled run starts at 8:00 PM IST on weekdays (owner, 20 Dec 2026; D-070; 4:05 PM from 15
to 18 Dec, 7:10 AM before that), when NSE's daily files, the provisional FII/DII figures, IBJA's
afternoon rates and the rupee and bond closes are out. Completeness and accuracy come first
(D-068): never stage an issue with an index, key number or section missing that the previous
issue carried. The pack should reach Shriansh by about midnight. The issue must be staged
(step 9) by 6:30 AM; otherwise the 7:00 AM send reports "no brief today" and nothing goes out.

**Figures at 8 PM (D-067, D-068, D-070).** Index and stock closes always come from the session
just ended and are never left out (owner, 15 Dec 2026). For other figures, use what is published
when the issue is written; a figure not yet out may be the previous session's, labelled with its
date. Never estimate a figure:
- FII/DII: NSE's provisional figures for today; if they are not out, the previous session's,
  dated (for example "Mon 14 Dec, provisional"), with month-to-date totals if a source gives them.
- IBJA: today's PM rates; if they are not published, today's AM rates, compared with the previous
  session's AM rates (like for like) and labelled as the morning rate.
- Index closes: NSE's daily index file for today; if it cannot be opened, official closing data
  for each of the five snapshot indices (Yahoo Finance's "At close" quote pages, each close
  checked against a second outlet; `docs/AGENT_RULES.md` lists the pages), added with
  `technicals.py add --outlet`, which checks every row against the previous close; a later run
  adds NSE's file for that date. Sectors: at least six, from NSE's file or Angel One's NSE
  sectoral indices table.
- Stock closes (gainers and losers, big movers, prices in stories): official closing prices
  (NSE's bhavcopy, or the stock's Yahoo Finance quote page), never midday or intraday prices.
- The rupee and the 10-year G-Sec yield: today's closes. Brent: the latest reading, labelled
  with no clock time (the settlement comes at about 1:00 AM IST), and the previous settlement
  with its date.
- Global: Asian closes for today; European closes for today if published (Europe closes at about
  10:00 PM IST in winter), otherwise the latest reading or the previous session's, labelled; US
  closes for the previous session (the US session runs from 8:00 PM to 2:30 AM IST), each dated;
  the US 10-year yield, the dollar index and spot gold and silver as the latest readings,
  labelled.
- `meta.india_as_of` is "Close, <session date>"; `meta.global_as_of` names each region's date,
  for example "Closes, Asia and Europe Mon 21 Dec, US Fri 18 Dec".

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
its content, with a box of scheduled events: "Today" in a morning edition, with the edition date's events
(from 21 Dec 2026, D-070), "Tomorrow" in an evening one (15 to 18 Dec, D-067). The masthead
reads "Morning snapshot".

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
   the check warns above 50 KB to leave room: shorten text rather than let it grow. The check
   report is written to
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
9. **Stage the send (D-070).** `python3 render/send_prep.py issues/<date>.json`. It writes
   `deliverables/send/<date>/` (the published Gmail summary with its logo inline, the logo and a
   plain-text part), the manifest `deliverables/send/<date>.json` and `latest.json`, which the
   Kubeerra Apps Script reads from GitHub at 7:00 AM on the edition date. It marks the issue
   ready only when its check report has no FAIL and its review log exists (exit code 2 when it
   is not ready); the Apps Script then emails each client under the Google Contacts label
   "Kubeerra Market Brief" their own copy, or, for an issue not marked ready, tells Shriansh and
   sends nothing. Never create a Gmail draft and never send email from the run.
10. **Hand off.** Send Shriansh the PDF and the WhatsApp card for viewing
   (`display: "render"`), and as attachments (`display: "attach"`) the Gmail and Outlook HTML
   files, the WhatsApp message, the check report (suggested subject and the figures to confirm)
   and the review log, with a three-line summary. End it with the send line: "This issue goes to
   the clients under "Kubeerra Market Brief" at 7:00 AM on <edition date>. To stop it, email
   HOLD from your address to kubeerra@dhariwalsecurities.com before 6:45 AM." If step 9 staged
   it as not ready, say so instead and give the reason. No email preview images (4 Dec 2026).
   See `docs/SENDING_GUIDE.md`.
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
- If any FAIL remains, still run step 9, which stages the issue as not ready so the 7:00 AM send
  tells Shriansh instead of sending, commit, and report the FAIL in the hand-off.
