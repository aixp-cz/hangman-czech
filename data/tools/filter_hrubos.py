# -*- coding: utf-8 -*-
# Zpracuje slova.txt ze hry Šibenice (Martin Hruboš): slova oddělená čárkou.
# Kontroluje UTF-8, převádí na malá písmena, filtruje regexem a délkou 2-15.
# Použití: python -I tools/filter_hrubos.py <raw slova.txt> <vystup.txt>
import re
import sys

PATTERN = re.compile(r"^[a-záčďéěíňóřšťúůýž]+$")
LEN_RE = re.compile(r"^[a-záčďéěíňóřšťúůýž]{2,15}$")


def main(src, dst):
    with open(src, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # při chybě skončí s výjimkou (není UTF-8)
    tokens = re.split(r"[,\s]+", text)
    tokens = [t for t in tokens if t]
    total = len(tokens)
    words = set()
    rejected_pattern = 0
    for t in tokens:
        w = t.lower()
        if not PATTERN.match(w):
            rejected_pattern += 1
            continue
        if LEN_RE.match(w):
            words.add(w)
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        for w in sorted(words):
            f.write(w + "\n")
    print("tokenu:", total, "mimo regex:", rejected_pattern, "vystup:", len(words))
    by_len = {}
    for w in words:
        by_len[len(w)] = by_len.get(len(w), 0) + 1
    for k in sorted(by_len):
        print("delka", k, by_len[k])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
