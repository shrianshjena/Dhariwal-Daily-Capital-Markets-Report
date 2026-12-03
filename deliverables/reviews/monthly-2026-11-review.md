# Review log: Kubeerra Market Brief · Monthly Review, November 2026

Published Thursday 3 December 2026 as a client edition. Issue file: `issues/monthly/2026-11.json`.
Category data: `data/monthly/2026-11-category-returns.json` (render/category_returns.py, AMFI NAV history).

The independent review used one compliance reviewer (rendered text of the PDF, Gmail email,
WhatsApp message and card) and three fact-checkers (A: markets; B: rupee, commodities, world,
policy and calendar; C: mutual funds, categories and glossary). Each started fresh. All four
returned CHANGES NEEDED. Every change below is applied in the issue file or templates; the
deliverables were rebuilt and checked afterwards.

## Compliance review

| # | Finding | Resolution |
| --- | --- | --- |
| 1 | Category headline ranked categories ("gained most", "lead") | "All six equity categories rose in November, by 7.23% to 12.23% on average" |
| 2 | "Since 8 Oct" column started at the year's low, reading as a timing cue | Column removed from the PDF and every other format |
| 3 | Card showed one-month category bars, sorted high to low, with no benchmark | Card panel now shows AMFI's October industry figures and net inflows by category; WhatsApp list now gives each category with its benchmark for November and one year; categories listed in the order of SEBI's circular everywhere |
| 4 | A named fund (SPDR Gold Shares) shown with a return | Replaced with "Gold also fell in dollar terms" |
| 5 | RBI headline gave an unattributed expectation | "Friday is decision day: all 14 economists in a Moneycontrol survey expected a rate rise" |
| 6 | Page 1 box said "Tomorrow is a key day for markets" | Dated (Friday 4 December) and reported facts only, attributed to Reuters and the Moneycontrol survey |
| 7 | Email calendar line had no source | Email calendar now names its sources, as the PDF does |
| 8 | Analyst quote over 15 words, with "tomorrow" | Paraphrased with the date |
| 9 | Card flows not labelled provisional | Tile label reads "Foreign investors · Nov · provisional" |
| 10 | Turn wording ("turnaround", "reversed", "returned", "firmed", "reversing") | Section renamed "From the October low"; sentences rewritten as what happened |
| 11 | Explainer sourced from a broker; three categories had no minimum | Minimums from SEBI's circular of 26 Feb 2026 (65% for mid cap, small cap and flexi cap); source SEBI and AMFI |
| 12 | "Best month since April 2020" as a headline | "Largest monthly gain since April 2020"; Marketcalls' attributed wording kept in the text |
| 13 | "Fell into a bear market" | "Fell to nearly 21% below its June peak during the month, Outlook Business reported" |
| 14 | Direct plan definition too narrow | "Bought without a distributor, for example on the fund house's website"; glossary adds Growth option, annualised return and hawkish |
| 15 | Chart note mentioned the daily brief's internal store | Reworded |
| 16 | A guide's address uses suitability wording | SIP or lump sum guide removed from the guides row |
| To confirm | Whether the Grievance Redressal Officer named in config/publication.json is current | Owner, 3 Dec: the officer has left. The name is removed and the grievance and WhatsApp number is now +91 77383 03185 (D-062); PDF and email re-rendered |

The reviewer's accuracy notes were also applied: debt inflows "led by" liquid and overnight funds
(the two exceeded the debt total), small cap inflow ₹6,408 crore in text and chart, chart titled
"February to November", SIP accounts "Nearly 10 crore" with September's count, a ten-year
survivorship and recategorisation note, the CAS abbreviation introduced in 2.3, the unsourced
"Mid-December" calendar row removed, and the closing auction glossary entry limited to F&O stocks.

## Fact-check A: markets

Every index level, change, flow figure and sector return matched its source or recomputed
exactly. Changes: the "last expiry settled the old way" sentence now cites Tapetide's market
calendar (Thursday 3 Dec Sensex weekly expiry; next NSE expiry Tue 8 Dec); the record is labelled
intraday; the sector table is called a selection of NSE's sector indices and its headline
reworded. Not verifiable in the review session: IBJA's page and Zee Business (see below).

## Fact-check B: rupee, commodities, world, policy, calendar

Changes: derivatives turnover labelled average daily; "dealers said" replaced by Choice Broking's
Pinky Yadav, who said it; "What stays" relabelled "New timings" (closing auction shortened from
20 to 10 minutes, 3:30 PM to 3:40 PM from 7 Dec; other contracts trade to 3:45 PM, from 3:40 PM),
with Zerodha Z-Connect added as a source; the 7 Dec calendar entry describes the rules taking
effect, not an expiry; rupee closes and October CPI labelled provisional; the Fed odds dated
2 December; the world headline says "emerging markets as a group"; the note says which rows are
price changes; the yield change reads "about −11 bp".

## Fact-check C: mutual funds, categories, glossary

All net flows, assets, SIP, folio and trend figures and all 24 benchmark returns matched.
The gross inflow and outflow figures, blocked for the reviewer, match AMFI's October report as
fetched on 3 Dec (equity 65,581.36 in, 32,587.72 out; debt 14,15,109.84 and 13,01,671.95; hybrid
34,113.53 and 30,599.47; grand total 15,68,132.38 and 13,94,303.39, used with the grand total
assets). Scheme counts: AMFI's NAV file labels two income distribution lines "Growth"
(a multi cap Regular line and a small cap Direct line); render/category_returns.py now reads the
scheme name as well and drops them. Multi cap Regular now counts 33 schemes, as AMFI's October
report does, and its averages moved: November 9.71% to 9.69%, three months 1.69% to 1.71%,
one year 7.03% to 7.29%, three years 12.92% to 13.16%. The remaining differences come from two
schemes launched in November (large and mid cap, small cap) and one flexi cap scheme sold only
through a Direct plan; the intro now says the averages cover schemes with a Regular plan,
Growth option.

## Figures to confirm before sending

- IBJA 999 closing rates: the 30 Nov PM rates (gold ₹1,25,131 per 10 g, silver ₹1,52,369 per kg)
  were confirmed on ibjarates.com on the evening of 3 Dec, once the owner approved the site.
  The page no longer shows 30 Oct; those rates (₹1,40,054 and ₹1,81,344) are the ones the daily
  run stored from IBJA at the time (data/ibja-rates.csv).
- The gross inflow and outflow figures were confirmed again by opening AMFI's October report.
- The Fed odds of about 91.5% (Kitco, 2 Dec) move daily; Kitco's 30 Nov report gave 96.4%.

## Checks after the changes

- PDF: ten pages, the last the full disclosures; no near-empty page; contents fit page 1.
- Gmail email: 77.5 KB (limit 102 KB); no horizontal scrolling from 320 px to 1,440 px with its
  style block, and from 360 px without it (as after pasting into Gmail).
- No em or en dashes; links only to kubeerra.com pages and the firm's email; the standard
  warning verbatim in all four files; registration line at the bottom only.
