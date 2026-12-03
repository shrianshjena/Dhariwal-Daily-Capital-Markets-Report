"""Kubeerra Monthly Review: renders the monthly newsletter from issues/monthly/<YYYY-MM>.json.

    python3 render/monthly.py issues/monthly/2026-11.json

Writes to out/monthly/<id>/:
  kubeerra-monthly-review-<id>.pdf            A4 PDF, the complete newsletter with charts
  kubeerra-monthly-review-<id>.html           Gmail email (summary, fluid full width, under 102 KB);
                                               also the page to open in Chrome
  kubeerra-monthly-review-<id>-whatsapp-card.png   card cropped to its content (no empty bands)
  kubeerra-monthly-review-<id>-whatsapp.txt   WhatsApp message
and prints the checks (email size, links, dashes, registration line and warning).

Same design tokens, fonts, disclosures and formatting as the daily brief (config/publication.json,
design-tokens/tokens.json, render/fmt.py). Category figures come from
data/monthly/<id>-category-returns.json (AMFI NAV history, worked out by the category script) and
the stored NSE index history (data/index-history.csv).
"""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup, escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fmt  # noqa: E402
from build import font_faces, glue, nobreak  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
GMAIL_LIMIT = 102_000      # Gmail clips larger messages
GMAIL_TARGET = 96_000


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


# ---------- figures -------------------------------------------------------------------------

def pct_change(a, b):
    return (b / a - 1) * 100


def crore(v, signed=True):
    """₹1,35,884 crore with a true minus sign."""
    s = fmt.sign(v) if signed else ""
    return f"{s}₹{fmt.group_indian(v, 0)} crore"


def crore_short(v):
    """Compact crore for charts: +1,35,884 or −57,760."""
    return f"{fmt.sign(v)}{fmt.group_indian(v, 0)}"


def history(index):
    rows = [r for r in csv.DictReader(open(ROOT / "data" / "index-history.csv", encoding="utf-8"))
            if r["index"] == index]
    return sorted((r["date"], float(r["close"])) for r in rows)


def month_ends(series):
    last = {}
    for d, c in series:
        last[d[:7]] = (d, c)
    return [last[k] for k in sorted(last)]


# ---------- SVG charts (shared by the PDF and the card) ---------------------------------------

def _t(x, y, text, size, color, font, anchor="middle", weight=400, ls=None):
    extra = f' letter-spacing="{ls}"' if ls else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}"{extra}>{escape(text)}</text>')


def svg_month_bars(data, C, F, w=600, h=170, value_size=11, label_size=10.5, highlight=None):
    """Vertical bars for monthly % changes, a zero line, values beside each bar. Room is kept
    above the tallest bar and below the deepest one for their values, and below that for the
    month labels, so a large fall never runs into its label."""
    vals = [v for _, v in data]
    vmax, vmin = max(max(vals), 0.0), min(min(vals), 0.0)
    top = value_size + 9 if vmax > 0 else 8
    bottom = label_size + 12 + (value_size + 7 if vmin < 0 else 0)
    left, right = 6, 6
    span = (vmax - vmin) or 1
    ph = h - top - bottom
    zero_y = top + ph * vmax / span
    slot = (w - left - right) / len(data)
    bw = slot * 0.58
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {w} {h}" role="img">']
    out.append(f'<line x1="{left}" y1="{zero_y:.1f}" x2="{w - right}" y2="{zero_y:.1f}" stroke="{C["border"]["default"]}" stroke-width="1"/>')
    for i, (label, v) in enumerate(data):
        x = left + slot * i + (slot - bw) / 2
        bh = ph * abs(v) / span
        y = zero_y - bh if v >= 0 else zero_y
        col = C["chart"]["gain"] if v >= 0 else C["chart"]["loss"]
        if highlight is not None and label != highlight:
            col = C["status"]["up"] + "99" if v >= 0 else C["status"]["down"] + "99"
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(bh, 1):.1f}" fill="{col}"/>')
        vy = y - 5 if v >= 0 else y + bh + value_size + 2
        out.append(_t(x + bw / 2, vy, fmt.pct(v, 1), value_size, col if label == highlight else C["text"]["secondary"],
                      F["sans"], weight=700 if label == highlight else 400))
        out.append(_t(x + bw / 2, h - 5, label.upper(), label_size, C["text"]["secondary"], F["mono"], ls="0.5"))
    out.append("</svg>")
    return Markup("".join(out))


