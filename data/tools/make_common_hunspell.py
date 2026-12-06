# -*- coding: utf-8 -*-
# Běžná podstatná jména z hunspellu: hunspell_nouns ∩ freq_cs -> common_hunspell.tsv
# (sestupně dle počtu, při shodě abecedně). Délka slova 2–15.
# Slova, která jsou v hunspellu i v hrubos_nouns, zůstávají (zdroj je hunspell).
# Slova, která hunspell nemá (tj. pocházejí jen z hrubos_nouns), do výstupu nevstoupí.
# Použití: python -I tools/make_common_hunspell.py <hunspell.txt> <freq.tsv> <vystup.tsv>
import re
import sys

WORD = re.compile(r"^[a-záčďéěíňóřšťúůýž]+$")


def read_words(path):
    with open(path, encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def main(hun, freq, dst):
    hunspell = read_words(hun)
    rows = []
    with open(freq, encoding="utf-8") as f:
        for line in f:
            w, n = line.rstrip("\n").split("\t")
            if w not in hunspell:
                continue
            if not (2 <= len(w) <= 15 and WORD.match(w)):
                continue
            rows.append((w, int(n)))
    rows.sort(key=lambda kv: (-kv[1], kv[0]))
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        for w, n in rows:
            f.write(f"{w}\t{n}\n")
    print("hunspell:", len(hunspell), "vystup:", len(rows))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(*sys.argv[1:4])
