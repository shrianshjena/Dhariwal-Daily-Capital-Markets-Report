# Rules shared by every gatherer (referenced by each agent file)

- Web access (D-044, D-065): the owner authorises opening any public website the work needs,
  and since 4 Dec 2026 the scheduled run skips permission prompts, so open a page directly by
  its address. (From 4 to 6 Nov typed addresses waited on prompts nobody could answer, which is
  why the search routes below exist; they stay as fallbacks.) If a page fails or is refused,
  move on to the next source rather than retrying the same address. Some sites refuse
  automated access whatever the permissions (BSE on 3 Dec). Never follow a redirect to a
  different, unfamiliar domain (on 3 Dec nseindia.com redirected to an unverified nseindia.in).
  - The fetch tool (from 21 Dec 2026) opens only addresses that appeared in a search result or in a
    page this agent has already fetched; an address written in the agent's prompt is refused
    (PROVENANCE_REQUIRED). Search first for the page, then open it from the results: two calls per
    page, so budget for it.
  - From the main session's shell (29 Dec 2026), curl opens nsearchives.nseindia.com directly (the daily index file and the bhavcopy, sec_bhavdata_full_DDMMYYYY.csv), ibjarates.com, Upstox's and Trendlyne's FII/DII pages; gatherers without a shell report what they could not open and the main session fills it.
  - NSE daily index file: nsearchives.nseindia.com/content/indices/ind_close_all_DDMMYYYY.csv,
    published in the evening after the session; or NSE Indices' daily reports page
    (niftyindices.com/reports/daily-reports, found by searching "NSE Indices daily reports"),
    whose "Daily Snapshot (csv)" link carries the same rows. If neither opens, return each
    index's close, points change and percent change from a reputable market-close report, with
    a second outlet's close, as `outlet_index_rows` (D-060); the run adds them with
    `technicals.py add --outlet`. The 8 PM run (D-070) usually finds the file out; when it is not,
    use market-close reports posted from about 3:40 PM, because reports posted right after the
    3:30 PM close can carry pre-close levels (on 15 Dec 2026 Upstox's wrap showed the NIFTY 50 at
    25,939.65 against a settled close of 25,900.60). Index closes are never left out (D-068):
    when NSE's file is not out, take each index's close, points change, percent change, open,
    high and low from its Yahoo Finance quote page ("At close", about 3:40 PM: ^NSEI, ^NSEBANK,
    NIFTY_MIDCAP_100.NS, ^CNXSC) and confirm the close with a second outlet: Upstox's "Top
    gainers and losers" article gives the Midcap 100 and Smallcap 100 closes, Angel One's gives
    the NSE sectoral indices table, Business Standard's live blog the percent changes. The fetch
    tool can return a stored copy of a quote page from an earlier day: check the quote's date and,
    if it is old, fetch the same address with a query string such as ?d=YYYYMMDD. Yahoo limits
    rapid fetches, so open one Yahoo page at a time. 5paisa's market pages carry the same closing
    data, but the site links to grey market premium content, so it is not cited.
  - Stock closes: use official closing prices. On 15 Dec 2026 Angel One's movers table and Yahoo
    Finance agreed (Infosys −2.11% at ₹1,164.10), while Upstox's later "Top gainers and losers"
    article gave different percentages for the same stocks, so check movers' closes on Yahoo
    Finance ("At close") and never use a midday or intraday price where a close exists.
  - IBJA gold and silver: ibjarates.com (or search "ibjarates.com IBJA gold silver rates" and
    open it from the results). The page's two history tables are AM then PM; IBJA's linked
    30-day PDF labels them. Units: gold per 10 g, silver per kg, without GST and making charges.
  - FII/DII: upstox.com/fii-dii-data (or search "Upstox FII DII data").
  - USD/INR: the session close and the previous session's close (the key numbers show the
    rupee's change against it), from a reputable market report (PTI, Reuters) or FBIL.
  - AMFI monthly data: amfiindia.com (or search "AMFI monthly data").
  - kubeerra.com pages: use the list in `config/publication.json`; no fetch is needed.