def svg_line(points, C, F, w=600, h=190, low=None, ref=None, ref_label=None, end_label=None, size=10.5):
    """Daily closes as a line with a shaded area, the low marked and a reference line (the record).
    The bottom margin holds the low's label above the month labels."""
    top, bottom, left, right = 26, size + 27, 4, 4
    vals = [v for _, v in points]
    lo = min(vals + ([ref] if ref else []))
    hi = max(vals + ([ref] if ref else []))
    pad = (hi - lo) * 0.06
    lo, hi = lo - pad, hi + pad
    pw, ph = w - left - right, h - top - bottom

    def X(i):
        return left + pw * i / (len(points) - 1)

    def Y(v):
        return top + ph * (hi - v) / (hi - lo)
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, (_, v) in enumerate(points))
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {w} {h}" role="img">']
    out.append(f'<polygon points="{X(0):.1f},{top + ph:.1f} {pts} {X(len(points) - 1):.1f},{top + ph:.1f}" fill="{C["brand"]["paleBlue"]}"/>')
    if ref:
        out.append(f'<line x1="{left}" y1="{Y(ref):.1f}" x2="{w - right}" y2="{Y(ref):.1f}" stroke="{C["brand"]["teal"]}" stroke-width="1" stroke-dasharray="4 3"/>')
        out.append(_t(left + 2, Y(ref) - 5, ref_label, size, C["brand"]["tealDark"], F["sans"], anchor="start", weight=600))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{C["brand"]["cobalt"]}" stroke-width="2.2" stroke-linejoin="round"/>')
    if low:
        i = next(k for k, (d, _) in enumerate(points) if d == low[0])
        out.append(f'<circle cx="{X(i):.1f}" cy="{Y(low[1]):.1f}" r="4" fill="{C["status"]["down"]}"/>')
        out.append(_t(X(i), Y(low[1]) + 17, low[2], size, C["status"]["down"], F["sans"], weight=600))
    last = len(points) - 1
    out.append(f'<circle cx="{X(last):.1f}" cy="{Y(points[-1][1]):.1f}" r="4" fill="{C["brand"]["cobalt"]}"/>')
    if end_label:
        # below the last close, clear of the line, on a white backing so it reads over the shading
        ly = Y(points[-1][1]) + 26
        tw = len(end_label) * size * 0.56
        out.append(f'<line x1="{X(last):.1f}" y1="{Y(points[-1][1]) + 4:.1f}" x2="{X(last):.1f}" y2="{ly - size:.1f}" stroke="{C["brand"]["cobalt"]}" stroke-width="0.8"/>')
        out.append(f'<rect x="{X(last) - tw - 3:.1f}" y="{ly - size - 1:.1f}" width="{tw + 6:.1f}" height="{size + 5:.1f}" fill="#FFFFFF" fill-opacity="0.9"/>')
        out.append(_t(X(last), ly, end_label, size, C["brand"]["cobalt"], F["sans"], anchor="end", weight=600))
    # month ticks; a month with only a few days at either end gets a tick but no label
    months = {}
    for i, (d, _) in enumerate(points):
        months.setdefault(d[:7], []).append(i)
    names = {"01": "Jan", "02": "Feb", "03": "Mar", "04": "Apr", "05": "May", "06": "Jun", "07": "Jul",
             "08": "Aug", "09": "Sep", "10": "Oct", "11": "Nov", "12": "Dec"}
    for m, idxs in months.items():
        i = idxs[0]
        if i > 0:
            out.append(f'<line x1="{X(i):.1f}" y1="{top + ph:.1f}" x2="{X(i):.1f}" y2="{top + ph + 4:.1f}" stroke="{C["border"]["default"]}"/>')
        if len(idxs) >= 5:
            out.append(_t(X(i) + 3, h - 6, names[m[5:7]].upper(), size - 0.5, C["text"]["secondary"], F["mono"], anchor="start", ls="0.5"))
    out.append("</svg>")
    return Markup("".join(out))


