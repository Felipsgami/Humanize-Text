#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
books.py · calibrate the meter on human books you own (EPUB and PDF), locally

The lexicon of scan.py was counted in speech (YouTube transcripts, film dialogue). Written prose
is the other half of human language: a register word that is rare in speech can be ordinary on
the page, and a rhythm threshold can flag a page of Machado de Assis. This script measures both
on books written by people, before 2021, and reports how often the meter fires on them.

    python books.py extract <folder> [<folder> ...] --only "<regex on file name>" [--cache DIR]
    python books.py stats [--cache DIR] [--out ../assets/calibration_books.json] [--chunks 0]
    python books.py list [--cache DIR]

WHICH BOOKS: one or two are enough, and they should be CONTEMPORARY prose written in the language
(not translated), published before 2021: the meter is judged against how people write now, not
against nineteenth-century novels. One fiction and one non-fiction cover the two registers. `--only`
takes a regular expression on the file name; without it, every book in the folders is read.

WHAT LEAVES YOUR MACHINE: nothing. Extracted text stays in the cache folder (outside this
repository by default: %LOCALAPPDATA%/humanize-text/books or ~/.cache/humanize-text/books).
`stats` writes only aggregate numbers (words, books, per-million rates, percentiles, false-positive
rates) to the output file, never a title, a sentence or a snippet: the books are under copyright
and the list of what someone reads is private.

WHAT COUNTS AS HUMAN: a work written before 2021 (list the later ones, and the ones whose date is
uncertain, under "exclude" in books_config.json in the cache folder; see EXCLUDE below). A translation counts as human prose of the target language, but is kept
in its own stratum ("translated") because translation has habits of its own; `original` is prose
written in the language. Edition dates are unknown, so a recent translation of an old book can slip
in: the stratum split is what lets you see it.