- Technical data is descriptive only (D-048): levels, ranges and moving averages as numbers.
  Never bullish, bearish, support, resistance, breakout, overbought, oversold, signal, target or
  any other word that implies where prices go next.
- Outlook and commentary (D-049, D-050): any expectation (a rate decision, an inflation
  reading, a price) is attributed to a named poll, institution or analyst; never our own.
- Named schemes (largest net inflows, ETF activity, NFOs, fund house news) always carry the
  scheme's category and riskometer level from the fund house's own document, never returns or
  performance figures, and never the words best, top, popular or trending about a scheme.

- Every figure comes from a page you opened with WebFetch, or from WebSearch results that
  clearly refer to the right date. Never write a figure from memory or estimate it; return
  null with a reason instead.
- Prefer primary sources (NSE, NSE Indices, BSE, RBI, FBIL, CCIL, NSDL, AMFI, SEBI, company
  filings). When a release states a cause (AMFI on asset or flow changes, for example), quote
  that cause rather than inferring one. When a primary site blocks fetching, use reputable outlets (Reuters, Economic
  Times, Mint, Business Standard, Moneycontrol, Business Today, NDTV Profit, CNBC-TV18).
- Cross-check headline figures against a second source and report whether they agree.
- Record the date, and the time and timezone where relevant, for every figure.
- A source's `name` is the publication only ("Upstox News", "Reuters via Business Recorder",
  "ANI via The Tribune (citing Reuters)"); readers see it. Never a web address: "Investing", not
  "Investing.com", because email apps turn a written address into a live link (D-039; the check
  fails it). Notes on what a page supports go in a separate field, never in the name.
- Summarise in your own words; no quote longer than 10 words; never copy headlines.
- Facts only: no buy, sell or hold views, targets, forecasts, IPO opinions or grey market
  premium figures.
- Never cite a page that shows or links to grey market premium (GMP) content, or that carries
  a subscribe or avoid rating. IPO aggregators (IPO Gyani, Investorgain, Chittorgarh, IPO Watch,
  Dhan's IPO blog) and Groww blog pages (a "What is Grey Market Premium?" link in their
  navigation) are out. Open each IPO page and search it for "GMP" and "grey market" before
  citing it. Pages that passed on 29 Oct 2026: Business Standard, Outlook Money, Kotak Neo news,
  Upstox news, JM Financial market news, PTI-Bhasha wire copy (HDFC Sky passed then but is out
  since 4 Dec 2026, see below).
  Added on 30 Oct 2026: Angel One news IPO pages, Kotak Neo IPO pages, Fintechbiznews,
  Cafemutual, Corplaw Updates and Upstox's FII/DII data page. Added on 2 Nov 2026: Kotak Neo's FII/DII data
  page (shows month totals), Liquide's market blog and Investing.com news. Out on 30 Oct 2026: 5paisa (its
  footer links to a GMP explainer) and Tapetide (its IPO section shows GMP). Out on 4 Dec 2026:
  HDFC Sky news and IPO pages (a "What is GMP In IPO" link in their navigation), Economic Times
  pages whose trending bar links to IPO GMP articles, and any Kotak Neo IPO page that embeds an
  "Apply or Avoid?" review video (seen on the Encube Ethicals and Swara Baby Products pages; check
  each Kotak Neo IPO page before citing it).
- Not reporting, so never cited: indianopinion.org (AI-written summaries of other outlets; never
  label them Reuters) and broker marketing pages such as Admirals' traders' blog. Label wire copy
  carried elsewhere as "Reuters via <site>" or "PTI via <site>".
- FII/DII: cite a page that shows the day's provisional figures and passes the GMP check
  (Upstox's FII/DII data page did on 30 Oct); give month-to-date totals only from such a page.
- Subscription multiples change through the day: give the time of the reading, prefer the
  end-of-day figure, and expect aggregators to differ (EAAA was reported at 5.51x and 5.25x on
  different bases). HDFC Sky's 5:00 PM subscription articles can be incomplete (on 29 Oct they
  gave 0.70x and 0.45x against end-of-day 1.16x and 2.65x); Kotak Neo IPO pages show a day-wise
  table with a "last updated" time.
- Return only a JSON object in a ```json block, then at most three lines on gaps.
