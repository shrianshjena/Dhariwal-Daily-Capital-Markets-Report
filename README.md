# Kubeerra Market Brief

A daily pre-market newsletter for Kubeerra, the digital brand of Dhariwal Securities Private
Limited (AMFI-registered Mutual Fund Distributor, ARN-369716). One structured issue file is
rendered to email HTML (classic Outlook, new Outlook, Outlook on the web, Gmail), an A4 PDF, a
plain-text alternative and a WhatsApp snapshot card.

Status: dry run 001 (29 Oct 2026) built and reviewed; RM pilot next. Owner and approver: Shriansh Jena.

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
                                    check-reports, reviews
    templates/                      email, PDF and card templates
    render/                         the build script and number formatting
    checks/                         automated checks and the review report
    learn/                          the learning library
    hosting/                        static files for the email logo (deploy to Vercel)
    tests/fixture-issue.json        synthetic issue for template tests (not real data)

## Commands

    pip install jinja2 jsonschema weasyprint pypdf pillow     # plus poppler-utils for the card and PDF page images
    python3 render/fill_sources.py issues/2026-10-29.json    # rebuild the sources list from the issue
    python3 render/build.py issues/2026-10-29.json             # Gmail summary and full Outlook HTML, text, PDF, card
    python3 checks/check_issue.py issues/2026-10-29.json
    python3 render/publish.py issues/2026-10-29.json           # copy deliverables into deliverables/
    python3 render/gmail_draft.py prepare issues/2026-10-29.json  # files for the unsent Gmail draft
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
