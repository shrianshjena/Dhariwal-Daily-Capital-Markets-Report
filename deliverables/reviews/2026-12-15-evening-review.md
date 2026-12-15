# Review log: Kubeerra Market Brief, Tue 15 Dec 2026, evening edition (client edition 029)

Session covered: Tue 15 Dec 2026, the day of the edition. This is the first evening edition
(D-067): a manual run started at about 4:05 PM IST at the owner's request, after the NSE close;
the scheduled task takes over from Wed 16 Dec at 4:05 PM IST. Four gatherers (markets, flows and
global, news and IPOs, funds), then a compliance review (text edition, Gmail summary, WhatsApp
message) and three fact-checkers (markets, flows, metals and global; outlook, news and calendar;
IPOs, funds and lesson), all started fresh. Final automated check: 0 FAIL, 4 WARN (the full
Outlook file at about 159 KB, which matters only if a Gmail reader receives the Outlook copy; the
7:00 PM time of a scheduled event and the 10:00 AM listing times of two IPOs, which are event
times, not data stamps). Gmail summary about 43 KB; PDF 14 pages, disclosures on the last.

## Figures published after the run, and gaps (D-067)

- **NSE's daily index files** could not be opened from the workspace (nsearchives.nseindia.com
  and niftyindices.com timed out or refused; the 15 Dec file was also not yet published at run
  time). The 14 Dec history rows now come from NSE's 14 Dec file, replacing the earlier outlet
  rows; the 15 Dec NIFTY 50 row comes from Angel One's market-close report (`--outlet`), and it
  passed the previous-close check. A later run should add NSE's 15 Dec file to replace it.
- **Nifty Bank, NIFTY Midcap 100 and NIFTY Smallcap 100** (restored after the owner's review, see
  below): Yahoo Finance's closing quotes ("At close", about 3:41 PM), each matching the stored
  14 Dec close plus its points change; the Midcap 100 change matches Upstox News and Business
  Standard (+0.01%), the Smallcap 100 close matches Upstox News, and Nifty Bank also matched
  5paisa's page (not cited: the site links to grey market premium content). The NIFTY 50's open,
  high and low also come from Yahoo Finance. India VIX is not shown, as in the morning edition.
- **Sectors:** Angel One's NSE sectoral indices table (three up, three down), as in the morning
  edition; no full NSE scoreboard until NSE's file is out.
- **USD/INR:** Monday's close of 92.17 (PTI), dated "14 Dec" in every format; Tuesday's close was
  not yet published. The rupee's opening (91.95) and early trade (92.02) are in the detail line.
- **FII and DII:** Monday 14 Dec, provisional, dated as such.
- **10-year G-Sec:** a midday reading (7.19%, down 1.5 bp from Monday's 7.205%), labelled.
- **Brent:** the 14 Dec front-month settlement ($84.78) on the card and the tile, because the
  late-afternoon readings from different sources disagreed; a late-afternoon reading near $83.4
  (Trading Economics) is in the detail line.
- **IBJA:** the 15 Dec morning rates (gold ₹1,25,956, silver ₹1,48,001), compared with the 14 Dec
  morning rates, labelled AM everywhere. The 14 Dec AM and PM rates and the 15 Dec AM rates were
  read from ibjarates.com in the workspace shell and added to `data/ibja-rates.csv`.
- **Global:** Asian closes for Tue 15 Dec; European and US closes for Mon 14 Dec; the US 10-year
  yield and the dollar index as late-afternoon readings (India time) on Tue 15 Dec.

## Fact-check findings and resolutions

All three fact-checkers' corrections were applied before the compliance review's:

- IPO desk: OYO's issuer named as "PRISM (OYO's parent)".
- Fund corner: passive assets grew on "net inflows and mark-to-market gains"; the KYC rule
  rewritten to SEBI's wording (all folios, zero balance for six months, easier on-boarding); debt
  fund net outflows corrected to ₹28,667.24 crore; UTI's fund news dropped (it pointed to one
  scheme without a riskometer, D-042).
- World markets: China described as lacklustre in November (AP); AI-related shares "rose but
  pared" their gains (AP); the US 10-year yield set to 4.86%.
- At a glance: ANI removed from the first bullet's sources; "substantially concluded" used for the
  trade talks, here and in the story, with the USTR and Commerce Department points attributed
  separately.
