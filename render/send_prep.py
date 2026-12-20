#!/usr/bin/env python3
"""Stage one issue for the 7:00 AM email send (D-070).

    python3 render/send_prep.py issues/<edition date>.json

The Kubeerra Apps Script (tools/apps-script/Code.gs), running in kubeerra@dhariwalsecurities.com,
emails the brief at 7:00 AM IST on the edition date to every contact under the Google Contacts
label "Kubeerra Market Brief", one message per person. It reads only what this script writes, in
deliverables/send/:

    <edition>/body.html   the Gmail summary email as published, its masthead logo shown as cid:logo
    <edition>/logo.png    the 48 px logo for that inline image
    <edition>/body.txt    the plain-text part: title, a note on the PDF, registration line, warning
    <edition>.json        the manifest: subject, files with their SHA-256, and whether it may go out
    latest.json           a copy of the newest manifest; the Apps Script reads this file only

`ready` is true only when the issue's check report has no FAIL and its review log exists, so an
issue that failed its checks is never sent: the Apps Script tells Shriansh instead. Run it after
render/publish.py; the PDF it names is the published copy in deliverables/pdf/. Staging folders
beyond the 14 most recent are removed; the manifests are kept as records.
"""
import datetime
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DELIVERABLES = ROOT / "deliverables"
SEND = DELIVERABLES / "send"
KEEP = 14
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rel(path):
    return path.relative_to(ROOT).as_posix()


def main():
    issue_path = Path(sys.argv[1])
    issue = json.loads(issue_path.read_text(encoding="utf-8"))
    meta = issue["meta"]
    edition = meta.get("edition_id") or meta["date"]
    stem = f"kubeerra-market-brief-{edition}"
    pub = json.loads((ROOT / "config" / "publication.json").read_text(encoding="utf-8"))

    gmail = DELIVERABLES / "gmail" / f"{stem}-gmail.html"
    pdf = DELIVERABLES / "pdf" / f"{stem}.pdf"
    report = DELIVERABLES / "check-reports" / f"{edition}-check-report.md"
    review = DELIVERABLES / "reviews" / f"{edition}-review.md"
    for path in (gmail, pdf):
        if not path.exists():
            sys.exit(f"missing {rel(path)}: run render/build.py and render/publish.py first")

    reasons = []
    if not report.exists():
        reasons.append(f"no check report ({rel(report)})")
    else:
        fails = [l[len("- FAIL: "):] for l in report.read_text(encoding="utf-8").splitlines() if l.startswith("- FAIL: ")]
        if fails:
            reasons.append(f"{len(fails)} check failure(s): " + "; ".join(fails)[:400])
    if not review.exists():
        reasons.append(f"no review log ({rel(review)})")
    if meta.get("audience") != "client":
        reasons.append("the issue is not a client edition")

    folder = SEND / edition
    folder.mkdir(parents=True, exist_ok=True)

    # the published Gmail summary, its first image (the masthead logo) pointed at the inline logo
    html = gmail.read_text(encoding="utf-8")
    html, n = re.subn(r'<img src="[^"]+"', '<img src="cid:logo"', html, count=1)
    if n != 1:
        sys.exit("no masthead logo found in the Gmail email")
    if re.search(r'<img src="(?!cid:logo")', html):
        sys.exit("the Gmail email has a second image; the sender inlines the masthead logo only")
    (folder / "body.html").write_text(html, encoding="utf-8")

    from PIL import Image
    logo = Image.open(ROOT / pub["assets"]["logo_email_local"]).convert("RGBA").resize((48, 48), Image.LANCZOS)
    flat = Image.new("RGB", logo.size, (11, 31, 51))   # navy, the Gmail masthead colour
    flat.paste(logo, mask=logo.split()[3])
    flat.quantize(colors=16).save(folder / "logo.png", format="PNG", optimize=True)

    subject = meta.get("subject") or f"{pub['name']} · {meta['weekday']} {edition}"
    reg = pub["registration"]
    text = "\n".join([
        f"{pub['name']} · {meta['weekday']} {datetime.date.fromisoformat(meta['date']):%-d %b %Y}",
        "",
        "The full brief is attached as a PDF. Your email app is showing the plain-text version of this message.",
        "",
        f"{pub['publisher']} · {reg['tagline']} · {reg['arn']} · EUIN {reg['euin']}",
        pub["disclosures_short"],
        pub["standard_warning"],
        "",
        f"{pub['unsubscribe']} {pub['contacts']['email']}.",
        "",
    ])
    (folder / "body.txt").write_text(text, encoding="utf-8")

    files = {"body_html": folder / "body.html", "body_txt": folder / "body.txt",
             "logo_png": folder / "logo.png", "pdf": pdf}
    now = datetime.datetime.now(IST).replace(microsecond=0)
    manifest = {
        "edition_date": meta["date"],
        "edition_id": edition,
        "edition": meta.get("edition"),
        "label": meta.get("label"),
        "india_as_of": meta.get("india_as_of"),
        "subject": subject,
        "pdf_name": pdf.name,
        "files": {k: rel(v) for k, v in files.items()},
        "sha256": {k: sha256(v) for k, v in files.items()},
        "ready": not reasons,
        "not_ready_reason": "; ".join(reasons),
        "staged_at": now.isoformat(),
        "send_at": f"{meta['date']}T07:00:00+05:30",
    }
    body = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    (SEND / f"{edition}.json").write_text(body, encoding="utf-8")

    # latest.json moves forward only: restaging an older issue never replaces a newer one
    latest = SEND / "latest.json"
    current = json.loads(latest.read_text(encoding="utf-8")) if latest.exists() else {}
    if not current or current.get("edition_date", "") <= manifest["edition_date"]:
        latest.write_text(body, encoding="utf-8")
        moved = True
    else:
        moved = False

    staged = sorted(p for p in SEND.iterdir() if p.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}.*", p.name))
    for old in staged[:-KEEP]:
        shutil.rmtree(old)
        print(f"removed  {rel(old)} (older than the {KEEP} most recent)")

    state = "READY" if manifest["ready"] else "NOT READY (" + manifest["not_ready_reason"] + ")"
    print(f"staged {rel(folder)} for {manifest['send_at']}: {state}")
    print(f"latest.json {'now points to' if moved else 'kept at'} "
          f"{manifest['edition_date'] if moved else current.get('edition_date')}")
    sys.exit(0 if manifest["ready"] else 2)


if __name__ == "__main__":
    main()