def svg_flow_bars(months, C, F, w=600, h=190, size=10.5):
    """Grouped bars per month: foreign (cobalt) and domestic (teal) institutions, ₹ crore."""
    vals = [m["fii"] for m in months] + [m["dii"] for m in months]
    vmax, vmin = max(max(vals), 0), min(min(vals), 0)
    top = size + 10
    bottom = size + 12 + (size + 6 if vmin < 0 else 0)
    left, right = 6, 6
    span = vmax - vmin
    ph = h - top - bottom
    zero_y = top + ph * vmax / span
    slot = (w - left - right) / len(months)
    bw = slot * 0.26
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {w} {h}" role="img">']
    out.append(f'<line x1="{left}" y1="{zero_y:.1f}" x2="{w - right}" y2="{zero_y:.1f}" stroke="{C["border"]["default"]}"/>')
    for i, m in enumerate(months):
        cx = left + slot * i + slot / 2
        for k, (key, col) in enumerate((("fii", C["brand"]["cobalt"]), ("dii", C["brand"]["teal"]))):
            v = m[key]
            x = cx - bw - 3 + k * (bw + 6)
            bh = ph * abs(v) / span
            y = zero_y - bh if v >= 0 else zero_y
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(bh, 1):.1f}" fill="{col}"/>')
            vy = y - 5 if v >= 0 else y + bh + size + 2
            out.append(_t(x + bw / 2, vy, crore_short(v), size - 1, C["text"]["primary"], F["sans"], weight=600))
        out.append(_t(cx, h - 5, m["label"].upper(), size, C["text"]["secondary"], F["mono"], ls="0.5"))
    out.append("</svg>")
    return Markup("".join(out))


def svg_columns(data, C, F, w=600, h=150, fmtv=None, size=10.5, floor=None):
    """Plain columns with values on top (SIP contributions); `floor` starts the axis above zero."""
    top, bottom, left, right = 22, 24, 6, 6
    vals = [v for _, v in data]
    base = floor if floor is not None else 0
    vmax = max(vals)
    ph = h - top - bottom
    slot = (w - left - right) / len(data)
    bw = slot * 0.56
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {w} {h}" role="img">']
    out.append(f'<line x1="{left}" y1="{top + ph:.1f}" x2="{w - right}" y2="{top + ph:.1f}" stroke="{C["border"]["default"]}"/>')
    for i, (label, v) in enumerate(data):
        x = left + slot * i + (slot - bw) / 2
        bh = ph * (v - base) / (vmax - base)
        last = i == len(data) - 1
        col = C["brand"]["cobalt"] if last else C["brand"]["cobalt"] + "80"
        out.append(f'<rect x="{x:.1f}" y="{top + ph - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}"/>')
        out.append(_t(x + bw / 2, top + ph - bh - 5, fmtv(v) if fmtv else str(v), size - 0.5,
                      C["text"]["primary"] if last else C["text"]["secondary"], F["sans"], weight=700 if last else 400))
        out.append(_t(x + bw / 2, h - 7, label.upper(), size, C["text"]["secondary"], F["mono"], ls="0.5"))
    out.append("</svg>")
    return Markup("".join(out))