EPUB needs only the standard library. PDF needs PyMuPDF (pip install pymupdf); without it PDFs are
skipped, and an EPUB of the same book is always preferred.
"""
import argparse, hashlib, html, json, os, random, re, statistics, sys, unicodedata, zipfile
from collections import Counter, defaultdict
from html.parser import HTMLParser

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scan  # noqa: E402

# Which books count, and which authors wrote in the language, depends on YOUR library, and the list
# of what someone reads is private. So the repository ships only generic defaults; your own lists go
# in books_config.json inside the cache folder (outside the repository), with these keys:
#   "exclude":        regular expressions on the file name (accents and case folded) for works written
#                     in 2021 or later, or whose date you cannot confirm. When in doubt, leave a book out:
#                     a missed human book costs a little precision, an AI-assisted text would poison it.
#   "authors_pt_br":  authors who wrote in Brazilian Portuguese (anyone else is read as translation)
#   "authors_pt_pt":  authors who wrote in European Portuguese (kept apart as pt-PT)
#   "authors_native": {"en": [...], "fr": [...]} authors who wrote in that language
EXCLUDE = [r"\bmanga\b", r"\bcomics?\b"]  # speech balloons, not prose
PT_BR = ["machado de assis", "jose de alencar", "aluisio de azevedo", "graciliano ramos", "mario de andrade",
         "jorge amado", "guimaraes rosa", "clarice lispector", "ariano suassuna", "joao cabral", "nelson rodrigues",
         "gilberto freyre", "sergio buarque"]
PT_PT = ["eca de queiroz", "jose-maria eca", "saramago"]
# Public-domain authors (Brazil: 70 years after death). Only these may give excerpts to tests/fp-corpus.
PUBLIC_DOMAIN = ["machado de assis", "jose de alencar", "aluisio de azevedo", "graciliano ramos", "mario de andrade",
                 "eca de queiroz", "jose-maria eca"]


def fold(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def default_cache():
    base = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".cache")
    return os.path.join(base, "humanize-text", "books")


# ─────────────── extraction ───────────────
class _Text(HTMLParser):
    BLOCK = {"p", "div", "br", "h1", "h2", "h3", "h4", "h5", "h6", "li", "blockquote", "tr", "section", "dd", "dt"}
    SKIP = {"script", "style", "head", "title", "nav"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.BLOCK:
            self.out.append("\n\n")
        if tag == "blockquote":
            self.out.append("> ")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in self.BLOCK:
            self.out.append("\n\n")

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)


def html_to_paragraphs(src):
    p = _Text()
    try:
        p.feed(src)
    except Exception:
        return ""
    t = "".join(p.out)
    t = re.sub(r"[ \t\r\f\v\u00a0]+", " ", t)
    t = re.sub(r" *\n *", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def epub_text(path):
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        opf = None
        if "META-INF/container.xml" in names:
            m = re.search(r'full-path="([^"]+)"', z.read("META-INF/container.xml").decode("utf-8", "ignore"))
            opf = m.group(1) if m else None
        order = []
        if opf and opf in names:
            o = z.read(opf).decode("utf-8", "ignore")
            base = os.path.dirname(opf)
            items = {}
            for m in re.finditer(r"<(?:\w+:)?item\b([^>]*)>", o):
                a = m.group(1)
                i, h = re.search(r'\bid="([^"]+)"', a), re.search(r'\bhref="([^"]+)"', a)
                if i and h:
                    items[i.group(1)] = html.unescape(h.group(1))
            for m in re.finditer(r'<(?:\w+:)?itemref\b[^>]*\bidref="([^"]+)"', o):
                h = items.get(m.group(1))
                if h:
                    full = os.path.normpath(os.path.join(base, h)).replace("\\", "/").split("#")[0]
                    if full in names:
                        order.append(full)
        if not order:
            order = sorted(n for n in names if n.lower().endswith((".xhtml", ".html", ".htm")))
        parts = []
        for n in order:
            if re.search(r"(^|/)(toc|nav|cover|copyright|colophon)\b", n, re.I):
                continue
            t = html_to_paragraphs(z.read(n).decode("utf-8", "ignore"))
            if len(t) > 200:
                parts.append(t)
        return "\n\n".join(parts)


def pdf_text(path):
    try:
        import fitz  # PyMuPDF
    except ImportError:
        return None
    out = []
    with fitz.open(path) as doc:
        for page in doc:
            for b in page.get_text("blocks"):
                if b[6] != 0:  # image block
                    continue
                t = b[4]
                t = re.sub(r"-\n(?=[a-zà-ÿ])", "", t)  # hyphenation at line end
                t = re.sub(r"\s*\n\s*", " ", t).strip()
                if len(t) > 1 and not re.fullmatch(r"[\d\s]+", t):  # page numbers
                    out.append(t)
    return "\n\n".join(out)


def parse_name(fn):
    """EPUB names here read 'Title - Author', PDF names 'Author - Title'."""
    stem, ext = os.path.splitext(fn)
    parts = [x.strip() for x in stem.split(" - ")]
    if ext.lower() == ".pdf":
        author, title = parts[0], " - ".join(parts[1:]) or parts[0]
    else:
        title, author = " - ".join(parts[:-1]) or parts[0], parts[-1]
    return title, author


def book_key(title):
    t = fold(re.sub(r"\(.*?\)", "", title.split("_")[0]))
    t = re.sub(r",\s*(o|a|os|as|um|uma|the|le|les)$", "", t.strip())
    t = re.sub(r"^(o|a|os|as|um|uma|the|le|les) ", "", t)
    return " ".join(re.findall(r"[a-z0-9]+", t)[:4])


def stratum(author, lang):
    a = fold(author)
    if lang != "pt":
        return "original" if lang in ("en", "fr", "es", "de") and _looks_native(a, lang) else "translated"
    if any(x in a for x in PT_PT):
        return "original-pt-PT"
    return "original" if any(x in a for x in PT_BR) else "translated"


# Authors known to have written in that language. Anyone else in an English or French file is read
# as a translation. Empty by default: fill "authors_native" in books_config.json.
NATIVE = {"en": [], "fr": []}


def load_config(cache):
    """Merge the local books_config.json (never committed) into the defaults above."""
    global EXCLUDE, PT_BR, PT_PT, NATIVE
    p = os.path.join(cache, "books_config.json")
    if not os.path.exists(p):
        return
    c = json.load(open(p, encoding="utf-8"))
    EXCLUDE = list(dict.fromkeys(EXCLUDE + c.get("exclude", [])))
    PT_BR = list(dict.fromkeys(PT_BR + c.get("authors_pt_br", [])))
    PT_PT = list(dict.fromkeys(PT_PT + c.get("authors_pt_pt", [])))
    for k, v in c.get("authors_native", {}).items():
        NATIVE[k] = list(dict.fromkeys(NATIVE.get(k, []) + v))


def _looks_native(a, lang):
    return any(x in a for x in NATIVE.get(lang, []))


def cmd_extract(a):
    cache = a.cache or default_cache()
    os.makedirs(cache, exist_ok=True)
    load_config(cache)
    man_p = os.path.join(cache, "manifest.json")
    manifest = json.load(open(man_p, encoding="utf-8")) if os.path.exists(man_p) else {}
    files = []
    for folder in a.folders:
        for fn in sorted(os.listdir(folder)):  # top level only: subfolders hold textbooks and scans
            if fn.lower().endswith((".epub", ".pdf")) and os.path.isfile(os.path.join(folder, fn)):
                files.append(os.path.join(folder, fn))
    by_key = defaultdict(list)
    excluded = []
    for f in files:
        fn = os.path.basename(f)
        if any(re.search(rx, fold(fn)) for rx in EXCLUDE):
            excluded.append(fn)
            continue
        if a.only and not re.search(fold(a.only), fold(fn)):
            continue
        title, author = parse_name(fn)
        by_key[book_key(title)].append((f, title, author))
    chosen = []
    for k, cands in by_key.items():
        cands.sort(key=lambda c: (not c[0].lower().endswith(".epub"), -os.path.getsize(c[0])))
        chosen.append(cands[0])
    if a.limit:
        chosen = chosen[: a.limit]
    done = skipped = 0
    for f, title, author in chosen:
        hid = hashlib.sha1(os.path.basename(f).encode("utf-8")).hexdigest()[:12]
        if hid in manifest and os.path.exists(os.path.join(cache, hid + ".txt")):
            continue
        try:
            text = epub_text(f) if f.lower().endswith(".epub") else pdf_text(f)
        except Exception as e:
            print(f"  cannot read {os.path.basename(f)}: {e}", file=sys.stderr)
            skipped += 1
            continue
        if not text or len(text) < 20000:
            skipped += 1
            continue
        lang = scan.detect_lang(text[len(text) // 3: len(text) // 3 + 40000])
        with open(os.path.join(cache, hid + ".txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
        manifest[hid] = dict(file=os.path.basename(f), title=title, author=author, lang=lang,
                             stratum=stratum(author, lang), chars=len(text),
                             public_domain=any(x in fold(author) for x in PUBLIC_DOMAIN))
        done += 1
        if done % 25 == 0:
            json.dump(manifest, open(man_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"  {done} extracted…")
    json.dump(manifest, open(man_p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"files {len(files)} · excluded by date {len(excluded)} · duplicates folded {len(files) - len(excluded) - len(by_key)}"
          f" · extracted now {done} · unreadable or too short {skipped} · in cache {len(manifest)}\ncache: {cache}")


# ─────────────── statistics ───────────────
def body(text):
    """Drop the first 8% and last 6%: front matter, prefaces, notes, indexes, publisher pages."""
    n = len(text)
    t = text[int(n * 0.08): int(n * 0.94)]
    return re.sub(r"\s*\[(?:P[áa]gina|Page|p\.)\s*\d+\]\s*", " ", t)  # page markers some EPUBs carry


REFLIKE = re.compile(r"\b[A-ZÀ-Ý]{3,}, (?:[A-Z]\.|[A-ZÀ-Ý][a-zà-ÿ]+)|\bpp?\. ?\d|\bv\. \d+, n\. \d+")


def chunks(text, size=1200):
    """~1,200-word runs of consecutive paragraphs. A run that reads like a bibliography or a notes
    section (surnames in capitals, page ranges) is not prose and is left out."""
    paras = [p for p in text.split("\n\n") if p.strip()]
    out, buf, w = [], [], 0
    for p in paras:
        buf.append(p)
        w += len(p.split())
        if w >= size:
            ch = "\n\n".join(buf)
            if len(REFLIKE.findall(ch)) < 8:
                out.append(ch)
            buf, w = [], 0
    return out


def pct(xs, q):
    if not xs:
        return None
    xs = sorted(xs)
    return round(xs[min(len(xs) - 1, int(q * (len(xs) - 1) + 0.5))], 3)


def cmd_stats(a):
    cache = a.cache or default_cache()
    manifest = json.load(open(os.path.join(cache, "manifest.json"), encoding="utf-8"))
    random.seed(11)
    lex = {}
    groups = defaultdict(lambda: dict(books=0, words=0, counts=Counter(), chunks=0, verdicts=Counter(),
                                      flags=Counter(), strong_chunks=Counter(), per_1000=[], cv=[], closes=[],
                                      triads=[], conn=[], dash=[]))
    local = defaultdict(lambda: defaultdict(Counter))  # rule → stratum → book file (local report only)
    for hid, m in sorted(manifest.items()):
        p = os.path.join(cache, hid + ".txt")
        if not os.path.exists(p):
            continue
        lang = m["lang"]
        g = groups[f"{lang}/{m['stratum']}"]
        text = body(open(p, encoding="utf-8").read())
        rules = lex.get(lang) or lex.setdefault(lang, scan.load_lexicon(lang))
        g["books"] += 1
        g["words"] += len(re.findall(r"\w+", text))
        for rg in rules:
            c = len(rg["rx"].findall(text))
            if c:
                g["counts"][rg["id"]] += c
                local[rg["id"]][m["stratum"]][m["file"]] += c
        cs = chunks(text)
        for ch in (random.sample(cs, min(a.chunks, len(cs))) if a.chunks else cs):
            r = scan.analyse_text(ch, "chunk", "literary", lang)
            g["chunks"] += 1
            g["verdicts"][r["verdict"]] += 1
            g["per_1000"].append(r["per_1000"])
            for f in r["structure"].get("flags", []):
                g["flags"][f] += 1
            for rid in {h["id"] for h in r["hits"].get("strong", [])}:
                g["strong_chunks"][rid] += 1
            st = r["structure"]
            g["closes"].append(st.get("punchline_closes_%", 0))
            g["triads"].append(st.get("triads_per_1000", 0))
            g["conn"].append(st.get("connectors_per_1000", 0))
            g["dash"].append(1000 * st.get("em_dashes", 0) / max(r["words"], 1))
            for para in ch.split("\n\n"):
                lens = [scan.nwords(s) for s in scan.sentences(para)]
                if len(lens) >= 4 and statistics.mean(lens):
                    g["cv"].append(statistics.pstdev(lens) / statistics.mean(lens))
    out = {"note": "Aggregates only: no titles, no text. Human books written before 2021, read locally by books.py.",
           "groups": {}}
    for k, g in sorted(groups.items()):
        lang = k.split("/")[0]
        rules = lex[lang]
        n = max(g["words"], 1)
        out["groups"][k] = {
            "books": g["books"], "words": g["words"], "chunks_scored": g["chunks"],
            "per_million": {rg["id"]: round(g["counts"][rg["id"]] / n * 1e6, 2) for rg in rules},
            "tier": {rg["id"]: rg["tier"] for rg in rules},
            "verdicts_%": {v: round(100 * c / max(g["chunks"], 1), 1) for v, c in g["verdicts"].most_common()},
            "flags_%": {f: round(100 * c / max(g["chunks"], 1), 1) for f, c in g["flags"].most_common()},
            "strong_rule_chunks_%": {r: round(100 * c / max(g["chunks"], 1), 1) for r, c in g["strong_chunks"].most_common()},
            "percentiles": {name: {q: pct(xs, q / 100) for q in (5, 50, 90, 95)}
                            for name, xs in (("paragraph_cv", g["cv"]), ("punchline_closes_%", g["closes"]),
                                             ("triads_per_1000", g["triads"]), ("connectors_per_1000", g["conn"]),
                                             ("em_dashes_per_1000", g["dash"]), ("pts_per_1000", g["per_1000"]))},
            "share_paragraphs_cv_below_0.30_%": round(100 * sum(c < 0.30 for c in g["cv"]) / max(len(g["cv"]), 1), 1),
        }
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    # The local report names books (where a rule fires): it stays in the cache, never in the repository.
    rep = os.path.join(cache, "rule-hits-by-book.json")
    json.dump({r: {s: dict(c.most_common(8)) for s, c in v.items()} for r, v in local.items()},
              open(rep, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, g in out["groups"].items():
        print(f"\n== {k}: {g['books']} books · {g['words']:,} words · {g['chunks_scored']} chunks")
        print("   verdicts: " + " · ".join(f"{v} {p}%" for v, p in g["verdicts_%"].items()))
        print("   flags: " + (" · ".join(f"{f} {p}%" for f, p in g["flags_%"].items()) or "none"))
        hot = [(r, pm) for r, pm in g["per_million"].items() if g["tier"][r] == "strong" and pm > 5]
        print("   strong rules above 5/M in these books: " + (", ".join(f"{r} {pm}" for r, pm in sorted(hot, key=lambda x: -x[1])) or "none"))
    print(f"\nwrote {a.out}\nlocal detail (names books, keep private): {rep}")


def cmd_list(a):
    cache = a.cache or default_cache()
    m = json.load(open(os.path.join(cache, "manifest.json"), encoding="utf-8"))
    c = Counter(f"{x['lang']}/{x['stratum']}" for x in m.values())
    print(f"{len(m)} books in {cache}\n" + "\n".join(f"  {k}: {v}" for k, v in c.most_common()))
    pd = [x["file"] for x in m.values() if x.get("public_domain")]
    print(f"public domain (excerpts allowed in tests): {len(pd)}")


def main():
    ap = argparse.ArgumentParser(description="calibrate scan.py on human books you own (local only)")
    sp = ap.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("extract"); x.add_argument("folders", nargs="+"); x.add_argument("--cache"); x.add_argument("--limit", type=int)
    x.add_argument("--only", help="regular expression on the file name: pick one or two books"); x.set_defaults(f=cmd_extract)
    x = sp.add_parser("stats"); x.add_argument("--cache"); x.add_argument("--chunks", type=int, default=0, help="chunks per book (0 = all)")
    x.add_argument("--out", default=os.path.join(HERE, "..", "assets", "calibration_books.json")); x.set_defaults(f=cmd_stats)
    x = sp.add_parser("list"); x.add_argument("--cache"); x.set_defaults(f=cmd_list)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
