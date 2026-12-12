#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
blind.py · blind pairwise test: do readers prefer the edited version?

The protocol follows what made blader/humanizer's test (#229) and itsryanlenk/humanist's
quality benchmark (MIT) worth reading, and fixes what their own write-ups say went wrong:

  * pairs are judged in BOTH orders, because judges pick the first passage more often
    (humanist measured 59.7% for slot A over 77 trials);
  * an identical pair (the edit changed nothing) is detected by hash and reported apart, never
    counted as a preference (in #229, 11 of 18 "checker" cells were byte-identical);
  * a CONTROL arm is supported (human text vs human text, or a version vs itself re-edited): its
    preference must sit near 50%, or the judges are measuring something else;
  * planned and judged trials are both reported: a cell that was half judged says so;
  * the judge is never told about AI, editing or authorship, and the reasons are scanned for those
    words afterwards (contamination check);
  * success is reader preference. An AI detector is not a judge here.

    python blind.py prepare --arm rewrite raw/ edited/ [--arm control humanA/ humanB/] --out trials/ [--lang pt]
    # give each trials/T-xxxx.md to a judge (a person, or a model in a fresh context, one trial per context)
    # collect answers in trials/judgments.csv: id,choice,why   (choice = 1, 2 or tie)
    python blind.py tally trials/

Files are paired by name: raw/essay1.md with edited/essay1.md. The second folder of each arm is the
treatment; "wins" are trials where the judge chose the treatment.
"""
import argparse, csv, hashlib, json, math, os, random, re, sys
from collections import defaultdict

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

PROMPT = {
    "en": ("You are an editor at a magazine. Two passages on the same subject follow. Read both in full.\n"
           "Which one would you rather publish as it stands? Judge only the writing: clarity, precision, "
           "specificity, voice, and whether every sentence earns its place.\n\n"
           "Answer in exactly three lines:\nchoice: 1 | 2 | tie\nwhy: one sentence\n"
           "weakest_line: the weakest sentence of the passage you did NOT choose, quoted\n"),
    "pt": ("Você é editor de uma revista. Seguem dois textos sobre o mesmo assunto. Leia os dois inteiros.\n"
           "Qual você publicaria como está? Julgue só a escrita: clareza, precisão, detalhe concreto, voz, e se "
           "cada frase merece estar ali.\n\n"
           "Responda em exatamente três linhas:\nchoice: 1 | 2 | tie\nwhy: uma frase\n"
           "weakest_line: a frase mais fraca do texto que você NÃO escolheu, entre aspas\n"),
}
CONTAMINATION = re.compile(r"\b(ai|a\.i\.|ia|llm|gpt|chatgpt|claude|model[oe]?|generated|gerad[oa]|"
                           r"humaniz\w*|machine|m[áa]quina|rob[oô]tic\w*|detector)\b", re.I)


def sha(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(re.sub(rb"\s+", b" ", fh.read()).strip()).hexdigest()


def cmd_prepare(a):
    random.seed(a.seed)
    os.makedirs(a.out, exist_ok=True)
    key, n_ident = {}, 0
    trials = []
    for arm, da, db in a.arm:
        names = sorted(set(os.listdir(da)) & set(os.listdir(db)))
        if not names:
            sys.exit(f"arm {arm}: no file names in common between {da} and {db}")
        for n in names:
            pa, pb = os.path.join(da, n), os.path.join(db, n)
            ident = sha(pa) == sha(pb)
            n_ident += ident
            for order in ((pa, pb), (pb, pa)) if a.orientations == "both" else ((pa, pb),):
                trials.append((arm, n, order, pb, ident))
    random.shuffle(trials)
    for i, (arm, n, (p1, p2), treat, ident) in enumerate(trials, 1):
        tid = f"T-{i:04d}"
        t1, t2 = (open(p, encoding="utf-8-sig").read().strip() for p in (p1, p2))
        with open(os.path.join(a.out, tid + ".md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(PROMPT[a.lang] + f"\n--- PASSAGE 1 ---\n\n{t1}\n\n--- PASSAGE 2 ---\n\n{t2}\n")
        key[tid] = dict(arm=arm, item=n, treatment_slot=1 if p1 == treat else 2, identical=ident)
    with open(os.path.join(a.out, "key.json"), "w", encoding="utf-8") as fh:
        json.dump(key, fh, indent=1)
    if not os.path.exists(os.path.join(a.out, "judgments.csv")):
        with open(os.path.join(a.out, "judgments.csv"), "w", encoding="utf-8", newline="") as fh:
            csv.writer(fh).writerow(["id", "choice", "why"])
    print(f"{len(trials)} trials in {a.out} ({n_ident} identical pair(s) flagged) · keep key.json away from judges")


def binom_p(k, n):
    """One-sided exact binomial: P(X >= k | n, 0.5)."""
    return sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n if n else 1.0


def cmd_tally(a):
    key = json.load(open(os.path.join(a.dir, "key.json"), encoding="utf-8"))
    rows = list(csv.DictReader(open(os.path.join(a.dir, "judgments.csv"), encoding="utf-8-sig")))
    arms = defaultdict(lambda: dict(planned=0, judged=0, wins=0, losses=0, ties=0, ident=0, slot1=0, decided=0))
    for tid, k in key.items():
        arms[k["arm"]]["planned"] += 1
    by_item = defaultdict(dict)
    contaminated = []
    for r in rows:
        tid, ch = r.get("id", "").strip(), r.get("choice", "").strip().lower()
        if tid not in key or ch not in ("1", "2", "tie"):
            continue
        k, g = key[tid], arms[key[tid]["arm"]]
        g["judged"] += 1
        if CONTAMINATION.search(r.get("why", "")):
            contaminated.append(tid)
        if k["identical"]:
            g["ident"] += 1
            continue
        if ch == "tie":
            g["ties"] += 1
            continue
        g["decided"] += 1
        g["slot1"] += ch == "1"
        won = int(ch) == k["treatment_slot"]
        g["wins" if won else "losses"] += 1
        by_item[(k["arm"], k["item"])][k["treatment_slot"]] = won
    print(f"{'arm':<12} {'judged/planned':>15} {'treatment wins':>15} {'ties':>5} {'identical':>9} {'p (one-sided)':>14} {'slot-1 rate':>11}")
    for arm, g in arms.items():
        n = g["wins"] + g["losses"]
        print(f"{arm:<12} {g['judged']:>7}/{g['planned']:<7} {g['wins']:>7}/{n:<7} {g['ties']:>5} {g['ident']:>9} "
              f"{binom_p(g['wins'], n):>14.2g} {100 * g['slot1'] / max(g['decided'], 1):>10.0f}%")
    pairs = [v for v in by_item.values() if len(v) == 2]
    if pairs:
        agree = sum(v[1] == v[2] for v in pairs)
        print(f"\nsame verdict in both orders: {agree} of {len(pairs)} pairs")
    if contaminated:
        print(f"CONTAMINATION: {len(contaminated)} reason(s) mention AI, models or detection ({', '.join(contaminated[:8])}): "
              "the judge was not judging the writing alone; report these apart")
    print("\nRead: a control arm near 50% and a slot-1 rate near 50% are what make a treatment result believable.")


def main():
    ap = argparse.ArgumentParser(description="blind pairwise preference test")
    sp = ap.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("prepare")
    x.add_argument("--arm", nargs=3, action="append", metavar=("NAME", "BASELINE_DIR", "TREATMENT_DIR"), required=True)
    x.add_argument("--out", required=True); x.add_argument("--lang", choices=list(PROMPT), default="en")
    x.add_argument("--orientations", choices=["both", "one"], default="both"); x.add_argument("--seed", type=int, default=229)
    x.set_defaults(f=cmd_prepare)
    x = sp.add_parser("tally"); x.add_argument("dir"); x.set_defaults(f=cmd_tally)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