def svg_ranges(rows, C, F, w=600, row_h=31, size=10.5, label_w=150):
    """One row per category: the range of scheme returns (lowest to highest), the average as a dot,
    the benchmark as a tick. No scheme is named."""
    top, bottom, right = 22, 10, 40
    h = top + row_h * len(rows) + bottom
    lo = min(min(r["min"], r.get("bench", r["min"])) for r in rows)
    hi = max(max(r["max"], r.get("bench", r["max"])) for r in rows)
    lo, hi = (min(0, lo) if lo < 2 else int(lo) - 1), int(hi) + 2
    pw = w - label_w - right

    def X(v):
        return label_w + pw * (v - lo) / (hi - lo)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 {w} {h}" role="img">']
    step = 2 if hi - lo <= 20 else 5
    t = (int(lo) // step) * step
    while t <= hi:
        if t >= lo:
            out.append(f'<line x1="{X(t):.1f}" y1="{top - 6}" x2="{X(t):.1f}" y2="{h - bottom}" stroke="{C["chart"]["track"]}"/>')
            out.append(_t(X(t), top - 10, f"{t}%", size - 1.5, C["text"]["secondary"], F["mono"]))
        t += step
    for i, r in enumerate(rows):
        y = top + row_h * i + row_h / 2
        out.append(_t(0, y + 4, r["name"], size + 0.5, C["text"]["primary"], F["sans"], anchor="start", weight=600))
        out.append(f'<line x1="{X(r["min"]):.1f}" y1="{y:.1f}" x2="{X(r["max"]):.1f}" y2="{y:.1f}" stroke="{C["brand"]["cobalt"]}66" stroke-width="7" stroke-linecap="round"/>')
        if r.get("bench") is not None:
            out.append(f'<line x1="{X(r["bench"]):.1f}" y1="{y - 9:.1f}" x2="{X(r["bench"]):.1f}" y2="{y + 9:.1f}" stroke="{C["brand"]["tealDark"]}" stroke-width="2"/>')
        out.append(f'<circle cx="{X(r["avg"]):.1f}" cy="{y:.1f}" r="5.5" fill="{C["brand"]["navy"]}"/>')
        out.append(_t(X(r["max"]) + 8, y + 4, fmt.pct(r["avg"]), size - 0.5, C["text"]["primary"], F["sans"], anchor="start", weight=700))
    out.append("</svg>")
    return Markup("".join(out))


# ---------- context ---------------------------------------------------------------------------

def build_context(issue, tokens, pub, cats):
    C = tokens["color"]
    S = issue["sources"]

    def srcnames(ids):
        seen, out = set(), []
        for i in ids:
            n = S[i]["name"]
            if n not in seen:
                seen.add(n)
                out.append(n)
        return out

    # index table with changes
    idx = []
    for r in issue["indices"]["rows"]:
        ch = pct_change(r["oct"], r["nov"])
        idx.append({**r, "chg": ch, "pts": r["nov"] - r["oct"]})

    # NIFTY 50: month by month (stored NSE history) and the daily line from end-August
    nifty = history("NIFTY 50")
    me = [x for x in month_ends(nifty) if x[0] <= "2026-11-30"]
    monthly = []
    for (d0, c0), (d1, c1) in zip(me, me[1:]):
        lab = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(d1[5:7]) - 1]
        monthly.append((lab, round(pct_change(c0, c1), 2)))
    line = [(d, c) for d, c in nifty if "2026-08-31" <= d <= "2026-12-02"]
    line.append(("2026-12-03", 25648.50))           # Thursday's close (HDFC Sky; Reuters)
    low = min(((d, c) for d, c in line if d <= "2026-11-30"), key=lambda x: x[1])

    F_pdf = {"sans": tokens["font"]["pdf"]["sans"].replace("'", ""), "mono": tokens["font"]["pdf"]["mono"].replace("'", "")}
    # The monthly bars, the line and the SIP columns sit two to a row in the PDF (about 87 mm wide
    # each), so they are drawn on a narrower canvas: their text then prints at about 6.5 to 7 pt.
    charts = {
        "monthly": svg_month_bars(monthly, C, F_pdf, w=340, h=190, value_size=9.4, label_size=8.8, highlight="Nov"),
        "line": svg_line(line, C, F_pdf, w=340, h=190, size=9.4,
                         low=(low[0], low[1], f"8 Oct low {fmt.level(low[1])}"),
                         ref=26373.20, ref_label="Record high 26,373.20", end_label=f"3 Dec {fmt.level(line[-1][1])}"),
        "flows": svg_flow_bars(issue["flows"]["months"], C, F_pdf, h=168),
        "sip": svg_columns([(m["label"], m["value"]) for m in issue["mf"]["sip_trend"]], C, F_pdf,
                           w=340, h=165, size=9.4, fmtv=lambda v: fmt.group_indian(v, 0), floor=29000),
    }

    # categories: averages (Regular plans) with benchmarks
    order = issue["categories"]["order"]
    bench = issue["categories"]["benchmarks"]
    keys = [("nov", "Nov"), ("m3", "3 months"), ("y1", "1 year"),
            ("y3", "3 years"), ("y5", "5 years"), ("y10", "10 years")]
    cat_rows = []
    for name in order:
        reg = cats["categories"][name]["Regular"]
        dirp = cats["categories"][name]["Direct"]
        cat_rows.append({
            "name": name, "schemes": reg["schemes"],
            "vals": {k: (reg[k]["avg"] if reg.get(k) else None) for k, _ in keys},
            "n": {k: (reg[k]["n"] if reg.get(k) else 0) for k, _ in keys},
            "min": reg["nov"]["min"], "max": reg["nov"]["max"], "avg": reg["nov"]["avg"],
            "direct_y1": dirp["y1"]["avg"] if dirp.get("y1") else None,
            "bench": bench[name],
        })
    charts["ranges"] = svg_ranges([{"name": r["name"], "min": r["min"], "max": r["max"], "avg": r["avg"],
                                    "bench": r["bench"]["nov"]} for r in cat_rows], C, F_pdf)

    # card versions (Chromium renders these; same tokens)
    F_card = {"sans": "General Sans, Hanken Grotesk, sans-serif", "mono": "JetBrains Mono, monospace"}
    card_charts = {
        "monthly": svg_month_bars(monthly, C, F_card, w=960, h=250, value_size=19, label_size=17, highlight="Nov"),
    }

    nov_low_gain = pct_change(low[1], 26150.55)
    return {
        "issue": issue, "pub": pub, "kb": pub["kubeerra_links"], "tokens": tokens, "C": C, "S": S, "srcnames": srcnames,
        "idx": idx, "monthly": monthly, "charts": charts, "card_charts": card_charts,
        "cat_rows": cat_rows, "cat_keys": keys, "cats_meta": cats, "low": low,
        "nov_low_gain": nov_low_gain, "fmt": fmt, "crore": crore, "crore_short": crore_short,
    }


