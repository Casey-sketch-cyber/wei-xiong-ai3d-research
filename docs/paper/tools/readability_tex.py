#!/usr/bin/env python3
"""Readability report for a LaTeX manuscript (prose only), after paperwrite tools/readability_report.py.

Usage: python3 docs/paper/tools/readability_tex.py docs/paper/peerj-cs/manuscript.tex

Per section and subsection: words, mean and max sentence length, share of sentences over 35 words,
numbers per 100 words, and jargon labels per 100 words. Figures, tables, equations, citations and
references are removed first. Targets (paperwrite skill, Section 8): mean <= 25 words, >35 words
<= 15% (aim < 5%), longest <= 40-50, Results numbers <= 8-12 per 100 words, labels <= 2 per 100 words
in Results and Discussion.
"""
import re
import statistics
import sys

# Insider terms a reader new to the topic has to stop at; extend as the draft changes.
LABELS = [r"\bprotocol\b", r"\bprefill", r"\bunder-coverage\b", r"\blatent\b", r"\bVAE\b", r"\bCFG\b",
          r"\bMAE\b", r"\bLPIPS\b", r"\bDISTS\b", r"\\Delta E|ΔE", r"\bCMA\b", r"\bAIC\b",
          r"\bnearest-neighbor\b", r"\bsidecar", r"\bsetup\b", r"\barm\b"]


def clean(tex):
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, flags=re.S)
    abstract = m.group(1) if m else ""
    tex = tex.split("\\begin{document}", 1)[-1]
    tex = re.sub(r"\\begin\{abstract\}.*?\\end\{abstract\}", " ", tex, flags=re.S)
    tex = "\\section{Abstract}" + abstract + tex
    tex = re.split(r"\\section\*\{Acknowledg", tex)[0]
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    tex = tex.replace("\\%", "%")
    tex = re.sub(r"\\begin\{(figure|table|equation|align)\*?\}.*?\\end\{\1\*?\}", " ", tex, flags=re.S)
    tex = re.sub(r"\\(cite[pt]?|citetext|citeauthor|ref|label|input|url|nolinkurl|href)\{[^}]*\}", "", tex)
    tex = re.sub(r"\\ensuremath\{[^}]*\}", "", tex)
    tex = tex.replace("{[}", "[").replace("{]}", "]").replace("~", " ")
    return tex


def sections(tex):
    parts = re.split(r"\\(section|subsection)\*?\{([^}]*)\}", tex)
    name, out = "front", []
    for i, p in enumerate(parts):
        if i % 3 == 1:
            continue
        if i % 3 == 2:
            name = ("  " if parts[i - 1] == "subsection" else "") + p
            continue
        text = re.sub(r"\\[a-zA-Z]+\*?", " ", p)
        text = re.sub(r"[{}]", "", text)
        if len(re.findall(r"[A-Za-z]+", text)) > 30:
            out.append((name, text))
    return out


def stats(text):
    sents = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text) if re.search(r"[A-Za-z]", s)]
    lens = [len(re.findall(r"[A-Za-z][A-Za-z'-]*|\d", s)) for s in sents]
    words = len(re.findall(r"[A-Za-z][A-Za-z'-]*", text))
    nums = len(re.findall(r"(?<![A-Za-z\d.])[−-]?\d+(?:\.\d+)?%?", text))
    labels = sum(len(re.findall(p, text)) for p in LABELS)
    return words, statistics.mean(lens), max(lens), sum(l > 35 for l in lens) / len(lens), \
        100 * nums / words, 100 * labels / words


def main(path):
    rows = sections(clean(open(path, encoding="utf-8").read()))
    print(f"{'Section':44s} {'words':>6s} {'meanSL':>6s} {'maxSL':>5s} {'>35w':>5s} {'num/100':>7s} {'lab/100':>7s}")
    allt = []
    for name, text in rows:
        w, m, mx, over, n, lab = stats(text)
        allt.append(text)
        print(f"{name[:44]:44s} {w:6d} {m:6.1f} {mx:5d} {over:5.0%} {n:7.1f} {lab:7.1f}")
    w, m, mx, over, n, lab = stats(" ".join(allt))
    print(f"{'ALL':44s} {w:6d} {m:6.1f} {mx:5d} {over:5.0%} {n:7.1f} {lab:7.1f}")


if __name__ == "__main__":
    main(sys.argv[1])
