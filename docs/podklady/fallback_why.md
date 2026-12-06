# Proč fallback `pattern` nepomáhá

A=common_hunspell, B=hunspell_nouns, diakritika=separate, ch=two; náhodný vzorek 3000 slov z B, která nejsou v A (random.Random(1).sample).

| varianta | fáze | tipů na slovo | chyb na slovo |
|---|---|---:|---:|
| static | greedy | 4,01 | 1,97 |
| static | static_len | 18,70 | 13,43 |
| static | **celkem** | 22,71 | 15,41 |
| pattern | greedy | 4,01 | 1,97 |
| pattern | pattern | 2,32 | 1,39 |
| pattern | static_len | 16,29 | 11,95 |
| pattern | **celkem** | 22,62 | 15,31 |

„Spodní mez abecedy“ (chyby hadače, který jede jen podle static_len(A, délka) od začátku): průměr 15,49; skutečné chyby varianty static: průměr 15,41; Pearsonova korelace 0,984.