WEIGHT_GLUE = re.compile(r"(?<=\d) (?=(?:g|kg)\b)")   # 10 g, per kg stays whole


def mglue(text):
    """The daily brief's typographic glue, plus weights (per 10 g)."""
    return glue(WEIGHT_GLUE.sub("\u00a0", str(text)))


def build_env():
    env = Environment(loader=FileSystemLoader(str(ROOT / "templates")),
                      autoescape=lambda n: bool(n) and n.endswith(".html.j2"),
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    env.filters["t"] = mglue
    env.filters["nb"] = nobreak
    env.filters["pct"] = lambda v, d=2: fmt.pct(v, d)
    env.filters["level"] = lambda v, d=2: fmt.level(v, d)
    env.filters["ind"] = lambda v, d=0: fmt.group_indian(v, d)
    env.filters["dir"] = fmt.direction
    return env


# ---------- checks ----------------------------------------------------------------------------

def check_email(html, pub):
    problems, notes = [], []
    size = len(html.encode("utf-8"))
    notes.append(f"Gmail email: {size:,} bytes (clip at {GMAIL_LIMIT:,}; target under {GMAIL_TARGET:,})")
    if size >= GMAIL_LIMIT:
        problems.append("email would be clipped by Gmail")
    for href in re.findall(r'href="([^"]+)"', html):
        if not (href.startswith("https://www.kubeerra.com/") or href.startswith("mailto:")):
            problems.append(f"link outside kubeerra.com: {href}")
    for label, text in (("standard warning", pub["standard_warning"]), ("ARN", pub["registration"]["arn"]),
                        ("tagline", pub["registration"]["tagline"])):
        if text not in html:
            problems.append(f"email lacks the {label}")
    return problems, notes


def check_text(name, text):
    out = []
    if "—" in text or "–" in text:
        out.append(f"{name}: contains an em or en dash")
    return out


# ---------- main ------------------------------------------------------------------------------

def main(issue_path):
    issue = load(issue_path)
    tokens = load(ROOT / "design-tokens" / "tokens.json")
    pub = load(ROOT / "config" / "publication.json")
    iid = issue["meta"]["id"]
    cats = load(ROOT / "data" / "monthly" / f"{iid}-category-returns.json")
    out = ROOT / "out" / "monthly" / iid
    out.mkdir(parents=True, exist_ok=True)
    stem = f"kubeerra-monthly-review-{iid}"
    env = build_env()
    ctx = build_context(issue, tokens, pub, cats)
    faces = font_faces()

    problems, notes = [], []

    # PDF
    from weasyprint import HTML
    pdf_html = env.get_template("monthly/pdf.html.j2").render(**ctx, font_faces=faces)
    HTML(string=pdf_html, base_url=str(ROOT)).write_pdf(out / f"{stem}.pdf")
    problems += check_text("pdf", pdf_html)

    # Gmail email (also the page to open in Chrome)
    email = env.get_template("monthly/email.html.j2").render(**ctx)
    (out / f"{stem}.html").write_text(email, encoding="utf-8")
    p, n = check_email(email, pub)
    problems += p + check_text("email", email)
    notes += n

    # WhatsApp message
    txt = env.get_template("monthly/whatsapp.txt.j2").render(**ctx)
    (out / f"{stem}-whatsapp.txt").write_text(txt, encoding="utf-8")
    problems += check_text("whatsapp", txt)

    # WhatsApp card: Chromium renders the page and the screenshot is cropped to the card itself
    card = env.get_template("monthly/card.html.j2").render(**ctx, font_faces=[{**f, "path": (ROOT / f["path"]).as_uri()} for f in faces],
                                                          logo=(ROOT / pub["assets"]["logo_pdf_local"]).as_uri())
    card_html = out / f"{stem}-card.html"
    card_html.write_text(card, encoding="utf-8")
    problems += check_text("card", card)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1080, "height": 1200}, device_scale_factor=1)
        page.goto(card_html.as_uri())
        page.wait_for_timeout(400)
        page.locator("#card").screenshot(path=str(out / f"{stem}-whatsapp-card.png"))
        box = page.locator("#card").bounding_box()
        browser.close()
    notes.append(f"WhatsApp card: {int(box['width'])} x {int(box['height'])} px")
    card_html.unlink()

    from pypdf import PdfReader
    notes.append(f"PDF: {len(PdfReader(out / f'{stem}.pdf').pages)} pages")
    for x in notes:
        print("NOTE", x)
    for x in problems:
        print("PROBLEM", x)
    print("written to", out)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
