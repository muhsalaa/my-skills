#!/usr/bin/env python3
"""Readability check for knowledge-bite decks.

Usage:
    python3 check-readability.py decks/<slug>/index.html

Reads every <p class="ds-prose"> block in the deck, then reports Flesch Reading
Ease, average sentence length, and every sentence over the hard limit.

Exit code 1 when a card fails, so a build step can stop on it.
"""

import re
import sys
from html import unescape
from pathlib import Path

FLESCH_FLOOR = 50
SENTENCE_MAX = 28
AVG_TARGET = (12, 18)


def syllables(word: str) -> int:
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    if len(word) <= 3:
        return 1
    word = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", word)
    word = re.sub(r"^y", "", word)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", word)))


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def analyze(text: str) -> dict:
    sentences = split_sentences(text)
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text)
    n_words = len(words)
    n_sent = max(1, len(sentences))
    n_syll = sum(syllables(w) for w in words)
    if n_words == 0:
        return {"flesch": 0.0, "avg": 0.0, "long": [], "words": 0, "sentences": 0}
    flesch = 206.835 - 1.015 * (n_words / n_sent) - 84.6 * (n_syll / n_words)
    long_sentences = [
        (len(re.findall(r"[A-Za-z][A-Za-z'-]*", s)), s)
        for s in sentences
        if len(re.findall(r"[A-Za-z][A-Za-z'-]*", s)) > SENTENCE_MAX
    ]
    return {
        "flesch": round(flesch, 1),
        "avg": round(n_words / n_sent, 1),
        "long": long_sentences,
        "words": n_words,
        "sentences": n_sent,
    }


def extract_cards(html: str) -> list[str]:
    blocks = re.findall(
        r'<p class="ds-prose">(.*?)</p>', html, flags=re.S | re.I
    )
    out = []
    for block in blocks:
        text = re.sub(r"<[^>]+>", " ", block)
        out.append(unescape(re.sub(r"\s+", " ", text)).strip())
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"No such file: {path}")
        return 2

    cards = extract_cards(path.read_text(encoding="utf-8"))
    if not cards:
        print(f'No <p class="ds-prose"> blocks found in {path}')
        return 2

    fails = 0
    scores = []
    avgs = []
    for index, text in enumerate(cards, start=1):
        result = analyze(text)
        scores.append(result["flesch"])
        avgs.append(result["avg"])
        bad = result["flesch"] < FLESCH_FLOOR or result["long"]
        if bad:
            fails += 1
        flag = "FAIL" if bad else "ok  "
        print(
            f"card {index:02d}  {flag}  flesch {result['flesch']:5.1f}  "
            f"avg {result['avg']:4.1f} w/s  {result['words']:3d} words"
        )
        for length, sentence in result["long"]:
            print(f"          {length}w > {SENTENCE_MAX}: {sentence[:110]}")

    avg_sentence = round(sum(avgs) / len(avgs), 1)
    low, high = AVG_TARGET
    print(
        f"\n{len(cards)} cards | min flesch {min(scores):.1f} | "
        f"avg sentence {avg_sentence} words | {fails} failing"
    )
    if not low <= avg_sentence <= high:
        print(f"note: average sentence {avg_sentence} is outside the {low}-{high} target")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