- Gold and silver: the headline compares with Monday morning's IBJA rates; the ETF outflow figure
  credited to the page that reported it.
- Gainers and losers: the extra sources set to ChiniMandi and Upstox.
- Stories: GAIL and Petronet moves labelled "midday" and sourced to Kotak Neo only; Vodafone Idea
  "in intraday trade", without the five-day-fall clause; UltraTech's plan "announced on 14 Dec";
  Yatra's "promoters".
- Market drivers: the rupee "opened stronger, near 92" (the "nine-month high" wording dropped as
  it conflicted with Reuters); the crude driver retitled "Crude eased in the afternoon"; the flash
  PMI event reworded.
- Calendar: listing times removed from the day-ahead entries; Svatantra Microfin, Sillverton and
  Appl Containers listings added; Patanjali Foods source address corrected.
- Not changed: the IBJA AM and PM labels (first table AM, second PM, as `docs/AGENT_RULES.md`
  says); small drift in live readings (spot gold, the dollar index) between the gatherer's and the
  checker's visits.

## Compliance review findings and resolutions

Verdict before fixes: changes needed (1 must-fix, 5 should-fix, 12 notes); no advice, IPO-view,
scheme-performance, disclosure or link breaches.

1. **Must-fix, US 10-year yield and dollar index undated and inconsistent with 3.1:** both rows
   now carry "15 Dec, late afternoon (India time)" (Gmail heading, PDF, Outlook, WhatsApp); the
   text edition's footnote says they are late-afternoon readings and that the yield's change is
   measured from Monday's final 4.851% (Babypips); 3.1 now gives AP's 4.86% at the close and the
   4.851% end of day. Resolved.
2. **Spot gold and silver not labelled as daytime readings:** "Spot gold, 15 Dec, late afternoon
   (India time)" and "Spot silver, 15 Dec, intraday" (FXStreet's reading). Resolved.
3. **Gold tile in the text and PDF without the IBJA session:** the build now adds "IBJA AM,
   15 Dec" to the gold tile whenever the morning rate is used. Resolved.
4. **Gmail note made USD/INR read as Tuesday's close:** the note under the key numbers (Gmail,
   Outlook, PDF) now says the rupee's close is Monday 14 Dec's and that Tuesday's was not yet
   published, whenever the tile carries an older close. Resolved.
5. **Oracle result against an unnamed estimate, from a social-media account:** the sentence and
   its source were dropped. Resolved.
6. **UTI fund news without a riskometer:** already dropped by the fact-check round. Resolved.
7. Officials not named: "government officials cited by Business Standard said ... may take three
   to four months", matching the article. Applied.
8. Exness price levels: the two dollar levels removed; the view stays attributed with "These are
   his views, not Kubeerra's." Applied.
9. Dollar sentence in Kubeerra's voice: now "The dollar reaches India through the rupee and
   foreign portfolio flows." Applied.
10. Education next to new fund offers: the Learn piece no longer mentions the three open life
    cycle fund offers. The Large & Mid Cap category explainer stays: it is the next category in
    the rotation (`learn/categories.json`), not chosen for the NFO. Owner's call.
