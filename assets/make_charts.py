# -*- coding: utf-8 -*-
"""Draws the README charts from the repository's own data (assets/calibration.json, the lexicons, scan.py output).

    python assets/make_charts.py

Every number in the pictures comes from a file in this repository; nothing is typed by hand except labels.
The SVGs follow the viewer's light or dark theme (prefers-color-scheme), so one file serves both.
"""
import json, math, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCRIPTS = ROOT / "scripts"

STYLE = """<style>
  :root { --bg:#FAF7F0; --ink:#1A1A1A; --muted:#6B6457; --rule:#D9D1C1; --red:#C42021; --gold:#A8842F; --teal:#2E5A55; --soft:#EFE8DA; }
  @media (prefers-color-scheme: dark) {
    :root { --bg:#111113; --ink:#EDE4D3; --muted:#A79F90; --rule:#34312C; --red:#E0473F; --gold:#C8A24A; --teal:#6FA39B; --soft:#1C1B19; }
  }
  .bg { fill: var(--bg); } .ink { fill: var(--ink); } .muted { fill: var(--muted); } .red { fill: var(--red); }
  .gold { fill: var(--gold); } .teal { fill: var(--teal); } .soft { fill: var(--soft); }
  .line { stroke: var(--rule); stroke-width: 1; } .redline { stroke: var(--red); stroke-width: 1.5; stroke-dasharray: 4 3; }
  .serif { font-family: Georgia, 'Times New Roman', 'Noto Serif', 'Noto Serif CJK JP', serif; }
  .sans { font-family: -apple-system, 'Segoe UI', Helvetica, Arial, 'Noto Sans', 'Noto Sans CJK JP', sans-serif; }
  .mono { font-family: ui-monospace, 'SFMono-Regular', Consolas, 'Liberation Mono', monospace; }
</style>"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{title}"><title>{title}</title>{STYLE}<rect class="bg" width="{w}" height="{h}" rx="14"/>{body}</svg>\n')


def t(x, y, s, cls="ink sans", size=14, anchor="start", weight="normal", extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{s}</text>'


LANGS = [("pt", "Portuguese", "speech"), ("en", "English", "speech"), ("es", "Spanish", "film"), ("fr", "French", "film"),
         ("de", "German", "film"), ("ru", "Russian", "prov"), ("zh", "Chinese", "prov"), ("he", "Hebrew", "prov"),
         ("fi", "Finnish", "prov"), ("sr", "Serbian", "prov"), ("th", "Thai", "prov")]
CHIP = {"pt": "pt-BR", "en": "en US/UK", "es": "es", "fr": "fr", "de": "de", "ru": "русский", "zh": "中文", "he": "עברית",
        "fi": "suomi", "sr": "srpski · српски", "th": "ไทย"}


def _cal():
    return json.loads((HERE / "calibration.json").read_text(encoding="utf-8"))


def banner():
    b = [t(48, 92, "humanize-text", "ink serif", 52, weight="bold"),
         t(50, 128, "Takes the AI sound out of a text without changing what it says,", "muted sans", 18),
         t(50, 152, "and without letting through what it says wrong.", "muted sans", 18),
         f'<rect class="red" x="50" y="172" width="64" height="3"/>']
    for kinds, y in ((("speech", "film"), 196), (("prov",), 236)):
        x = 50
        for code, _, kind in LANGS:
            if kind not in kinds:
                continue
            name = CHIP[code]
            w = 28 + sum(15 if ord(c) > 0x2E80 else 7.8 for c in name)
            if kind == "prov":
                b.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="none" stroke="var(--gold)" stroke-width="1.6"/>')
                b.append(t(x + w / 2, y + 20, name, "gold sans", 14, "middle", "bold"))
            else:
                b.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="15" class="{"gold" if kind == "film" else "teal"}"/>')
                b.append(t(x + w / 2, y + 20, name, "bg sans", 14, "middle", "bold"))
            x += w + 10
    total = sum(d["words"] for d in _cal().values()) / 1e6
    b.append(t(50, 292, f"Every lexicon counted against human language: {total:.1f} M words.  "
                        "Teal: YouTube speech · gold: film and TV dialogue · outline: provisional, subtitle-counted.", "muted sans", 13))
    stats = [("11", "languages, any script kept"), ("28", "tics in two orders"), ("6", "fact types guarded"), ("0", "dependencies")]
    for i, (n, lab) in enumerate(stats):
        cx = 820 + (i % 2) * 190
        cy = 60 + (i // 2) * 100
        b.append(t(cx, cy + 34, n, "red serif", 46, weight="bold"))
        b.append(t(cx, cy + 58, lab, "muted sans", 13))
    return svg(1200, 314, "".join(b), "humanize-text: languages and key numbers")


def calibration():
    data = _cal()
    step = 31
    bottom = 146 + 22 * step
    W, H = 1200, bottom + 70
    x0, x1 = 250, 1150
    lo, hi = 0.05, 1000.0
    X = lambda v: x0 + (math.log10(max(v, lo)) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0)
    b = [t(40, 46, "How often each rule fires in real human language", "ink serif", 24, weight="bold"),
         t(40, 72, "One dot per rule: occurrences per million words (log scale). Strong rules sit low, so one hit in your text means "
                   "something; weak ones are common in speech and only count in clusters.", "muted sans", 13)]
    for v in (0.1, 1, 5, 10, 100, 1000):
        b.append(f'<line x1="{X(v):.1f}" y1="100" x2="{X(v):.1f}" y2="{bottom}" class="line"/>')
        b.append(t(X(v), bottom + 16, f"{v:g}", "muted sans", 12, "middle"))
    b.append(f'<line x1="{X(5):.1f}" y1="96" x2="{X(5):.1f}" y2="{bottom}" class="redline"/>')
    b.append(t(X(5) + 6, 112, "5 per million: ceiling for a strong second-order rule", "red sans", 12))
    y = 138
    for i, (code, label, kind) in enumerate(LANGS):
        d = data[code]
        if i == 5:
            y += 18
            b.append(f'<line x1="40" y1="{y - 20}" x2="{x1}" y2="{y - 20}" stroke="var(--gold)" stroke-width="1" stroke-dasharray="2 4"/>')
            b.append(t(40, y - 25, "provisional languages, counted in 2.5 M words of subtitles each (2026-12-06)", "gold sans", 11))
        for tier in ("strong", "weak"):
            vals = [r["per_million"] for r in d["rules"] if r["tier"] == tier]
            b.append(t(40, y + 5, f"{label} · {tier}", "ink sans", 13, weight="bold" if tier == "strong" else "normal"))
            b.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" class="line"/>')
            for v in vals:
                b.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="4.6" class="{"red" if tier == "strong" else "gold"}" fill-opacity="0.72"/>')
            med = sorted(vals)[len(vals) // 2] if vals else 0
            b.append(t(x1 + 4, y + 15, f"median {med:g}", "muted sans", 10, "end"))
            y += step
    pt, en = data["pt"], data["en"]
    b.append(t(40, H - 30, f"Portuguese and English: {pt['words'] / 1e6:.1f} M and {en['words'] / 1e6:.1f} M words of YouTube transcripts "
                          f"({pt['channels']} and {en['channels']} channels). Every other language: 2.5 M words of film and TV subtitles "
                          "(OpenSubtitles 2018, OPUS).", "muted sans", 11))
    b.append(t(40, H - 13, "First-order editorial rules (calls to like and subscribe, recaps, “not X but Y”) stay strong whatever their "
                          "count; a dot right of the line on a strong row is one of those.", "muted sans", 11))
    return svg(W, H, "".join(b), "Calibration of the lexicon against human language")


def languages():
    """Rules per language (stacked by weight) and the size of the human corpus each was counted in."""
    sys.path.insert(0, str(SCRIPTS))
    import scan
    data = _cal()
    W, step = 1200, 40
    H = 150 + step * len(LANGS) + 30
    b = [t(40, 46, "Eleven languages, each with its own lexicon", "ink serif", 24, weight="bold"),
         t(40, 72, "Left: rules in each lexicon by weight. Right: words of human language the lexicon was counted in. "
                   "Five languages are deep; six are provisional until a native editor reads them.", "muted sans", 13)]
    xa, xb, scale_r = 200, 640, 300 / 14e6
    b.append(t(xa, 112, "rules: strong · weak · watch", "muted sans", 12))
    b.append(t(xb, 112, "human corpus (millions of words)", "muted sans", 12))
    y = 124
    for code, label, kind in LANGS:
        rules = scan.load_lexicon(code)
        n = {k: sum(r["tier"] == k for r in rules) for k in ("strong", "weak", "watch")}
        b.append(t(40, y + 17, label, "ink sans", 15, weight="bold"))
        b.append(t(40, y + 32, CHIP[code], "muted sans", 11))
        x = xa
        for k, cls in (("strong", "red"), ("weak", "gold"), ("watch", "muted")):
            w = n[k] * 7
            if w:
                b.append(f'<rect x="{x}" y="{y + 4}" width="{w}" height="22" class="{cls}" rx="3"/>')
                if n[k] > 2:
                    b.append(t(x + w / 2, y + 20, str(n[k]), "bg sans", 12, "middle", "bold"))
                x += w + 2
        b.append(t(x + 6, y + 20, str(sum(n.values())), "ink sans", 13, weight="bold"))
        words = data[code]["words"]
        w = max(3, words * scale_r)
        cls = "teal" if kind == "speech" else "gold"
        op = "0.45" if kind == "prov" else "1"
        b.append(f'<rect x="{xb}" y="{y + 4}" width="{w:.1f}" height="22" class="{cls}" fill-opacity="{op}" rx="3"/>')
        src = {"speech": f"YouTube speech, {data[code].get('channels')} channels", "film": "film and TV subtitles",
               "prov": "subtitles, provisional"}[kind]
        b.append(t(xb + w + 8, y + 20, f"{words / 1e6:.1f} M · {src}", "ink sans", 12))
        y += step
    b.append(t(40, H - 16, "Rule counts read from scripts/lexicon_*.tsv; corpus sizes from assets/calibration.json.", "muted sans", 11))
    return svg(W, H, "".join(b), "Lexicon size and corpus size for each language")


def meter():
    """What scan.py measures, in the order it reads a text."""
    W, H = 1200, 440
    b = [t(40, 46, "What the meter reads", "ink serif", 24, weight="bold"),
         t(40, 72, "scan.py, one file, Python standard library. It points at paragraphs; the rewrite is done by reading.", "muted sans", 13)]

    def box(x, y, w, h, cls="soft"):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" class="{cls}"/>'

    def arrow(x1, y1, x2, y2):
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 6}" y2="{y2}" stroke="var(--muted)" stroke-width="1.6"/>'
                f'<polygon points="{x2},{y2} {x2 - 9},{y2 - 5} {x2 - 9},{y2 + 5}" class="muted"/>')

    b += [box(40, 100, 180, 250), t(130, 132, "Text", "ink serif", 20, "middle", "bold"),
          t(130, 158, "a paste, a file", "muted sans", 12, "middle"), t(130, 174, "or a whole folder", "muted sans", 12, "middle"),
          t(130, 214, "language read from", "ink sans", 12, "middle"), t(130, 230, "script and function words", "ink sans", 12, "middle"),
          t(130, 270, "quotations, code, headings,", "muted sans", 11, "middle"), t(130, 285, "italics and tables are", "muted sans", 11, "middle"),
          t(130, 300, "masked before counting", "muted sans", 11, "middle"), arrow(222, 225, 264, 225)]
    layers = [("Lexicon", "red", "strong: one hit calls for an edit · weak: only in clusters · watch: noted"),
              ("Rhythm", "teal", "sentence-length spread · punchline closes · fragment runs · uniform paragraphs"),
              ("Structure", "gold", "dash density · flat punctuation · triads · connectors · template headings · emoji markers"),
              ("Hard rules", "red", "chatbot residue · template fields nobody filled · invisible characters · text aimed at the editor")]
    y = 100
    for name, cls, line in layers:
        b.append(box(266, y, 520, 56))
        b.append(f'<rect x="266" y="{y}" width="8" height="56" rx="4" class="{cls}"/>')
        b.append(t(290, y + 24, name, "ink sans", 15, weight="bold"))
        words, lines, cur = line.split(" · "), [], ""
        for w_ in words:
            if len(cur) + len(w_) > 62:
                lines.append(cur.rstrip(" ·"))
                cur = ""
            cur += w_ + " · "
        lines.append(cur.rstrip(" ·"))
        for i, ln in enumerate(lines[:2]):
            b.append(t(290, y + 40 + i * 13, ln, "muted sans", 11.5))
        y += 64
    b.append(arrow(788, 225, 830, 225))
    verdicts = [("CLEAN", "teal", "under 6 pts / 1,000 words"), ("TOUCH-UP", "gold", "6 to 15"),
                ("PARTIAL REWRITE", "gold", "15 to 30"), ("REBUILD", "red", "over 30, or any hard rule")]
    y = 108
    for name, cls, lab in verdicts:
        b.append(f'<rect x="834" y="{y}" width="160" height="40" rx="20" class="{cls}"/>')
        b.append(t(914, y + 25, name, "bg sans", 13, "middle", "bold"))
        b.append(t(1004, y + 18, lab, "muted sans", 11.5))
        y += 58
    b.append(t(40, 380, "Around it", "ink sans", 13, weight="bold"))
    tools = ["--facts BEFORE AFTER     numbers, dates, DOIs, links, formulas, names and non-Latin terms, in and out",
             "--regress BEFORE AFTER   fails a rewrite that adds a strong tell or flattens the rhythm",
             "--clean-invisible · --validate-lexicon CORPUS · books.py · blind.py"]
    for i, s in enumerate(tools):
        b.append(t(130, 380 + i * 18, s, "muted mono", 12))
    return svg(W, H, "".join(b), "What scan.py measures")


def human_prose():
    """False alarms on contemporary human prose, from books.py (aggregates only)."""
    g = json.loads((HERE / "calibration_books.json").read_text(encoding="utf-8"))["groups"]["pt/original"]
    W, H = 1200, 340
    b = [t(40, 46, "Does it flag human writers? Rarely", "ink serif", 24, weight="bold"),
         t(40, 72, f"{g['books']} contemporary Brazilian books written before 2021, {g['words']:,} words, scored in "
                   f"{g['chunks_scored']} chunks. Titles and text never leave the machine.", "muted sans", 13)]
    x0, x1 = 40, 1160
    x = x0
    for k, cls in (("CLEAN", "teal"), ("TOUCH-UP", "gold"), ("PARTIAL-REWRITE", "red"), ("REBUILD", "red")):
        v = g["verdicts_%"].get(k, 0)
        if not v:
            continue
        w = (x1 - x0) * v / 100
        b.append(f'<rect x="{x:.1f}" y="96" width="{w:.1f}" height="44" class="{cls}"/>')
        if w > 200:
            b.append(t(x + 12, 124, f"{k} {v:g}%", "bg sans", 15, weight="bold"))
        else:
            b.append(t(x + w, 158, f"{k} {v:g}%", "ink sans", 13, "end", "bold"))
        x += w
    b.append(t(40, 186, "Flags raised on the human chunks (% of chunks)", "ink sans", 14, weight="bold"))
    y = 200
    for k, v in sorted(g["flags_%"].items(), key=lambda kv: -kv[1]):
        b.append(t(40, y + 13, k, "muted sans", 12))
        b.append(f'<rect x="230" y="{y}" width="{v * 22:.1f}" height="16" rx="3" class="gold"/>')
        b.append(t(236 + v * 22, y + 13, f"{v:g}%", "ink sans", 12))
        y += 22
    p = g["percentiles"]["pts_per_1000"]
    b.append(t(660, 176, "Score of the human chunks (points per 1,000 words)", "ink sans", 14, weight="bold"))
    b.append(t(660, 200, f"median {p['50']:g} · 90th percentile {p['90']:g} · 95th percentile {p['95']:g}", "muted sans", 13))
    b.append(t(660, 226, "Strong rules that fired in human prose (% of chunks):", "muted sans", 13))
    yy = 248
    for k, v in g["strong_rule_chunks_%"].items():
        b.append(t(680, yy, f"{k}  {v:g}%", "ink mono", 12))
        yy += 18
    b.append(t(40, H - 14, "Read by scripts/books.py; aggregates in assets/calibration_books.json. A new rule must not raise these numbers.",
               "muted sans", 11))
    return svg(W, H, "".join(b), "False alarms on human prose")


def before_after():
    W, H = 1200, 250
    b = [t(40, 46, "The same paragraph, before and after", "ink serif", 24, weight="bold"),
         t(40, 70, "scan.py points per 1,000 words on the README example; the verdict changes with the score.", "muted sans", 13)]
    sys.path.insert(0, str(SCRIPTS))
    import scan
    rows = []
    for lang, label in (("en", "English"), ("pt", "Portuguese")):
        for stage in ("before", "after"):
            r = scan.analyse(str(ROOT / "examples" / f"{lang}_{stage}.md"))
            rows.append((f"{label}, {stage}", r["per_1000"], r["verdict"], "red" if stage == "before" else "teal"))
    x0, x1 = 230, 1000
    y = 100
    for lab, v, verdict, cls in rows:
        w = max(4, (x1 - x0) * v / 220)
        b.append(t(40, y + 15, lab, "ink sans", 14))
        b.append(f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="22" rx="4" class="{cls}"/>')
        b.append(t(x0 + w + 10, y + 16, f"{v:g} · {verdict}", "ink sans", 13, weight="bold"))
        y += 34
    for v, name in ((6, "clean"), (15, "touch-up"), (30, "partial rewrite")):
        xx = x0 + (x1 - x0) * v / 220
        b.append(f'<line x1="{xx:.1f}" y1="92" x2="{xx:.1f}" y2="{y}" class="redline"/>')
    b.append(t(x0, y + 22, "dashed lines: verdict thresholds at 6, 15 and 30 points per 1,000 words (published prose)", "muted sans", 11))
    return svg(W, H + 10, "".join(b), "Score before and after the rewrite")


def scripts_chart():
    W, H = 1200, 330
    b = [t(40, 46, "Text in any script stays exactly as written", "ink serif", 24, weight="bold"),
         t(40, 70, "What the meter and the fact guard do with non-Latin text (tested in tests/test_scan.py).", "muted sans", 13)]
    rows = [
        ("物の哀れ · 道 · 한", "Japanese, Chinese, Korean", "tracked as a term: if it disappears in the rewrite, the fact guard reports it"),
        ("مقامات · می\u200cخواهم", "Arabic, Persian", "tracked; ZWNJ (U+200C) is Persian spelling and is never called invisible"),
        ("תורה · धर्म · ἀλήθεια · тоска", "Hebrew, Devanagari, Greek, Cyrillic", "tracked as terms; RLM, LRM and ZWJ are kept as orthography"),
        ("１９９７ · ١٩٩٧\u200e · ۱۹۹۷\u200e · १९९७", "digits of other scripts", "read as the same number 1997, so a script change is not a fact change"),
        ("U+202E · U+200B · U+E0041", "bidi override, zero width, tag", "reported with the line as a hard rule; never deleted by the tool"),
    ]
    y = 104
    for sample, name, what in rows:
        b.append(f'<rect x="40" y="{y - 22}" width="1120" height="38" rx="8" class="soft"/>')
        b.append(t(56, y + 3, sample, "ink serif", 18))
        b.append(t(400, y + 2, name, "ink sans", 14, weight="bold"))
        b.append(t(660, y + 2, what, "muted sans", 13))
        y += 46
    return svg(W, H, "".join(b), "Handling of non-Latin scripts")


def main():
    out = {"banner.svg": banner(), "calibration.svg": calibration(), "before-after.svg": before_after(), "scripts.svg": scripts_chart(),
           "languages.svg": languages(), "meter.svg": meter(), "human-prose.svg": human_prose()}
    for name, text in out.items():
        with open(HERE / name, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("wrote", name)


if __name__ == "__main__":
    main()
