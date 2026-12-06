# -*- coding: utf-8 -*-
# Průnik (hunspell_nouns ∪ hrubos_nouns) ∩ freq_cs.tsv -> common_nouns.tsv (sestupně dle počtu).
# Použití: python -I tools/common_nouns.py <hunspell.txt> <hrubos.txt> <freq.tsv> <vystup.tsv>
import sys


def read_words(path):
    with open(path, encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def main(hun, hru, freq, dst):
    nouns = read_words(hun) | read_words(hru)
    rows = []
    with open(freq, encoding="utf-8") as f:
        for line in f:
            w, n = line.rstrip("\n").split("\t")
            if w in nouns:
                rows.append((w, int(n)))
    rows.sort(key=lambda kv: (-kv[1], kv[0]))
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        for w, n in rows:
            f.write(f"{w}\t{n}\n")
    print("nouns celkem:", len(nouns), "vystup:", len(rows))


if __name__ == "__main__":
    main(*sys.argv[1:5])
