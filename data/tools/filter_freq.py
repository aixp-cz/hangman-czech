# -*- coding: utf-8 -*-
# Filtr frekvenčního seznamu (řádky "slovo počet") -> TSV slovo<TAB>počet.
# Použití: python -I tools/filter_freq.py <raw cs_50k.txt> <vystup.tsv>
import re
import sys

PATTERN = re.compile(r"^[a-záčďéěíňóřšťúůýž]{2,15}$")


def main(src, dst):
    counts = {}
    total = 0
    bad_lines = 0
    with open(src, encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) != 2:
                bad_lines += 1
                continue
            total += 1
            w, n = parts[0].lower(), int(parts[1])
            if not PATTERN.match(w):
                continue
            counts[w] = counts.get(w, 0) + n
    rows = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        for w, n in rows:
            f.write(f"{w}\t{n}\n")
    print("radku:", total, "nevalidnich:", bad_lines, "vystup:", len(rows))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
