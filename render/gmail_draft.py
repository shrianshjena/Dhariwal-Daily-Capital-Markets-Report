#!/usr/bin/env python3
"""Prepare the morning Gmail draft (D-043, D-064) and check it once Gmail has saved it.

    python3 render/gmail_draft.py prepare issues/2026-12-04.json
    python3 render/gmail_draft.py queries issues/2026-12-04.json
    python3 render/gmail_draft.py verify issues/2026-12-04.json <saved get_draft FULL_CONTENT result>

prepare writes out/<date>/gmail-draft/:
    body.html          the Gmail summary email, its logo pointing at the first attachment (cid:att0),
                       because Gmail drafts drop images hosted elsewhere
    body-nologo.html   the fallback: a lettered K tile drawn in HTML instead of the logo image
    logo.png           the 48 px logo for that inline attachment
    attachments.json   the create_draft attachments: the logo (inline, first) and the full PDF.
                       Each content field is a file reference, sha256:<hex>:<absolute path>, which
                       the Gmail tool fills in from the file itself, so nothing is copied by hand
                       (on 4 Nov 2026 two miscopied characters left a corrupt logo in the email)
    attachments-nologo.json   the PDF alone, for body-nologo.html
    subject.txt, expected-numbers.txt

queries prints Gmail search queries (also saved as queries.txt) that check the saved draft without
reading it back: run list_drafts with each; the new draft's id must be in every result. Together
they require the PDF attachment, the registration line, the standard warning and every number in
body.html (tested 4 Dec 2026).

verify is the fuller check for when get_draft FULL_CONTENT is saved to a file by the tool (a large
result): every number with its count, and the logo. get_draft does not list a draft's attachments.
Gmail refuses the RAW format for drafts with attachments, so the old verify-raw check (which
compared the logo byte for byte) no longer applies: with file references the logo cannot be
miscopied. Any failure means the draft is deleted; the HTML files stay the source of truth.
"""
import hashlib
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self._skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script", "title"):
            self._skip += 1
        if tag == "div" and "display:none" in (dict(attrs).get("style") or ""):
            self._skip += 1  # the hidden preheader is not part of the visible body

    def handle_endtag(self, tag):
        if tag in ("style", "script", "title") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def numbers(text):
    return Counter(n.replace(",", "") for n in NUMBER.findall(text))


def visible_text(html):
    # drop the hidden preheader block whole, then collect text
    html = re.sub(r'<div style="display:none;[^"]*">.*?</div>', "", html, count=1, flags=re.S)
    parser = Text()
    parser.feed(html)
    return " ".join(" ".join(parser.parts).split())


