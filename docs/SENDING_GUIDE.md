# Sending the Kubeerra Market Brief

Each issue produces these files (in `out/<date>/` during the run, and in `deliverables/` on
GitHub, where the 14 most recent issues are kept):

- `kubeerra-market-brief-<date>-gmail.html`: the email for Gmail, a summary of the issue that
  goes with the PDF attached (D-064). It fills the reading pane up to 1,160 px, with section
  cards two to a row on a computer and one to a row on a phone, and stays around 40 KB, well
  under the point where Gmail clips an email (about 102 KB; attachments do not count).
- `kubeerra-market-brief-<date>-outlook.html`: the email for Outlook, classic, new or on the web:
  the full issue (light masthead and footer, so it stays readable if Outlook drops text colours
  on paste).
- `kubeerra-market-brief-<date>.pdf`: the A4 edition with every section, attached to the email
  and archived.
- The WhatsApp card (PNG, 1080 px wide and only as tall as its content, D-063) and the WhatsApp
  message to send with it, and the plain-text edition.

## Automatic sending (from Tue 22 Dec 2026, D-070)

The run starts at 8:00 PM IST on weekdays and builds the issue for the next trading day. When it
has passed its checks, `render/send_prep.py` stages it in `deliverables/send/` on GitHub. At about
7:00 AM IST on that day, an Apps Script in the Kubeerra Google account
(kubeerra@dhariwalsecurities.com; code in `tools/apps-script/`) emails it to every contact under
the Google Contacts label "Kubeerra Market Brief": one message per person, addressed to that
person alone, so nobody sees anyone else's address. The body is the Gmail summary with the logo,
and the full PDF is attached. No Gmail draft is made. Friday's issue goes out on Monday, and the
issue before a market holiday on the next trading day.

Each morning the script emails Shriansh (ALERT_EMAIL) what it did: "sent to N clients", or why it
sent nothing:

- **not sent today:** the issue failed its checks or had no review log.
- **no brief today:** no issue was staged for a trading day, because the evening run did not finish.
- **held, not sent:** a HOLD email stopped it.
- **daily limit reached:** Google's daily limit stopped it part way. Apps Script can email 1,500
  recipients a day from a Google Workspace account.
- **the morning send failed:** an error, such as an expired GitHub token or a staged file that
  does not match its manifest.

**To stop a morning's send:** email Kubeerra (kubeerra@dhariwalsecurities.com) from your address
with the subject HOLD, before 6:45 AM. To send it later that day after all, open the script and
run `sendTodayNow`.

**Recipients:** add or remove clients under the "Kubeerra Market Brief" label in Google Contacts,
in the Kubeerra account. The script reads the label every morning and uses each contact's primary
email address.

**Unsubscribes:** a client who replies "Unsubscribe" to the brief is skipped from then on and
listed in the morning email, so you can remove them from the label. The email footer also offers
dhariwal.securities@kubeerra.com. Requests sent there do not reach the Kubeerra mailbox, so remove
those clients from the label by hand.

### One-time setup (about 10 minutes)

1. **GitHub token.** On GitHub, go to Settings, Developer settings, Personal access tokens,
   Fine-grained tokens, and generate a new token:
   - name "Kubeerra sender", expiry one year;
   - repository access: only `dhariwal-daily-capital-markets-report`;
   - permission: Contents, read-only.

   Copy the token.
2. **The script.** Sign in as kubeerra@dhariwalsecurities.com, open script.google.com and create a
   new project named "Kubeerra Market Brief sender".
3. In **Project Settings** (the gear), tick "Show appsscript.json manifest file in editor".
4. In the editor, replace the contents of `Code.gs` with `tools/apps-script/Code.gs`, and
   `appsscript.json` with `tools/apps-script/appsscript.json`. Save.
5. In **Project Settings, Script Properties**, add:
   - `GITHUB_TOKEN`: the token.
   - `ALERT_EMAIL`: optional; it defaults to shrianshjena@dhariwalsecurities.com.
   - `HOLD_FROM`: optional, comma-separated addresses allowed to send HOLD; it defaults to
     ALERT_EMAIL.
