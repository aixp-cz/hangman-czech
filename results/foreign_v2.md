# Experiment „cizí slovník“ – dvě varianty fallbacku

Vygenerováno 2026-12-06 17:51:48, výpočet 243,6 s.

Hadač greedy zná slovník A, slovo je ze slovníku B. Když mu dojdou kandidáti z A:
- **static** – tipuje podle pevného pořadí static_len z A a odkrytý vzor ignoruje;
- **pattern** – vezme slova z A, která mají odkrytá písmena na stejných místech (netrefená písmena ignoruje), a tipne nezkoušené písmeno, které je v nejvíce z nich; když žádné není, pokračuje podle static_len.

Prohra při limitu N = slovo stálo N a více chyb.

| A (zná) | B (slova) | pravidla | fallback | slov B | průměr B | slov mimo A | průměr mimo A | medián | prohra ≥8 | prohra ≥11 |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| common_hunspell | hunspell_nouns | diakritika=separate,ch=two | static | 31032 | 13,53 | 26661 | 15,34 | 15 | 86,5 % | 71,2 % |
| common_hunspell | hunspell_nouns | diakritika=separate,ch=two | pattern | 31032 | 13,41 | 26661 | 15,20 | 15 | 86,3 % | 70,5 % |
| hunspell_nouns | common_hunspell | diakritika=separate,ch=two | static | 4371 | 3,25 | 0 | – | – | – | – |
| hunspell_nouns | common_hunspell | diakritika=separate,ch=two | pattern | 4371 | 3,25 | 0 | – | – | – | – |
| hunspell_nouns | hrubos_nouns | diakritika=separate,ch=two | static | 23560 | 3,87 | 2813 | 16,19 | 16 | 87,1 % | 74,1 % |
| hunspell_nouns | hrubos_nouns | diakritika=separate,ch=two | pattern | 23560 | 3,85 | 2813 | 16,08 | 16 | 87,1 % | 73,5 % |
| common_hunspell | hunspell_nouns | diakritika=merged,ch=two | static | 30473 | 9,05 | 26140 | 10,21 | 10 | 75,4 % | 47,8 % |
| common_hunspell | hunspell_nouns | diakritika=merged,ch=two | pattern | 30473 | 9,03 | 26140 | 10,19 | 10 | 75,5 % | 47,6 % |
| hunspell_nouns | common_hunspell | diakritika=merged,ch=two | static | 4333 | 2,74 | 0 | – | – | – | – |
| hunspell_nouns | common_hunspell | diakritika=merged,ch=two | pattern | 4333 | 2,74 | 0 | – | – | – | – |
| hunspell_nouns | hrubos_nouns | diakritika=merged,ch=two | static | 23051 | 2,88 | 2684 | 10,84 | 11 | 78,4 % | 54,8 % |
| hunspell_nouns | hrubos_nouns | diakritika=merged,ch=two | pattern | 23051 | 2,87 | 2684 | 10,75 | 11 | 77,6 % | 53,9 % |

## 10 nejtěžších slov mimo A

- A=common_hunspell, B=hunspell_nouns, diakritika=separate,ch=two, static: watt (38), swap (37), whig (37), kůr (36), quasar (36), růž (36), squat (36), squatt (36), tůň (36), čeleď (36)
- A=common_hunspell, B=hunspell_nouns, diakritika=separate,ch=two, pattern: watt (38), swap (37), whig (37), kůr (36), quasar (36), růž (36), squat (36), squatt (36), tůň (36), čeleď (36)
- A=hunspell_nouns, B=hrubos_nouns, diakritika=separate,ch=two, static: rúr (39), úpa (38), naďa (37), aš (36), kanaďanka (36), kiwi (36), ottawa (36), quebec (36), sleď (36), žďas (36)
- A=hunspell_nouns, B=hrubos_nouns, diakritika=separate,ch=two, pattern: rúr (39), úpa (38), naďa (37), aš (36), kanaďanka (36), kiwi (36), ottawa (36), quebec (36), sleď (36), žďas (36)
- A=common_hunspell, B=hunspell_nouns, diakritika=merged,ch=two, static: watt (23), swap (22), whig (22), báj (21), jek (21), jer (21), jho (21), jod/jód (21), jíl (21), quasar (21)
- A=common_hunspell, B=hunspell_nouns, diakritika=merged,ch=two, pattern: watt (23), swap (22), whig (22), báj (21), jho (21), jod/jód (21), jíl (21), quasar (21), squat (21), squatt (21)
- A=hunspell_nouns, B=hrubos_nouns, diakritika=merged,ch=two, static: ex (22), kiwi (22), jojo (21), ottawa (21), quebec (21), agáta (20), aqualung (20), erwin (20), jaffa (20), jana (20)
- A=hunspell_nouns, B=hrubos_nouns, diakritika=merged,ch=two, pattern: ex (22), kiwi (22), jojo (21), ottawa (21), quebec (21), aqualung (20), erwin (20), jaffa (20), jana (20), java/jáva (20)