def prepare(issue_path):
    issue = json.loads(Path(issue_path).read_text(encoding="utf-8"))
    date = issue["meta"].get("edition_id") or issue["meta"]["date"]
    out = ROOT / "out" / date
    folder = out / "gmail-draft"
    folder.mkdir(parents=True, exist_ok=True)
    html = (out / f"kubeerra-market-brief-{date}-gmail.html").read_text(encoding="utf-8")
    html, n = re.subn(r'<img src="[^"]+"', '<img src="cid:att0"', html, count=1)
    if n != 1:
        sys.exit("no masthead logo found in the Gmail email")
    # short lines (a break after each block closing tag) so the body can be read and copied
    # whole; whitespace between these tags does not change how the email renders
    html = re.sub(r"(</(?:p|tr|table|h1|h2|h3|div|style|head)>)", r"\1\n", html)
    (folder / "body.html").write_text(html, encoding="utf-8")
    # fallback when the logo cannot be attached intact: the same email with a lettered tile drawn
    # in HTML (gold K on black, as in the logo), so the masthead never shows a broken image
    tile = ('<td width="48" height="48" valign="middle" align="center" bgcolor="#0A0A0A" style="width:48px;'
            'height:48px;background-color:#0A0A0A;border:2px solid #C9A227;text-align:center;font-family:Georgia,'
            '\'Times New Roman\',serif;font-size:30px;line-height:44px;font-weight:700;color:#D4AF37;">K</td>')
    nologo, n = re.subn(r'<td width="48" valign="middle" style="width:48px;"><img src="cid:att0"[^>]*></td>',
                        lambda m: tile, html, count=1)
    if n != 1:
        sys.exit("could not build the fallback masthead")
    (folder / "body-nologo.html").write_text(nologo, encoding="utf-8")

    from PIL import Image
    pub = json.loads((ROOT / "config" / "publication.json").read_text(encoding="utf-8"))
    # 48 px and 16 colours on the navy masthead colour: about 1 KB, sharp at the size shown
    logo = Image.open(ROOT / pub["assets"]["logo_email_local"]).convert("RGBA").resize((48, 48), Image.LANCZOS)
    flat = Image.new("RGB", logo.size, (11, 31, 51))  # navy, the Gmail masthead colour
    flat.paste(logo, mask=logo.split()[3])
    flat.quantize(colors=16).save(folder / "logo.png", format="PNG", optimize=True)
    for stale in ("logo.b64", "logo.sha256"):   # the hand-copied logo before file references
        (folder / stale).unlink(missing_ok=True)

    pdf = out / f"kubeerra-market-brief-{date}.pdf"
    if not pdf.exists():
        sys.exit(f"missing {pdf.relative_to(ROOT)}: run render/build.py first")
    def ref(path):
        return f"sha256:{hashlib.sha256(path.read_bytes()).hexdigest()}:{path.resolve().as_posix()}"
    logo_att = {"filename": "kubeerra-logo.png", "mimeType": "image/png", "inline": True,
                "content": ref(folder / "logo.png")}
    pdf_att = {"filename": pdf.name, "mimeType": "application/pdf", "content": ref(pdf)}
    # the logo must stay first: body.html shows it as cid:att0 (zero-based position, all attachments)
    (folder / "attachments.json").write_text(json.dumps([logo_att, pdf_att], indent=2) + "\n", encoding="utf-8")
    (folder / "attachments-nologo.json").write_text(json.dumps([pdf_att], indent=2) + "\n", encoding="utf-8")

    subject = issue["meta"].get("subject") or f"Kubeerra Market Brief · {issue['meta']['weekday']} {date}"
    (folder / "subject.txt").write_text(subject + "\n", encoding="utf-8")
    expected = numbers(visible_text(html))
    (folder / "expected-numbers.txt").write_text(
        "\n".join(f"{k} x{v}" for k, v in sorted(expected.items())) + "\n", encoding="utf-8")
    print(f"prepared {folder.relative_to(ROOT)}: body.html {len(html.encode('utf-8')):,} bytes "
          f"(Gmail clips above about 102 KB), PDF {pdf.stat().st_size:,} bytes attached by file reference, "
          f"{sum(expected.values())} numbers")


# A number as Gmail's search sees it: digits with their commas and decimals, not glued to letters
# ("68th", "24K" and "Q2" are left out, since Gmail indexes them as words, and so are clock times)
SEARCH_NUMBER = re.compile(r"(?<![\w.,:])\d(?:[\d,]*\d)?(?:\.\d+)?(?![\w:])")   # not times such as 7:00
REQUIRED_PHRASES = ("AMFI-registered Mutual Fund Distributor", "read all scheme related documents carefully")