6. Choose `setup` and press **Run**. Approve the permissions: Gmail, read-only Contacts, requests to
   GitHub, and triggers. Google warns that the app is unverified because it is your own script:
   choose Advanced, then open the project. A "set up" email follows, with the number of addresses
   under the label.
7. Run `testSendToMe`: the latest staged issue arrives at ALERT_EMAIL, marked [Test]. Run `dryRun`
   at any time to see what the next 7:00 AM send would do. `removeTriggers` stops all sending.

If a Google Workspace policy blocks Apps Script, the People API or requests to outside sites, the
Workspace admin must allow them for the Kubeerra account. The token expires after a year; the
morning email says so when GitHub refuses it, and a new token goes into GITHUB_TOKEN.

## Sending by hand (when the automatic send did not run)

1. Open the check report: it must contain no FAIL lines.
2. Confirm the headline figures listed under "Figures to confirm" against their sources.
3. Open the Gmail file in Chrome, press Ctrl+A and Ctrl+C, and paste into a new message from the
   Kubeerra account.
4. Paste the suggested subject line (the first line of the check report) and attach the PDF.
5. In Bcc, type "Kubeerra Market Brief" and pick the label, so Gmail adds its contacts and
   recipients don't see each other. Then send.

The preview inside the Claude app cannot load images hosted on the web, so the logo looks missing
there even when it is fine. The HTML file opened in Chrome or Edge shows it.

Gmail keeps only the inline styles of an email it saves or pastes, not its style block. The
Gmail file is built for that: its cards and key numbers wrap on narrow screens from inline
styles alone, with no sideways scrolling from 360 px wide (320 px with the style block).

## Outlook (classic, new Outlook and Outlook on the web)

1. Open the Outlook file in Microsoft Edge or Google Chrome.
2. Press Ctrl+A, then Ctrl+C.
3. In Outlook, start a new message, click in the body and press Ctrl+V.
4. Paste the suggested subject line and attach the PDF.
5. Send it to yourself first and open it on your phone.

Outlook may drop text colours when it pastes. The Outlook file is built for that: every line of
text sits on a white or pale background, so it stays readable in black, and rises and falls
keep their ▲ and ▼ markers. Do not paste the Gmail file into Outlook.

Some classic Outlook builds also offer Insert > Attach File > Insert as Text for an HTML file,
which carries the HTML across unchanged. Use it if your version shows that option.

## Links

Readers' links go only to kubeerra.com pages and the firm's email address (D-039). Outside
sources are named in the text without links; their addresses stay in the issue file and the
check report for verification.

## Known differences between clients

- Classic Outlook ignores rounded corners and some letter spacing; the layout holds.
- Gmail clips an email body above about 102 KB, which would hide the disclosures at the bottom;
  the check script keeps the Gmail file under 96 KB, and the summary is about 40 KB.
  The attached PDF does not count toward that limit. Outlook does not clip, but Word adds its
  own markup when you paste, so a Gmail reader of an Outlook-sent copy may see "View entire
  message"; the PDF carries the complete issue either way.
- The Outlook email's contents list links to each part within the email. Gmail on the web and
  Outlook follow them; some phone apps do not, and simply ignore the links.
- Some phone apps tint backgrounds in dark mode; the emails ask for the light scheme.

## WhatsApp

Send the card first, then paste the WhatsApp message file as the next message. The card shows
the six key numbers (NIFTY 50, Sensex, the midcap and smallcap indices, IBJA gold and USD/INR),
the NIFTY 50's range and recent closes, its top gainers and losers and today's scheduled events. The message opens
with the registered name and ARN (SEBI's social media disclosure rule) and ends with the short
disclaimer, the standard warning and the link to the full disclaimer on kubeerra.com. FII and DII
flows are in the message, not on the card (D-054). Forward the card and message together, never
the card with the message removed.
