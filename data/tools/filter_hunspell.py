# -*- coding: utf-8 -*-
# Filtr podstatných jmen z hunspell cs_CZ.dic (UTF-8).
# Použití: python -I tools/filter_hunspell.py <vstup.dic> <vystup.txt>
import re
import sys

PATTERN = re.compile(r"^[a-záčďéěíňóřšťúůýž]+$")
LEN_RE = re.compile(r"^[a-záčďéěíňóřšťúůýž]{2,15}$")


def main(src, dst):
    words = set()
    stats = {"lines": 0, "kept_raw": 0}
    with open(src, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue
            stats["lines"] += 1
            if "/" in line:
                word, flags = line.split("/", 1)
            else:
                word, flags = line, ""
            if not PATTERN.match(word):
                continue
            if not flags:
                # bez příznaků: nelze ověřit, že jde o podstatné jméno -> vynecháno
                continue
            if flags[0] not in "HPZM":
                continue
            if "N" in flags:
                continue
            stats["kept_raw"] += 1
            if LEN_RE.match(word):
                words.add(word)
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        for w in sorted(words):
            f.write(w + "\n")
    print("radku v dic:", stats["lines"], "vyhovujicich (pred dedupe):", stats["kept_raw"], "vystup:", len(words))
    by_len = {}
    for w in words:
        by_len[len(w)] = by_len.get(len(w), 0) + 1
    for k in sorted(by_len):
        print("delka", k, by_len[k])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