def queries(issue_path, per_query=24):
    """Gmail search queries that find the new draft only if it holds every number of body.html,
    the registration line, the standard warning and the attached PDF. The run checks the draft
    with these instead of reading it back: a body typed into the draft tool cannot be read back
    and compared without typing it out again (tested 4 Dec 2026: quoted numbers such as
    "25,670.00" and "1,23,996" match exactly, and a number not in the draft matches nothing)."""
    issue = json.loads(Path(issue_path).read_text(encoding="utf-8"))
    date = issue["meta"].get("edition_id") or issue["meta"]["date"]
    folder = ROOT / "out" / date / "gmail-draft"
    text = visible_text((folder / "body.html").read_text(encoding="utf-8"))
    seen, nums = set(), []
    for n in SEARCH_NUMBER.findall(text):
        if len(n.replace(",", "").replace(".", "")) >= 2 and n not in seen:
            seen.add(n)
            nums.append(n)
    terms = [f'filename:kubeerra-market-brief-{date}.pdf'] + [f'"{p}"' for p in REQUIRED_PHRASES]
    terms += [f'"{n}"' for n in nums]
    lines = [" ".join(terms[i:i + per_query]) for i in range(0, len(terms), per_query)]
    (folder / "queries.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)
    print(f"# {len(lines)} queries, {len(nums)} numbers: run list_drafts with each; "
          f"the new draft's id must be in every result", file=sys.stderr)


def draft_parts(text):
    """The HTML body and attachment names from a saved get_draft result: JSON (a draft holding a
    message, or the message itself), or the HTML on its own."""
    names = []
    try:
        data = json.loads(text)
    except ValueError:
        return text, None
    found = {"html": None}
    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k in ("htmlBody", "html_body") and isinstance(v, str) and found["html"] is None:
                    found["html"] = v
                elif k in ("filename", "fileName", "name") and isinstance(v, str) and "." in v:
                    names.append(v)
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
        elif isinstance(node, str) and node.lstrip().startswith("{") and "htmlBody" in node:
            try:   # a saved tool result can wrap the draft's JSON in a text field
                walk(json.loads(node))
            except ValueError:
                pass
    walk(data)
    return found["html"], names


def verify(issue_path, returned_path):
    issue = json.loads(Path(issue_path).read_text(encoding="utf-8"))
    date = issue["meta"].get("edition_id") or issue["meta"]["date"]
    folder = ROOT / "out" / date / "gmail-draft"
    expected = numbers(visible_text((folder / "body.html").read_text(encoding="utf-8")))
    returned = Path(returned_path).read_text(encoding="utf-8")
    html, names = draft_parts(returned)
    ok = True
    if html is None:
        # a PLAIN_TEXT result: numbers only
        got = numbers(visible_text(returned) if re.search(r"<(td|p|table)\b", returned) else returned)
        print("NOTE: no HTML body in the saved result; checked the text only. Use FULL_CONTENT.")
    else:
        got = numbers(visible_text(html))
        if re.search(r'<img[^>]+src="(?:cid:|https://mail\.google\.com|https://[^"]*googleusercontent)', html):
            print("LOGO OK: the masthead logo is an inline attachment")
        elif ">K</td>" in html:
            print("LOGO TILE: the draft uses the lettered tile")
        else:
            ok = False
            print("LOGO MISSING: no inline logo and no lettered tile in the draft")
    pdf_name = f"kubeerra-market-brief-{date}.pdf"
    if names is not None and names:
        if pdf_name in names:
            print(f"PDF OK: {pdf_name} is attached")
        else:
            ok = False
            print(f"PDF MISSING: {pdf_name} is not among the draft's attachments ({', '.join(names)})")
    elif names is not None:
        print(f"NOTE: get_draft does not list a draft's attachments; confirm the PDF with list_drafts, "
              f"query filename:{pdf_name}: the new draft's id must be in the result")
    missing, extra = expected - got, got - expected
    if missing or extra:
        ok = False
        print("DRAFT MISMATCH: numbers differ from the Gmail email; delete the draft and say so in the hand-off")
        for k, v in sorted(missing.items()):
            print(f"  missing from draft: {k} (x{v})")
        for k, v in sorted(extra.items()):
            print(f"  extra in draft:     {k} (x{v})")
    else:
        print(f"NUMBERS OK: all {sum(expected.values())} numbers match the Gmail email")
    if not ok:
        sys.exit(1)
    print("DRAFT OK")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "prepare":
        prepare(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == "verify-raw":
        sys.exit("verify-raw is retired (Gmail refuses RAW for drafts with attachments): "
                 "save get_draft FULL_CONTENT and run verify")
    elif len(sys.argv) >= 3 and sys.argv[1] == "queries":
        queries(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == "verify":
        verify(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