11. Brent settlement timing: "Tuesday's settlement comes after this brief." Applied.
12. Daytime figures (GAIL and Petronet at midday, Fibe's subscription by late afternoon on 14 Dec):
    kept, labelled; final figures were not gathered. Owner's call.
13. Sources: the technical snapshot now names Angel One's market-close report for 15 Dec; the Bank
    of Korea and ETF item, sourced only to a bullion dealer, was dropped; "Kotak Neo's Anindya
    Banerjee" was checked and kept (Business Standard calls him "Head of Commodity, Currency and
    Rate Derivatives at Kotak Neo").
14. Gmail fixed lines: "the PDF has the full scoreboard" now appears only when the PDF lists more
    sectors than the email (not today); "the full list of sources" became "the sources for every
    section" (D-035: the PDF names sources in each section). The "Index closes, Tue 15 Dec 2026"
    card label is the standing template label and was left as it is.
15. SIP change corrected to −0.61% (₹195 crore on ₹32,160 crore); the gold and silver headline and
    the At a glance bullet now give the numbers (gold −0.18%, silver −1.33% against Monday
    morning). The "near 92" and "91.95" rupee openings come from different sources (Business
    Standard's 92 and PTI's 91.95) and are consistent. Applied.
16. Typos: double full stops after corporate action details, the capital after a semicolon, the
    "Thu 24 and Fri 25 Dec" calendar line (now two entries) and "St. Louis Fed". Fixed.
17. Missing indices: confirmed as data gaps (see above).
18. The WhatsApp message's opening line has no EUIN: it is the standing format, unchanged; the
    EUIN is in the full disclosures. The Gmail logo is a hosted image, not a link (D-039 is not
    affected); a saved Gmail draft attaches the logo instead (D-064).

## Owner's review at 4:52 PM and the completeness pass (D-068)

The owner compared the morning and evening WhatsApp cards: the evening card had lost the NIFTY
Midcap 100 and Smallcap 100. Index and stock closes must always reflect the latest session, other
figures may be the previous day's where appropriate, and completeness matters more than an
earlier delivery. A section-by-section comparison with the morning edition (client edition 028)
found, and this pass fixed:

- Snapshot and key numbers: Nifty Bank, Midcap 100 and Smallcap 100 added (five indices, six key
  numbers, the card with Midcap and Smallcap and Brent in place of gold); Nifty Bank added to the
  technical snapshot; the At a glance bullet names the broader indices.
- Sectors: six instead of four (Angel One's table).
- Market drivers: "Inflation and rates" and "Record trade deficit" restored from the morning
  edition (still current); global cue "US stocks fell on Monday" and global event "Central bank
  week" restored, the event dated Thursday 17 and Friday 18 Dec.
- Big movers: Petronet LNG (−4.90%, ₹330.90) and GAIL (−7.08%, ₹186.65), at Yahoo Finance's
  closes, with the QatarEnergy supply cut as the reason (Kotak Neo; Upstox News); the GAIL and
  Petronet story, which gave midday prices, was folded into them.
- Vodafone Idea: the story now gives its close (+1.41% at ₹11.50) as well as the intraday high.
- Fund corner: the morning edition's four highlights (gold and silver ETFs, SIP registrations,
  large and mid cap flows, folios) added to the evening's three.
- Not restored: the morning edition named sixteen new fund offers without a riskometer level,
  which D-042 does not allow; the evening edition names the seven with riskometers from their fund
  houses and counts the rest. `checks/check_issue.py` now fails an issue that names an offer
  without one, or whose snapshot or technical snapshot lacks a required index.
- Stock closes: Angel One's movers table and Yahoo Finance agree (Infosys −2.11% at ₹1,164.10,
  Power Grid −1.77% at ₹263.50); Upstox's later "Top gainers and losers" article gave other
  percentages for the same stocks and is not used for stock closes.

A fresh fact-checker verified every restored figure against its source (Yahoo Finance's closing
quotes, Angel One's sectoral table, Kotak Neo, Upstox News, Business Standard, AP, Newsquawk, AMFI,
Cafemutual): all numbers and dates confirmed. Two sentences were corrected: GAIL's reason now adds
JPMorgan's comment that lower crude prices could hurt margins in its gas trading business (Kotak
Neo; Upstox News), with "closed at the day's low" credited to Yahoo Finance only; and "Inflation
and rates" now says Reuters reported the swap-market pricing before the CPI release. Notes: Yahoo's
"Previous close" field on the NIFTY 50 and Nifty Bank pages was one session stale (its change
figures were right); Upstox's article misprints the Midcap 100 close as 62,399; Nifty Bank's
15 Dec figures rest on Yahoo Finance alone (5paisa agreed, uncited), so the technical note says so.

## Pages that could not be opened

- nsearchives.nseindia.com (`ind_close_all_15122026.csv` and `sec_bhavdata_full_15122026.csv`): client error up to about 5:10 PM (not yet published), and shell timeouts.
- Yahoo Finance's Smallcap 100 quote page (^CNXSC): the fetch service's rate limit, twice; Upstox News and Business Standard were used instead.
- The built-in browser could not be added to this conversation.
- niftyindices.com: shell timeouts.
- Moneycontrol, Mint and CNBC-TV18 refuse automated access; they were not used and not worked
  around.
- Pages that show or link to grey market premiums were not cited.

## Figures to confirm before sending

- The NIFTY 50 and Sensex closes against NSE's and BSE's own files, once published.
- If PTI's Tuesday rupee close or NSE's 15 Dec provisional FII and DII figures are out before
  sending, the owner may prefer them; the issue as built shows Monday's, dated.
