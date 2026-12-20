# Kubeerra Market Brief

A daily pre-market newsletter for Kubeerra, the digital brand of Dhariwal Securities Private
Limited (AMFI-registered Mutual Fund Distributor, ARN-369716). One structured issue file is
rendered to email HTML (classic Outlook, new Outlook, Outlook on the web, Gmail), an A4 PDF, a
plain-text alternative and a WhatsApp snapshot card.

Status: client editions since 30 Oct 2026. From Mon 21 Dec 2026 the issue is prepared each weekday at
8 PM IST and emailed at 7:00 AM on the next trading day by an Apps Script in the Kubeerra Google
account (D-070; `docs/SENDING_GUIDE.md`). Owner and approver: Shriansh Jena.

## Layout

    CLAUDE.md                       rules for any Claude session working here
    docs/                           editorial standards, sending guide, agent rules, project record
    .claude/skills/daily-market-report/   the daily procedure
    .claude/agents/                 four gatherers, a compliance reviewer, a fact-checker
    design-tokens/tokens.json       colours, fonts, spacing (navy, cobalt, teal)
    config/publication.json         legal lines, disclosures, contacts, asset locations
    schema/issue.schema.json        the contract every issue file meets
    issues/                         one JSON file per issue
    deliverables/                   committed deliverables: pdf, gmail, outlook, whatsapp, text,
                                    check-reports, reviews, and send/ (the issue staged for 7:00 AM)
    templates/                      email, PDF and card templates
    render/                         the build script and number formatting
    checks/                         automated checks and the review report
    learn/                          the learning library
    hosting/                        static files for the email logo (deploy to Vercel)
    tools/apps-script/              the 7:00 AM sender for the Kubeerra Google account
    tests/fixture-issue.json        synthetic issue for template tests (not real data)

## Commands

    pip install jinja2 jsonschema weasyprint pypdf pillow     # plus poppler-utils for the card and PDF page images
    python3 render/fill_sources.py issues/2026-10-29.json    # rebuild the sources list from the issue
    python3 render/build.py issues/2026-10-29.json             # Gmail summary and full Outlook HTML, text, PDF, card
    python3 checks/check_issue.py issues/2026-10-29.json
    python3 render/publish.py issues/2026-10-29.json           # copy deliverables into deliverables/
    python3 render/send_prep.py issues/2026-10-29.json         # stage the issue for the 7:00 AM send
    python3 render/build.py tests/fixture-issue.json --no-previews   # template smoke test

Outputs land in `out/<date>/` (not committed); `render/publish.py` copies each issue's deliverables
into `deliverables/<format>/` for collaborators, keeping the 14 most recent issues (D-041).

## Fonts

General Sans (Fontshare, ITF Free Font License 2.0; licence in `assets/fonts/FFL-GeneralSans.txt`)
sets the PDF and the WhatsApp card. JetBrains Mono sets labels (SIL Open Font License 1.1).
Hanken Grotesk stays as a fallback. The ▲ and ▼ signs come from DejaVu Sans. Email uses
system fonts by design (Outlook and Gmail ignore web fonts).

The font files must never be served publicly. Vercel deploys only `hosting/`: the root
`.vercelignore` allows nothing else.
