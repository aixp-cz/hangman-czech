# Šibenice – které české slovo stroj neuhodne: výsledky

Vygenerováno 2026-12-06 17:41:22, výpočet trval 857,3 s.

## Jak číst

- Chyba = tip písmena (tokenu), které ve slově není. Měříme chyby do úplného odkrytí slova.
- Prohra při limitu N = slovo stálo N a více chyb. Klasická šibenice má 7–12 chyb podle obrázku.
- Pravidla: `diakritika=separate` – á je jiné písmeno než a; `merged` – hraje se bez diakritiky (tip „r“ odkryje r i ř), slova se stejným tvarem splývají (statistiky jsou počítané přes tvary, u slov se ukazují všechny původní podoby oddělené lomítkem).
- `ch=two` – c a h zvlášť; `ch=one` – ch je jedno písmeno a jedno políčko (v tipech jako [ch]).
- Greedy i static_len znají jen slova stejné délky; static a vowels_first počítají četnost přes všechna slova seznamu a kandidáty nefiltrují.
- Remízy se rozhodují podle kódu znaku (a < b < … < z < á < č …).
- U greedy je u nejtěžších slov posloupnost tipů: `+` zásah, `-` chyba.

## Seznamy

| seznam | zdroj | slov |
|---|---|---:|
| hunspell_nouns | data/hunspell_nouns.txt | 31032 |
| hrubos_nouns | data/hrubos_nouns.txt | 23560 |
| common_nouns | data/common_nouns.tsv (celý, seřazený podle četnosti) | 4994 |
| common_top2000 | data/common_nouns.tsv, prvních 2000 | 2000 |
| common_hunspell | data/common_hunspell.tsv (celý, seřazený podle četnosti) | 4371 |
| common_hunspell_top2000 | data/common_hunspell.tsv, prvních 2000 | 2000 |

## Přehled: průměr chyb a podíl proher (limit 8 / 11)

| seznam | pravidla | hadač | tvarů | průměr | medián | max | prohra ≥8 | prohra ≥11 |
|---|---|---|---:|---:|---:|---:|---:|---:|
| hunspell_nouns | diakritika=separate,ch=two | greedy | 31032 | 2,04 | 2 | 17 | 2,1 % | 0,3 % |
| hunspell_nouns | diakritika=separate,ch=two | static | 31032 | 14,98 | 14 | 37 | 85,9 % | 71,7 % |
| hunspell_nouns | diakritika=separate,ch=two | static_len | 31032 | 14,79 | 14 | 37 | 85,2 % | 70,8 % |
| hunspell_nouns | diakritika=separate,ch=two | vowels_first | 31032 | 20,46 | 20 | 37 | 100,0 % | 99,8 % |
| hunspell_nouns | diakritika=separate,ch=two | rollout | 31032 | 2,11 | 2 | 14 | 2,2 % | 0,3 % |
| hunspell_nouns | diakritika=separate,ch=two | minimax (jen délky 2, 13, 14, 15) | 2042 | 0,26 | 0 | 3 | 0,0 % | 0,0 % |
| hunspell_nouns | diakritika=separate,ch=one | greedy | 31032 | 2,07 | 2 | 16 | 2,2 % | 0,4 % |
| hunspell_nouns | diakritika=separate,ch=one | static | 31032 | 15,48 | 15 | 38 | 85,9 % | 71,6 % |
| hunspell_nouns | diakritika=separate,ch=one | static_len | 31032 | 15,25 | 14 | 38 | 85,4 % | 71,3 % |
| hunspell_nouns | diakritika=separate,ch=one | vowels_first | 31032 | 20,84 | 20 | 38 | 100,0 % | 99,8 % |
| hunspell_nouns | diakritika=separate,ch=one | rollout | 31032 | 2,14 | 2 | 15 | 2,2 % | 0,3 % |
| hunspell_nouns | diakritika=separate,ch=one | minimax (jen délky 2, 13, 14, 15) | 1965 | 0,26 | 0 | 3 | 0,0 % | 0,0 % |
| hunspell_nouns | diakritika=merged,ch=two | greedy | 30473 | 1,69 | 1 | 14 | 0,7 % | 0,0 % |
| hunspell_nouns | diakritika=merged,ch=two | static | 30473 | 10,12 | 10 | 22 | 74,0 % | 46,7 % |
| hunspell_nouns | diakritika=merged,ch=two | static_len | 30473 | 10,06 | 10 | 22 | 73,0 % | 46,2 % |
| hunspell_nouns | diakritika=merged,ch=two | vowels_first | 30473 | 10,67 | 11 | 22 | 80,9 % | 51,2 % |
| hunspell_nouns | diakritika=merged,ch=two | rollout | 30473 | 1,73 | 1 | 12 | 0,7 % | 0,0 % |
| hunspell_nouns | diakritika=merged,ch=two | minimax (jen délky 2, 10, 11, 12, 13, 14, 15) | 9357 | 0,47 | 0 | 3 | 0,0 % | 0,0 % |
| hunspell_nouns | diakritika=merged,ch=one | greedy | 30473 | 1,73 | 1 | 14 | 0,8 % | 0,1 % |
| hunspell_nouns | diakritika=merged,ch=one | static | 30473 | 10,38 | 10 | 23 | 73,7 % | 47,8 % |
| hunspell_nouns | diakritika=merged,ch=one | static_len | 30473 | 10,29 | 10 | 23 | 73,1 % | 47,1 % |
| hunspell_nouns | diakritika=merged,ch=one | vowels_first | 30473 | 10,89 | 11 | 23 | 80,4 % | 51,9 % |
| hunspell_nouns | diakritika=merged,ch=one | rollout | 30473 | 1,78 | 1 | 13 | 0,9 % | 0,0 % |
| hunspell_nouns | diakritika=merged,ch=one | minimax (jen délky 2, 10, 11, 12, 13, 14, 15) | 9183 | 0,47 | 0 | 3 | 0,0 % | 0,0 % |
| hrubos_nouns | diakritika=separate,ch=two | greedy | 23560 | 2,19 | 2 | 15 | 2,6 % | 0,4 % |
| hrubos_nouns | diakritika=separate,ch=two | static | 23560 | 15,30 | 15 | 37 | 86,1 % | 72,5 % |
| hrubos_nouns | diakritika=separate,ch=two | static_len | 23560 | 15,06 | 14 | 38 | 85,7 % | 71,4 % |
| hrubos_nouns | diakritika=separate,ch=two | vowels_first | 23560 | 20,71 | 20 | 37 | 100,0 % | 99,8 % |
| hrubos_nouns | diakritika=separate,ch=two | rollout | 23560 | 2,23 | 2 | 15 | 2,6 % | 0,4 % |
| hrubos_nouns | diakritika=separate,ch=two | minimax (jen délky 2, 13, 14, 15) | 1255 | 0,21 | 0 | 4 | 0,0 % | 0,0 % |
| hrubos_nouns | diakritika=separate,ch=one | greedy | 23560 | 2,21 | 2 | 16 | 2,7 % | 0,5 % |
| hrubos_nouns | diakritika=separate,ch=one | static | 23560 | 15,80 | 15 | 38 | 86,3 % | 72,6 % |
| hrubos_nouns | diakritika=separate,ch=one | static_len | 23560 | 15,53 | 15 | 39 | 85,7 % | 71,9 % |
| hrubos_nouns | diakritika=separate,ch=one | vowels_first | 23560 | 21,08 | 21 | 38 | 100,0 % | 99,8 % |
| hrubos_nouns | diakritika=separate,ch=one | rollout | 23560 | 2,28 | 2 | 16 | 3,0 % | 0,5 % |
| hrubos_nouns | diakritika=separate,ch=one | minimax (jen délky 2, 13, 14, 15) | 1211 | 0,21 | 0 | 4 | 0,0 % | 0,0 % |
| hrubos_nouns | diakritika=merged,ch=two | greedy | 23051 | 1,83 | 1 | 13 | 0,9 % | 0,1 % |
| hrubos_nouns | diakritika=merged,ch=two | static | 23051 | 10,17 | 10 | 22 | 73,8 % | 47,5 % |
| hrubos_nouns | diakritika=merged,ch=two | static_len | 23051 | 10,10 | 10 | 22 | 72,8 % | 46,8 % |
| hrubos_nouns | diakritika=merged,ch=two | vowels_first | 23051 | 10,73 | 11 | 22 | 81,4 % | 51,8 % |
| hrubos_nouns | diakritika=merged,ch=two | rollout | 23051 | 1,85 | 1 | 11 | 1,0 % | 0,0 % |
| hrubos_nouns | diakritika=merged,ch=two | minimax (jen délky 2, 11, 12, 13, 14, 15) | 3829 | 0,30 | 0 | 3 | 0,0 % | 0,0 % |
| hrubos_nouns | diakritika=merged,ch=one | greedy | 23051 | 1,87 | 1 | 14 | 1,2 % | 0,1 % |
| hrubos_nouns | diakritika=merged,ch=one | static | 23051 | 10,41 | 10 | 23 | 73,5 % | 48,6 % |
| hrubos_nouns | diakritika=merged,ch=one | static_len | 23051 | 10,32 | 10 | 23 | 73,0 % | 47,4 % |
| hrubos_nouns | diakritika=merged,ch=one | vowels_first | 23051 | 10,94 | 11 | 23 | 80,9 % | 52,4 % |
| hrubos_nouns | diakritika=merged,ch=one | rollout | 23051 | 1,89 | 1 | 12 | 1,2 % | 0,1 % |
| hrubos_nouns | diakritika=merged,ch=one | minimax (jen délky 2, 11, 12, 13, 14, 15) | 3730 | 0,28 | 0 | 3 | 0,0 % | 0,0 % |
| common_nouns | diakritika=separate,ch=two | greedy | 4994 | 2,55 | 2 | 16 | 3,1 % | 0,5 % |
| common_nouns | diakritika=separate,ch=two | static | 4994 | 15,62 | 15 | 37 | 87,3 % | 73,4 % |
| common_nouns | diakritika=separate,ch=two | static_len | 4994 | 15,36 | 14 | 37 | 86,9 % | 72,7 % |
| common_nouns | diakritika=separate,ch=two | vowels_first | 4994 | 21,07 | 21 | 37 | 100,0 % | 100,0 % |
| common_nouns | diakritika=separate,ch=two | rollout | 4994 | 2,61 | 2 | 14 | 3,6 % | 0,7 % |
| common_nouns | diakritika=separate,ch=two | minimax (jen délky 2, 10, 11, 12, 13, 14, 15) | 325 | 0,50 | 0 | 4 | 0,0 % | 0,0 % |
| common_nouns | diakritika=separate,ch=one | greedy | 4994 | 2,58 | 2 | 15 | 3,4 % | 0,7 % |
| common_nouns | diakritika=separate,ch=one | static | 4994 | 16,19 | 15 | 38 | 87,8 % | 74,5 % |
| common_nouns | diakritika=separate,ch=one | static_len | 4994 | 15,83 | 15 | 38 | 87,0 % | 73,3 % |
| common_nouns | diakritika=separate,ch=one | vowels_first | 4994 | 21,49 | 21 | 38 | 100,0 % | 100,0 % |
| common_nouns | diakritika=separate,ch=one | rollout | 4994 | 2,71 | 2 | 14 | 4,2 % | 0,8 % |
| common_nouns | diakritika=separate,ch=one | minimax (jen délky 2, 9, 10, 11, 12, 13, 14, 15) | 647 | 0,64 | 0 | 4 | 0,0 % | 0,0 % |
| common_nouns | diakritika=merged,ch=two | greedy | 4946 | 2,12 | 2 | 12 | 1,2 % | 0,1 % |
| common_nouns | diakritika=merged,ch=two | static | 4946 | 10,61 | 11 | 22 | 75,6 % | 52,5 % |
| common_nouns | diakritika=merged,ch=two | static_len | 4946 | 10,46 | 11 | 22 | 75,0 % | 50,8 % |
| common_nouns | diakritika=merged,ch=two | vowels_first | 4946 | 11,32 | 11 | 22 | 84,1 % | 58,4 % |
| common_nouns | diakritika=merged,ch=two | rollout | 4946 | 2,18 | 2 | 11 | 1,4 % | 0,0 % |
| common_nouns | diakritika=merged,ch=two | minimax (jen délky 2, 8, 9, 10, 11, 12, 13, 14, 15) | 1242 | 0,67 | 1 | 3 | 0,0 % | 0,0 % |
| common_nouns | diakritika=merged,ch=one | greedy | 4946 | 2,16 | 2 | 12 | 1,5 % | 0,1 % |
| common_nouns | diakritika=merged,ch=one | static | 4946 | 10,89 | 11 | 23 | 76,1 % | 52,1 % |
| common_nouns | diakritika=merged,ch=one | static_len | 4946 | 10,72 | 11 | 23 | 75,9 % | 51,2 % |
| common_nouns | diakritika=merged,ch=one | vowels_first | 4946 | 11,55 | 11 | 23 | 84,9 % | 57,6 % |
| common_nouns | diakritika=merged,ch=one | rollout | 4946 | 2,18 | 2 | 11 | 1,6 % | 0,1 % |
| common_nouns | diakritika=merged,ch=one | minimax (jen délky 2, 8, 9, 10, 11, 12, 13, 14, 15) | 1213 | 0,68 | 1 | 3 | 0,0 % | 0,0 % |
| common_top2000 | diakritika=separate,ch=two | greedy | 2000 | 2,37 | 2 | 15 | 2,1 % | 0,4 % |
| common_top2000 | diakritika=separate,ch=two | static | 2000 | 15,50 | 14 | 37 | 87,2 % | 73,7 % |
| common_top2000 | diakritika=separate,ch=two | static_len | 2000 | 15,16 | 14 | 36 | 86,5 % | 72,7 % |
| common_top2000 | diakritika=separate,ch=two | vowels_first | 2000 | 21,03 | 21 | 37 | 100,0 % | 100,0 % |
| common_top2000 | diakritika=separate,ch=two | rollout | 2000 | 2,40 | 2 | 13 | 1,9 % | 0,4 % |
| common_top2000 | diakritika=separate,ch=two | minimax (jen délky 2, 9, 10, 11, 12, 13) | 163 | 0,52 | 0 | 2 | 0,0 % | 0,0 % |
| common_top2000 | diakritika=separate,ch=one | greedy | 2000 | 2,38 | 2 | 14 | 1,9 % | 0,4 % |
| common_top2000 | diakritika=separate,ch=one | static | 2000 | 16,11 | 15 | 38 | 87,2 % | 74,5 % |
| common_top2000 | diakritika=separate,ch=one | static_len | 2000 | 15,65 | 15 | 37 | 86,4 % | 73,4 % |
| common_top2000 | diakritika=separate,ch=one | vowels_first | 2000 | 21,46 | 21 | 38 | 100,0 % | 100,0 % |
| common_top2000 | diakritika=separate,ch=one | rollout | 2000 | 2,52 | 2 | 14 | 2,2 % | 0,3 % |
| common_top2000 | diakritika=separate,ch=one | minimax (jen délky 2, 9, 10, 11, 12, 13) | 153 | 0,43 | 0 | 3 | 0,0 % | 0,0 % |
| common_top2000 | diakritika=merged,ch=two | greedy | 1991 | 1,95 | 2 | 10 | 0,6 % | 0,0 % |
| common_top2000 | diakritika=merged,ch=two | static | 1991 | 10,67 | 11 | 22 | 76,0 % | 53,7 % |
| common_top2000 | diakritika=merged,ch=two | static_len | 1991 | 10,48 | 11 | 22 | 75,0 % | 50,7 % |
| common_top2000 | diakritika=merged,ch=two | vowels_first | 1991 | 11,44 | 12 | 22 | 87,0 % | 59,1 % |
| common_top2000 | diakritika=merged,ch=two | rollout | 1991 | 2,07 | 2 | 10 | 0,5 % | 0,0 % |
| common_top2000 | diakritika=merged,ch=two | minimax (jen délky 2, 7, 8, 9, 10, 11, 12, 13) | 675 | 0,80 | 1 | 4 | 0,0 % | 0,0 % |
| common_top2000 | diakritika=merged,ch=one | greedy | 1991 | 1,98 | 2 | 10 | 0,6 % | 0,0 % |
| common_top2000 | diakritika=merged,ch=one | static | 1991 | 11,00 | 11 | 23 | 77,3 % | 53,1 % |
| common_top2000 | diakritika=merged,ch=one | static_len | 1991 | 10,76 | 11 | 23 | 75,2 % | 51,4 % |
| common_top2000 | diakritika=merged,ch=one | vowels_first | 1991 | 11,71 | 11 | 23 | 87,3 % | 60,5 % |
| common_top2000 | diakritika=merged,ch=one | rollout | 1991 | 2,00 | 2 | 10 | 0,6 % | 0,0 % |
| common_top2000 | diakritika=merged,ch=one | minimax (jen délky 2, 8, 9, 10, 11, 12, 13) | 337 | 0,50 | 0 | 3 | 0,0 % | 0,0 % |
| common_hunspell | diakritika=separate,ch=two | greedy | 4371 | 2,46 | 2 | 14 | 2,7 % | 0,4 % |
| common_hunspell | diakritika=separate,ch=two | static | 4371 | 15,54 | 15 | 37 | 87,1 % | 73,4 % |
| common_hunspell | diakritika=separate,ch=two | static_len | 4371 | 15,21 | 14 | 36 | 86,5 % | 72,1 % |
| common_hunspell | diakritika=separate,ch=two | vowels_first | 4371 | 21,01 | 21 | 37 | 100,0 % | 100,0 % |
| common_hunspell | diakritika=separate,ch=two | rollout | 4371 | 2,60 | 2 | 13 | 3,0 % | 0,5 % |
| common_hunspell | diakritika=separate,ch=two | minimax (jen délky 2, 10, 11, 12, 13, 14, 15) | 285 | 0,47 | 0 | 3 | 0,0 % | 0,0 % |
| common_hunspell | diakritika=separate,ch=one | greedy | 4371 | 2,51 | 2 | 14 | 3,1 % | 0,6 % |
| common_hunspell | diakritika=separate,ch=one | static | 4371 | 16,13 | 15 | 38 | 87,8 % | 75,0 % |
| common_hunspell | diakritika=separate,ch=one | static_len | 4371 | 15,67 | 15 | 37 | 86,4 % | 72,3 % |
| common_hunspell | diakritika=separate,ch=one | vowels_first | 4371 | 21,44 | 21 | 38 | 100,0 % | 100,0 % |
| common_hunspell | diakritika=separate,ch=one | rollout | 4371 | 2,55 | 2 | 13 | 3,1 % | 0,7 % |
| common_hunspell | diakritika=separate,ch=one | minimax (jen délky 2, 10, 11, 12, 13, 14, 15) | 275 | 0,45 | 0 | 3 | 0,0 % | 0,0 % |
| common_hunspell | diakritika=merged,ch=two | greedy | 4333 | 2,08 | 2 | 12 | 0,9 % | 0,0 % |
| common_hunspell | diakritika=merged,ch=two | static | 4333 | 10,63 | 11 | 22 | 76,0 % | 52,5 % |
| common_hunspell | diakritika=merged,ch=two | static_len | 4333 | 10,44 | 11 | 22 | 75,2 % | 50,9 % |
| common_hunspell | diakritika=merged,ch=two | vowels_first | 4333 | 11,32 | 11 | 22 | 84,4 % | 58,4 % |
| common_hunspell | diakritika=merged,ch=two | rollout | 4333 | 2,10 | 2 | 11 | 1,0 % | 0,1 % |
| common_hunspell | diakritika=merged,ch=two | minimax (jen délky 2, 8, 9, 10, 11, 12, 13, 14, 15) | 1089 | 0,67 | 1 | 3 | 0,0 % | 0,0 % |
| common_hunspell | diakritika=merged,ch=one | greedy | 4333 | 2,11 | 2 | 12 | 1,2 % | 0,1 % |
| common_hunspell | diakritika=merged,ch=one | static | 4333 | 10,91 | 11 | 23 | 76,4 % | 52,3 % |
| common_hunspell | diakritika=merged,ch=one | static_len | 4333 | 10,70 | 11 | 23 | 76,0 % | 51,1 % |
| common_hunspell | diakritika=merged,ch=one | vowels_first | 4333 | 11,56 | 11 | 23 | 85,2 % | 57,6 % |
| common_hunspell | diakritika=merged,ch=one | rollout | 4333 | 2,14 | 2 | 11 | 1,5 % | 0,0 % |
| common_hunspell | diakritika=merged,ch=one | minimax (jen délky 2, 8, 9, 10, 11, 12, 13, 14, 15) | 1064 | 0,67 | 1 | 3 | 0,0 % | 0,0 % |
| common_hunspell_top2000 | diakritika=separate,ch=two | greedy | 2000 | 2,28 | 2 | 13 | 2,0 % | 0,1 % |
| common_hunspell_top2000 | diakritika=separate,ch=two | static | 2000 | 15,31 | 14 | 37 | 86,7 % | 72,1 % |
| common_hunspell_top2000 | diakritika=separate,ch=two | static_len | 2000 | 14,92 | 14 | 35 | 86,0 % | 70,8 % |
| common_hunspell_top2000 | diakritika=separate,ch=two | vowels_first | 2000 | 20,97 | 21 | 37 | 100,0 % | 100,0 % |
| common_hunspell_top2000 | diakritika=separate,ch=two | rollout | 2000 | 2,40 | 2 | 12 | 1,9 % | 0,2 % |
| common_hunspell_top2000 | diakritika=separate,ch=two | minimax (jen délky 2, 9, 10, 11, 12, 13) | 177 | 0,50 | 0 | 3 | 0,0 % | 0,0 % |
| common_hunspell_top2000 | diakritika=separate,ch=one | greedy | 2000 | 2,31 | 2 | 12 | 2,1 % | 0,3 % |
| common_hunspell_top2000 | diakritika=separate,ch=one | static | 2000 | 15,92 | 15 | 38 | 87,1 % | 73,9 % |
| common_hunspell_top2000 | diakritika=separate,ch=one | static_len | 2000 | 15,41 | 14 | 36 | 85,5 % | 71,6 % |
| common_hunspell_top2000 | diakritika=separate,ch=one | vowels_first | 2000 | 21,42 | 21 | 38 | 100,0 % | 100,0 % |
| common_hunspell_top2000 | diakritika=separate,ch=one | rollout | 2000 | 2,38 | 2 | 12 | 2,1 % | 0,3 % |
| common_hunspell_top2000 | diakritika=separate,ch=one | minimax (jen délky 2, 9, 10, 11, 12, 13) | 166 | 0,50 | 0 | 3 | 0,0 % | 0,0 % |
| common_hunspell_top2000 | diakritika=merged,ch=two | greedy | 1991 | 1,90 | 2 | 10 | 0,6 % | 0,0 % |
| common_hunspell_top2000 | diakritika=merged,ch=two | static | 1991 | 10,65 | 11 | 22 | 76,2 % | 53,1 % |
| common_hunspell_top2000 | diakritika=merged,ch=two | static_len | 1991 | 10,43 | 11 | 22 | 74,8 % | 50,3 % |
| common_hunspell_top2000 | diakritika=merged,ch=two | vowels_first | 1991 | 11,43 | 11 | 22 | 86,3 % | 59,7 % |
| common_hunspell_top2000 | diakritika=merged,ch=two | rollout | 1991 | 1,97 | 2 | 10 | 0,5 % | 0,0 % |
| common_hunspell_top2000 | diakritika=merged,ch=two | minimax (jen délky 2, 7, 8, 9, 10, 11, 12, 13) | 708 | 0,83 | 1 | 4 | 0,0 % | 0,0 % |
| common_hunspell_top2000 | diakritika=merged,ch=one | greedy | 1991 | 1,95 | 2 | 10 | 0,7 % | 0,0 % |
| common_hunspell_top2000 | diakritika=merged,ch=one | static | 1991 | 10,99 | 11 | 23 | 77,9 % | 52,6 % |
| common_hunspell_top2000 | diakritika=merged,ch=one | static_len | 1991 | 10,71 | 11 | 23 | 75,3 % | 50,3 % |
| common_hunspell_top2000 | diakritika=merged,ch=one | vowels_first | 1991 | 11,71 | 11 | 23 | 86,7 % | 60,3 % |
| common_hunspell_top2000 | diakritika=merged,ch=one | rollout | 1991 | 1,95 | 2 | 10 | 0,7 % | 0,0 % |
| common_hunspell_top2000 | diakritika=merged,ch=one | minimax (jen délky 2, 8, 9, 10, 11, 12, 13) | 362 | 0,57 | 0 | 3 | 0,0 % | 0,0 % |

## Detail podle seznamu, pravidel a hadače

### hunspell_nouns · diakritika=separate,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), op (3), úl (3), oj (2), du (1) |
| 3 | 350 | 350 | 6,36 | 6 | 17 | 45,1 % | 33,7 % | 24,9 % | 11,1 % | 7,1 % | r | věž (17), řiť (16), gag (15), říš (15), zář (14) |
| 4 | 1180 | 1180 | 5,09 | 5 | 14 | 28,2 % | 17,8 % | 10,6 % | 2,8 % | 1,1 % | a | jóga (14), zvěř (14), fixa (13), oáza (13), číča (13) |
| 5 | 2680 | 2680 | 4,27 | 4 | 13 | 15,6 % | 8,6 % | 4,1 % | 0,7 % | 0,3 % | a | běžka (13), micka (13), džíny (12), ficka (12), fouňa (12) |
| 6 | 3629 | 3629 | 3,20 | 3 | 11 | 4,4 % | 1,7 % | 0,5 % | 0,0 % | 0,0 % | a | putyka (11), přítěž (10), půjčka (10), čtečka (10), chřtán (9) |
| 7 | 4604 | 4604 | 2,54 | 2 | 9 | 1,7 % | 0,7 % | 0,2 % | 0,0 % | 0,0 % | a | měňavka (9), prdýlka (9), pěnička (9), rytinka (9), síťovka (9) |
| 8 | 4858 | 4858 | 1,90 | 2 | 7 | 0,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | baštýřka (7), chybička (7), prvnička (7), psychóza (7), puchýřka (7) |
| 9 | 4289 | 4289 | 1,31 | 1 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dmuchavka (6), sjezdařka (6), bulbulčík (5), břichatka (5), defenzíva (5) |
| 10 | 3312 | 3312 | 0,91 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | cementárna (4), curriculum (4), družinářka (4), primitivum (4), pryskyřník (4) |
| 11 | 2462 | 2462 | 0,58 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chráněnkyně (4), pánbíčkářka (4), přímluvkyně (4), cininsulfát (3), dvouplošník (3) |
| 12 | 1626 | 1626 | 0,40 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chininsulfát (3), glycyrrhizin (3), lymfocystóza (3), minisídliště (3), podpologrupa (3) |
| 13 | 1036 | 1036 | 0,29 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimetylsulfát (2) |
| 14 | 643 | 643 | 0,23 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), dimethylsulfát (2), distributivita (2), hindustánština (2) |
| 15 | 354 | 354 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | ethylendinitrát (2), instrumentárium (2), adenylátcykláza (1), akupunkturistka (1), akvateraristika (1) |

Nejtěžší slova celkově: věž (17), řiť (16), gag (15), říš (15), jóga (14), zvěř (14), zář (14), číš (14), běžka (13), fix (13), fixa (13), fág (13), mem (13), micka (13), oáza (13), tůň (13), vaz (13), záď (13), číča (13), šváb (13)

Pořadí tipů u 5 nejtěžších:

- **věž** (17 chyb): `r- l- k- s- d- e- t- n- p- m- b- h- f- z- í- a- i- v+ ě+ ž+`
- **řiť** (16 chyb): `r- l- k- s- d- e- t- n- p- m- b- h- f- z- í- a- i+ ř+ ť+`
- **gag** (15 chyb): `r- l- k- s- d- e- t- n- p- m- b- h- f- z- í- a+ g+`
- **říš** (15 chyb): `r- l- k- s- d- e- t- n- p- m- b- h- f- z- í+ š+ č- ř+`
- **jóga** (14 chyb): `a+ r- k- m- v- u- n- d- l- t- p- á- s- í- f- g+ j+ ó+`

### hunspell_nouns · diakritika=separate,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 18,33 | 13 | 34 | 88,9 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | úd (34), úl (34), oj (28), fa (22), du (13) |
| 3 | 350 | 350 | 18,26 | 17 | 37 | 93,1 % | 88,6 % | 84,9 % | 77,1 % | 73,1 % | a | káď (37), loď (37), píď (37), sáď (37), záď (37) |
| 4 | 1180 | 1180 | 17,36 | 16 | 36 | 91,5 % | 86,9 % | 84,2 % | 76,4 % | 70,7 % | a | méďa (36), příď (36), watt (36), žerď (36), swap (35) |
| 5 | 2680 | 2680 | 17,08 | 16 | 36 | 91,2 % | 88,2 % | 85,3 % | 77,1 % | 74,3 % | a | squat (36), tweet (36), čeleď (36), ceďák (35), loďka (35) |
| 6 | 3629 | 3629 | 15,96 | 15 | 36 | 90,2 % | 86,9 % | 83,9 % | 74,5 % | 69,4 % | a | quasar (36), squatt (36), kapraď (35), žďárák (35), mokřaď (34) |
| 7 | 4604 | 4604 | 15,82 | 16 | 35 | 91,7 % | 88,6 % | 84,5 % | 75,1 % | 70,6 % | a | aquavit (35), háďátko (34), loďstvo (34), paroloď (34), píďalka (34) |
| 8 | 4858 | 4858 | 15,36 | 15 | 35 | 91,5 % | 87,5 % | 83,2 % | 73,1 % | 68,1 % | a | aquapark (35), freeware (34), gigawatt (34), habaďura (34), habaďůra (34) |
| 9 | 4289 | 4289 | 14,62 | 14 | 34 | 90,5 % | 86,8 % | 81,6 % | 71,7 % | 67,3 % | a | becquerel (34), nářaďovna (33), quercetin (33), shareware (33), conquista (32) |
| 10 | 3312 | 3312 | 13,93 | 14 | 32 | 88,5 % | 83,8 % | 78,3 % | 68,5 % | 63,6 % | a | maďarizace (32), maďarština (32), rottweiler (32), rotweiller (32), workoholik (32) |
| 11 | 2462 | 2462 | 13,21 | 13 | 33 | 86,9 % | 82,0 % | 76,5 % | 67,3 % | 60,7 % | a | marqueterie (33), bouquinista (32), kapraďorost (32), quarterback (32), wollastonit (31) |
| 12 | 1626 | 1626 | 12,79 | 12 | 32 | 86,0 % | 81,5 % | 76,5 % | 65,0 % | 57,1 % | a | streetworker (32), odmašťovadlo (30), crowdfunding (29), maloměšťačka (29), odkorňovačka (29) |
| 13 | 1036 | 1036 | 12,16 | 12 | 29 | 84,4 % | 80,4 % | 76,1 % | 63,2 % | 50,8 % | a | cornwallština (29), rozvolňovadlo (29), snowboardista (29), novorozeňátko (27), psychowalkman (27) |
| 14 | 643 | 643 | 12,13 | 12 | 31 | 83,4 % | 79,2 % | 73,6 % | 59,4 % | 50,5 % | a | antidarwinista (31), novofundlanďan (31), gigawatthodina (30), kilowatthodina (29), terawatthodina (29) |
| 15 | 354 | 354 | 11,49 | 11 | 30 | 84,2 % | 80,2 % | 74,0 % | 54,8 % | 47,5 % | a | antidarwinistka (30), znečisťovatelka (25), znečišťovatelka (25), arterioskleróza (23), existencialista (23) |

Nejtěžší slova celkově: káď (37), loď (37), píď (37), sáď (37), záď (37), ďas (37), méďa (36), příď (36), quasar (36), squat (36), squatt (36), tweet (36), wan (36), watt (36), web (36), čeleď (36), žerď (36), aquapark (35), aquavit (35), ceďák (35)

### hunspell_nouns · diakritika=separate,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 5,22 | 5 | 9 | 33,3 % | 22,2 % | 11,1 % | 0,0 % | 0,0 % | a | ar (9), op (8), um (7), oj (6), fa (5) |
| 3 | 350 | 350 | 17,36 | 16 | 36 | 88,6 % | 85,4 % | 82,3 % | 75,1 % | 72,6 % | r | wan (36), web (36), děd (35), kůl (35), kůr (35) |
| 4 | 1180 | 1180 | 16,83 | 16 | 36 | 90,1 % | 86,5 % | 83,7 % | 76,5 % | 72,5 % | a | méďa (36), příď (36), watt (36), žerď (36), swap (35) |
| 5 | 2680 | 2680 | 16,71 | 16 | 37 | 91,0 % | 87,9 % | 85,4 % | 77,3 % | 72,5 % | a | tweet (37), squat (36), twist (36), swing (35), waltz (35) |
| 6 | 3629 | 3629 | 15,86 | 15 | 36 | 89,3 % | 86,3 % | 82,5 % | 73,9 % | 70,3 % | a | quasar (36), squatt (36), newton (35), kapraď (34), whiska (34) |
| 7 | 4604 | 4604 | 15,77 | 15 | 35 | 91,7 % | 88,6 % | 84,5 % | 75,7 % | 71,2 % | a | aquavit (35), háďátko (34), loďstvo (34), paroloď (34), píďalka (34) |
| 8 | 4858 | 4858 | 15,27 | 15 | 35 | 91,4 % | 87,9 % | 83,2 % | 73,1 % | 68,2 % | a | aquapark (35), freeware (34), gigawatt (34), habaďura (34), habaďůra (34) |
| 9 | 4289 | 4289 | 14,62 | 15 | 34 | 90,6 % | 85,6 % | 80,6 % | 71,6 % | 67,3 % | a | becquerel (34), nářaďovna (33), quercetin (33), conquista (32), drožďárna (32) |
| 10 | 3312 | 3312 | 13,86 | 14 | 32 | 88,4 % | 83,1 % | 77,9 % | 68,4 % | 63,3 % | a | maďarizace (32), maďarština (32), ethoxyquin (31), hrotoústka (31), předúprava (31) |
| 11 | 2462 | 2462 | 12,91 | 12 | 33 | 86,4 % | 81,5 % | 76,0 % | 64,3 % | 56,5 % | a | kapraďorost (33), marqueterie (32), bouquinista (31), quarterback (31), wollastonit (31) |
| 12 | 1626 | 1626 | 12,38 | 12 | 32 | 83,7 % | 80,2 % | 75,6 % | 61,1 % | 52,2 % | a | streetworker (32), crowdfunding (29), mnohoúhelník (29), odmašťovadlo (29), snowboarding (29) |
| 13 | 1036 | 1036 | 11,64 | 11 | 29 | 84,1 % | 75,8 % | 68,9 % | 55,7 % | 48,4 % | a | rozvolňovadlo (29), sprosťárnička (28), novorozeňátko (27), poddůstojnice (27), videopůjčovna (27) |
| 14 | 643 | 643 | 11,49 | 11 | 30 | 83,4 % | 77,1 % | 72,8 % | 55,8 % | 44,5 % | a | novofundlanďan (30), antidarwinista (26), pojišťovatelka (26), zajišťovatelka (26), broskvomandloň (25) |
| 15 | 354 | 354 | 10,62 | 10 | 27 | 82,5 % | 76,6 % | 67,2 % | 47,2 % | 38,7 % | o | antidarwinistka (27), cholesterolémie (22), rostlinolékařka (22), uzpůsobovatelka (22), velkoprůmyslník (22) |

Nejtěžší slova celkově: tweet (37), méďa (36), příď (36), quasar (36), squat (36), squatt (36), twist (36), wan (36), watt (36), web (36), žerď (36), aquapark (35), aquavit (35), děd (35), kůl (35), kůr (35), newton (35), růž (35), swap (35), swing (35)

### hunspell_nouns · diakritika=separate,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 21,22 | 20 | 33 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | oj (33), fa (29), um (21), du (20), úd (20) |
| 3 | 350 | 350 | 23,17 | 23 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | káď (37), loď (37), píď (37), sáď (37), záď (37) |
| 4 | 1180 | 1180 | 22,01 | 22 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | méďa (36), příď (36), watt (36), žerď (36), swap (35) |
| 5 | 2680 | 2680 | 22,09 | 22 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | squat (36), tweet (36), čeleď (36), ceďák (35), loďka (35) |
| 6 | 3629 | 3629 | 21,18 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | quasar (36), squatt (36), kapraď (35), žďárák (35), mokřaď (34) |
| 7 | 4604 | 4604 | 21,01 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,5 % | a | aquavit (35), háďátko (34), loďstvo (34), paroloď (34), píďalka (34) |
| 8 | 4858 | 4858 | 20,63 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 99,9 % | 99,2 % | a | aquapark (35), freeware (34), gigawatt (34), habaďura (34), habaďůra (34) |
| 9 | 4289 | 4289 | 20,27 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 99,7 % | 99,0 % | a | becquerel (34), nářaďovna (33), quercetin (33), shareware (33), conquista (32) |
| 10 | 3312 | 3312 | 19,76 | 20 | 32 | 100,0 % | 100,0 % | 100,0 % | 99,9 % | 99,0 % | a | maďarizace (32), maďarština (32), rottweiler (32), rotweiller (32), workoholik (32) |
| 11 | 2462 | 2462 | 19,28 | 19 | 33 | 100,0 % | 100,0 % | 100,0 % | 99,6 % | 98,4 % | a | marqueterie (33), bouquinista (32), kapraďorost (32), quarterback (32), wollastonit (31) |
| 12 | 1626 | 1626 | 18,91 | 19 | 32 | 100,0 % | 100,0 % | 100,0 % | 99,5 % | 98,2 % | a | streetworker (32), odmašťovadlo (30), crowdfunding (29), cytotoxicita (29), maloměšťačka (29) |
| 13 | 1036 | 1036 | 18,31 | 18 | 29 | 100,0 % | 100,0 % | 100,0 % | 99,1 % | 97,5 % | a | cornwallština (29), kanthaxanthin (29), rozvolňovadlo (29), snowboardista (29), dibenzodioxin (28) |
| 14 | 643 | 643 | 18,16 | 18 | 31 | 100,0 % | 100,0 % | 100,0 % | 98,9 % | 96,9 % | a | antidarwinista (31), novofundlanďan (31), gigawatthodina (30), kilowatthodina (29), terawatthodina (29) |
| 15 | 354 | 354 | 17,81 | 18 | 30 | 100,0 % | 100,0 % | 100,0 % | 98,9 % | 96,6 % | a | antidarwinistka (30), existencialista (27), hydroxidchlorid (27), intertextualita (27), altsaxofonistka (26) |

Nejtěžší slova celkově: káď (37), loď (37), píď (37), sáď (37), záď (37), ďas (37), méďa (36), příď (36), quasar (36), squat (36), squatt (36), tweet (36), wan (36), watt (36), web (36), čeleď (36), žerď (36), aquapark (35), aquavit (35), ceďák (35)

### hunspell_nouns · diakritika=separate,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,78 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | ú | du (3), op (3), um (3), la (2), oj (2) |
| 3 | 350 | 350 | 6,53 | 6 | 14 | 46,9 % | 36,0 % | 27,7 % | 14,9 % | 10,3 % | o | fén (14), kyz (14), píď (14), řev (14), šéf (14) |
| 4 | 1180 | 1180 | 5,22 | 5 | 14 | 29,3 % | 19,5 % | 10,9 % | 2,0 % | 0,8 % | a | jóga (14), fixa (13), imám (13), oáza (13), číča (13) |
| 5 | 2680 | 2680 | 4,56 | 4 | 12 | 18,6 % | 9,5 % | 4,4 % | 0,6 % | 0,1 % | a | dížka (12), ficka (12), zídka (12), řádka (12), deňka (11) |
| 6 | 3629 | 3629 | 3,32 | 3 | 10 | 5,5 % | 1,7 % | 0,5 % | 0,0 % | 0,0 % | a | chůdka (10), půjčka (10), žvejka (10), chybka (9), chýška (9) |
| 7 | 4604 | 4604 | 2,62 | 2 | 9 | 1,7 % | 0,4 % | 0,0 % | 0,0 % | 0,0 % | a | rytinka (9), výšinka (9), bužírka (8), bábovka (8), děvenka (8) |
| 8 | 4858 | 4858 | 1,91 | 2 | 7 | 0,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | baštýřka (7), chybička (7), prvnička (7), puchýřka (7), pýchavka (7) |
| 9 | 4289 | 4289 | 1,33 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bulbulčík (5), defenzíva (5), hvězdička (5), průkrčník (5), pustulóza (5) |
| 10 | 3312 | 3312 | 0,92 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | cementárna (4), curriculum (4), družinářka (4), primitivum (4), pryskyřník (4) |
| 11 | 2462 | 2462 | 0,61 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chráněnkyně (4), přímluvkyně (4), cininsulfát (3), demethyláza (3), dvouplošník (3) |
| 12 | 1626 | 1626 | 0,41 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chininsulfát (3), glycyrrhizin (3), minisídliště (3), státoprávník (3), baskřídlovka (2) |
| 13 | 1036 | 1036 | 0,29 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimetylsulfát (2) |
| 14 | 643 | 643 | 0,23 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), dimethylsulfát (2), distributivita (2), hindustánština (2) |
| 15 | 354 | 354 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | ethylendinitrát (2), instrumentárium (2), adenylátcykláza (1), akupunkturistka (1), akvateraristika (1) |

Nejtěžší slova celkově: fén (14), jóga (14), kyz (14), píď (14), řev (14), šéf (14), žák (14), býk (13), běs (13), díž (13), dým (13), děd (13), děs (13), fixa (13), fág (13), fík (13), imám (13), kyv (13), oáza (13), číča (13)

### hunspell_nouns · diakritika=separate,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | du (3), um (3), úl (3), op (2), úd (2) |
| 13 | 1036 | 1036 | 0,29 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimetylsulfát (2) |
| 14 | 643 | 643 | 0,23 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), dimethylsulfát (2), distributivita (2), hindustánština (2) |
| 15 | 354 | 354 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | ethylendinitrát (2), instrumentárium (2), adenylátcykláza (1), akupunkturistka (1), akvateraristika (1) |

Nejtěžší slova celkově: du (3), um (3), úl (3), demultiplexing (2), denzitometrie (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimethylsulfid (2), dimethylsulfát (2), dimetylsulfát (2), disciplinárka (2), distributivita (2), distribučníma (2), ekotysiologie (2), ethylendinitrát (2), hindustánština (2), hydroxypropyl (2), hyperglykemie (2), hyperglykémie (2)

### hunspell_nouns · diakritika=separate,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), op (3), úl (3), oj (2), du (1) |
| 3 | 378 | 378 | 6,61 | 6 | 15 | 47,6 % | 37,0 % | 28,3 % | 15,3 % | 9,5 % | r | býk (15), sós (15), šém (15), žák (15), fág (14) |
| 4 | 1216 | 1216 | 5,17 | 5 | 16 | 28,5 % | 18,5 % | 11,2 % | 3,5 % | 1,9 % | a | něha (16), chyba (15), ústa (15), liga (14), táta (14) |
| 5 | 2757 | 2757 | 4,29 | 4 | 13 | 15,6 % | 8,5 % | 4,1 % | 0,7 % | 0,3 % | a | ficka (13), májka (13), běžka (12), gejša (12), jímka (12) |
| 6 | 3649 | 3649 | 3,20 | 3 | 10 | 4,2 % | 1,5 % | 0,4 % | 0,0 % | 0,0 % | a | gnómón (10), přítěž (10), flérka (9), prusík (9), průvěs (9) |
| 7 | 4622 | 4622 | 2,54 | 2 | 9 | 1,7 % | 0,6 % | 0,2 % | 0,0 % | 0,0 % | a | chuťovka (9), fyzička (9), pěnička (9), rytinka (9), výšinka (9) |
| 8 | 4900 | 4900 | 1,89 | 2 | 8 | 0,1 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | výslužka (8), blůzička (7), pámelník (7), slídička (7), vydřička (7) |
| 9 | 4243 | 4243 | 1,29 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bruslařka (5), bulbulčík (5), defenzíva (5), hvězdička (5), minibanka (5) |
| 10 | 3294 | 3294 | 0,89 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | cementárna (4), curriculum (4), družinářka (4), kokosovník (4), primitivum (4) |
| 11 | 2440 | 2440 | 0,57 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chininsulfát (4), pánbíčkářka (4), přímluvkyně (4), cininsulfát (3), dvouplošník (3) |
| 12 | 1568 | 1568 | 0,39 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | glycyrrhizin (3), lymfocystóza (3), minisídliště (3), podpologrupa (3), aminodifenyl (2) |
| 13 | 1028 | 1028 | 0,30 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimetylsulfát (2) |
| 14 | 635 | 635 | 0,21 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), dimethylsulfát (2), distributivita (2), hindustánština (2) |
| 15 | 293 | 293 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | t | dialkylarylamin (2), dialkyldisulfid (2), farmakodynamika (2), karbonylfluorid (2), mikrobiololožka (2) |

Nejtěžší slova celkově: něha (16), býk (15), chyba (15), sós (15), ústa (15), šém (15), žák (15), fág (14), fón (14), gen (14), liga (14), mys (14), píď (14), sém (14), táta (14), úcta (14), řiť (14), chán (13), fet (13), ficka (13)

Pořadí tipů u 5 nejtěžších:

- **něha** (16 chyb): `a+ r- m- k- v- u- o- í- e- á- p- ó- d- i- l- t- b- h+ n+ ě+`
- **býk** (15 chyb): `r- l- o- e- a- i- á- u- í- t- d- ě- y- é- ó- b+ k+ ý+`
- **chyba** (15 chyb): `a+ r- m- k- v- u- o- í- e- á- p- ó- d- i- l- t- b+ ch+ y+`
- **sós** (15 chyb): `r- l- o- e- a- i- á- u- í- t- d- ě- y- é- ó+ f- s+`
- **ústa** (15 chyb): `a+ r- m- k- v- u- o- í- e- á- p- ó- d- i- l- t+ ú+ c- s+`

### hunspell_nouns · diakritika=separate,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 18,67 | 13 | 35 | 88,9 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | úd (35), úl (35), oj (29), fa (22), du (13) |
| 3 | 378 | 378 | 19,08 | 18 | 38 | 93,7 % | 89,4 % | 86,0 % | 78,8 % | 75,1 % | a | káď (38), loď (38), píď (38), sáď (38), záď (38) |
| 4 | 1216 | 1216 | 18,10 | 18 | 37 | 91,8 % | 87,3 % | 84,6 % | 77,1 % | 71,5 % | a | méďa (37), příď (37), watt (37), žerď (37), swap (36) |
| 5 | 2757 | 2757 | 17,70 | 17 | 37 | 91,4 % | 88,5 % | 85,7 % | 77,8 % | 75,0 % | a | squat (37), tweet (37), čeleď (37), ceďák (36), loďka (36) |
| 6 | 3649 | 3649 | 16,46 | 16 | 37 | 90,2 % | 87,0 % | 83,9 % | 74,6 % | 69,6 % | a | quasar (37), squatt (37), kapraď (36), žďárák (36), mokřaď (35) |
| 7 | 4622 | 4622 | 16,29 | 16 | 36 | 91,7 % | 88,6 % | 84,6 % | 75,2 % | 70,7 % | a | aquavit (36), háďátko (35), loďstvo (35), obchoďák (35), paroloď (35) |
| 8 | 4900 | 4900 | 15,81 | 16 | 36 | 91,6 % | 87,6 % | 83,4 % | 73,3 % | 68,9 % | a | aquapark (36), freeware (35), gigawatt (35), habaďura (35), habaďůra (35) |
| 9 | 4243 | 4243 | 15,04 | 15 | 35 | 90,4 % | 86,6 % | 81,4 % | 71,7 % | 67,5 % | a | becquerel (35), nářaďovna (34), quercetin (34), shareware (34), conquista (33) |
| 10 | 3294 | 3294 | 14,35 | 14 | 33 | 88,5 % | 83,8 % | 78,2 % | 68,5 % | 63,1 % | a | maďarizace (33), maďarština (33), rottweiler (33), rotweiller (33), workoholik (33) |
| 11 | 2440 | 2440 | 13,64 | 13 | 34 | 86,8 % | 81,8 % | 76,3 % | 66,2 % | 59,1 % | a | marqueterie (34), bouquinista (33), kapraďorost (33), quarterback (33), wollastonit (32) |
| 12 | 1568 | 1568 | 13,16 | 12 | 33 | 85,5 % | 80,8 % | 76,4 % | 63,1 % | 55,5 % | a | streetworker (33), odmašťovadlo (31), crowdfunding (30), maloměšťačka (30), odkorňovačka (30) |
| 13 | 1028 | 1028 | 12,58 | 12 | 30 | 84,1 % | 80,3 % | 75,4 % | 58,3 % | 51,6 % | a | cornwallština (30), rozvolňovadlo (30), snowboardista (30), novorozeňátko (28), sprosťárnička (28) |
| 14 | 635 | 635 | 12,86 | 12 | 32 | 83,1 % | 78,7 % | 74,2 % | 60,8 % | 53,4 % | a | antidarwinista (32), novofundlanďan (32), gigawatthodina (31), kilowatthodina (30), terawatthodina (30) |
| 15 | 293 | 293 | 11,35 | 11 | 31 | 80,9 % | 74,7 % | 68,3 % | 51,2 % | 43,7 % | a | antidarwinistka (31), znečisťovatelka (26), znečišťovatelka (26), arterioskleróza (24), existencialista (24) |

Nejtěžší slova celkově: káď (38), loď (38), píď (38), sáď (38), záď (38), ďas (38), méďa (37), příď (37), quasar (37), squat (37), squatt (37), tweet (37), wan (37), watt (37), web (37), čeleď (37), žerď (37), aquapark (36), aquavit (36), ceďák (36)

### hunspell_nouns · diakritika=separate,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 5,22 | 5 | 9 | 33,3 % | 22,2 % | 11,1 % | 0,0 % | 0,0 % | a | ar (9), op (8), um (7), oj (6), fa (5) |
| 3 | 378 | 378 | 17,91 | 17 | 37 | 89,4 % | 86,5 % | 83,6 % | 77,0 % | 71,7 % | r | wan (37), web (37), kůl (36), kůr (36), růž (36) |
| 4 | 1216 | 1216 | 17,35 | 17 | 37 | 90,4 % | 86,9 % | 84,2 % | 77,2 % | 71,8 % | a | méďa (37), příď (37), watt (37), žerď (37), swap (36) |
| 5 | 2757 | 2757 | 17,19 | 16 | 38 | 91,3 % | 88,2 % | 85,8 % | 77,9 % | 73,3 % | a | tweet (38), squat (37), twist (37), swing (36), waltz (36) |
| 6 | 3649 | 3649 | 16,37 | 16 | 37 | 89,4 % | 86,4 % | 82,6 % | 74,1 % | 70,4 % | a | quasar (37), squatt (37), newton (36), kapraď (35), whiska (35) |
| 7 | 4622 | 4622 | 16,21 | 16 | 36 | 91,7 % | 88,6 % | 84,6 % | 76,5 % | 71,5 % | a | aquavit (36), háďátko (35), loďstvo (35), obchoďák (35), paroloď (35) |
| 8 | 4900 | 4900 | 15,71 | 15 | 36 | 91,5 % | 88,0 % | 83,2 % | 73,9 % | 68,6 % | a | aquapark (36), freeware (35), gigawatt (35), habaďura (35), habaďůra (35) |
| 9 | 4243 | 4243 | 15,04 | 15 | 35 | 90,4 % | 86,6 % | 81,4 % | 71,7 % | 67,2 % | a | becquerel (35), nářaďovna (34), quercetin (34), conquista (33), drožďárna (33) |
| 10 | 3294 | 3294 | 14,28 | 14 | 33 | 88,9 % | 83,4 % | 77,8 % | 68,5 % | 63,0 % | a | maďarizace (33), maďarština (33), ethoxyquin (32), hrotoústka (32), předúprava (32) |
| 11 | 2440 | 2440 | 13,31 | 13 | 34 | 86,3 % | 81,2 % | 75,3 % | 63,5 % | 57,0 % | a | kapraďorost (34), marqueterie (33), bouquinista (32), quarterback (32), wollastonit (32) |
| 12 | 1568 | 1568 | 12,73 | 12 | 32 | 83,9 % | 78,9 % | 73,9 % | 59,9 % | 52,9 % | a | odmašťovadlo (32), maloměšťačka (31), odkorňovačka (31), streetworker (30), zahušťovadlo (30) |
| 13 | 1028 | 1028 | 11,98 | 11 | 29 | 83,4 % | 75,3 % | 69,4 % | 57,7 % | 48,8 % | a | cornwallština (29), rozvolňovadlo (29), snowboardista (29), sprosťárnička (29), autoprotolýza (27) |
| 14 | 635 | 635 | 12,02 | 12 | 31 | 82,5 % | 76,9 % | 72,1 % | 56,5 % | 50,1 % | a | novofundlanďan (31), antidarwinista (27), pojišťovatelka (27), zajišťovatelka (27), broskvomandloň (26) |
| 15 | 293 | 293 | 10,48 | 10 | 26 | 80,5 % | 74,1 % | 66,9 % | 46,1 % | 39,2 % | t | antidarwinistka (26), rostlinolékařka (25), arterioskleróza (21), helmintozoonóza (21), paratuberkulóza (21) |

Nejtěžší slova celkově: tweet (38), méďa (37), příď (37), quasar (37), squat (37), squatt (37), twist (37), wan (37), watt (37), web (37), žerď (37), aquapark (36), aquavit (36), kůl (36), kůr (36), newton (36), růž (36), swap (36), swing (36), tůň (36)

### hunspell_nouns · diakritika=separate,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 21,33 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | oj (34), fa (29), um (21), du (20), úd (20) |
| 3 | 378 | 378 | 23,94 | 23 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | káď (38), loď (38), píď (38), sáď (38), záď (38) |
| 4 | 1216 | 1216 | 22,55 | 22 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | méďa (37), příď (37), watt (37), žerď (37), swap (36) |
| 5 | 2757 | 2757 | 22,61 | 22 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | squat (37), tweet (37), čeleď (37), ceďák (36), loďka (36) |
| 6 | 3649 | 3649 | 21,54 | 21 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | quasar (37), squatt (37), kapraď (36), žďárák (36), mokřaď (35) |
| 7 | 4622 | 4622 | 21,35 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,5 % | a | aquavit (36), háďátko (35), loďstvo (35), obchoďák (35), paroloď (35) |
| 8 | 4900 | 4900 | 20,98 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 99,9 % | 99,2 % | a | aquapark (36), freeware (35), gigawatt (35), habaďura (35), habaďůra (35) |
| 9 | 4243 | 4243 | 20,57 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 99,6 % | 99,0 % | a | becquerel (35), nářaďovna (34), quercetin (34), shareware (34), conquista (33) |
| 10 | 3294 | 3294 | 20,07 | 20 | 33 | 100,0 % | 100,0 % | 100,0 % | 99,9 % | 99,0 % | a | maďarizace (33), maďarština (33), rottweiler (33), rotweiller (33), workoholik (33) |
| 11 | 2440 | 2440 | 19,63 | 19 | 34 | 100,0 % | 100,0 % | 100,0 % | 99,5 % | 98,4 % | a | marqueterie (34), bouquinista (33), kapraďorost (33), quarterback (33), wollastonit (32) |
| 12 | 1568 | 1568 | 19,21 | 19 | 33 | 100,0 % | 100,0 % | 100,0 % | 99,5 % | 98,1 % | a | streetworker (33), odmašťovadlo (31), crowdfunding (30), cytotoxicita (30), maloměšťačka (30) |
| 13 | 1028 | 1028 | 18,66 | 18 | 30 | 100,0 % | 100,0 % | 100,0 % | 99,1 % | 97,5 % | a | cornwallština (30), kanthaxanthin (30), rozvolňovadlo (30), snowboardista (30), dibenzodioxin (29) |
| 14 | 635 | 635 | 18,76 | 19 | 32 | 100,0 % | 100,0 % | 100,0 % | 98,9 % | 96,9 % | a | antidarwinista (32), novofundlanďan (32), gigawatthodina (31), kilowatthodina (30), terawatthodina (30) |
| 15 | 293 | 293 | 17,76 | 17 | 31 | 100,0 % | 100,0 % | 100,0 % | 98,6 % | 95,9 % | a | antidarwinistka (31), existencialista (28), intertextualita (28), altsaxofonistka (27), austromarxistka (27) |

Nejtěžší slova celkově: káď (38), loď (38), píď (38), sáď (38), záď (38), ďas (38), méďa (37), příď (37), quasar (37), squat (37), squatt (37), tweet (37), wan (37), watt (37), web (37), čeleď (37), žerď (37), aquapark (36), aquavit (36), ceďák (36)

### hunspell_nouns · diakritika=separate,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,78 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | ú | du (3), op (3), um (3), la (2), oj (2) |
| 3 | 378 | 378 | 6,62 | 6 | 15 | 47,9 % | 37,3 % | 28,3 % | 15,3 % | 9,5 % | r | býk (15), sós (15), žák (15), fág (14), fén (14) |
| 4 | 1216 | 1216 | 5,18 | 5 | 14 | 29,1 % | 18,4 % | 10,2 % | 2,6 % | 1,4 % | l | fixa (14), oáza (14), imám (13), jóga (13), číča (13) |
| 5 | 2757 | 2757 | 4,52 | 4 | 13 | 18,2 % | 8,8 % | 3,8 % | 0,5 % | 0,2 % | a | ficka (13), májka (13), běžka (12), jímka (12), micka (12) |
| 6 | 3649 | 3649 | 3,39 | 3 | 9 | 6,1 % | 1,8 % | 0,2 % | 0,0 % | 0,0 % | a | gnómón (9), půjčka (9), půltón (9), tygřík (9), zmizík (9) |
| 7 | 4622 | 4622 | 2,63 | 2 | 9 | 1,6 % | 0,5 % | 0,1 % | 0,0 % | 0,0 % | a | fyzička (9), pěnička (9), rytinka (9), výšinka (9), zacházka (9) |
| 8 | 4900 | 4900 | 1,95 | 2 | 7 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hrnčířka (7), muchnička (7), baštýřka (6), bonbónka (6), brusička (6) |
| 9 | 4243 | 4243 | 1,30 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bulbulčík (5), defenzíva (5), hvězdička (5), průkrčník (5), pustulóza (5) |
| 10 | 3294 | 3294 | 0,90 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | cementárna (4), curriculum (4), družinářka (4), primitivum (4), pryskyřník (4) |
| 11 | 2440 | 2440 | 0,60 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chininsulfát (4), přímluvkyně (4), cininsulfát (3), demethyláza (3), dvouplošník (3) |
| 12 | 1568 | 1568 | 0,39 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | glycyrrhizin (3), minisídliště (3), baskřídlovka (2), butylformiát (2), dielektrikum (2) |
| 13 | 1028 | 1028 | 0,30 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimetylsulfát (2) |
| 14 | 635 | 635 | 0,21 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), dimethylsulfát (2), distributivita (2), hindustánština (2) |
| 15 | 293 | 293 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | t | dialkylarylamin (2), dialkyldisulfid (2), farmakodynamika (2), karbonylfluorid (2), mikrobiololožka (2) |

Nejtěžší slova celkově: býk (15), sós (15), žák (15), fixa (14), fág (14), fén (14), fón (14), gen (14), mys (14), oáza (14), píď (14), řiť (14), šéf (14), šém (14), chán (13), fet (13), ficka (13), fík (13), imám (13), jóga (13)

### hunspell_nouns · diakritika=separate,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | du (3), um (3), úl (3), op (2), úd (2) |
| 13 | 1028 | 1028 | 0,30 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimetylsulfát (2) |
| 14 | 635 | 635 | 0,21 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), dimethylsulfát (2), distributivita (2), hindustánština (2) |
| 15 | 293 | 293 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | t | dialkylarylamin (2), dialkyldisulfid (2), farmakodynamika (2), karbonylfluorid (2), mikrobiololožka (2) |

Nejtěžší slova celkově: du (3), um (3), úl (3), demultiplexing (2), denzitometrie (2), dialkylarylamin (2), dialkyldisulfid (2), diethylsulfát (2), dimethylether (2), dimethylethyl (2), dimethylsulfid (2), dimethylsulfát (2), dimetylsulfát (2), distributivita (2), ekotysiologie (2), ethylcelulóza (2), farmakodynamika (2), hindustánština (2), hydroxypropyl (2), hyperglykemie (2)

### hunspell_nouns · diakritika=merged,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,33 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | op (3), la (2), oj (2), um (2), ar (1) |
| 3 | 321 | 350 | 5,58 | 6 | 14 | 36,1 % | 24,9 % | 15,0 % | 3,7 % | 1,6 % | r | tep (14), mem (13), liz (12), maz/máz (12), věk (12) |
| 4 | 1133 | 1180 | 4,36 | 4 | 11 | 15,3 % | 5,7 % | 2,1 % | 0,2 % | 0,0 % | a | nána (11), tíha (11), fixa (10), lada (10), vtip (10) |
| 5 | 2597 | 2680 | 3,67 | 4 | 11 | 6,3 % | 2,3 % | 0,7 % | 0,0 % | 0,0 % | a | výzva (11), osoba (10), popka (10), tetka (10), vázka/vážka (10) |
| 6 | 3540 | 3629 | 2,72 | 3 | 8 | 0,5 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | magika (8), setina (8), třtina (8), džunka (7), mluvka (7) |
| 7 | 4511 | 4604 | 2,16 | 2 | 8 | 0,4 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | mazurka (8), závěrka (8), žárovka (8), babočka (7), bavlnka (7) |
| 8 | 4790 | 4858 | 1,53 | 1 | 7 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | tužtička (7), pumpička (6), větvička (6), záchytka (6), bachyňka (5) |
| 9 | 4224 | 4289 | 1,03 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hvízdalka (5), topologie (5), šedesátka (5), bezblanka (4), delegátka (4) |
| 10 | 3265 | 3312 | 0,69 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | curriculum (3), desaturace (3), genealožka (3), holografie (3), hydrologie (3) |
| 11 | 2447 | 2462 | 0,48 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), produktovod (3), selektivita (3), tributylcín (3), trojplošník (3) |
| 12 | 1611 | 1626 | 0,30 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | kovodružstvo (3), biopsycholog (2), butylchlorid (2), crowdfunding (2), dibrompropyl (2) |
| 13 | 1031 | 1036 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), dimethylether (2), dimethylethyl (2), ekotysiologie (2), hyperglykemie/hyperglykémie (2) |
| 14 | 643 | 643 | 0,17 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), miniinterrupce (2), morfostruktura (2), superinvestice (2) |
| 15 | 351 | 354 | 0,17 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), benzotrichlorid (1), bibliopsycholog (1), biogerontologie (1), bioluminiscence (1) |

Nejtěžší slova celkově: tep (14), mem (13), liz (12), maz/máz (12), věk (12), fax (11), gen (11), jev (11), jíl (11), mim (11), mix (11), nána (11), typ (11), tíha (11), výzva (11), bal (10), fet (10), fix (10), fixa (10), jek (10)

Pořadí tipů u 5 nejtěžších:

- **tep** (14 chyb): `r- o- a- e+ l- s- z- c- d- b- f- j- g- k- m- p+ t+`
- **mem** (13 chyb): `r- o- a- e+ l- s- z- c- d- b- f- j- g- k- m+`
- **liz** (12 chyb): `r- o- a- e- i+ s- d- n- t- p- f- j- m- l+ z+`
- **maz/máz** (12 chyb): `r- o- a+ s- k- t- d- n- v- g- b- c- f- m+ z+`
- **věk** (12 chyb): `r- o- a- e+ l- s- z- c- d- b- f- j- g- k+ v+`

### hunspell_nouns · diakritika=merged,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 12,56 | 13 | 21 | 88,9 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | oj (21), fa (20), du (13), um (13), úd (13) |
| 3 | 321 | 350 | 12,26 | 12 | 22 | 89,4 % | 81,3 % | 77,6 % | 61,4 % | 54,8 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 1133 | 1180 | 11,89 | 12 | 22 | 86,1 % | 82,6 % | 75,9 % | 65,3 % | 53,4 % | a | watt (22), swap (21), taxa (21), text (21), whig (21) |
| 5 | 2597 | 2680 | 11,50 | 12 | 22 | 86,8 % | 80,3 % | 74,2 % | 60,1 % | 53,0 % | a | tweet (22), squat (21), twist (21), anexe (20), bixin (20) |
| 6 | 3540 | 3629 | 10,79 | 11 | 21 | 84,3 % | 78,5 % | 71,6 % | 53,8 % | 44,9 % | a | quasar (21), squatt (21), dioxid (20), maxima (20), newton (20) |
| 7 | 4511 | 4604 | 10,45 | 11 | 20 | 83,2 % | 76,7 % | 68,1 % | 50,4 % | 41,1 % | a | aquavit (20), exegeze (20), axolotl (19), browser (19), exarace (19) |
| 8 | 4790 | 4858 | 9,96 | 10 | 20 | 81,1 % | 73,7 % | 64,6 % | 43,8 % | 34,7 % | a | aquapark (20), freeware (20), gigawatt (20), teletext (20), wellness (20) |
| 9 | 4224 | 4289 | 9,87 | 10 | 19 | 81,4 % | 73,3 % | 63,6 % | 43,8 % | 34,3 % | a | becquerel (19), excelence (19), exercicie (19), kajakářka (19), krajkářka (19) |
| 10 | 3265 | 3312 | 9,52 | 9 | 19 | 78,5 % | 69,6 % | 60,1 % | 40,3 % | 31,6 % | a | excellence (19), ethylhexyl (18), exacerbace (18), rottweiler (18), rotweiller (18) |
| 11 | 2447 | 2462 | 9,35 | 9 | 18 | 78,1 % | 69,3 % | 59,1 % | 40,0 % | 31,4 % | a | alkoxyalkyl (18), marqueterie (18), antioxidant (17), bouquinista (17), exobiologie (17) |
| 12 | 1611 | 1626 | 9,16 | 9 | 18 | 76,5 % | 68,5 % | 58,0 % | 38,7 % | 29,3 % | a | streetworker (18), cytotoxicita (17), excentricita (16), fetotoxicita (16), fotoreportér (16) |
| 13 | 1031 | 1036 | 8,87 | 9 | 17 | 74,7 % | 66,4 % | 56,6 % | 36,7 % | 22,5 % | a | kanthaxanthin (17), dibenzodioxin (16), hydroxypropyl (16), reengineering (16), sopránsaxofon (16) |
| 14 | 643 | 643 | 8,65 | 9 | 17 | 73,6 % | 64,1 % | 53,3 % | 31,1 % | 21,3 % | a | antidarwinista (17), ekotoxikologie (16), gigawatthodina (16), toxikokinetika (16), altsaxofonista (15) |
| 15 | 351 | 354 | 8,43 | 9 | 16 | 72,4 % | 62,7 % | 51,0 % | 28,2 % | 16,5 % | a | antidarwinistka (16), existencialista (15), fototermometrie (15), hydroxidchlorid (15), intertextualita (15) |

Nejtěžší slova celkově: tweet (22), wan (22), watt (22), web (22), box (21), fax (21), fix (21), lux (21), mix (21), oj (21), quasar (21), sex (21), squat (21), squatt (21), swap (21), taxa (21), text (21), twist (21), whig (21), afix (20)

### hunspell_nouns · diakritika=merged,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 4,00 | 4 | 8 | 22,2 % | 11,1 % | 0,0 % | 0,0 % | 0,0 % | u | ar (8), op (7), um (6), oj (5), fa (4) |
| 3 | 321 | 350 | 11,70 | 12 | 22 | 81,9 % | 77,9 % | 71,3 % | 59,8 % | 53,0 % | r | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 1133 | 1180 | 11,56 | 12 | 22 | 86,1 % | 80,4 % | 72,3 % | 59,1 % | 51,5 % | a | watt (22), swap (21), taxa (21), text (21), whig (21) |
| 5 | 2597 | 2680 | 11,30 | 12 | 22 | 86,3 % | 79,3 % | 72,5 % | 59,2 % | 50,4 % | a | tweet (22), squat (21), twist (21), agama (20), anexe (20) |
| 6 | 3540 | 3629 | 10,73 | 11 | 21 | 82,3 % | 76,8 % | 70,3 % | 54,2 % | 44,9 % | a | quasar (21), squatt (21), dioxid (20), maxima (20), newton (20) |
| 7 | 4511 | 4604 | 10,47 | 11 | 20 | 83,2 % | 76,1 % | 69,2 % | 50,4 % | 41,1 % | a | aquavit (20), exegeze (20), axolotl (19), browser (19), exarace (19) |
| 8 | 4790 | 4858 | 9,91 | 10 | 20 | 80,9 % | 72,3 % | 62,6 % | 43,5 % | 34,8 % | a | aquapark (20), freeware (20), gigawatt (20), teletext (20), wellness (20) |
| 9 | 4224 | 4289 | 9,84 | 10 | 19 | 81,6 % | 72,1 % | 62,7 % | 43,8 % | 34,3 % | a | becquerel (19), excelence (19), exercicie (19), kajakářka (19), krajkářka (19) |
| 10 | 3265 | 3312 | 9,51 | 9 | 19 | 78,2 % | 69,1 % | 59,7 % | 41,4 % | 32,8 % | a | excellence (19), ethylhexyl (18), exacerbace (18), rottweiler (18), rotweiller (18) |
| 11 | 2447 | 2462 | 9,34 | 10 | 18 | 77,9 % | 69,5 % | 59,0 % | 40,5 % | 30,6 % | a | marqueterie (18), alkoxyalkyl (17), bouquinista (17), nástrojárna (17), quarterback (17) |
| 12 | 1611 | 1626 | 9,10 | 9 | 18 | 75,8 % | 67,7 % | 59,4 % | 37,6 % | 27,4 % | a | streetworker (18), cytotoxicita (17), excentricita (16), fetotoxicita (16), fotoreportér (16) |
| 13 | 1031 | 1036 | 8,77 | 9 | 16 | 76,6 % | 64,8 % | 54,1 % | 32,2 % | 21,8 % | a | kanthaxanthin (16), cornwallština (15), dataprojektor (15), dibenzodioxin (15), fosforescence (15) |
| 14 | 643 | 643 | 8,62 | 9 | 17 | 74,3 % | 64,7 % | 53,7 % | 32,3 % | 20,1 % | a | antidarwinista (17), gigawatthodina (16), ekotoxikologie (15), kilowatthodina (15), terawatthodina (15) |
| 15 | 351 | 354 | 8,38 | 9 | 16 | 74,4 % | 65,5 % | 52,7 % | 23,9 % | 13,1 % | a | antidarwinistka (16), elektropřípojka (14), existencialista (14), fototermometrie (14), hydroxidchlorid (14) |

Nejtěžší slova celkově: tweet (22), wan (22), watt (22), web (22), box (21), fax (21), fix (21), gag (21), lux (21), mix (21), quasar (21), sex (21), squat (21), squatt (21), swap (21), taxa (21), text (21), twist (21), whig (21), afix (20)

### hunspell_nouns · diakritika=merged,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 12,89 | 13 | 21 | 88,9 % | 88,9 % | 88,9 % | 66,7 % | 66,7 % | a | oj (21), fa (20), um (14), du (13), úd (13) |
| 3 | 321 | 350 | 12,93 | 13 | 22 | 91,9 % | 89,7 % | 85,7 % | 71,7 % | 62,6 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 1133 | 1180 | 12,48 | 13 | 22 | 93,0 % | 88,3 % | 80,2 % | 65,9 % | 59,1 % | a | watt (22), swap (21), taxa (21), text (21), whig (21) |
| 5 | 2597 | 2680 | 12,10 | 12 | 22 | 93,4 % | 87,5 % | 81,6 % | 65,2 % | 57,2 % | a | tweet (22), squat (21), twist (21), anexe (20), bixin (20) |
| 6 | 3540 | 3629 | 11,41 | 11 | 21 | 91,4 % | 85,8 % | 77,1 % | 59,5 % | 49,9 % | a | quasar (21), squatt (21), dioxid (20), maxima (20), newton (20) |
| 7 | 4511 | 4604 | 11,03 | 11 | 20 | 90,2 % | 83,6 % | 75,4 % | 56,2 % | 45,2 % | a | aquavit (20), exegeze (20), axolotl (19), browser (19), exarace (19) |
| 8 | 4790 | 4858 | 10,60 | 11 | 20 | 88,9 % | 81,1 % | 72,8 % | 50,4 % | 38,7 % | a | aquapark (20), freeware (20), gigawatt (20), teletext (20), wellness (20) |
| 9 | 4224 | 4289 | 10,40 | 10 | 19 | 87,4 % | 80,6 % | 71,8 % | 48,7 % | 37,3 % | a | becquerel (19), excelence (19), exercicie (19), kajakářka (19), krajkářka (19) |
| 10 | 3265 | 3312 | 10,04 | 10 | 19 | 86,4 % | 77,5 % | 67,5 % | 44,2 % | 33,7 % | a | excellence (19), ethylhexyl (18), exacerbace (18), rottweiler (18), rotweiller (18) |
| 11 | 2447 | 2462 | 9,78 | 10 | 18 | 84,6 % | 75,6 % | 65,9 % | 42,1 % | 32,1 % | a | alkoxyalkyl (18), marqueterie (18), antioxidant (17), bouquinista (17), exobiologie (17) |
| 12 | 1611 | 1626 | 9,61 | 10 | 18 | 85,1 % | 74,9 % | 64,6 % | 41,0 % | 29,9 % | a | streetworker (18), cytotoxicita (17), excentricita (16), fetotoxicita (16), fotoreportér (16) |
| 13 | 1031 | 1036 | 9,22 | 9 | 17 | 81,1 % | 70,2 % | 60,1 % | 37,1 % | 23,0 % | a | kanthaxanthin (17), dibenzodioxin (16), hydroxypropyl (16), reengineering (16), sopránsaxofon (16) |
| 14 | 643 | 643 | 8,88 | 9 | 17 | 77,9 % | 68,1 % | 55,1 % | 31,7 % | 21,0 % | a | antidarwinista (17), ekotoxikologie (16), gigawatthodina (16), toxikokinetika (16), altsaxofonista (15) |
| 15 | 351 | 354 | 8,72 | 9 | 16 | 78,6 % | 68,1 % | 55,3 % | 28,8 % | 16,8 % | a | antidarwinistka (16), existencialista (15), fototermometrie (15), hydroxidchlorid (15), intertextualita (15) |

Nejtěžší slova celkově: tweet (22), wan (22), watt (22), web (22), box (21), fax (21), fix (21), lux (21), mix (21), oj (21), quasar (21), sex (21), squat (21), squatt (21), swap (21), taxa (21), text (21), twist (21), whig (21), afix (20)

### hunspell_nouns · diakritika=merged,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,33 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | op (3), la (2), oj (2), um (2), ar (1) |
| 3 | 321 | 350 | 5,71 | 6 | 12 | 39,9 % | 26,5 % | 15,3 % | 3,1 % | 0,6 % | a | liz (12), mem (12), gen (11), jíl (11), maz/máz (11) |
| 4 | 1133 | 1180 | 4,50 | 5 | 10 | 17,4 % | 6,9 % | 1,4 % | 0,0 % | 0,0 % | a | páka (10), župa (10), baba/bába (9), fuga (9), gema (9) |
| 5 | 2597 | 2680 | 3,74 | 4 | 10 | 6,7 % | 1,8 % | 0,3 % | 0,0 % | 0,0 % | a | popka (10), tetka (10), vázka/vážka (10), nažka (9), nožka (9) |
| 6 | 3540 | 3629 | 2,75 | 3 | 7 | 0,4 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | džunka (7), fajfka (7), jařina (7), mluvka (7), mřenka (7) |
| 7 | 4511 | 4604 | 2,20 | 2 | 7 | 0,2 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bumážka (7), bábovka (7), běhavka (7), hasička (7), jahůdka (7) |
| 8 | 4790 | 4858 | 1,58 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | konvička (5), lasturka (5), mostovka (5), omývačka (5), pazderka (5) |
| 9 | 4224 | 4289 | 1,07 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | brynzárna (4), bylinářka (4), dmuchavka (4), hluchavka (4), homotopie (4) |
| 10 | 3265 | 3312 | 0,70 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | curriculum (3), holografie (3), hydrologie (3), hygrologie (3), hypertenze (3) |
| 11 | 2447 | 2462 | 0,49 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), produktovod (3), tributylcín (3), trojplošník (3), windsurfing (3) |
| 12 | 1611 | 1626 | 0,31 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | kovodružstvo (3), biopsycholog (2), butylchlorid (2), crowdfunding (2), dibrompropyl (2) |
| 13 | 1031 | 1036 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), dimethylether (2), dimethylethyl (2), ekotysiologie (2), hyperglykemie/hyperglykémie (2) |
| 14 | 643 | 643 | 0,17 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), miniinterrupce (2), morfostruktura (2), superinvestice (2) |
| 15 | 351 | 354 | 0,17 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), benzotrichlorid (1), bibliopsycholog (1), biogerontologie (1), bioluminiscence (1) |

Nejtěžší slova celkově: liz (12), mem (12), gen (11), jíl (11), maz/máz (11), mim (11), mix (11), typ (11), věk (11), řev (11), fax (10), fix (10), fén (10), jih (10), krk (10), lux (10), mls (10), popka (10), puk (10), páka (10)

### hunspell_nouns · diakritika=merged,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,33 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | op (3), la (2), oj (2), um (2), ar (1) |
| 10 | 3265 | 3312 | 0,70 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | curriculum (3), holografie (3), hydrologie (3), hygrologie (3), hypertenze (3) |
| 11 | 2447 | 2462 | 0,49 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), produktovod (3), tributylcín (3), trojplošník (3), windsurfing (3) |
| 12 | 1611 | 1626 | 0,30 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | kovodružstvo (3), biopsycholog (2), butylchlorid (2), crowdfunding (2), dibrompropyl (2) |
| 13 | 1031 | 1036 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), dimethylether (2), dimethylethyl (2), ekotysiologie (2), hyperglykemie/hyperglykémie (2) |
| 14 | 643 | 643 | 0,17 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), miniinterrupce (2), morfostruktura (2), superinvestice (2) |
| 15 | 351 | 354 | 0,17 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), benzotrichlorid (1), bibliopsycholog (1), biogerontologie (1), bioluminiscence (1) |

Nejtěžší slova celkově: curriculum (3), dvouplošník (3), holografie (3), hydrologie (3), hygrologie (3), hypertenze (3), imprinting (3), individuum (3), kompozitum (3), kovodružstvo (3), kriminolog (3), morušovník (3), nozografie (3), op (3), petrologie (3), primitivum (3), principium (3), produktovod (3), protisklon (3), prošívačka (3)

### hunspell_nouns · diakritika=merged,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,33 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | op (3), la (2), oj (2), um (2), ar (1) |
| 3 | 348 | 378 | 5,79 | 6 | 14 | 39,4 % | 27,3 % | 17,0 % | 5,2 % | 2,6 % | r | tep (14), liz (13), maz/máz (13), věk (13), fax (12) |
| 4 | 1168 | 1216 | 4,43 | 4 | 12 | 16,4 % | 6,6 % | 2,1 % | 0,3 % | 0,1 % | a | tíha (12), fixa (11), nána (11), jícha (10), lada (10) |
| 5 | 2674 | 2757 | 3,73 | 4 | 10 | 6,9 % | 2,1 % | 0,5 % | 0,0 % | 0,0 % | a | popka (10), tetka (10), vázka/vážka (10), chůdka (9), dýměj (9) |
| 6 | 3561 | 3649 | 2,74 | 3 | 8 | 0,7 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | hazuka (8), setina (8), třtina (8), upínka (8), zásoba (8) |
| 7 | 4528 | 4622 | 2,17 | 2 | 8 | 0,5 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | hasička (8), mazurka (8), závěrka (8), šípatka (8), žárovka (8) |
| 8 | 4830 | 4900 | 1,55 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chajdička (5), chránička (5), dozdívka (5), fontánka (5), hantýrka (5) |
| 9 | 4181 | 4243 | 1,03 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | topologie (5), bezblanka (4), chuligánka (4), doxologie (4), husopaska (4) |
| 10 | 3247 | 3294 | 0,68 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | citrusářka (3), curriculum (3), desaturace (3), genealožka (3), holografie (3) |
| 11 | 2424 | 2440 | 0,47 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), produktovod (3), tributylcín (3), trojplošník (3), windsurfing (3) |
| 12 | 1555 | 1568 | 0,30 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | kovodružstvo (3), substruktura (3), chromylchlorid (2), crowdfunding (2), dibrompropyl (2) |
| 13 | 1023 | 1028 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), dimethylether (2), dimethylethyl (2), ekotysiologie (2), hyperglykemie/hyperglykémie (2) |
| 14 | 634 | 635 | 0,16 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), miniinterrupce (2), morfostruktura (2), superinvestice (2) |
| 15 | 291 | 293 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), bioluminiscence (1), biometeorologie (1), elektrodispečer (1) |

Nejtěžší slova celkově: tep (14), liz (13), maz/máz (13), věk (13), fax (12), gen (12), jíl (12), mim (12), mix (12), tíha (12), fix (11), fixa (11), jev (11), jih (11), mech/měch (11), mem (11), mls (11), nána (11), puk (11), typ (11)

Pořadí tipů u 5 nejtěžších:

- **tep** (14 chyb): `r- o- a- e+ l- s- z- c- d- b- f- j- m- g- k- p+ t+`
- **liz** (13 chyb): `r- o- a- e- i+ s- d- n- t- p- ch- f- j- m- l+ z+`
- **maz/máz** (13 chyb): `r- o- a+ s- k- n- t- d- v- g- b- ch- c- f- m+ z+`
- **věk** (13 chyb): `r- o- a- e+ l- s- z- c- d- b- f- j- m- g- k+ v+`
- **fax** (12 chyb): `r- o- a+ s- k- n- t- d- v- g- b- ch- c- f+ x+`

### hunspell_nouns · diakritika=merged,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 12,56 | 13 | 22 | 88,9 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | oj (22), fa (20), du (13), um (13), úd (13) |
| 3 | 348 | 378 | 12,95 | 13 | 23 | 90,2 % | 82,8 % | 77,3 % | 64,4 % | 58,3 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 1168 | 1216 | 12,30 | 12 | 23 | 86,6 % | 79,9 % | 76,4 % | 66,4 % | 54,8 % | a | watt (23), swap (22), taxa (22), text (22), whig (22) |
| 5 | 2674 | 2757 | 11,87 | 12 | 23 | 84,7 % | 80,0 % | 74,8 % | 61,2 % | 54,4 % | a | tweet (23), squat (22), twist (22), anexe (21), bixin (21) |
| 6 | 3561 | 3649 | 11,01 | 11 | 22 | 83,0 % | 78,0 % | 71,8 % | 54,1 % | 45,2 % | a | quasar (22), squatt (22), dioxid (21), maxima (21), newton (21) |
| 7 | 4528 | 4622 | 10,68 | 11 | 21 | 83,4 % | 76,7 % | 68,2 % | 50,6 % | 41,3 % | a | aquavit (21), exegeze (21), axolotl (20), browser (20), exarace (20) |
| 8 | 4830 | 4900 | 10,22 | 10 | 21 | 81,2 % | 73,9 % | 64,9 % | 44,2 % | 36,0 % | a | aquapark (21), freeware (21), gigawatt (21), teletext (21), wellness (21) |
| 9 | 4181 | 4243 | 10,06 | 10 | 20 | 81,3 % | 73,0 % | 63,3 % | 43,9 % | 36,6 % | a | becquerel (20), excelence (20), exercicie (20), kajakářka (20), krajkářka (20) |
| 10 | 3247 | 3294 | 9,72 | 9 | 20 | 78,4 % | 69,5 % | 59,9 % | 42,0 % | 34,8 % | a | excellence (20), ethylhexyl (19), exacerbace (19), rottweiler (19), rotweiller (19) |
| 11 | 2424 | 2440 | 9,55 | 9 | 19 | 77,9 % | 69,0 % | 58,8 % | 42,7 % | 34,5 % | a | alkoxyalkyl (19), marqueterie (19), antioxidant (18), bouquinista (18), exobiologie (18) |
| 12 | 1555 | 1568 | 9,32 | 9 | 19 | 75,7 % | 67,6 % | 58,1 % | 41,3 % | 31,1 % | a | streetworker (19), cytotoxicita (18), excentricita (17), fetotoxicita (17), fytotoxicita (17) |
| 13 | 1023 | 1028 | 9,03 | 9 | 18 | 74,5 % | 66,3 % | 56,1 % | 37,8 % | 25,8 % | a | kanthaxanthin (18), dibenzodioxin (17), hydroxypropyl (17), sopránsaxofon (17), autosexualita (16) |
| 14 | 634 | 635 | 8,96 | 9 | 18 | 72,9 % | 63,6 % | 54,6 % | 37,4 % | 28,1 % | a | antidarwinista (18), ekotoxikologie (17), gigawatthodina (17), toxikokinetika (17), altsaxofonista (16) |
| 15 | 291 | 293 | 8,27 | 8 | 17 | 67,4 % | 58,1 % | 49,1 % | 28,2 % | 15,5 % | a | antidarwinistka (17), existencialista (16), intertextualita (16), altsaxofonistka (15), austromarxistka (15) |

Nejtěžší slova celkově: tweet (23), wan (23), watt (23), web (23), box (22), fax (22), fix (22), lux (22), mix (22), oj (22), quasar (22), sex (22), squat (22), squatt (22), swap (22), taxa (22), text (22), twist (22), whig (22), afix (21)

### hunspell_nouns · diakritika=merged,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 4,00 | 4 | 8 | 22,2 % | 11,1 % | 0,0 % | 0,0 % | 0,0 % | u | ar (8), op (7), um (6), oj (5), fa (4) |
| 3 | 348 | 378 | 12,34 | 12 | 23 | 83,3 % | 79,6 % | 73,6 % | 62,9 % | 55,7 % | r | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 1168 | 1216 | 11,92 | 12 | 23 | 86,6 % | 81,0 % | 73,1 % | 60,4 % | 53,0 % | a | watt (23), swap (22), taxa (22), text (22), whig (22) |
| 5 | 2674 | 2757 | 11,64 | 12 | 23 | 86,7 % | 79,9 % | 73,3 % | 60,4 % | 51,8 % | a | tweet (23), squat (22), twist (22), agama (21), anexe (21) |
| 6 | 3561 | 3649 | 10,96 | 11 | 22 | 82,4 % | 76,9 % | 70,1 % | 54,5 % | 44,5 % | a | quasar (22), squatt (22), dioxid (21), maxima (21), newton (21) |
| 7 | 4528 | 4622 | 10,67 | 11 | 21 | 83,4 % | 76,1 % | 69,3 % | 50,6 % | 41,3 % | a | aquavit (21), exegeze (21), axolotl (20), browser (20), exarace (20) |
| 8 | 4830 | 4900 | 10,17 | 10 | 21 | 81,1 % | 72,5 % | 62,9 % | 43,9 % | 36,0 % | a | aquapark (21), freeware (21), gigawatt (21), teletext (21), wellness (21) |
| 9 | 4181 | 4243 | 10,02 | 10 | 20 | 81,4 % | 71,8 % | 62,4 % | 43,9 % | 36,6 % | a | becquerel (20), excelence (20), exercicie (20), shareware (20), antitoxin (19) |
| 10 | 3247 | 3294 | 9,69 | 9 | 20 | 78,1 % | 68,9 % | 59,7 % | 42,0 % | 35,1 % | a | excellence (20), ethylhexyl (19), exacerbace (19), rottweiler (19), rotweiller (19) |
| 11 | 2424 | 2440 | 9,49 | 9 | 19 | 77,7 % | 69,5 % | 59,5 % | 41,6 % | 32,5 % | a | marqueterie (19), alkoxyalkyl (18), bouquinista (18), nástrojárna (18), quarterback (18) |
| 12 | 1555 | 1568 | 9,19 | 9 | 19 | 75,2 % | 67,7 % | 59,3 % | 38,4 % | 27,9 % | a | streetworker (19), cytotoxicita (18), excentricita (17), fetotoxicita (17), fytotoxicita (17) |
| 13 | 1023 | 1028 | 8,89 | 9 | 17 | 76,4 % | 64,3 % | 54,5 % | 34,8 % | 24,3 % | a | kanthaxanthin (17), cornwallština (16), dataprojektor (16), dibenzodioxin (16), hydroxypropyl (16) |
| 14 | 634 | 635 | 8,91 | 9 | 18 | 74,0 % | 65,1 % | 55,7 % | 36,0 % | 25,2 % | a | antidarwinista (18), gigawatthodina (17), ekotoxikologie (16), kilowatthodina (16), terawatthodina (16) |
| 15 | 291 | 293 | 8,14 | 8 | 16 | 71,1 % | 63,9 % | 49,1 % | 22,7 % | 13,7 % | a | antidarwinistka (16), elektropřípojka (14), existencialista (14), intertextualita (14), altsaxofonistka (13) |

Nejtěžší slova celkově: tweet (23), wan (23), watt (23), web (23), box (22), fax (22), fix (22), gag (22), lux (22), mix (22), quasar (22), sex (22), squat (22), squatt (22), swap (22), taxa (22), text (22), twist (22), whig (22), afix (21)

### hunspell_nouns · diakritika=merged,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 12,89 | 13 | 22 | 88,9 % | 88,9 % | 88,9 % | 66,7 % | 55,6 % | a | oj (22), fa (20), um (14), du (13), úd (13) |
| 3 | 348 | 378 | 13,53 | 13 | 23 | 92,5 % | 90,5 % | 86,8 % | 70,4 % | 65,2 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 1168 | 1216 | 12,80 | 13 | 23 | 93,2 % | 88,7 % | 80,8 % | 66,7 % | 60,4 % | a | watt (23), swap (22), taxa (22), text (22), whig (22) |
| 5 | 2674 | 2757 | 12,41 | 13 | 23 | 93,6 % | 87,9 % | 78,8 % | 66,0 % | 58,4 % | a | tweet (23), squat (22), twist (22), anexe (21), bixin (21) |
| 6 | 3561 | 3649 | 11,57 | 12 | 22 | 91,4 % | 83,0 % | 75,2 % | 59,8 % | 50,2 % | a | quasar (22), squatt (22), dioxid (21), maxima (21), newton (21) |
| 7 | 4528 | 4622 | 11,22 | 11 | 21 | 89,6 % | 82,7 % | 75,6 % | 56,4 % | 45,4 % | a | aquavit (21), exegeze (21), axolotl (20), browser (20), exarace (20) |
| 8 | 4830 | 4900 | 10,82 | 11 | 21 | 88,5 % | 81,1 % | 72,8 % | 50,8 % | 39,2 % | a | aquapark (21), freeware (21), gigawatt (21), teletext (21), wellness (21) |
| 9 | 4181 | 4243 | 10,56 | 10 | 20 | 87,2 % | 80,1 % | 71,5 % | 48,1 % | 38,6 % | a | becquerel (20), excelence (20), exercicie (20), kajakářka (20), krajkářka (20) |
| 10 | 3247 | 3294 | 10,21 | 10 | 20 | 86,2 % | 77,4 % | 67,3 % | 44,8 % | 35,6 % | a | excellence (20), ethylhexyl (19), exacerbace (19), rottweiler (19), rotweiller (19) |
| 11 | 2424 | 2440 | 9,96 | 10 | 19 | 84,2 % | 75,5 % | 65,6 % | 43,4 % | 34,7 % | a | alkoxyalkyl (19), marqueterie (19), antioxidant (18), bouquinista (18), exobiologie (18) |
| 12 | 1555 | 1568 | 9,75 | 10 | 19 | 84,4 % | 73,9 % | 64,0 % | 42,5 % | 31,1 % | a | streetworker (19), cytotoxicita (18), excentricita (17), fetotoxicita (17), fytotoxicita (17) |
| 13 | 1023 | 1028 | 9,38 | 10 | 18 | 81,0 % | 70,0 % | 60,9 % | 38,4 % | 26,0 % | a | kanthaxanthin (18), dibenzodioxin (17), hydroxypropyl (17), sopránsaxofon (17), autosexualita (16) |
| 14 | 634 | 635 | 9,20 | 9 | 18 | 77,4 % | 67,7 % | 56,3 % | 37,4 % | 27,9 % | a | antidarwinista (18), ekotoxikologie (17), gigawatthodina (17), toxikokinetika (17), altsaxofonista (16) |
| 15 | 291 | 293 | 8,57 | 9 | 17 | 74,9 % | 64,3 % | 51,5 % | 28,2 % | 15,5 % | a | antidarwinistka (17), existencialista (16), intertextualita (16), altsaxofonistka (15), austromarxistka (15) |

Nejtěžší slova celkově: tweet (23), wan (23), watt (23), web (23), box (22), fax (22), fix (22), lux (22), mix (22), oj (22), quasar (22), sex (22), squat (22), squatt (22), swap (22), taxa (22), text (22), twist (22), whig (22), afix (21)

### hunspell_nouns · diakritika=merged,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,33 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | op (3), la (2), oj (2), um (2), ar (1) |
| 3 | 348 | 378 | 5,97 | 6 | 13 | 44,0 % | 30,2 % | 18,4 % | 3,7 % | 2,0 % | a | liz (13), gen (12), jíl (12), mim (12), mix (12) |
| 4 | 1168 | 1216 | 4,66 | 5 | 11 | 19,8 % | 9,4 % | 3,8 % | 0,1 % | 0,0 % | k | pipa/pípa (11), fixa (10), gema (10), mela (10), mříž (10) |
| 5 | 2674 | 2757 | 3,76 | 4 | 10 | 7,1 % | 2,0 % | 0,4 % | 0,0 % | 0,0 % | a | popka (10), tetka (10), chůdka (9), dálka (9), hádka (9) |
| 6 | 3561 | 3649 | 2,82 | 3 | 7 | 0,4 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dareba (7), jahoda (7), maděra (7), mluvka (7), mřenka (7) |
| 7 | 4528 | 4622 | 2,23 | 2 | 8 | 0,5 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | žárovka (8), bavlnka (7), běhavka (7), chytačka (7), datumka (7) |
| 8 | 4830 | 4900 | 1,59 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chajdička (5), chránička (5), dozdívka (5), fontánka (5), hantýrka (5) |
| 9 | 4181 | 4243 | 1,07 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bezblanka (4), chuligánka (4), homotopie (4), mykologie (4), myzofobie (4) |
| 10 | 3247 | 3294 | 0,70 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | citrusářka (3), curriculum (3), holografie (3), hydroponie (3), hypertenze (3) |
| 11 | 2424 | 2440 | 0,47 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), produktovod (3), tributylcín (3), trojplošník (3), windsurfing (3) |
| 12 | 1555 | 1568 | 0,30 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | kovodružstvo (3), chromylchlorid (2), crowdfunding (2), dibrompropyl (2), diskontinuum (2) |
| 13 | 1023 | 1028 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), dimethylether (2), dimethylethyl (2), ekotysiologie (2), hyperglykemie/hyperglykémie (2) |
| 14 | 634 | 635 | 0,16 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), miniinterrupce (2), superinvestice (2), trikresylester (2) |
| 15 | 291 | 293 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), bioluminiscence (1), biometeorologie (1), elektrodispečer (1) |

Nejtěžší slova celkově: liz (13), gen (12), jíl (12), mim (12), mix (12), věk (12), řev (12), fix (11), fén (11), gag (11), jih (11), mls (11), pipa/pípa (11), typ (11), duch (10), fax (10), fixa (10), fík (10), gema (10), hlt (10)

### hunspell_nouns · diakritika=merged,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,33 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | op (3), la (2), oj (2), um (2), ar (1) |
| 10 | 3247 | 3294 | 0,70 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | citrusářka (3), curriculum (3), holografie (3), hydroponie (3), hypertenze (3) |
| 11 | 2424 | 2440 | 0,47 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), produktovod (3), tributylcín (3), trojplošník (3), windsurfing (3) |
| 12 | 1555 | 1568 | 0,30 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | kovodružstvo (3), chromylchlorid (2), crowdfunding (2), dibrompropyl (2), diskontinuum (2) |
| 13 | 1023 | 1028 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | denzitometrie (2), dimethylether (2), dimethylethyl (2), ekotysiologie (2), hyperglykemie/hyperglykémie (2) |
| 14 | 634 | 635 | 0,16 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | demultiplexing (2), dimethylsulfid (2), miniinterrupce (2), superinvestice (2), trikresylester (2) |
| 15 | 291 | 293 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), bioluminiscence (1), biometeorologie (1), elektrodispečer (1) |

Nejtěžší slova celkově: citrusářka (3), curriculum (3), dvouplošník (3), holografie (3), hydroponie (3), hypertenze (3), hypnologie (3), hypsofobie (3), imprinting (3), individuum (3), kompozitum (3), kovodružstvo (3), mimochodník (3), nozografie (3), nymfomanka (3), op (3), petrologie (3), primitivum (3), principium (3), produktovod (3)

### hrubos_nouns · diakritika=separate,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,62 | 1,5 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), oj (3), ex (2), úl (2), aš (1) |
| 3 | 340 | 340 | 6,45 | 6 | 15 | 46,5 % | 36,2 % | 27,1 % | 12,6 % | 8,2 % | r | fón (15), nůž (15), věž (15), běs (14), fén (14) |
| 4 | 1140 | 1140 | 5,10 | 5 | 14 | 28,6 % | 18,0 % | 10,4 % | 2,6 % | 1,1 % | a | jóga (14), fixa (13), číča (13), déšť (12), fuga (12) |
| 5 | 2394 | 2394 | 4,22 | 4 | 14 | 14,8 % | 7,9 % | 4,3 % | 0,8 % | 0,4 % | a | sýpka (14), dýčka (13), čočka (13), běžka (12), páčka (12) |
| 6 | 3092 | 3092 | 3,15 | 3 | 11 | 4,6 % | 1,7 % | 0,5 % | 0,0 % | 0,0 % | a | putyka (11), chůdka (10), mluvčí (10), pryčka (10), půjčka (10) |
| 7 | 3837 | 3837 | 2,51 | 2 | 10 | 2,1 % | 0,8 % | 0,2 % | 0,0 % | 0,0 % | a | výšinka (10), císařka (9), lízinka (9), prdýlka (9), rytinka (9) |
| 8 | 3685 | 3685 | 1,86 | 2 | 8 | 0,3 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | bytůstka (8), pumpařka (8), baštýřka (7), hrnčířka (7), průměrka (7) |
| 9 | 3012 | 3012 | 1,26 | 1 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | sjezdařka (6), chytračka (5), dmuchavka (5), exocytóza (5), fotomaska (5) |
| 10 | 2206 | 2206 | 0,85 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | cementárna (4), pittsburgh (4), sebedůvěra (4), triumvirát (4), vrstevnice (4) |
| 11 | 1609 | 1609 | 0,55 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | přímluvkyně (4), cininsulfát (3), demethyláza (3), glycyrrhiza (3), multisystém (3) |
| 12 | 990 | 990 | 0,35 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | glycyrrhizin (3), vzájemnůstka (3), baskřídlovka (2), bioindikátor (2), biokonjungát (2) |
| 13 | 650 | 650 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dimethylether (2), dimetylsulfát (2), disciplinárka (2), distribučníma (2), hydroxypropyl (2) |
| 14 | 392 | 392 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | distributivita (2), hindustánština (2), hypokoristikon (2), imunomodulátor (2), rovnoběžnostěn (2) |
| 15 | 205 | 205 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | azoxysloučenina (1), benzylpyridinia (1), biogerontologie (1), biometeorologie (1), demultiplikátor (1) |

Nejtěžší slova celkově: fón (15), nůž (15), věž (15), běs (14), fén (14), huť (14), jóga (14), sýpka (14), tůň (14), věc (14), šéf (14), běh (13), dýčka (13), fixa (13), myš (13), pás (13), tón (13), zub (13), čočka (13), číča (13)

Pořadí tipů u 5 nejtěžších:

- **fón** (15 chyb): `r- l- k- e- a- o- i- d- á- í- t- u- m- ě- f+ n+ é- ó+`
- **nůž** (15 chyb): `r- l- k- e- a- o- i- d- á- í- t- u- m- ě- f- n+ ů+ ž+`
- **věž** (15 chyb): `r- l- k- e- a- o- i- d- á- í- t- u- m- ě+ b- v+ c- ž+`
- **běs** (14 chyb): `r- l- k- e- a- o- i- d- á- í- t- u- m- ě+ b+ h- s+`
- **fén** (14 chyb): `r- l- k- e- a- o- i- d- á- í- t- u- m- ě- f+ n+ é+`

### hrubos_nouns · diakritika=separate,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 24,38 | 26 | 35 | 87,5 % | 87,5 % | 87,5 % | 87,5 % | 87,5 % | a | úd (35), úl (35), ex (31), oj (27), aš (25) |
| 3 | 340 | 340 | 18,92 | 18 | 37 | 93,5 % | 90,0 % | 86,5 % | 77,9 % | 75,0 % | a | káď (37), loď (37), píď (37), zeď (37), záď (37) |
| 4 | 1140 | 1140 | 17,66 | 16 | 37 | 92,1 % | 87,7 % | 85,1 % | 77,1 % | 74,8 % | a | naďa (37), kiwi (36), příď (36), sleď (36), watt (36) |
| 5 | 2394 | 2394 | 17,09 | 16 | 36 | 91,2 % | 88,2 % | 85,2 % | 78,5 % | 74,3 % | a | čeleď (36), loďka (35), luďka (35), měďák (35), twist (35) |
| 6 | 3092 | 3092 | 16,03 | 15 | 36 | 89,8 % | 86,5 % | 83,1 % | 74,5 % | 69,7 % | a | quasar (36), quebec (36), squatt (36), kapraď (35), ottawa (35) |
| 7 | 3837 | 3837 | 15,82 | 15 | 35 | 91,4 % | 88,1 % | 84,2 % | 74,5 % | 70,8 % | a | aquavit (35), maďarka (35), čaďanka (35), paroloď (34), píďalka (34) |
| 8 | 3685 | 3685 | 15,33 | 15 | 35 | 91,3 % | 88,2 % | 82,9 % | 73,3 % | 68,7 % | a | aqualung (35), urquhart (35), freeware (34), habaďura (34), habaďůra (34) |
| 9 | 3012 | 3012 | 14,63 | 14 | 36 | 91,3 % | 85,8 % | 80,4 % | 70,9 % | 66,3 % | a | kanaďanka (36), rwanďanka (34), uganďanka (34), hollywood (33), nářaďovna (33) |
| 10 | 2206 | 2206 | 14,22 | 14 | 34 | 89,0 % | 83,6 % | 78,8 % | 69,3 % | 64,1 % | a | granaďanka (34), barbuďanka (33), burunďanka (33), holanďanka (33), islanďanka (33) |
| 11 | 1609 | 1609 | 13,66 | 14 | 32 | 87,7 % | 82,6 % | 77,0 % | 68,2 % | 61,9 % | a | kapraďorost (32), kapverďanka (32), wollastonit (31), zimbabwanka (31), botswaňanka (30) |
| 12 | 990 | 990 | 13,31 | 13 | 34 | 86,4 % | 81,8 % | 76,9 % | 65,3 % | 60,0 % | a | falklanďanka (34), wordprocesor (31), newfoundland (30), maloměšťačka (29), mnohoúhelník (28) |
| 13 | 650 | 650 | 12,49 | 13 | 29 | 84,2 % | 79,8 % | 74,3 % | 64,0 % | 57,8 % | a | cornwallština (29), sprosťárnička (27), autotransfúze (26), kanthaxanthin (26), radiodiagnóza (26) |
| 14 | 392 | 392 | 12,37 | 12 | 31 | 83,2 % | 78,8 % | 71,9 % | 62,0 % | 55,6 % | a | novozélanďanka (31), kilowatthodina (29), snowboardistka (28), acetylcelulóza (26), alkalicelulóza (26) |
| 15 | 205 | 205 | 11,86 | 12 | 30 | 82,4 % | 79,0 % | 74,1 % | 61,0 % | 53,7 % | a | antidarwinistka (30), znečisťovatelka (25), znečišťovatelka (25), arterioskleróza (24), hydroxidchlorid (24) |

Nejtěžší slova celkově: káď (37), loď (37), naďa (37), píď (37), zeď (37), záď (37), šeď (37), kanaďanka (36), kiwi (36), příď (36), quasar (36), quebec (36), sleď (36), squatt (36), wan (36), watt (36), web (36), čeleď (36), žerď (36), žďas (36)

### hrubos_nouns · diakritika=separate,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 6,75 | 7,5 | 11 | 62,5 % | 50,0 % | 37,5 % | 12,5 % | 0,0 % | a | aš (11), ex (10), um (9), ar (8), oj (7) |
| 3 | 340 | 340 | 18,16 | 17 | 38 | 90,6 % | 87,9 % | 84,7 % | 77,6 % | 74,7 % | r | rúr (38), úpa (37), wan (36), web (36), box (35) |
| 4 | 1140 | 1140 | 17,06 | 16 | 37 | 90,5 % | 86,9 % | 84,2 % | 77,4 % | 71,8 % | a | kiwi (37), watt (37), naďa (36), swap (36), příď (35) |
| 5 | 2394 | 2394 | 16,78 | 16 | 36 | 91,1 % | 88,5 % | 85,0 % | 77,1 % | 73,1 % | a | čeleď (36), loďka (35), luďka (35), měďák (35), twist (35) |
| 6 | 3092 | 3092 | 15,86 | 15 | 36 | 89,5 % | 85,8 % | 82,9 % | 73,7 % | 70,1 % | a | kapraď (36), mokřaď (35), ottawa (35), quasar (35), quebec (35) |
| 7 | 3837 | 3837 | 15,77 | 15 | 35 | 91,2 % | 88,0 % | 83,8 % | 75,1 % | 70,8 % | a | aquavit (35), maďarka (35), čaďanka (35), paroloď (34), píďalka (34) |
| 8 | 3685 | 3685 | 15,26 | 15 | 35 | 91,1 % | 88,1 % | 82,9 % | 73,3 % | 68,6 % | a | aqualung (35), urquhart (35), freeware (34), habaďura (34), habaďůra (34) |
| 9 | 3012 | 3012 | 14,58 | 14 | 36 | 91,0 % | 86,0 % | 80,2 % | 70,9 % | 65,8 % | a | kanaďanka (36), rwanďanka (34), uganďanka (34), nářaďovna (33), quercetin (33) |
| 10 | 2206 | 2206 | 14,15 | 14 | 32 | 88,8 % | 83,5 % | 78,9 % | 69,3 % | 64,1 % | a | granaďanka (32), jacquelina (32), předúprava (32), barbuďanka (31), bhútáňanka (31) |
| 11 | 1609 | 1609 | 13,20 | 13 | 32 | 86,8 % | 82,0 % | 75,7 % | 63,6 % | 57,7 % | a | kapraďorost (32), kapverďanka (32), bahrajňanka (30), mimozemšťan (30), nešťastnice (30) |
| 12 | 990 | 990 | 12,60 | 12 | 34 | 84,6 % | 79,5 % | 74,6 % | 60,9 % | 54,7 % | a | falklanďanka (34), maloměšťačka (30), wordprocesor (30), newfoundland (29), odkorňovačka (29) |
| 13 | 650 | 650 | 11,74 | 11 | 28 | 83,4 % | 78,9 % | 70,8 % | 56,0 % | 47,8 % | a | sprosťárnička (28), zbožňovatelka (27), autoprotolýza (26), autotransfúze (26), cornwallština (26) |
| 14 | 392 | 392 | 11,55 | 11 | 29 | 83,2 % | 78,3 % | 72,4 % | 56,4 % | 47,7 % | a | novozélanďanka (29), pojišťovatelka (27), sierraleoňanka (26), pobožnůstkářka (25), vypůjčovatelka (25) |
| 15 | 205 | 205 | 10,63 | 10 | 25 | 81,5 % | 74,1 % | 65,4 % | 48,3 % | 40,0 % | a | antidarwinistka (25), rostlinolékařka (24), uzpůsobovatelka (23), arterioskleróza (20), znečisťovatelka (20) |

Nejtěžší slova celkově: rúr (38), kiwi (37), watt (37), úpa (37), kanaďanka (36), kapraď (36), naďa (36), swap (36), wan (36), web (36), čeleď (36), aqualung (35), aquavit (35), box (35), fax (35), fix (35), loďka (35), luďka (35), maďarka (35), mix (35)

### hrubos_nouns · diakritika=separate,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 25,12 | 25,5 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | ex (34), oj (33), aš (31), fa (29), um (22) |
| 3 | 340 | 340 | 23,49 | 23 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | káď (37), loď (37), píď (37), zeď (37), záď (37) |
| 4 | 1140 | 1140 | 22,10 | 22 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | naďa (37), kiwi (36), příď (36), sleď (36), watt (36) |
| 5 | 2394 | 2394 | 22,12 | 22 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | čeleď (36), loďka (35), luďka (35), měďák (35), twist (35) |
| 6 | 3092 | 3092 | 21,23 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,9 % | a | quasar (36), quebec (36), squatt (36), kapraď (35), ottawa (35) |
| 7 | 3837 | 3837 | 21,06 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,5 % | a | aquavit (35), maďarka (35), čaďanka (35), paroloď (34), píďalka (34) |
| 8 | 3685 | 3685 | 20,72 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,2 % | a | aqualung (35), urquhart (35), freeware (34), habaďura (34), habaďůra (34) |
| 9 | 3012 | 3012 | 20,35 | 20 | 36 | 100,0 % | 100,0 % | 100,0 % | 99,7 % | 99,0 % | a | kanaďanka (36), rwanďanka (34), uganďanka (34), hollywood (33), nářaďovna (33) |
| 10 | 2206 | 2206 | 19,92 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 99,9 % | 98,7 % | a | granaďanka (34), barbuďanka (33), burunďanka (33), holanďanka (33), islanďanka (33) |
| 11 | 1609 | 1609 | 19,60 | 20 | 32 | 100,0 % | 100,0 % | 100,0 % | 99,6 % | 98,7 % | a | kapraďorost (32), kapverďanka (32), wollastonit (31), zimbabwanka (31), botswaňanka (30) |
| 12 | 990 | 990 | 19,27 | 19 | 34 | 100,0 % | 100,0 % | 100,0 % | 99,5 % | 97,9 % | a | falklanďanka (34), wordprocesor (31), newfoundland (30), cytotoxicita (29), maloměšťačka (29) |
| 13 | 650 | 650 | 18,51 | 19 | 29 | 100,0 % | 100,0 % | 100,0 % | 99,2 % | 97,7 % | a | cornwallština (29), kanthaxanthin (29), dibenzodioxin (28), hydroxypropyl (28), autosexualita (27) |
| 14 | 392 | 392 | 18,36 | 18 | 31 | 100,0 % | 100,0 % | 100,0 % | 98,7 % | 96,7 % | a | novozélanďanka (31), kilowatthodina (29), ekotoxikologie (28), snowboardistka (28), extenzionalita (27) |
| 15 | 205 | 205 | 17,91 | 18 | 30 | 100,0 % | 100,0 % | 100,0 % | 99,0 % | 98,0 % | a | antidarwinistka (30), hydroxidchlorid (27), altsaxofonistka (26), austromarxistka (26), hydrogenxenonan (26) |

Nejtěžší slova celkově: káď (37), loď (37), naďa (37), píď (37), zeď (37), záď (37), šeď (37), kanaďanka (36), kiwi (36), příď (36), quasar (36), quebec (36), sleď (36), squatt (36), wan (36), watt (36), web (36), čeleď (36), žerď (36), žďas (36)

### hrubos_nouns · diakritika=separate,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,62 | 1,5 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), oj (3), ex (2), úl (2), aš (1) |
| 3 | 340 | 340 | 6,48 | 6 | 15 | 46,8 % | 36,2 % | 26,5 % | 12,6 % | 8,2 % | r | fón (15), nůž (15), věž (15), běs (14), fén (14) |
| 4 | 1140 | 1140 | 5,12 | 5 | 14 | 29,1 % | 19,2 % | 10,4 % | 2,3 % | 1,1 % | a | jóga (14), fixa (13), číča (13), déšť (12), fuga (12) |
| 5 | 2394 | 2394 | 4,28 | 4 | 13 | 15,7 % | 8,2 % | 4,2 % | 0,7 % | 0,3 % | a | běžka (13), micka (13), žofka (13), ficka (12), jožka (12) |
| 6 | 3092 | 3092 | 3,27 | 3 | 10 | 4,7 % | 1,6 % | 0,4 % | 0,0 % | 0,0 % | a | chůdka (10), půjčka (10), čtečka (10), chybka (9), chřiby (9) |
| 7 | 3837 | 3837 | 2,63 | 2 | 9 | 1,9 % | 0,7 % | 0,1 % | 0,0 % | 0,0 % | a | příluka (9), schůzka (9), sůvička (9), vázička (9), úchylka (9) |
| 8 | 3685 | 3685 | 1,89 | 2 | 8 | 0,2 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bytůstka (8), baštýřka (7), hrnčířka (7), průměrka (7), strmělka (7) |
| 9 | 3012 | 3012 | 1,25 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | cibulačka (5), hvězdička (5), minibanka (5), správkyně (5), strážkyně (5) |
| 10 | 2206 | 2206 | 0,86 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | cementárna (4), pittsburgh (4), sebedůvěra (4), triumvirát (4), vyprávěnka (4) |
| 11 | 1609 | 1609 | 0,51 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | přímluvkyně (4), cininsulfát (3), multisystém (3), příslušnice (3), příznivkyně (3) |
| 12 | 990 | 990 | 0,36 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | glycyrrhizin (3), baskřídlovka (2), bioindikátor (2), bioinženýrka (2), biokonjungát (2) |
| 13 | 650 | 650 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dimethylether (2), dimetylsulfát (2), disciplinárka (2), distribučníma (2), hydroxypropyl (2) |
| 14 | 392 | 392 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | distributivita (2), hindustánština (2), hypokoristikon (2), imunomodulátor (2), rovnoběžnostěn (2) |
| 15 | 205 | 205 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | azoxysloučenina (1), benzylpyridinia (1), biogerontologie (1), biometeorologie (1), demultiplikátor (1) |

Nejtěžší slova celkově: fón (15), nůž (15), věž (15), běs (14), fén (14), huť (14), jóga (14), tůň (14), věc (14), šéf (14), běh (13), běžka (13), fixa (13), micka (13), myš (13), pás (13), tón (13), zub (13), číča (13), říš (13)

### hrubos_nouns · diakritika=separate,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,62 | 1,5 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), oj (3), ex (2), úl (2), aš (1) |
| 13 | 650 | 650 | 0,23 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dimethylether (2), dimetylsulfát (2), disciplinárka (2), distribučníma (2), hydroxypropyl (2) |
| 14 | 392 | 392 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | distributivita (2), hindustánština (2), hypokoristikon (2), imunomodulátor (2), rovnoběžnostěn (2) |
| 15 | 205 | 205 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | azoxysloučenina (1), benzylpyridinia (1), biogerontologie (1), biometeorologie (1), demultiplikátor (1) |

Nejtěžší slova celkově: um (4), oj (3), dimethylether (2), dimetylsulfát (2), disciplinárka (2), distributivita (2), distribučníma (2), ex (2), hindustánština (2), hydroxypropyl (2), hypokoristikon (2), hysterektomie (2), imunomodulátor (2), mezifrekvence (2), reengineering (2), rovnoběžnostěn (2), sedmdesátnice (2), superintelekt (2), supersymetrie (2), úl (2)

### hrubos_nouns · diakritika=separate,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,62 | 1,5 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), oj (3), ex (2), úl (2), aš (1) |
| 3 | 364 | 364 | 6,66 | 6 | 16 | 48,9 % | 38,7 % | 28,8 % | 15,1 % | 10,4 % | r | nůž (16), huť (15), jód (15), věž (15), díž (14) |
| 4 | 1175 | 1175 | 5,17 | 5 | 14 | 28,9 % | 19,0 % | 11,1 % | 2,8 % | 1,4 % | a | fixa (14), oáza (14), cáchy (13), jóga (13), číča (13) |
| 5 | 2458 | 2458 | 4,30 | 4 | 15 | 15,9 % | 8,5 % | 4,3 % | 1,1 % | 0,5 % | a | sýpka (15), němka (14), běžka (13), cévka (13), výška (13) |
| 6 | 3094 | 3094 | 3,12 | 3 | 10 | 4,2 % | 1,4 % | 0,4 % | 0,0 % | 0,0 % | a | půjčka (10), půltón (10), žvejka (10), bhópál (9), dyftýn (9) |
| 7 | 3863 | 3863 | 2,53 | 2 | 10 | 2,1 % | 0,8 % | 0,3 % | 0,0 % | 0,0 % | a | výšinka (10), jahůdka (9), ježovka (9), lízinka (9), páťačka (9) |
| 8 | 3691 | 3691 | 1,85 | 2 | 8 | 0,1 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | suflérka (8), mošnička (7), mydlářka (7), zvědavka (7), baštýřka (6) |
| 9 | 2962 | 2962 | 1,23 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oštěpařka (5), správkyně (5), strážkyně (5), státověda (5), subsystém (5) |
| 10 | 2199 | 2199 | 0,84 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | difuzivita (4), hydrosféra (4), pittsburgh (4), triumvirát (4), vrstevnice (4) |
| 11 | 1575 | 1575 | 0,49 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | přímluvkyně (4), cininsulfát (3), multisystém (3), příslušnice (3), příznivkyně (3) |
| 12 | 968 | 968 | 0,33 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | glycyrrhizin (3), podpologrupa (3), baskřídlovka (2), bioindikátor (2), biokonjungát (2) |
| 13 | 642 | 642 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dimethylether (2), dimetylsulfát (2), disciplinárka (2), distribučníma (2), hydroxypropyl (2) |
| 14 | 390 | 390 | 0,17 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | distributivita (2), hindustánština (2), hydroxidchlorid (2), hypokoristikon (2), imunomodulátor (2) |
| 15 | 171 | 171 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | azoxysloučenina (1), benzylpyridinia (1), biogerontologie (1), biometeorologie (1), demultiplikátor (1) |

Nejtěžší slova celkově: nůž (16), huť (15), jód (15), sýpka (15), věž (15), díž (14), děs (14), fixa (14), fón (14), němka (14), oáza (14), pych (14), pás (14), tuf (14), věc (14), řev (14), běs (13), běžka (13), cáchy (13), cévka (13)

Pořadí tipů u 5 nejtěžších:

- **nůž** (16 chyb): `r- l- e- o- a- i- k- m- á- í- u- t- ě- f- ch- d- n+ ů+ ž+`
- **huť** (15 chyb): `r- l- e- o- a- i- k- m- á- í- u+ d- p- s- b- f- h+ ť+`
- **jód** (15 chyb): `r- l- e- o- a- i- k- m- á- í- u- t- ě- f- ch- d+ j+ ó+`
- **sýpka** (15 chyb): `a+ k+ l- r- t- u- i- d- č- í- o- á- e- š- b- v- m- p+ s+ ý+`
- **věž** (15 chyb): `r- l- e- o- a- i- k- m- á- í- u- t- ě+ b- d- v+ c- ž+`

### hrubos_nouns · diakritika=separate,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 24,62 | 26 | 36 | 87,5 % | 87,5 % | 87,5 % | 87,5 % | 87,5 % | a | úd (36), úl (36), ex (32), oj (27), aš (25) |
| 3 | 364 | 364 | 19,78 | 19 | 38 | 94,0 % | 90,7 % | 87,4 % | 79,4 % | 76,6 % | a | káď (38), loď (38), píď (38), zeď (38), záď (38) |
| 4 | 1175 | 1175 | 18,33 | 18 | 38 | 92,3 % | 88,1 % | 85,5 % | 77,8 % | 72,3 % | a | naďa (38), kiwi (37), příď (37), sleď (37), watt (37) |
| 5 | 2458 | 2458 | 17,70 | 17 | 37 | 91,4 % | 88,5 % | 85,6 % | 77,7 % | 74,4 % | a | čeleď (37), loďka (36), luďka (36), měďák (36), twist (36) |
| 6 | 3094 | 3094 | 16,48 | 16 | 37 | 89,8 % | 86,5 % | 83,1 % | 74,1 % | 69,6 % | a | quasar (37), quebec (37), squatt (37), kapraď (36), ottawa (36) |
| 7 | 3863 | 3863 | 16,23 | 16 | 36 | 91,5 % | 88,2 % | 84,0 % | 75,2 % | 71,0 % | a | aquavit (36), maďarka (36), čaďanka (36), obchoďák (35), paroloď (35) |
| 8 | 3691 | 3691 | 15,76 | 16 | 36 | 91,4 % | 88,1 % | 83,8 % | 73,5 % | 69,3 % | a | aqualung (36), urquhart (36), freeware (35), habaďura (35), habaďůra (35) |
| 9 | 2962 | 2962 | 15,07 | 15 | 37 | 90,9 % | 86,8 % | 81,0 % | 70,8 % | 65,9 % | a | kanaďanka (37), rwanďanka (35), uganďanka (35), hollywood (34), nářaďovna (34) |
| 10 | 2199 | 2199 | 14,68 | 15 | 35 | 88,9 % | 84,3 % | 79,1 % | 69,2 % | 64,8 % | a | granaďanka (35), barbuďanka (34), burunďanka (34), holanďanka (34), islanďanka (34) |
| 11 | 1575 | 1575 | 14,07 | 14 | 33 | 87,6 % | 82,2 % | 76,1 % | 66,7 % | 61,1 % | a | kapraďorost (33), kapverďanka (33), wollastonit (32), zimbabwanka (32), botswaňanka (31) |
| 12 | 968 | 968 | 13,72 | 14 | 35 | 86,4 % | 81,5 % | 77,4 % | 65,4 % | 60,8 % | a | falklanďanka (35), wordprocesor (32), newfoundland (31), maloměšťačka (30), mnohoúhelník (29) |
| 13 | 642 | 642 | 13,06 | 13 | 30 | 83,8 % | 79,0 % | 74,0 % | 64,8 % | 62,0 % | a | cornwallština (30), sprosťárnička (28), autotransfúze (27), kanthaxanthin (27), radiodiagnóza (27) |
| 14 | 390 | 390 | 13,20 | 13 | 32 | 82,6 % | 77,4 % | 72,6 % | 63,8 % | 59,5 % | a | novozélanďanka (32), kilowatthodina (30), snowboardistka (29), acetylcelulóza (27), alkalicelulóza (27) |
| 15 | 171 | 171 | 11,72 | 12 | 31 | 80,1 % | 73,7 % | 69,0 % | 59,6 % | 55,6 % | a | antidarwinistka (31), znečisťovatelka (26), znečišťovatelka (26), arterioskleróza (25), altsaxofonistka (24) |

Nejtěžší slova celkově: káď (38), loď (38), naďa (38), píď (38), zeď (38), záď (38), šeď (38), kanaďanka (37), kiwi (37), příď (37), quasar (37), quebec (37), sleď (37), squatt (37), wan (37), watt (37), web (37), čeleď (37), žerď (37), žďas (37)

### hrubos_nouns · diakritika=separate,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 6,75 | 7,5 | 11 | 62,5 % | 50,0 % | 37,5 % | 12,5 % | 0,0 % | a | aš (11), ex (10), um (9), ar (8), oj (7) |
| 3 | 364 | 364 | 18,74 | 18 | 39 | 92,0 % | 88,5 % | 85,7 % | 78,6 % | 75,0 % | r | rúr (39), úpa (38), wan (37), web (37), box (36) |
| 4 | 1175 | 1175 | 17,59 | 17 | 38 | 90,8 % | 87,3 % | 84,7 % | 78,0 % | 72,6 % | a | kiwi (38), watt (38), naďa (37), swap (37), příď (36) |
| 5 | 2458 | 2458 | 17,34 | 17 | 37 | 91,4 % | 88,8 % | 85,4 % | 77,7 % | 72,9 % | a | čeleď (37), loďka (36), luďka (36), měďák (36), twist (36) |
| 6 | 3094 | 3094 | 16,36 | 16 | 37 | 89,5 % | 85,8 % | 82,9 % | 73,7 % | 70,1 % | a | kapraď (37), mokřaď (36), ottawa (36), quasar (36), quebec (36) |
| 7 | 3863 | 3863 | 16,20 | 16 | 36 | 91,3 % | 88,1 % | 83,9 % | 76,1 % | 71,4 % | a | aquavit (36), maďarka (36), čaďanka (36), obchoďák (35), paroloď (35) |
| 8 | 3691 | 3691 | 15,71 | 15 | 36 | 91,1 % | 87,9 % | 83,7 % | 74,5 % | 68,9 % | a | aqualung (36), urquhart (36), habaďura (35), habaďůra (35), náklaďák (35) |
| 9 | 2962 | 2962 | 15,01 | 15 | 36 | 91,2 % | 85,6 % | 80,1 % | 70,6 % | 65,6 % | a | kanaďanka (36), polopoušť (35), křesťanka (34), quercetin (34), rwanďanka (34) |
| 10 | 2199 | 2199 | 14,57 | 14 | 33 | 89,0 % | 83,5 % | 78,7 % | 69,2 % | 64,9 % | a | granaďanka (33), jacquelina (33), předúprava (33), barbuďanka (32), bhútáňanka (32) |
| 11 | 1575 | 1575 | 13,57 | 13 | 33 | 87,0 % | 81,7 % | 75,1 % | 62,7 % | 57,0 % | a | kapraďorost (33), kapverďanka (33), mimozemšťan (31), nešťastnice (31), wollastonit (31) |
| 12 | 968 | 968 | 12,89 | 12 | 34 | 84,3 % | 79,0 % | 74,1 % | 59,9 % | 52,5 % | a | falklanďanka (34), maloměšťačka (32), wordprocesor (31), newfoundland (30), odkorňovačka (30) |
| 13 | 642 | 642 | 12,11 | 11 | 29 | 83,2 % | 78,7 % | 70,4 % | 56,5 % | 49,1 % | a | autoprotolýza (29), sprosťárnička (29), zbožňovatelka (28), autotransfúze (26), cornwallština (26) |
| 14 | 390 | 390 | 12,04 | 11 | 30 | 82,3 % | 77,7 % | 71,8 % | 58,2 % | 49,7 % | a | novozélanďanka (30), pojišťovatelka (28), sierraleoňanka (27), pobožnůstkářka (26), vypůjčovatelka (26) |
| 15 | 171 | 171 | 10,20 | 10 | 24 | 74,9 % | 67,3 % | 59,6 % | 45,0 % | 38,6 % | a | antidarwinistka (24), arterioskleróza (24), rostlinolékařka (23), uzpůsobovatelka (23), elektropřípojka (19) |

Nejtěžší slova celkově: rúr (39), kiwi (38), watt (38), úpa (38), kapraď (37), naďa (37), swap (37), wan (37), web (37), čeleď (37), aqualung (36), aquavit (36), box (36), fax (36), fix (36), kanaďanka (36), loďka (36), luďka (36), maďarka (36), mix (36)

### hrubos_nouns · diakritika=separate,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 25,25 | 25,5 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | ex (35), oj (33), aš (31), fa (29), um (22) |
| 3 | 364 | 364 | 24,23 | 23 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | káď (38), loď (38), píď (38), zeď (38), záď (38) |
| 4 | 1175 | 1175 | 22,64 | 22 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | naďa (38), kiwi (37), příď (37), sleď (37), watt (37) |
| 5 | 2458 | 2458 | 22,62 | 22 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | čeleď (37), loďka (36), luďka (36), měďák (36), twist (36) |
| 6 | 3094 | 3094 | 21,56 | 21 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,9 % | a | quasar (37), quebec (37), squatt (37), kapraď (36), ottawa (36) |
| 7 | 3863 | 3863 | 21,35 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,5 % | a | aquavit (36), maďarka (36), čaďanka (36), obchoďák (35), paroloď (35) |
| 8 | 3691 | 3691 | 21,03 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,2 % | a | aqualung (36), urquhart (36), freeware (35), habaďura (35), habaďůra (35) |
| 9 | 2962 | 2962 | 20,62 | 20 | 37 | 100,0 % | 100,0 % | 100,0 % | 99,7 % | 99,0 % | a | kanaďanka (37), rwanďanka (35), uganďanka (35), hollywood (34), nářaďovna (34) |
| 10 | 2199 | 2199 | 20,25 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 99,9 % | 98,7 % | a | granaďanka (35), barbuďanka (34), burunďanka (34), holanďanka (34), islanďanka (34) |
| 11 | 1575 | 1575 | 19,91 | 20 | 33 | 100,0 % | 100,0 % | 100,0 % | 99,6 % | 98,7 % | a | kapraďorost (33), kapverďanka (33), wollastonit (32), zimbabwanka (32), botswaňanka (31) |
| 12 | 968 | 968 | 19,59 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 99,5 % | 97,8 % | a | falklanďanka (35), wordprocesor (32), newfoundland (31), cytotoxicita (30), maloměšťačka (30) |
| 13 | 642 | 642 | 18,96 | 19 | 30 | 100,0 % | 100,0 % | 100,0 % | 99,2 % | 97,7 % | a | cornwallština (30), kanthaxanthin (30), dibenzodioxin (29), hydroxypropyl (29), antichartistka (28) |
| 14 | 390 | 390 | 19,03 | 19 | 32 | 100,0 % | 100,0 % | 100,0 % | 98,7 % | 96,7 % | a | novozélanďanka (32), kilowatthodina (30), ekotoxikologie (29), snowboardistka (29), charakteristika (28) |
| 15 | 171 | 171 | 17,90 | 18 | 31 | 100,0 % | 100,0 % | 100,0 % | 98,8 % | 97,7 % | a | antidarwinistka (31), altsaxofonistka (27), austromarxistka (27), hydrogenxenonan (27), heterosexualita (26) |

Nejtěžší slova celkově: káď (38), loď (38), naďa (38), píď (38), zeď (38), záď (38), šeď (38), kanaďanka (37), kiwi (37), příď (37), quasar (37), quebec (37), sleď (37), squatt (37), wan (37), watt (37), web (37), čeleď (37), žerď (37), žďas (37)

### hrubos_nouns · diakritika=separate,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,62 | 1,5 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), oj (3), ex (2), úl (2), aš (1) |
| 3 | 364 | 364 | 6,72 | 7 | 16 | 50,5 % | 39,8 % | 28,8 % | 15,4 % | 11,0 % | r | nůž (16), jód (15), věž (15), díž (14), děs (14) |
| 4 | 1175 | 1175 | 5,30 | 5 | 14 | 31,4 % | 20,7 % | 12,5 % | 2,9 % | 1,2 % | a | fixa (14), oáza (14), jóga (13), číča (13), žáha (13) |
| 5 | 2458 | 2458 | 4,48 | 4 | 14 | 19,1 % | 10,1 % | 4,8 % | 0,9 % | 0,4 % | a | micka (14), žofka (14), ficka (13), jožka (13), běžka (12) |
| 6 | 3094 | 3094 | 3,24 | 3 | 10 | 4,4 % | 1,6 % | 0,4 % | 0,0 % | 0,0 % | a | půjčka (10), žvejka (10), hybrid (9), hydrid (9), přívěs (9) |
| 7 | 3863 | 3863 | 2,64 | 2 | 9 | 2,3 % | 0,8 % | 0,1 % | 0,0 % | 0,0 % | a | chybička (9), jahůdka (9), sůvička (9), vázička (9), bábovka (8) |
| 8 | 3691 | 3691 | 1,88 | 2 | 7 | 0,1 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | myšlénka (7), průduška (7), sněhulka (7), baštýřka (6), bonbónka (6) |
| 9 | 2962 | 2962 | 1,24 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oštěpařka (5), správkyně (5), strážkyně (5), subsystém (5), vyzvánění (5) |
| 10 | 2199 | 2199 | 0,84 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | difuzivita (4), pittsburgh (4), triumvirát (4), vyprávěčka (4), čtyřhvězda (4) |
| 11 | 1575 | 1575 | 0,49 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | přímluvkyně (4), cininsulfát (3), multisystém (3), příslušnice (3), příznivkyně (3) |
| 12 | 968 | 968 | 0,34 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | glycyrrhizin (3), baskřídlovka (2), bioindikátor (2), biokonjungát (2), bionidikátor (2) |
| 13 | 642 | 642 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dimethylether (2), dimetylsulfát (2), disciplinárka (2), distribučníma (2), hydroxypropyl (2) |
| 14 | 390 | 390 | 0,17 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | distributivita (2), hindustánština (2), hydroxidchlorid (2), hypokoristikon (2), imunomodulátor (2) |
| 15 | 171 | 171 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | azoxysloučenina (1), benzylpyridinia (1), biogerontologie (1), biometeorologie (1), demultiplikátor (1) |

Nejtěžší slova celkově: nůž (16), jód (15), věž (15), díž (14), děs (14), fixa (14), fón (14), huť (14), micka (14), oáza (14), pych (14), pás (14), věc (14), žofka (14), běs (13), děj (13), ficka (13), fág (13), fén (13), gen (13)

### hrubos_nouns · diakritika=separate,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,62 | 1,5 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | um (4), oj (3), ex (2), úl (2), aš (1) |
| 13 | 642 | 642 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dimethylether (2), dimetylsulfát (2), disciplinárka (2), distribučníma (2), hydroxypropyl (2) |
| 14 | 390 | 390 | 0,17 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | distributivita (2), hindustánština (2), hydroxidchlorid (2), hypokoristikon (2), imunomodulátor (2) |
| 15 | 171 | 171 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | azoxysloučenina (1), benzylpyridinia (1), biogerontologie (1), biometeorologie (1), demultiplikátor (1) |

Nejtěžší slova celkově: um (4), oj (3), dimethylether (2), dimetylsulfát (2), disciplinárka (2), distributivita (2), distribučníma (2), ex (2), hindustánština (2), hydroxidchlorid (2), hydroxypropyl (2), hypokoristikon (2), hysterektomie (2), imunomodulátor (2), mezifrekvence (2), reengineering (2), rovnoběžnostěn (2), sedmdesátnice (2), superintelekt (2), supersymetrie (2)

### hrubos_nouns · diakritika=merged,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,50 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oj (3), um (3), ex (2), úl (2), aš (1) |
| 3 | 311 | 340 | 5,83 | 6 | 13 | 43,1 % | 28,9 % | 17,0 % | 3,2 % | 1,0 % | a | mix (13), vaz (12), šik (12), fix (11), gag (11) |
| 4 | 1084 | 1140 | 4,38 | 4 | 11 | 16,2 % | 6,5 % | 2,4 % | 0,1 % | 0,0 % | a | kuna (11), fuga (10), mříž (10), spíž/špíz/špíž (10), čača (10) |
| 5 | 2313 | 2394 | 3,69 | 4 | 11 | 7,2 % | 2,3 % | 0,6 % | 0,0 % | 0,0 % | a | soška (11), pepka (10), vodka (10), vázka/vážka (10), bytča (9) |
| 6 | 3016 | 3092 | 2,66 | 3 | 8 | 0,5 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | setina (8), třtina (8), celina (7), lyžina (7), maxima (7) |
| 7 | 3743 | 3837 | 2,15 | 2 | 7 | 0,5 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bumážka (7), bábovka (7), běhavka (7), jahůdka (7), mayovka (7) |
| 8 | 3613 | 3685 | 1,52 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dozdívka (5), fajnovka (5), hantýrka (5), hostinka (5), jihlávka (5) |
| 9 | 2967 | 3012 | 0,99 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | šedesátka (5), fotomaska (4), husopaska (4), mikrovolt (4), podotázka (4) |
| 10 | 2175 | 2206 | 0,65 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | burunďanka (3), hydroponie (3), imprinting (3), morušovník (3), pittsburgh (3) |
| 11 | 1598 | 1609 | 0,43 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), futuroložka (3), sedmdesátka (3), trojplošník (3), windsurfing (3) |
| 12 | 981 | 990 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | butylchlorid (2), dolnoplošník (2), glycyrrhizin (2), hornoplošník (2), hydrochlorid (2) |
| 13 | 647 | 650 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxypropyl (2), hysterektomie (2), imunoglobulin (2), antidepresiva (1), benzylchlorid (1) |
| 14 | 392 | 392 | 0,13 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hypokoristikon (2), badmintonistka (1), benzoylchlorid (1), benzylcelulóza (1), biopsychologie (1) |
| 15 | 203 | 205 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), biometeorologie (1), elektroprodukce (1), etnomuzikologie (1) |

Nejtěžší slova celkově: mix (13), vaz (12), šik (12), fix (11), gag (11), jih (11), krk (11), kuna (11), lup (11), nůž (11), soška (11), yin (11), drn (10), fuga (10), fík (10), luh (10), moc/moč (10), mříž (10), pepka (10), ryv (10)

Pořadí tipů u 5 nejtěžších:

- **mix** (13 chyb): `a- e- o- i+ t- p- l- r- d- n- c- f- h- k- m+ x+`
- **vaz** (12 chyb): `a+ r- l- s- d- h- k- n- f- m- b- c- g- v+ z+`
- **šik** (12 chyb): `a- e- o- i+ t- p- l- r- d- n- c- f- h- k+ s+`
- **fix** (11 chyb): `a- e- o- i+ t- p- l- r- d- n- c- f+ k- x+`
- **gag** (11 chyb): `a+ r- l- s- d- h- k- n- f- m- b- c- g+`

### hrubos_nouns · diakritika=merged,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 14,25 | 13,5 | 22 | 87,5 % | 87,5 % | 75,0 % | 75,0 % | 75,0 % | a | ex (22), oj (21), fa (20), um (14), úd (13) |
| 3 | 311 | 340 | 12,39 | 13 | 22 | 90,4 % | 83,3 % | 78,8 % | 62,7 % | 56,3 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 1084 | 1140 | 11,87 | 12 | 22 | 86,8 % | 83,0 % | 76,8 % | 64,6 % | 53,0 % | a | kiwi (22), watt (22), jojo (21), swap (21), taxa (21) |
| 5 | 2313 | 2394 | 11,52 | 12 | 21 | 86,3 % | 80,7 % | 74,9 % | 61,0 % | 53,2 % | a | twist (21), anexe (20), bixin (20), erwin (20), exces (20) |
| 6 | 3016 | 3092 | 10,78 | 11 | 21 | 84,3 % | 78,9 % | 71,7 % | 54,2 % | 44,9 % | a | ottawa (21), quasar (21), quebec (21), squatt (21), dioxid (20) |
| 7 | 3743 | 3837 | 10,39 | 11 | 20 | 82,6 % | 75,8 % | 66,6 % | 50,3 % | 40,9 % | a | aquavit (20), exegeze (20), twitter (20), browser (19), exekuce (19) |
| 8 | 3613 | 3685 | 9,94 | 10 | 20 | 81,2 % | 71,8 % | 63,4 % | 45,2 % | 35,5 % | a | aqualung (20), freeware (20), teletext (20), urquhart (20), download (19) |
| 9 | 2967 | 3012 | 9,72 | 10 | 19 | 78,9 % | 71,7 % | 62,9 % | 42,5 % | 32,5 % | a | excelence (19), exercicie (19), hollywood (19), kajakářka (19), krajkářka (19) |
| 10 | 2175 | 2206 | 9,37 | 9 | 17 | 77,3 % | 68,9 % | 59,1 % | 39,0 % | 29,8 % | a | axikoložka (17), axiomatika (17), extratřída (17), extroverze (17), jacquelina (17) |
| 11 | 1598 | 1609 | 9,26 | 9 | 17 | 76,3 % | 67,8 % | 58,1 % | 38,8 % | 30,6 % | a | antioxidant (17), botswaňanka (17), exteriorita (17), lexikologie (17), oxaloacetát (17) |
| 12 | 981 | 990 | 9,15 | 9 | 17 | 78,0 % | 68,1 % | 57,6 % | 36,7 % | 27,8 % | a | cytotoxicita (17), wordprocesor (17), alexandreida (16), excentricita (16), falklanďanka (16) |
| 13 | 647 | 650 | 8,86 | 9 | 17 | 76,2 % | 64,8 % | 54,6 % | 36,0 % | 22,9 % | a | kanthaxanthin (17), dibenzodioxin (16), hydroxypropyl (16), reengineering (16), autosexualita (15) |
| 14 | 392 | 392 | 8,47 | 9 | 16 | 73,7 % | 62,5 % | 50,8 % | 29,8 % | 20,7 % | a | ekotoxikologie (16), extenzionalita (15), kilowatthodina (15), fenoloxigenáza (14), fotoreportérka (14) |
| 15 | 203 | 205 | 8,19 | 9 | 16 | 70,4 % | 60,1 % | 50,2 % | 23,2 % | 12,3 % | a | antidarwinistka (16), hydroxidchlorid (15), altsaxofonistka (14), austromarxistka (14), hydrogenxenonan (14) |

Nejtěžší slova celkově: ex (22), kiwi (22), wan (22), watt (22), web (22), box (21), fax (21), fix (21), jojo (21), mix (21), oj (21), ottawa (21), quasar (21), quebec (21), sex (21), squatt (21), swap (21), taxa (21), text (21), twist (21)

### hrubos_nouns · diakritika=merged,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 6,12 | 6,5 | 10 | 50,0 % | 37,5 % | 25,0 % | 0,0 % | 0,0 % | a | ex (10), aš (9), ar (8), oj (7), um (6) |
| 3 | 311 | 340 | 12,04 | 12 | 22 | 84,6 % | 80,7 % | 74,3 % | 63,0 % | 56,9 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 1084 | 1140 | 11,56 | 12 | 22 | 86,5 % | 80,6 % | 72,9 % | 58,7 % | 50,8 % | a | kiwi (22), watt (22), jojo (21), swap (21), taxa (21) |
| 5 | 2313 | 2394 | 11,33 | 12 | 21 | 86,3 % | 80,0 % | 73,4 % | 59,4 % | 51,2 % | a | twist (21), agama (20), agáta (20), anexe (20), bixin (20) |
| 6 | 3016 | 3092 | 10,70 | 11 | 21 | 82,2 % | 76,9 % | 70,9 % | 53,7 % | 44,3 % | a | ottawa (21), quasar (21), quebec (21), squatt (21), dioxid (20) |
| 7 | 3743 | 3837 | 10,36 | 11 | 20 | 82,1 % | 74,8 % | 66,3 % | 50,3 % | 40,9 % | a | aquavit (20), exegeze (20), twitter (20), browser (19), exekuce (19) |
| 8 | 3613 | 3685 | 9,92 | 10 | 20 | 79,3 % | 71,0 % | 63,3 % | 45,2 % | 35,5 % | a | aqualung (20), freeware (20), teletext (20), urquhart (20), download (19) |
| 9 | 2967 | 3012 | 9,69 | 10 | 19 | 79,2 % | 70,3 % | 61,4 % | 42,5 % | 32,5 % | a | excelence (19), exercicie (19), hollywood (19), kajakářka (19), krajkářka (19) |
| 10 | 2175 | 2206 | 9,34 | 9 | 17 | 76,5 % | 67,7 % | 58,9 % | 39,1 % | 29,8 % | a | axikoložka (17), axiomatika (17), extratřída (17), extroverze (17), jacquelina (17) |
| 11 | 1598 | 1609 | 9,24 | 9 | 17 | 77,3 % | 68,4 % | 58,4 % | 37,6 % | 28,9 % | a | antioxidant (17), botswaňanka (17), exteriorita (17), lexikologie (17), oxaloacetát (17) |
| 12 | 981 | 990 | 9,04 | 9 | 17 | 75,4 % | 67,6 % | 59,3 % | 36,9 % | 26,0 % | a | cytotoxicita (17), wordprocesor (17), alexandreida (16), excentricita (16), lexikalizace (16) |
| 13 | 647 | 650 | 8,76 | 9 | 17 | 75,9 % | 68,3 % | 56,3 % | 30,4 % | 18,5 % | a | kanthaxanthin (17), dibenzodioxin (16), hydroxypropyl (16), autosexualita (15), cornwallština (15) |
| 14 | 392 | 392 | 8,41 | 9 | 15 | 71,9 % | 61,7 % | 51,0 % | 31,9 % | 21,2 % | a | ekotoxikologie (15), kilowatthodina (15), extenzionalita (14), fotoreportérka (14), jedenáctiletka (14) |
| 15 | 203 | 205 | 8,17 | 9 | 16 | 70,4 % | 63,1 % | 50,2 % | 20,2 % | 10,3 % | a | antidarwinistka (16), elektropřípojka (14), hydroxidchlorid (14), altsaxofonistka (13), austromarxistka (13) |

Nejtěžší slova celkově: kiwi (22), wan (22), watt (22), web (22), box (21), fax (21), fix (21), gag (21), jojo (21), mix (21), ottawa (21), quasar (21), quebec (21), sex (21), squatt (21), swap (21), taxa (21), text (21), twist (21), afix (20)

### hrubos_nouns · diakritika=merged,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 14,50 | 14 | 22 | 87,5 % | 87,5 % | 87,5 % | 62,5 % | 62,5 % | a | ex (22), oj (21), fa (20), um (15), úd (13) |
| 3 | 311 | 340 | 12,88 | 13 | 22 | 93,2 % | 89,7 % | 84,9 % | 71,1 % | 61,4 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 1084 | 1140 | 12,41 | 12,5 | 22 | 92,4 % | 88,4 % | 80,4 % | 66,1 % | 58,6 % | a | kiwi (22), watt (22), jojo (21), swap (21), taxa (21) |
| 5 | 2313 | 2394 | 12,08 | 12 | 21 | 93,2 % | 87,2 % | 81,0 % | 65,5 % | 57,7 % | a | twist (21), anexe (20), bixin (20), erwin (20), exces (20) |
| 6 | 3016 | 3092 | 11,38 | 12 | 21 | 91,5 % | 85,3 % | 76,9 % | 60,1 % | 50,0 % | a | ottawa (21), quasar (21), quebec (21), squatt (21), dioxid (20) |
| 7 | 3743 | 3837 | 10,96 | 11 | 20 | 90,1 % | 83,5 % | 75,0 % | 54,9 % | 44,3 % | a | aquavit (20), exegeze (20), twitter (20), browser (19), exekuce (19) |
| 8 | 3613 | 3685 | 10,60 | 11 | 20 | 89,0 % | 81,3 % | 73,4 % | 51,0 % | 39,6 % | a | aqualung (20), freeware (20), teletext (20), urquhart (20), download (19) |
| 9 | 2967 | 3012 | 10,30 | 10 | 19 | 87,0 % | 80,0 % | 70,4 % | 46,9 % | 35,7 % | a | excelence (19), exercicie (19), hollywood (19), kajakářka (19), krajkářka (19) |
| 10 | 2175 | 2206 | 9,92 | 10 | 17 | 85,3 % | 77,1 % | 66,5 % | 43,0 % | 32,3 % | a | axikoložka (17), axiomatika (17), extratřída (17), extroverze (17), jacquelina (17) |
| 11 | 1598 | 1609 | 9,71 | 10 | 17 | 83,3 % | 74,5 % | 63,9 % | 40,4 % | 30,9 % | a | antioxidant (17), botswaňanka (17), exteriorita (17), lexikologie (17), oxaloacetát (17) |
| 12 | 981 | 990 | 9,61 | 10 | 17 | 85,8 % | 76,1 % | 64,7 % | 39,7 % | 28,4 % | a | cytotoxicita (17), wordprocesor (17), alexandreida (16), excentricita (16), falklanďanka (16) |
| 13 | 647 | 650 | 9,24 | 9 | 17 | 84,1 % | 73,0 % | 58,7 % | 36,9 % | 23,0 % | a | kanthaxanthin (17), dibenzodioxin (16), hydroxypropyl (16), reengineering (16), autosexualita (15) |
| 14 | 392 | 392 | 8,76 | 9 | 16 | 79,1 % | 67,9 % | 53,1 % | 30,1 % | 20,4 % | a | ekotoxikologie (16), extenzionalita (15), kilowatthodina (15), fenoloxigenáza (14), fotoreportérka (14) |
| 15 | 203 | 205 | 8,49 | 9 | 16 | 74,9 % | 67,0 % | 53,7 % | 24,1 % | 12,3 % | a | antidarwinistka (16), hydroxidchlorid (15), altsaxofonistka (14), austromarxistka (14), hydrogenxenonan (14) |

Nejtěžší slova celkově: ex (22), kiwi (22), wan (22), watt (22), web (22), box (21), fax (21), fix (21), jojo (21), mix (21), oj (21), ottawa (21), quasar (21), quebec (21), sex (21), squatt (21), swap (21), taxa (21), text (21), twist (21)

### hrubos_nouns · diakritika=merged,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,50 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oj (3), um (3), ex (2), úl (2), aš (1) |
| 3 | 311 | 340 | 5,68 | 6 | 11 | 40,5 % | 28,6 % | 17,7 % | 2,6 % | 0,0 % | r | jih (11), mix (11), moc/moč (11), suť (11), tep (11) |
| 4 | 1084 | 1140 | 4,55 | 5 | 10 | 18,7 % | 8,3 % | 2,7 % | 0,0 % | 0,0 % | s | fixa (10), gema (10), mela (10), póza (10), veta/věta (10) |
| 5 | 2313 | 2394 | 3,72 | 4 | 11 | 7,1 % | 2,3 % | 0,4 % | 0,0 % | 0,0 % | a | soška (11), pepka (10), vodka (10), vázka/vážka (10), mamka (9) |
| 6 | 3016 | 3092 | 2,69 | 3 | 7 | 0,1 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | maxima (7), mřenka (7), zásoba (7), žvejka (7), blůzka (6) |
| 7 | 3743 | 3837 | 2,16 | 2 | 7 | 0,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bumážka (7), bábovka (7), běhavka (7), jahůdka (7), mayovka (7) |
| 8 | 3613 | 3685 | 1,52 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dozdívka (5), fajnovka (5), hantýrka (5), hostinka (5), jihlávka (5) |
| 9 | 2967 | 3012 | 1,01 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | brynzárna (4), dmuchavka (4), hluchavka (4), husopaska (4), putifarka (4) |
| 10 | 2175 | 2206 | 0,66 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | burunďanka (3), hydroponie (3), imprinting (3), morušovník (3), pittsburgh (3) |
| 11 | 1598 | 1609 | 0,42 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), sedmdesátka (3), trojplošník (3), windsurfing (3), botulotoxin (2) |
| 12 | 981 | 990 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | butylchlorid (2), dolnoplošník (2), glycyrrhizin (2), hornoplošník (2), hydrochlorid (2) |
| 13 | 647 | 650 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxypropyl (2), hysterektomie (2), imunoglobulin (2), antidepresiva (1), benzylchlorid (1) |
| 14 | 392 | 392 | 0,13 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hypokoristikon (2), badmintonistka (1), benzoylchlorid (1), benzylcelulóza (1), biopsychologie (1) |
| 15 | 203 | 205 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), biometeorologie (1), elektroprodukce (1), etnomuzikologie (1) |

Nejtěžší slova celkově: jih (11), mix (11), moc/moč (11), soška (11), suť (11), tep (11), typ (11), šot (11), žok (11), fix (10), fixa (10), gag (10), gema (10), lev (10), lup (10), mela (10), mop (10), nůž (10), pepka (10), póza (10)

### hrubos_nouns · diakritika=merged,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9, 10.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,50 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oj (3), um (3), ex (2), úl (2), aš (1) |
| 11 | 1598 | 1609 | 0,43 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), sedmdesátka (3), trojplošník (3), windsurfing (3), bicyklistka (2) |
| 12 | 981 | 990 | 0,25 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | butylchlorid (2), dolnoplošník (2), glycyrrhizin (2), hornoplošník (2), hydrochlorid (2) |
| 13 | 647 | 650 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxypropyl (2), hysterektomie (2), imunoglobulin (2), antidepresiva (1), benzylchlorid (1) |
| 14 | 392 | 392 | 0,13 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hypokoristikon (2), badmintonistka (1), benzoylchlorid (1), benzylcelulóza (1), biopsychologie (1) |
| 15 | 203 | 205 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), biometeorologie (1), elektroprodukce (1), etnomuzikologie (1) |

Nejtěžší slova celkově: dvouplošník (3), oj (3), sedmdesátka (3), trojplošník (3), um (3), windsurfing (3), bicyklistka (2), botulotoxin (2), butylchlorid (2), chlorodusík (2), chlorofylin (2), chlorovodík (2), chytristika (2), citronovník (2), dekonvoluce (2), dobrodružka (2), dolnoplošník (2), domýšlivost (2), dvojplošník (2), dysprozodie (2)

### hrubos_nouns · diakritika=merged,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,50 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oj (3), um (3), ex (2), úl (2), aš (1) |
| 3 | 334 | 364 | 6,07 | 6 | 14 | 46,1 % | 32,9 % | 21,0 % | 4,5 % | 2,1 % | a | mix (14), vaz (13), šik (13), gag (12), jih (12) |
| 4 | 1118 | 1175 | 4,44 | 4 | 12 | 17,0 % | 7,4 % | 2,9 % | 0,3 % | 0,1 % | a | kuna (12), fuga (11), mříž (11), chůva (10), džíp (10) |
| 5 | 2377 | 2458 | 3,73 | 4 | 11 | 7,7 % | 2,8 % | 0,9 % | 0,0 % | 0,0 % | a | soška (11), holka (10), pepka (10), pumpa (10), vázka/vážka (10) |
| 6 | 3019 | 3094 | 2,68 | 3 | 8 | 0,7 % | 0,2 % | 0,0 % | 0,0 % | 0,0 % | a | setina (8), shybka (8), svěrka (8), třtina (8), upínka (8) |
| 7 | 3769 | 3863 | 2,17 | 2 | 8 | 0,6 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | šípatka (8), bumážka (7), bábovka (7), jahůdka (7), ježatka (7) |
| 8 | 3619 | 3691 | 1,53 | 1 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | poptávka (6), chajdička (5), dmuchavka (5), dozdívka (5), fajnovka (5) |
| 9 | 2917 | 2962 | 0,99 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bylinářka (4), honovačka (4), husopaska (4), mikrovolt (4), pošetilka (4) |
| 10 | 2168 | 2199 | 0,65 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bohoslužba (3), citrusářka (3), hydroponie (3), imprinting (3), miliontina/milióntina (3) |
| 11 | 1564 | 1575 | 0,40 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), trojplošník (3), windsurfing (3), botulotoxin (2), butylchlorid (2) |
| 12 | 960 | 968 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dolnoplošník (2), glycyrrhizin (2), hornoplošník (2), kyberkultura (2), mnohoplošník (2) |
| 13 | 639 | 642 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxypropyl (2), hysterektomie (2), imunoglobulin (2), antidepresiva (1), benzoylchlorid (1) |
| 14 | 389 | 390 | 0,12 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxidchlorid (2), hypokoristikon (2), badmintonistka (1), benzylcelulóza (1), demultiplexing (1) |
| 15 | 170 | 171 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), biometeorologie (1), elektroprodukce (1), etnomuzikologie (1) |

Nejtěžší slova celkově: mix (14), vaz (13), šik (13), gag (12), jih (12), kuna (12), nůž (12), tep (12), fix (11), fuga (11), krk (11), luh (11), mech/měch (11), mříž (11), pach (11), soška (11), vích (11), yin (11), zoe (11), chůva (10)

Pořadí tipů u 5 nejtěžších:

- **mix** (14 chyb): `a- o- e- i+ t- p- l- r- c- d- n- f- ch- h- k- m+ x+`
- **vaz** (13 chyb): `a+ r- s- l- d- h- m- n- f- k- b- c- ch- g- v+ z+`
- **šik** (13 chyb): `a- o- e- i+ t- p- l- r- c- d- n- f- ch- h- k+ s+`
- **gag** (12 chyb): `a+ r- s- l- d- h- m- n- f- k- b- c- ch- g+`
- **jih** (12 chyb): `a- o- e- i+ t- p- l- r- c- d- n- f- ch- h+ j+`

### hrubos_nouns · diakritika=merged,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 14,38 | 13,5 | 23 | 87,5 % | 87,5 % | 75,0 % | 75,0 % | 75,0 % | a | ex (23), oj (21), fa (20), um (14), úd (13) |
| 3 | 334 | 364 | 12,97 | 13 | 23 | 91,0 % | 84,4 % | 78,4 % | 65,3 % | 59,3 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 1118 | 1175 | 12,23 | 12 | 23 | 87,2 % | 80,8 % | 77,2 % | 65,7 % | 54,5 % | a | kiwi (23), watt (23), swap (22), taxa (22), text (22) |
| 5 | 2377 | 2458 | 11,83 | 12 | 22 | 85,1 % | 80,2 % | 75,4 % | 62,1 % | 54,5 % | a | twist (22), anexe (21), bixin (21), chinin (21), chochol (21) |
| 6 | 3019 | 3094 | 10,94 | 11 | 22 | 83,0 % | 78,2 % | 71,7 % | 54,3 % | 44,9 % | a | ottawa (22), quasar (22), quebec (22), squatt (22), dioxid (21) |
| 7 | 3769 | 3863 | 10,59 | 11 | 21 | 83,2 % | 76,0 % | 66,8 % | 50,7 % | 41,3 % | a | aquavit (21), exegeze (21), twitter (21), browser (20), exekuce (20) |
| 8 | 3619 | 3691 | 10,17 | 10 | 21 | 81,2 % | 71,8 % | 63,4 % | 45,3 % | 36,2 % | a | aqualung (21), freeware (21), teletext (21), urquhart (21), download (20) |
| 9 | 2917 | 2962 | 9,88 | 10 | 20 | 78,6 % | 71,2 % | 62,2 % | 42,0 % | 33,7 % | a | excelence (20), exercicie (20), hollywood (20), rwanďanka (20), shareware (20) |
| 10 | 2168 | 2199 | 9,58 | 9 | 18 | 77,2 % | 68,8 % | 58,9 % | 40,3 % | 33,0 % | a | axikoložka (18), axiomatika (18), extratřída (18), extroverze (18), jacquelina (18) |
| 11 | 1564 | 1575 | 9,43 | 9 | 18 | 75,8 % | 67,1 % | 57,0 % | 40,7 % | 33,7 % | a | antioxidant (18), botswaňanka (18), exteriorita (18), lexikologie (18), oxaloacetát (18) |
| 12 | 960 | 968 | 9,37 | 9 | 18 | 77,5 % | 67,7 % | 57,5 % | 40,5 % | 32,5 % | a | cytotoxicita (18), wordprocesor (18), alexandreida (17), excentricita (17), lexikalizace (17) |
| 13 | 639 | 642 | 9,11 | 9 | 18 | 75,9 % | 64,6 % | 54,3 % | 41,0 % | 28,5 % | a | kanthaxanthin (18), dibenzodioxin (17), hydroxypropyl (17), antichartistka (16), autosexualita (16) |
| 14 | 389 | 390 | 8,85 | 9 | 17 | 73,5 % | 62,7 % | 51,9 % | 36,5 % | 28,5 % | a | ekotoxikologie (17), charakteristika (16), chloroplatnatan (16), extenzionalita (16), hydroxidchlorid (16) |
| 15 | 170 | 171 | 8,09 | 8 | 17 | 65,9 % | 54,7 % | 48,8 % | 25,9 % | 14,7 % | a | antidarwinistka (17), altsaxofonistka (15), austromarxistka (15), hydrogenxenonan (15), heterosexualita (14) |

Nejtěžší slova celkově: ex (23), kiwi (23), wan (23), watt (23), web (23), box (22), fax (22), fix (22), mix (22), ottawa (22), quasar (22), quebec (22), sex (22), squatt (22), swap (22), taxa (22), text (22), twist (22), achát (21), afix (21)

### hrubos_nouns · diakritika=merged,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 6,12 | 6,5 | 10 | 50,0 % | 37,5 % | 25,0 % | 0,0 % | 0,0 % | a | ex (10), aš (9), ar (8), oj (7), um (6) |
| 3 | 334 | 364 | 12,58 | 13 | 23 | 85,6 % | 82,0 % | 76,0 % | 65,3 % | 59,3 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 1118 | 1175 | 11,91 | 12 | 23 | 86,9 % | 81,2 % | 73,7 % | 60,6 % | 53,0 % | a | kiwi (23), watt (23), jojo (22), swap (22), taxa (22) |
| 5 | 2377 | 2458 | 11,66 | 12 | 22 | 86,7 % | 82,0 % | 75,3 % | 60,5 % | 52,3 % | a | twist (22), agama (21), agáta (21), anexe (21), bixin (21) |
| 6 | 3019 | 3094 | 10,90 | 11 | 22 | 82,2 % | 76,9 % | 70,9 % | 53,6 % | 44,9 % | a | ottawa (22), quasar (22), quebec (22), squatt (22), dioxid (21) |
| 7 | 3769 | 3863 | 10,57 | 11 | 21 | 82,6 % | 75,0 % | 66,5 % | 50,7 % | 41,3 % | a | aquavit (21), exegeze (21), twitter (21), browser (20), exekuce (20) |
| 8 | 3619 | 3691 | 10,15 | 10 | 21 | 79,4 % | 71,1 % | 63,4 % | 45,3 % | 36,2 % | a | aqualung (21), freeware (21), teletext (21), urquhart (21), download (20) |
| 9 | 2917 | 2962 | 9,84 | 10 | 20 | 78,9 % | 69,8 % | 60,7 % | 42,1 % | 33,7 % | a | excelence (20), exercicie (20), hollywood (20), rwanďanka (20), shareware (20) |
| 10 | 2168 | 2199 | 9,55 | 9 | 18 | 76,4 % | 67,6 % | 58,7 % | 40,8 % | 33,5 % | a | axikoložka (18), axiomatika (18), extratřída (18), extroverze (18), jacquelina (18) |
| 11 | 1564 | 1575 | 9,35 | 9 | 18 | 76,8 % | 67,7 % | 57,4 % | 38,7 % | 30,3 % | a | antioxidant (18), botswaňanka (18), exteriorita (18), lexikologie (18), oxaloacetát (18) |
| 12 | 960 | 968 | 9,12 | 9 | 18 | 74,9 % | 66,9 % | 58,5 % | 36,7 % | 26,4 % | a | cytotoxicita (18), wordprocesor (18), alexandreida (17), excentricita (17), lexikalizace (17) |
| 13 | 639 | 642 | 8,86 | 9 | 18 | 75,6 % | 67,9 % | 55,7 % | 31,0 % | 22,2 % | a | kanthaxanthin (18), dibenzodioxin (17), hydroxypropyl (17), autosexualita (16), cornwallština (16) |
| 14 | 389 | 390 | 8,71 | 9 | 16 | 72,8 % | 64,5 % | 53,2 % | 34,4 % | 22,9 % | a | ekotoxikologie (16), kilowatthodina (16), charakteristika (15), chloroplatnatan (15), extenzionalita (15) |
| 15 | 170 | 171 | 7,72 | 8 | 16 | 66,5 % | 52,4 % | 41,2 % | 20,0 % | 10,6 % | a | antidarwinistka (16), elektropřípojka (14), altsaxofonistka (13), austromarxistka (13), hydrogenxenonan (13) |

Nejtěžší slova celkově: kiwi (23), wan (23), watt (23), web (23), box (22), fax (22), fix (22), gag (22), jojo (22), mix (22), ottawa (22), quasar (22), quebec (22), sex (22), squatt (22), swap (22), taxa (22), text (22), twist (22), afix (21)

### hrubos_nouns · diakritika=merged,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 14,62 | 14 | 23 | 87,5 % | 87,5 % | 87,5 % | 62,5 % | 62,5 % | a | ex (23), oj (21), fa (20), um (15), úd (13) |
| 3 | 334 | 364 | 13,42 | 13 | 23 | 93,7 % | 90,4 % | 85,9 % | 69,5 % | 63,8 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 1118 | 1175 | 12,69 | 13 | 23 | 92,7 % | 88,7 % | 81,0 % | 66,7 % | 59,9 % | a | kiwi (23), watt (23), swap (22), taxa (22), text (22) |
| 5 | 2377 | 2458 | 12,35 | 12 | 22 | 93,4 % | 87,6 % | 79,2 % | 66,2 % | 58,9 % | a | twist (22), anexe (21), bixin (21), chinin (21), chochol (21) |
| 6 | 3019 | 3094 | 11,50 | 12 | 22 | 91,5 % | 82,7 % | 75,0 % | 60,1 % | 50,1 % | a | ottawa (22), quasar (22), quebec (22), squatt (22), dioxid (21) |
| 7 | 3769 | 3863 | 11,15 | 11 | 21 | 89,7 % | 82,4 % | 75,6 % | 55,2 % | 44,7 % | a | aquavit (21), exegeze (21), twitter (21), browser (20), exekuce (20) |
| 8 | 3619 | 3691 | 10,79 | 11 | 21 | 88,7 % | 81,4 % | 73,3 % | 51,1 % | 39,7 % | a | aqualung (21), freeware (21), teletext (21), urquhart (21), download (20) |
| 9 | 2917 | 2962 | 10,42 | 10 | 20 | 86,8 % | 79,4 % | 69,8 % | 46,0 % | 35,7 % | a | excelence (20), exercicie (20), hollywood (20), rwanďanka (20), shareware (20) |
| 10 | 2168 | 2199 | 10,10 | 10 | 18 | 85,1 % | 77,2 % | 66,4 % | 43,3 % | 33,9 % | a | axikoložka (18), axiomatika (18), extratřída (18), extroverze (18), jacquelina (18) |
| 11 | 1564 | 1575 | 9,86 | 10 | 18 | 82,9 % | 74,0 % | 63,2 % | 41,0 % | 33,7 % | a | antioxidant (18), botswaňanka (18), exteriorita (18), lexikologie (18), oxaloacetát (18) |
| 12 | 960 | 968 | 9,81 | 10 | 18 | 85,3 % | 75,6 % | 64,4 % | 42,3 % | 32,6 % | a | cytotoxicita (18), wordprocesor (18), alexandreida (17), excentricita (17), lexikalizace (17) |
| 13 | 639 | 642 | 9,49 | 9 | 18 | 84,0 % | 72,6 % | 59,2 % | 41,8 % | 28,6 % | a | kanthaxanthin (18), dibenzodioxin (17), hydroxypropyl (17), antichartistka (16), autosexualita (16) |
| 14 | 389 | 390 | 9,15 | 9 | 17 | 78,7 % | 67,9 % | 54,8 % | 36,5 % | 28,3 % | a | ekotoxikologie (17), charakteristika (16), chloroplatnatan (16), extenzionalita (16), hydroxidchlorid (16) |
| 15 | 170 | 171 | 8,41 | 8,5 | 17 | 70,6 % | 62,9 % | 50,0 % | 25,9 % | 14,7 % | a | antidarwinistka (17), altsaxofonistka (15), austromarxistka (15), hydrogenxenonan (15), heterosexualita (14) |

Nejtěžší slova celkově: ex (23), kiwi (23), wan (23), watt (23), web (23), box (22), fax (22), fix (22), mix (22), ottawa (22), quasar (22), quebec (22), sex (22), squatt (22), swap (22), taxa (22), text (22), twist (22), achát (21), afix (21)

### hrubos_nouns · diakritika=merged,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,50 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oj (3), um (3), ex (2), úl (2), aš (1) |
| 3 | 334 | 364 | 5,86 | 6 | 12 | 41,9 % | 29,9 % | 19,8 % | 5,1 % | 1,2 % | r | jih (12), tep (12), šos (12), šot (12), chov (11) |
| 4 | 1118 | 1175 | 4,66 | 5 | 11 | 20,7 % | 9,9 % | 3,6 % | 0,3 % | 0,0 % | s | fixa (11), póza (11), župa (11), fuga (10), gema (10) |
| 5 | 2377 | 2458 | 3,80 | 4 | 11 | 8,8 % | 2,3 % | 0,6 % | 0,0 % | 0,0 % | a | soška (11), holka (10), pepka (10), vázka/vážka (10), chůdka (9) |
| 6 | 3019 | 3094 | 2,69 | 3 | 7 | 0,6 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chrupka (7), hodina (7), macecha (7), maxima (7), mýtina (7) |
| 7 | 3769 | 3863 | 2,19 | 2 | 7 | 0,5 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bumážka (7), bábovka (7), běhavka (7), jahůdka (7), levačka (7) |
| 8 | 3619 | 3691 | 1,58 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chajdička (5), dmuchavka (5), dozdívka (5), esesačka (5), fajnovka (5) |
| 9 | 2917 | 2962 | 1,00 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bylinářka (4), husopaska (4), puritánka (4), putifarka (4), rozprávka (4) |
| 10 | 2168 | 2199 | 0,66 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bohoslužba (3), citrusářka (3), hydroponie (3), imprinting (3), miliontina/milióntina (3) |
| 11 | 1564 | 1575 | 0,41 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), trojplošník (3), windsurfing (3), botulotoxin (2), butylchlorid (2) |
| 12 | 960 | 968 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dolnoplošník (2), glycyrrhizin (2), hornoplošník (2), kyberkultura (2), mnohoplošník (2) |
| 13 | 639 | 642 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxypropyl (2), hysterektomie (2), imunoglobulin (2), antidepresiva (1), benzoylchlorid (1) |
| 14 | 389 | 390 | 0,12 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxidchlorid (2), hypokoristikon (2), badmintonistka (1), benzylcelulóza (1), demultiplexing (1) |
| 15 | 170 | 171 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), biometeorologie (1), elektroprodukce (1), etnomuzikologie (1) |

Nejtěžší slova celkově: jih (12), tep (12), šos (12), šot (12), chov (11), fixa (11), gag (11), mix (11), mop (11), pop (11), pot (11), puch (11), póza (11), soška (11), suť (11), typ (11), tón (11), vích (11), věk (11), žok (11)

### hrubos_nouns · diakritika=merged,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9, 10.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,50 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | oj (3), um (3), ex (2), úl (2), aš (1) |
| 11 | 1564 | 1575 | 0,41 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dvouplošník (3), trojplošník (3), windsurfing (3), botulotoxin (2), butylchlorid (2) |
| 12 | 960 | 968 | 0,24 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dolnoplošník (2), glycyrrhizin (2), hornoplošník (2), kyberkultura (2), mnohoplošník (2) |
| 13 | 639 | 642 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxypropyl (2), hysterektomie (2), imunoglobulin (2), antidepresiva (1), benzoylchlorid (1) |
| 14 | 389 | 390 | 0,12 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hydroxidchlorid (2), hypokoristikon (2), badmintonistka (1), benzylcelulóza (1), demultiplexing (1) |
| 15 | 170 | 171 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | antropoekoložka (1), biogerontologie (1), biometeorologie (1), elektroprodukce (1), etnomuzikologie (1) |

Nejtěžší slova celkově: dvouplošník (3), oj (3), trojplošník (3), um (3), windsurfing (3), botulotoxin (2), butylchlorid (2), citronovník (2), dekonvoluce (2), dobrodružka (2), dolnoplošník (2), domýšlivost (2), dvojplošník (2), ex (2), fluorovodík (2), fotomodelka (2), futurologie (2), futuroložka (2), glycyrrhizin (2), gnozeologie (2)

### common_nouns · diakritika=separate,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (4), ex (3), du (2), op (2), um (2) |
| 3 | 234 | 234 | 5,88 | 6 | 16 | 40,2 % | 28,2 % | 20,9 % | 8,5 % | 6,0 % | o | tyč (16), věž (15), šéf (15), síť (14), věc (14) |
| 4 | 618 | 618 | 4,36 | 4 | 12 | 17,5 % | 9,5 % | 5,3 % | 0,8 % | 0,2 % | a | číča (12), déšť (11), jóga (11), mříž (11), píča (11) |
| 5 | 1033 | 1033 | 3,41 | 3 | 10 | 6,5 % | 2,4 % | 1,1 % | 0,0 % | 0,0 % | a | sigma (10), sázka (10), tříšť (10), špunt (10), chlup (9) |
| 6 | 991 | 991 | 2,46 | 2 | 8 | 1,9 % | 0,3 % | 0,0 % | 0,0 % | 0,0 % | a | přítěž (8), soutěž (8), výmysl (8), bonbón (7), byznys (7) |
| 7 | 875 | 875 | 1,75 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), výsměch (6), brigáda (5), družice (5), dětství (5) |
| 8 | 571 | 571 | 1,26 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | strážník (5), tvářička (5), umělkyně (5), zrádkyně (5), domovník (4) |
| 9 | 347 | 347 | 0,81 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | prázdniny (3), předtucha (3), rychlovka (3), strážkyně (3), ultimátum (3) |
| 10 | 191 | 191 | 0,64 | 0 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | návštěvník (5), chloroform (4), informátor (3), ministryně (3), východisko (3) |
| 11 | 71 | 71 | 0,35 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), komunikátor (2), kondicionér (2), koordinátor (2), kriminálník (2) |
| 12 | 33 | 33 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), naslouchátko (1), poddůstojník (1), podplukovník (1), přitažlivost (1) |
| 13 | 14 | 14 | 0,21 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), prostředníček (1), viceprezident (1), antidepresiva (0), francouzština (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: tyč (16), věž (15), šéf (15), síť (14), věc (14), síň (13), tác (13), tón (13), zář (13), byt (12), sun (12), záď (12), číča (12), řev (12), řiť (12), bus (11), déšť (11), fén (11), jóga (11), míč (11)

Pořadí tipů u 5 nejtěžších:

- **tyč** (16 chyb): `o- e- a- k- i- r- d- l- p- m- b- n- á- s- v- f- t+ y+ č+`
- **věž** (15 chyb): `o- e- a- k- i- r- d- l- p- m- b- n- á- s- v+ ě+ c- ž+`
- **šéf** (15 chyb): `o- e- a- k- i- r- d- l- p- m- b- n- á- s- v- f+ é+ š+`
- **síť** (14 chyb): `o- e- a- k- i- r- d- l- p- m- b- n- á- s+ í+ ň- ť+`
- **věc** (14 chyb): `o- e- a- k- i- r- d- l- p- m- b- n- á- s- v+ ě+ c+`

### common_nouns · diakritika=separate,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 18,22 | 14 | 33 | 77,8 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | úl (33), ex (32), oj (27), fa (26), du (14) |
| 3 | 234 | 234 | 17,57 | 16 | 37 | 93,2 % | 88,9 % | 85,5 % | 74,8 % | 71,4 % | a | loď (37), píď (37), zeď (37), záď (37), wan (36) |
| 4 | 618 | 618 | 16,88 | 16 | 36 | 92,2 % | 87,5 % | 84,0 % | 75,9 % | 72,7 % | a | kiwi (36), méďa (36), příď (36), jóga (34), kóje (34) |
| 5 | 1033 | 1033 | 16,40 | 15 | 36 | 91,3 % | 87,8 % | 85,1 % | 77,9 % | 73,3 % | a | tweet (36), loďka (35), twist (35), kanón (34), swing (34) |
| 6 | 991 | 991 | 15,67 | 15 | 34 | 91,6 % | 87,7 % | 84,3 % | 75,5 % | 70,0 % | a | bonbón (34), newton (34), tvrďák (34), milión (33), balkón (32) |
| 7 | 875 | 875 | 15,21 | 14 | 34 | 91,0 % | 88,5 % | 83,3 % | 72,7 % | 68,2 % | a | loďstvo (34), tequila (34), twitter (34), blonďák (33), western (33) |
| 8 | 571 | 571 | 14,65 | 14 | 34 | 90,5 % | 88,1 % | 81,3 % | 69,4 % | 64,4 % | a | náklaďák (34), hardware (33), obchoďák (33), broadway (32), browning (32) |
| 9 | 347 | 347 | 13,90 | 13 | 33 | 93,1 % | 84,7 % | 78,1 % | 68,3 % | 62,0 % | a | hollywood (33), projížďka (31), křesťanka (30), excelence (29), protiútok (28) |
| 10 | 191 | 191 | 13,77 | 13 | 31 | 89,0 % | 83,2 % | 77,5 % | 62,3 % | 57,1 % | a | vzducholoď (31), washington (30), pojišťovna (28), puberťačka (28), hospodyňka (27) |
| 11 | 71 | 71 | 14,06 | 14 | 32 | 85,9 % | 77,5 % | 73,2 % | 63,4 % | 60,6 % | a | quarterback (32), mimozemšťan (28), křesťanství (27), toxikologie (26), trojúhelník (24) |
| 12 | 33 | 33 | 13,42 | 13 | 24 | 84,8 % | 75,8 % | 72,7 % | 63,6 % | 60,6 % | a | heterosexuál (24), poddůstojník (23), severovýchod (23), přitažlivost (20), identifikace (19) |
| 13 | 14 | 14 | 12,36 | 12 | 23 | 78,6 % | 78,6 % | 78,6 % | 57,1 % | 50,0 % | a | homosexualita (23), francouzština (17), ošetřovatelka (17), profesionálka (16), velvyslankyně (16) |
| 14 | 6 | 6 | 11,33 | 11,5 | 16 | 83,3 % | 83,3 % | 83,3 % | 50,0 % | 50,0 % | a | vyšetřovatelka (16), dělostřelectvo (15), představenstvo (13), roztleskávačka (10), spolupracovník (9) |
| 15 | 1 | 1 | 8,00 | 8 | 8 | 100,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (8) |

Nejtěžší slova celkově: loď (37), píď (37), zeď (37), záď (37), kiwi (36), méďa (36), příď (36), tweet (36), wan (36), web (36), fór (35), gól (35), kód (35), loďka (35), mód (35), pól (35), twist (35), tón (35), bonbón (34), jóga (34)

### common_nouns · diakritika=separate,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 6,56 | 7 | 11 | 55,6 % | 44,4 % | 33,3 % | 11,1 % | 0,0 % | a | úl (11), ex (10), ar (9), op (8), um (7) |
| 3 | 234 | 234 | 16,73 | 15 | 36 | 88,9 % | 86,3 % | 82,1 % | 73,9 % | 70,1 % | o | síť (36), řiť (36), wan (35), web (35), daň (34) |
| 4 | 618 | 618 | 16,46 | 16 | 37 | 92,2 % | 87,7 % | 82,7 % | 75,6 % | 70,2 % | a | kiwi (37), méďa (35), příď (35), dlaň (34), dřeň (34) |
| 5 | 1033 | 1033 | 16,14 | 15 | 36 | 90,8 % | 88,3 % | 84,7 % | 76,3 % | 71,2 % | a | tweet (36), loďka (35), twist (35), kanón (34), swing (34) |
| 6 | 991 | 991 | 15,62 | 15 | 34 | 90,8 % | 87,7 % | 84,3 % | 74,1 % | 71,0 % | a | newton (34), tvrďák (34), absťák (32), kampaň (32), parťák (32) |
| 7 | 875 | 875 | 15,19 | 15 | 34 | 91,0 % | 88,1 % | 84,2 % | 72,7 % | 68,0 % | a | loďstvo (34), tequila (34), blonďák (33), ďáblice (33), maratón (32) |
| 8 | 571 | 571 | 14,56 | 14 | 33 | 91,8 % | 87,9 % | 81,1 % | 70,1 % | 64,6 % | a | diagnóza (33), důsledek (33), prognóza (32), pochodeň (31), průstřel (31) |
| 9 | 347 | 347 | 13,70 | 13 | 32 | 89,9 % | 85,0 % | 79,3 % | 68,3 % | 61,4 % | a | křesťanka (32), hollywood (30), protiútok (30), projížďka (29), brambůrky (28) |
| 10 | 191 | 191 | 13,51 | 13 | 29 | 87,4 % | 79,1 % | 74,9 % | 63,4 % | 59,2 % | a | hospodyňka (29), vzducholoď (28), východisko (27), washington (26), pojišťovna (25) |
| 11 | 71 | 71 | 12,51 | 12 | 25 | 83,1 % | 76,1 % | 73,2 % | 66,2 % | 53,5 % | e | psycholožka (25), toxikologie (25), quarterback (23), trojúhelník (23), mimozemšťan (22) |
| 12 | 33 | 33 | 11,58 | 12 | 23 | 87,9 % | 81,8 % | 75,8 % | 51,5 % | 51,5 % | e | poddůstojník (23), severovýchod (21), společenství (21), šéfinspektor (20), encyklopedie (18) |
| 13 | 14 | 14 | 10,64 | 13 | 16 | 71,4 % | 64,3 % | 64,3 % | 57,1 % | 57,1 % | a | prostředníček (16), homosexualita (15), obdivovatelka (15), ošetřovatelka (15), profesionálka (15) |
| 14 | 6 | 6 | 9,50 | 9,5 | 14 | 83,3 % | 66,7 % | 66,7 % | 33,3 % | 33,3 % | v | vyšetřovatelka (14), dělostřelectvo (13), roztleskávačka (10), spolupracovník (9), administrativa (7) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: kiwi (37), síť (36), tweet (36), řiť (36), loďka (35), méďa (35), příď (35), twist (35), wan (35), web (35), daň (34), dlaň (34), dřeň (34), hňup (34), kanón (34), kůň (34), loďstvo (34), newton (34), swing (34), síň (34)

### common_nouns · diakritika=separate,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 22,89 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | ex (34), oj (32), fa (31), um (22), du (20) |
| 3 | 234 | 234 | 22,99 | 22 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | loď (37), píď (37), zeď (37), záď (37), wan (36) |
| 4 | 618 | 618 | 21,73 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | kiwi (36), méďa (36), příď (36), choť (34), déšť (34) |
| 5 | 1033 | 1033 | 21,67 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | tweet (36), loďka (35), twist (35), pečeť (34), swing (34) |
| 6 | 991 | 991 | 21,16 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | newton (34), tvrďák (34), absťák (32), kampaň (32), maxima (32) |
| 7 | 875 | 875 | 20,88 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | loďstvo (34), tequila (34), twitter (34), blonďák (33), koťátko (33) |
| 8 | 571 | 571 | 20,13 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,1 % | a | náklaďák (34), hardware (33), obchoďák (33), broadway (32), browning (32) |
| 9 | 347 | 347 | 20,03 | 20 | 33 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,1 % | a | hollywood (33), excelence (31), křesťanka (31), projížďka (31), alexandra (29) |
| 10 | 191 | 191 | 19,50 | 19 | 31 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,4 % | a | vzducholoď (31), washington (30), pojišťovna (29), puberťačka (29), alexandrie (28) |
| 11 | 71 | 71 | 19,39 | 18 | 32 | 100,0 % | 100,0 % | 100,0 % | 98,6 % | 97,2 % | a | quarterback (32), mimozemšťan (29), křesťanství (28), toxikologie (28), trajektorie (26) |
| 12 | 33 | 33 | 19,36 | 19 | 26 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | heterosexuál (26), přitažlivost (25), identifikace (24), poddůstojník (24), přemožitelka (24) |
| 13 | 14 | 14 | 18,21 | 17,5 | 25 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | homosexualita (25), francouzština (22), ošetřovatelka (22), profesionálka (21), zaměstnankyně (19) |
| 14 | 6 | 6 | 17,67 | 18,5 | 21 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | vyšetřovatelka (21), dělostřelectvo (20), představenstvo (20), roztleskávačka (17), administrativa (15) |
| 15 | 1 | 1 | 16,00 | 16 | 16 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezidentka (16) |

Nejtěžší slova celkově: loď (37), píď (37), zeď (37), záď (37), kiwi (36), méďa (36), příď (36), tweet (36), wan (36), web (36), loďka (35), síť (35), twist (35), řiť (35), choť (34), daň (34), déšť (34), ex (34), kůň (34), loďstvo (34)

### common_nouns · diakritika=separate,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (4), ex (3), du (2), op (2), um (2) |
| 3 | 234 | 234 | 6,55 | 6 | 14 | 49,6 % | 38,0 % | 27,8 % | 11,5 % | 6,4 % | ě | nůž (14), fén (13), kůň (13), mág (13), řiť (13) |
| 4 | 618 | 618 | 4,47 | 4 | 11 | 19,4 % | 10,8 % | 5,5 % | 1,0 % | 0,0 % | a | déšť (11), husa (11), mříž (11), píča (11), číča (11) |
| 5 | 1033 | 1033 | 3,49 | 3 | 10 | 6,2 % | 2,2 % | 1,0 % | 0,0 % | 0,0 % | a | sigma (10), tříšť (10), špunt (10), chlup (9), džíny (9) |
| 6 | 991 | 991 | 2,46 | 2 | 8 | 1,4 % | 0,2 % | 0,0 % | 0,0 % | 0,0 % | a | přítěž (8), výmysl (8), byznys (7), hulvát (7), humbuk (7) |
| 7 | 875 | 875 | 1,76 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), výsměch (6), brigáda (5), družice (5), dětství (5) |
| 8 | 571 | 571 | 1,25 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | strážník (5), umělkyně (5), zrádkyně (5), jízdenka (4), kluziště (4) |
| 9 | 347 | 347 | 0,80 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | prázdniny (3), předtucha (3), strážkyně (3), ultimátum (3), vyzvánění (3) |
| 10 | 191 | 191 | 0,66 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | návštěvník (3), průzkumník (3), příslušník (3), zástupkyně (3), alchymista (2) |
| 11 | 71 | 71 | 0,35 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), komunikátor (2), kondicionér (2), koordinátor (2), kriminálník (2) |
| 12 | 33 | 33 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), naslouchátko (1), poddůstojník (1), podplukovník (1), přitažlivost (1) |
| 13 | 14 | 14 | 0,21 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), prostředníček (1), viceprezident (1), antidepresiva (0), francouzština (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: nůž (14), fén (13), kůň (13), mág (13), řiť (13), šéf (13), býk (12), dík (12), kód (12), sex (12), sir (12), síť (12), tyč (12), tón (12), řád (12), byt (11), déšť (11), gól (11), husa (11), míč (11)

### common_nouns · diakritika=separate,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (4), ex (3), du (2), op (2), um (2) |
| 10 | 191 | 191 | 0,60 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | návštěvník (3), průzkumník (3), příslušník (3), zástupkyně (3), alchymista (2) |
| 11 | 71 | 71 | 0,35 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), komunikátor (2), kondicionér (2), koordinátor (2), kriminálník (2) |
| 12 | 33 | 33 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), naslouchátko (1), poddůstojník (1), podplukovník (1), přitažlivost (1) |
| 13 | 14 | 14 | 0,21 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), prostředníček (1), viceprezident (1), antidepresiva (0), francouzština (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: úl (4), ex (3), návštěvník (3), průzkumník (3), příslušník (3), zástupkyně (3), alchymista (2), angličanka (2), angličtina (2), arcibiskup (2), disciplína (2), dobrovolník (2), du (2), iniciativa (2), instalatér (2), komunikátor (2), komunismus (2), kondicionér (2), koordinátor (2), kriminálka (2)

### common_nouns · diakritika=separate,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (4), ex (3), du (2), op (2), um (2) |
| 3 | 251 | 251 | 6,09 | 6 | 15 | 43,0 % | 33,1 % | 23,9 % | 10,0 % | 6,8 % | o | myš (15), nůž (15), mys (14), býk (13), kůň (13) |
| 4 | 633 | 633 | 4,39 | 4 | 13 | 17,9 % | 10,0 % | 6,0 % | 1,3 % | 0,5 % | a | číča (13), husa (12), zvěř (12), jóga (11), mříž (11) |
| 5 | 1059 | 1059 | 3,41 | 3 | 11 | 5,9 % | 2,1 % | 0,9 % | 0,1 % | 0,0 % | a | plášť (11), břímě (10), sázka (10), hudba (9), němka (9) |
| 6 | 978 | 978 | 2,44 | 2 | 8 | 1,7 % | 0,3 % | 0,0 % | 0,0 % | 0,0 % | a | dvířka (8), přítěž (8), soutěž (8), bonbón (7), byznys (7) |
| 7 | 859 | 859 | 1,70 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), brigáda (5), družice (5), dětství (5), průmysl (5) |
| 8 | 567 | 567 | 1,24 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | umělkyně (5), zrádkyně (5), domovník (4), kluziště (4), lékárník (4) |
| 9 | 335 | 335 | 0,78 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chemikálie (3), prázdniny (3), strážkyně (3), ultimátum (3), vyzvánění (3) |
| 10 | 186 | 186 | 0,59 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | informátor (3), ministryně (3), návštěvník (3), instruktor (2), kompliment (2) |
| 11 | 70 | 70 | 0,34 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), komunikátor (2), kondicionér (2), koordinátor (2), kriminálník (2) |
| 12 | 27 | 27 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), poddůstojník (1), podplukovník (1), přitažlivost (1), antikoncepce (0) |
| 13 | 13 | 13 | 0,23 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), prostředníček (1), viceprezident (1), antidepresiva (0), francouzština (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: myš (15), nůž (15), mys (14), býk (13), kůň (13), mág (13), věž (13), číča (13), řiť (13), běh (12), fén (12), husa (12), míč (12), sex (12), síť (12), věk (12), zvěř (12), řád (12), šik (12), šéf (12)

Pořadí tipů u 5 nejtěžších:

- **myš** (15 chyb): `o- e- a- r- i- u- á- d- l- t- í- ě- f- k- m+ y+ s- š+`
- **nůž** (15 chyb): `o- e- a- r- i- u- á- d- l- t- í- ě- f- k- m- n+ ů+ ž+`
- **mys** (14 chyb): `o- e- a- r- i- u- á- d- l- t- í- ě- f- k- m+ y+ s+`
- **býk** (13 chyb): `o- e- a- r- i- u- á- d- l- t- í- ě- f- k+ b+ ý+`
- **kůň** (13 chyb): `o- e- a- r- i- u- á- d- l- t- í- ě- f- k+ ň+ ů+`

### common_nouns · diakritika=separate,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 18,44 | 13 | 34 | 77,8 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | úl (34), ex (33), oj (28), fa (27), du (13) |
| 3 | 251 | 251 | 18,16 | 17 | 38 | 93,6 % | 89,6 % | 86,5 % | 76,5 % | 73,3 % | a | loď (38), píď (38), zeď (38), záď (38), wan (37) |
| 4 | 633 | 633 | 17,47 | 17 | 37 | 92,4 % | 87,8 % | 84,4 % | 76,5 % | 69,5 % | a | kiwi (37), méďa (37), příď (37), jóga (35), kóje (35) |
| 5 | 1059 | 1059 | 16,98 | 16 | 37 | 91,5 % | 88,1 % | 85,5 % | 77,8 % | 70,7 % | a | tweet (37), loďka (36), twist (36), kanón (35), swing (35) |
| 6 | 978 | 978 | 16,11 | 15 | 35 | 91,5 % | 87,5 % | 84,0 % | 73,7 % | 69,8 % | a | bonbón (35), newton (35), tvrďák (35), milión (34), balkón (33) |
| 7 | 859 | 859 | 15,70 | 15 | 35 | 90,8 % | 88,2 % | 83,0 % | 75,4 % | 69,2 % | a | loďstvo (35), obchoďák (35), tequila (35), twitter (35), blonďák (34) |
| 8 | 567 | 567 | 15,16 | 14 | 35 | 90,5 % | 87,1 % | 81,7 % | 74,6 % | 68,1 % | a | náklaďák (35), hardware (34), broadway (33), browning (33), firewall (33) |
| 9 | 335 | 335 | 14,59 | 14 | 34 | 92,2 % | 87,8 % | 83,3 % | 68,1 % | 61,2 % | a | hollywood (34), vzducholoď (33), projížďka (32), křesťanka (31), excelence (30) |
| 10 | 186 | 186 | 14,45 | 14 | 31 | 91,9 % | 89,2 % | 82,3 % | 65,1 % | 59,1 % | a | washington (31), pojišťovna (29), puberťačka (29), hospodyňka (28), alexandrie (27) |
| 11 | 70 | 70 | 14,97 | 16 | 33 | 87,1 % | 81,4 % | 77,1 % | 65,7 % | 61,4 % | a | quarterback (33), mimozemšťan (29), křesťanství (28), toxikologie (27), severovýchod (25) |
| 12 | 27 | 27 | 14,00 | 13 | 25 | 88,9 % | 88,9 % | 81,5 % | 66,7 % | 59,3 % | a | heterosexuál (25), poddůstojník (24), přitažlivost (21), identifikace (20), přemožitelka (20) |
| 13 | 13 | 13 | 12,69 | 11 | 24 | 92,3 % | 84,6 % | 84,6 % | 53,8 % | 46,2 % | a | homosexualita (24), francouzština (18), ošetřovatelka (17), profesionálka (17), velvyslankyně (16) |
| 14 | 6 | 6 | 11,17 | 11,5 | 16 | 83,3 % | 83,3 % | 66,7 % | 50,0 % | 50,0 % | a | vyšetřovatelka (16), dělostřelectvo (15), představenstvo (13), roztleskávačka (10), spolupracovník (8) |
| 15 | 1 | 1 | 7,00 | 7 | 7 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (7) |

Nejtěžší slova celkově: loď (38), píď (38), zeď (38), záď (38), kiwi (37), méďa (37), příď (37), tweet (37), wan (37), web (37), fór (36), gól (36), kód (36), loďka (36), mód (36), pól (36), twist (36), tón (36), bonbón (35), choť (35)

### common_nouns · diakritika=separate,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 6,56 | 7 | 11 | 55,6 % | 44,4 % | 33,3 % | 11,1 % | 0,0 % | a | úl (11), ex (10), ar (9), op (8), um (7) |
| 3 | 251 | 251 | 17,23 | 16 | 37 | 89,6 % | 87,3 % | 83,3 % | 72,5 % | 69,7 % | o | wan (37), web (37), choť (36), síť (36), řiť (36) |
| 4 | 633 | 633 | 16,87 | 16 | 38 | 92,4 % | 88,0 % | 83,1 % | 75,5 % | 70,0 % | a | kiwi (38), méďa (36), příď (36), dlaň (35), dřeň (35) |
| 5 | 1059 | 1059 | 16,74 | 15 | 37 | 92,6 % | 89,6 % | 85,2 % | 76,9 % | 71,9 % | a | tweet (37), loďka (36), twist (36), kanón (35), swing (35) |
| 6 | 978 | 978 | 16,02 | 15 | 35 | 90,8 % | 87,5 % | 84,0 % | 73,7 % | 69,8 % | a | newton (35), tvrďák (35), absťák (33), parťák (33), pošťák (33) |
| 7 | 859 | 859 | 15,58 | 15 | 35 | 90,8 % | 88,2 % | 82,4 % | 73,7 % | 68,5 % | a | maratón (35), tequila (35), twitter (35), hypnóza (34), stadión (34) |
| 8 | 567 | 567 | 14,94 | 14 | 34 | 91,7 % | 86,1 % | 81,8 % | 73,4 % | 67,7 % | a | náklaďák (34), štěňátko (34), jehňátko (33), objížďka (32), útočiště (32) |
| 9 | 335 | 335 | 14,23 | 14 | 33 | 89,0 % | 84,5 % | 77,9 % | 66,3 % | 61,8 % | a | křesťanka (33), hollywood (32), protiútok (32), brambůrky (30), důstojník (28) |
| 10 | 186 | 186 | 13,94 | 14 | 28 | 87,1 % | 79,0 % | 75,3 % | 67,7 % | 64,0 % | a | hospodyňka (28), washington (27), pojišťovna (26), puberťačka (26), instalatér (25) |
| 11 | 70 | 70 | 12,91 | 12,5 | 28 | 81,4 % | 77,1 % | 71,4 % | 62,9 % | 54,3 % | e | severovýchod (28), toxikologie (26), quarterback (24), trojúhelník (24), dehydratace (23) |
| 12 | 27 | 27 | 11,26 | 11 | 23 | 81,5 % | 66,7 % | 63,0 % | 55,6 % | 48,1 % | e | poddůstojník (23), společenství (21), šéfinspektor (20), heterosexuál (19), specializace (18) |
| 13 | 13 | 13 | 10,54 | 12 | 16 | 69,2 % | 69,2 % | 69,2 % | 61,5 % | 61,5 % | a | prostředníček (16), homosexualita (15), profesionálka (15), obdivovatelka (14), ošetřovatelka (14) |
| 14 | 6 | 6 | 9,50 | 9,5 | 14 | 83,3 % | 66,7 % | 66,7 % | 33,3 % | 33,3 % | v | vyšetřovatelka (14), dělostřelectvo (13), roztleskávačka (10), spolupracovník (9), administrativa (7) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: kiwi (38), tweet (37), wan (37), web (37), choť (36), loďka (36), méďa (36), příď (36), síť (36), twist (36), řiť (36), daň (35), dlaň (35), dřeň (35), hňup (35), kanón (35), kůň (35), maratón (35), newton (35), swing (35)

### common_nouns · diakritika=separate,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 23,22 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | ex (35), oj (33), fa (32), um (22), du (20) |
| 3 | 251 | 251 | 23,50 | 22 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | loď (38), píď (38), zeď (38), záď (38), wan (37) |
| 4 | 633 | 633 | 22,15 | 21 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | kiwi (37), méďa (37), příď (37), déšť (35), oběť (35) |
| 5 | 1059 | 1059 | 22,10 | 21 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | tweet (37), loďka (36), twist (36), pečeť (35), swing (35) |
| 6 | 978 | 978 | 21,45 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | newton (35), tvrďák (35), absťák (33), kampaň (33), maxima (33) |
| 7 | 859 | 859 | 21,25 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | loďstvo (35), obchoďák (35), tequila (35), twitter (35), blonďák (34) |
| 8 | 567 | 567 | 20,55 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,1 % | a | náklaďák (35), hardware (34), broadway (33), browning (33), firewall (33) |
| 9 | 335 | 335 | 20,48 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,1 % | a | hollywood (34), vzducholoď (33), excelence (32), křesťanka (32), projížďka (32) |
| 10 | 186 | 186 | 20,01 | 19 | 31 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,4 % | a | washington (31), pojišťovna (30), puberťačka (30), alexandrie (29), exmanželka (29) |
| 11 | 70 | 70 | 20,17 | 19 | 33 | 100,0 % | 100,0 % | 100,0 % | 98,6 % | 97,1 % | a | quarterback (33), mimozemšťan (30), křesťanství (29), toxikologie (29), trajektorie (27) |
| 12 | 27 | 27 | 20,00 | 19 | 27 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | heterosexuál (27), přitažlivost (26), identifikace (25), poddůstojník (25), přemožitelka (25) |
| 13 | 13 | 13 | 18,31 | 17 | 26 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | homosexualita (26), francouzština (23), ošetřovatelka (22), profesionálka (22), prostředníček (18) |
| 14 | 6 | 6 | 17,83 | 18,5 | 21 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | vyšetřovatelka (21), dělostřelectvo (20), představenstvo (20), roztleskávačka (17), administrativa (15) |
| 15 | 1 | 1 | 15,00 | 15 | 15 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezidentka (15) |

Nejtěžší slova celkově: loď (38), píď (38), zeď (38), záď (38), kiwi (37), méďa (37), příď (37), tweet (37), wan (37), web (37), choť (36), loďka (36), síť (36), twist (36), řiť (36), daň (35), déšť (35), ex (35), kůň (35), loďstvo (35)

### common_nouns · diakritika=separate,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (4), ex (3), du (2), op (2), um (2) |
| 3 | 251 | 251 | 6,31 | 6 | 14 | 47,4 % | 36,7 % | 26,7 % | 12,0 % | 6,0 % | m | nůž (14), dík (13), fén (13), kůň (13), sex (13) |
| 4 | 633 | 633 | 4,71 | 5 | 12 | 23,5 % | 13,9 % | 6,6 % | 1,7 % | 0,3 % | r | píča (12), číča (12), diář (11), dudy (11), dítě (11) |
| 5 | 1059 | 1059 | 3,63 | 3 | 10 | 7,8 % | 2,7 % | 0,8 % | 0,0 % | 0,0 % | l | břímě (10), vzduch (10), vízum (10), hudba (9), výbuch (9) |
| 6 | 978 | 978 | 2,56 | 2 | 7 | 0,9 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (7), chřipka (7), hulvát (7), humbuk (7), nárůst (7) |
| 7 | 859 | 859 | 1,73 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), družice (5), dětství (5), průmysl (5), průsmyk (5) |
| 8 | 567 | 567 | 1,25 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | umělkyně (5), zrádkyně (5), kluziště (4), lékárník (4), příručka (4) |
| 9 | 335 | 335 | 0,78 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chemikálie (3), prázdniny (3), strážkyně (3), ultimátum (3), vyzvánění (3) |
| 10 | 186 | 186 | 0,59 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | informátor (3), ministryně (3), návštěvník (3), instruktor (2), kompliment (2) |
| 11 | 70 | 70 | 0,34 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), komunikátor (2), kondicionér (2), koordinátor (2), kriminálník (2) |
| 12 | 27 | 27 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), poddůstojník (1), podplukovník (1), přitažlivost (1), antikoncepce (0) |
| 13 | 13 | 13 | 0,23 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), prostředníček (1), viceprezident (1), antidepresiva (0), francouzština (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: nůž (14), dík (13), fén (13), kůň (13), sex (13), síť (13), řiť (13), řád (13), šéf (13), býk (12), chán (12), kód (12), píča (12), síň (12), číča (12), šek (12), šik (12), běh (11), chyt (11), diář (11)

### common_nouns · diakritika=separate,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,67 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (4), ex (3), du (2), op (2), um (2) |
| 9 | 335 | 335 | 0,78 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chemikálie (3), prázdniny (3), strážkyně (3), ultimátum (3), vyzvánění (3) |
| 10 | 186 | 186 | 0,59 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | informátor (3), ministryně (3), návštěvník (3), instruktor (2), kompliment (2) |
| 11 | 70 | 70 | 0,34 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), komunikátor (2), kondicionér (2), koordinátor (2), kriminálník (2) |
| 12 | 27 | 27 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), poddůstojník (1), podplukovník (1), přitažlivost (1), antikoncepce (0) |
| 13 | 13 | 13 | 0,23 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), prostředníček (1), viceprezident (1), antidepresiva (0), francouzština (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: úl (4), chemikálie (3), ex (3), informátor (3), ministryně (3), návštěvník (3), prázdniny (3), strážkyně (3), ultimátum (3), vyzvánění (3), blondýnka (2), bohatství (2), centimetr (2), delikvent (2), destrukce (2), dispečink (2), dobrovolník (2), du (2), džentlmen (2), excelence (2)

### common_nouns · diakritika=merged,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,44 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ex (3), op (3), oj (2), um (2), du (1) |
| 3 | 225 | 234 | 5,16 | 5 | 12 | 32,4 % | 19,6 % | 8,9 % | 1,8 % | 0,4 % | a | vír (12), liz (11), sex (11), tep (11), jen (10) |
| 4 | 606 | 618 | 3,79 | 4 | 9 | 8,1 % | 2,1 % | 0,2 % | 0,0 % | 0,0 % | a | táta (9), chyt (8), džin (8), hala (8), jazz (8) |
| 5 | 1022 | 1033 | 2,96 | 3 | 8 | 0,9 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | hanka (8), buben (7), facka (7), fotka (7), jazyk (7) |
| 6 | 980 | 991 | 1,98 | 2 | 7 | 0,1 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | sfinga (7), sprcha (6), výtvor (6), výživa (6), byznys (5) |
| 7 | 871 | 875 | 1,40 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), konkurz (4), lidičky (4), minutka (4), mužstvo (4) |
| 8 | 571 | 571 | 0,89 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | domovník (4), instinkt (3), institut (3), krucifix (3), pomocník (3) |
| 9 | 346 | 347 | 0,62 | 0,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | propustka (3), blondýnka (2), brambůrky (2), dobrodruh (2), důstojník (2) |
| 10 | 191 | 191 | 0,45 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chloroform (3), vzducholoď (3), instruktor (2), komunismus (2), konstrukce (2) |
| 11 | 71 | 71 | 0,20 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), afghánistán (1), alkoholička (1), harmonogram (1), komunikátor (1) |
| 12 | 33 | 33 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), naslouchátko (1), poddůstojník (1), podplukovník (1), přitažlivost (1) |
| 13 | 14 | 14 | 0,14 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), zdravotnictví (1), antidepresiva (0), homosexualita (0), korespondence (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: vír (12), liz (11), sex (11), tep (11), jen (10), jih (10), sos (10), šek (10), fix (9), gen (9), krk (9), lev (9), mix (9), rum (9), rys (9), táta (9), wan (9), yin (9), zip (9), zoe (9)

Pořadí tipů u 5 nejtěžších:

- **vír** (12 chyb): `a- o- e- i+ t- d- n- s- m- p- f- h- l- r+ v+`
- **liz** (11 chyb): `a- o- e- i+ t- d- n- s- m- p- f- h- l+ z+`
- **sex** (11 chyb): `a- o- e+ d- z- l- c- f- v- b- n- s+ k- x+`
- **tep** (11 chyb): `a- o- e+ d- z- l- c- f- v- b- n- s- p+ t+`
- **jen** (10 chyb): `a- o- e+ d- z- l- c- f- v- b- n+ g- j+`

### common_nouns · diakritika=merged,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 13,44 | 13 | 22 | 88,9 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | ex (22), oj (21), fa (20), um (14), du (13) |
| 3 | 225 | 234 | 12,38 | 12 | 22 | 91,1 % | 83,6 % | 78,2 % | 63,6 % | 56,0 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 606 | 618 | 11,58 | 12 | 22 | 87,3 % | 79,9 % | 75,6 % | 62,7 % | 50,7 % | a | kiwi (22), jojo (21), text (21), esej (20), exil (20) |
| 5 | 1022 | 1033 | 11,28 | 12 | 22 | 84,0 % | 79,1 % | 73,1 % | 59,5 % | 51,1 % | a | tweet (22), twist (21), botox (20), jaffa (20), lexie (20) |
| 6 | 980 | 991 | 10,71 | 11 | 20 | 84,4 % | 79,0 % | 71,8 % | 54,8 % | 45,0 % | a | maxima (20), newton (20), antrax (19), elixír (19), expert (19) |
| 7 | 871 | 875 | 10,26 | 10 | 20 | 82,7 % | 74,9 % | 66,8 % | 49,5 % | 38,5 % | a | twitter (20), foxtrot (19), maximum (19), tequila (19), western (19) |
| 8 | 571 | 571 | 9,68 | 10 | 19 | 80,6 % | 69,7 % | 60,2 % | 42,6 % | 33,1 % | a | hardware (19), broadway (18), browning (18), expedice (18), firewall (18) |
| 9 | 346 | 347 | 9,44 | 10 | 19 | 76,6 % | 68,2 % | 61,8 % | 40,2 % | 28,3 % | a | excelence (19), hollywood (19), alexandra (17), existence (17), loajalita (17) |
| 10 | 191 | 191 | 8,96 | 9 | 16 | 73,8 % | 61,8 % | 51,8 % | 33,5 % | 26,2 % | a | alexandrie (16), exmanželka (16), experiment (16), filadelfie (16), fotoaparát (16) |
| 11 | 71 | 71 | 8,90 | 8 | 17 | 71,8 % | 60,6 % | 49,3 % | 36,6 % | 32,4 % | a | quarterback (17), toxikologie (16), trajektorie (15), afghánistán (14), harmonogram (14) |
| 12 | 33 | 33 | 8,88 | 9 | 14 | 72,7 % | 63,6 % | 54,5 % | 39,4 % | 27,3 % | a | heterosexuál (14), identifikace (13), poddůstojník (13), defibrilátor (12), neurochirurg (12) |
| 13 | 14 | 14 | 7,71 | 8 | 13 | 64,3 % | 50,0 % | 50,0 % | 35,7 % | 14,3 % | a | homosexualita (13), velvyslankyně (12), francouzština (11), profesionálka (11), zaměstnankyně (11) |
| 14 | 6 | 6 | 5,83 | 5,5 | 10 | 33,3 % | 16,7 % | 16,7 % | 0,0 % | 0,0 % | a | vyšetřovatelka (10), administrativa (7), roztleskávačka (6), dělostřelectvo (5), představenstvo (4) |
| 15 | 1 | 1 | 5,00 | 5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (5) |

Nejtěžší slova celkově: ex (22), kiwi (22), tweet (22), wan (22), web (22), box (21), fax (21), fix (21), jojo (21), lux (21), mix (21), oj (21), sex (21), text (21), twist (21), botox (20), děj (20), esej (20), exil (20), fa (20)

### common_nouns · diakritika=merged,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 5,56 | 6 | 10 | 44,4 % | 33,3 % | 22,2 % | 0,0 % | 0,0 % | a | ex (10), ar (9), op (8), um (7), oj (6) |
| 3 | 225 | 234 | 11,78 | 12 | 22 | 83,1 % | 78,7 % | 72,4 % | 61,3 % | 55,1 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 606 | 618 | 11,30 | 11 | 22 | 85,3 % | 80,7 % | 73,8 % | 56,9 % | 48,0 % | a | kiwi (22), jojo (21), text (21), esej (20), exil (20) |
| 5 | 1022 | 1033 | 11,09 | 12 | 22 | 83,8 % | 77,9 % | 72,4 % | 59,1 % | 50,2 % | a | tweet (22), twist (21), botox (20), lexie (20), luxus (20) |
| 6 | 980 | 991 | 10,67 | 11 | 20 | 84,2 % | 77,7 % | 70,2 % | 55,5 % | 45,3 % | a | maxima (20), newton (20), antrax (19), elixír (19), expert (19) |
| 7 | 871 | 875 | 10,18 | 10 | 20 | 81,9 % | 74,7 % | 67,0 % | 47,0 % | 37,2 % | a | twitter (20), foxtrot (19), maximum (19), tequila (19), western (19) |
| 8 | 571 | 571 | 9,72 | 10 | 19 | 80,9 % | 71,8 % | 59,4 % | 40,3 % | 32,6 % | a | expedice (19), alexandr (18), exemplář (18), exmanžel (18), hardware (18) |
| 9 | 346 | 347 | 9,37 | 9,5 | 19 | 76,9 % | 69,4 % | 59,2 % | 41,0 % | 28,9 % | a | excelence (19), hollywood (19), reference (18), alexandra (17), existence (17) |
| 10 | 191 | 191 | 8,91 | 9 | 16 | 71,7 % | 59,7 % | 51,8 % | 34,0 % | 27,7 % | a | alexandrie (16), exmanželka (16), experiment (16), washington (16), apokalypsa (15) |
| 11 | 71 | 71 | 8,63 | 9 | 17 | 73,2 % | 62,0 % | 54,9 % | 35,2 % | 18,3 % | e | toxikologie (17), quarterback (15), dobrovolník (14), trajektorie (14), občerstvení (13) |
| 12 | 33 | 33 | 8,42 | 9 | 14 | 78,8 % | 60,6 % | 51,5 % | 27,3 % | 18,2 % | e | heterosexuál (14), poddůstojník (13), severovýchod (13), encyklopedie (12), neurochirurg (12) |
| 13 | 14 | 14 | 6,50 | 5,5 | 11 | 42,9 % | 35,7 % | 28,6 % | 14,3 % | 0,0 % | e | homosexualita (11), obdivovatelka (11), zaměstnankyně (10), francouzština (9), velvyslankyně (8) |
| 14 | 6 | 6 | 4,83 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | roztleskávačka (7), vyšetřovatelka (7), administrativa (6), představenstvo (4), spolupracovník (4) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: kiwi (22), tweet (22), wan (22), web (22), box (21), fax (21), fix (21), jojo (21), lux (21), mix (21), sex (21), text (21), twist (21), botox (20), ego (20), esej (20), exil (20), gel (20), gen (20), gin (20)

### common_nouns · diakritika=merged,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 13,89 | 13 | 22 | 88,9 % | 88,9 % | 88,9 % | 66,7 % | 55,6 % | a | ex (22), oj (21), fa (20), um (15), du (13) |
| 3 | 225 | 234 | 13,11 | 13 | 22 | 96,4 % | 91,6 % | 88,0 % | 70,2 % | 64,9 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 606 | 618 | 12,17 | 12 | 22 | 92,9 % | 87,5 % | 80,5 % | 65,5 % | 57,3 % | a | kiwi (22), jojo (21), text (21), esej (20), exil (20) |
| 5 | 1022 | 1033 | 12,02 | 12 | 22 | 94,2 % | 88,5 % | 79,0 % | 65,2 % | 57,7 % | a | tweet (22), twist (21), botox (20), jaffa (20), lexie (20) |
| 6 | 980 | 991 | 11,47 | 12 | 20 | 91,8 % | 85,2 % | 78,6 % | 62,9 % | 52,2 % | a | maxima (20), newton (20), antrax (19), elixír (19), expert (19) |
| 7 | 871 | 875 | 10,98 | 11 | 20 | 90,9 % | 83,5 % | 76,6 % | 57,2 % | 44,8 % | a | twitter (20), foxtrot (19), maximum (19), tequila (19), western (19) |
| 8 | 571 | 571 | 10,42 | 10 | 19 | 89,3 % | 80,7 % | 73,9 % | 47,1 % | 37,0 % | a | hardware (19), broadway (18), browning (18), expedice (18), firewall (18) |
| 9 | 346 | 347 | 10,15 | 10 | 19 | 85,8 % | 78,9 % | 68,2 % | 47,4 % | 34,1 % | a | excelence (19), hollywood (19), alexandra (17), existence (17), loajalita (17) |
| 10 | 191 | 191 | 9,54 | 9 | 16 | 81,2 % | 70,7 % | 57,6 % | 36,6 % | 27,7 % | a | alexandrie (16), exmanželka (16), experiment (16), filadelfie (16), fotoaparát (16) |
| 11 | 71 | 71 | 9,45 | 9 | 17 | 83,1 % | 69,0 % | 56,3 % | 36,6 % | 31,0 % | a | quarterback (17), toxikologie (16), trajektorie (15), afghánistán (14), harmonogram (14) |
| 12 | 33 | 33 | 9,39 | 10 | 14 | 81,8 % | 72,7 % | 60,6 % | 39,4 % | 30,3 % | a | heterosexuál (14), identifikace (13), poddůstojník (13), defibrilátor (12), napodobenina (12) |
| 13 | 14 | 14 | 8,14 | 8 | 13 | 71,4 % | 64,3 % | 35,7 % | 21,4 % | 7,1 % | a | homosexualita (13), francouzština (11), profesionálka (11), obdivovatelka (10), zaměstnankyně (9) |
| 14 | 6 | 6 | 6,33 | 6,5 | 8 | 50,0 % | 16,7 % | 0,0 % | 0,0 % | 0,0 % | a | administrativa (8), dělostřelectvo (7), roztleskávačka (7), představenstvo (6), vyšetřovatelka (6) |
| 15 | 1 | 1 | 6,00 | 6 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (6) |

Nejtěžší slova celkově: ex (22), kiwi (22), tweet (22), wan (22), web (22), box (21), fax (21), fix (21), jojo (21), lux (21), mix (21), oj (21), sex (21), text (21), twist (21), botox (20), děj (20), esej (20), exil (20), fa (20)

### common_nouns · diakritika=merged,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,44 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ex (3), op (3), oj (2), um (2), du (1) |
| 3 | 225 | 234 | 5,44 | 6 | 11 | 38,2 % | 26,2 % | 14,2 % | 0,4 % | 0,0 % | a | jih (11), fet (10), krk (10), liz (10), rum (10) |
| 4 | 606 | 618 | 3,83 | 4 | 9 | 7,6 % | 1,7 % | 0,2 % | 0,0 % | 0,0 % | a | táta (9), džin (8), hala (8), mříž (8), sova (8) |
| 5 | 1022 | 1033 | 2,96 | 3 | 8 | 0,7 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | hanka (8), facka (7), fotka (7), půvab (7), sigma (7) |
| 6 | 980 | 991 | 2,17 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | důvtip (6), humbuk (6), vzduch (6), výstup (6), bambus (5) |
| 7 | 871 | 875 | 1,40 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), konkurz (4), lidičky (4), princip (4), průmysl (4) |
| 8 | 571 | 571 | 0,89 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 346 | 347 | 0,62 | 1 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | brambůrky (2), dobrodruh (2), důstojník (2), filozofie (2), hollywood (2) |
| 10 | 191 | 191 | 0,59 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | alchymista (2), angličanka (2), angličtina (2), arcibiskup (2), disciplína (2) |
| 11 | 71 | 71 | 0,20 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), afghánistán (1), alkoholička (1), harmonogram (1), komunikátor (1) |
| 12 | 33 | 33 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), naslouchátko (1), poddůstojník (1), podplukovník (1), přitažlivost (1) |
| 13 | 14 | 14 | 0,14 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), zdravotnictví (1), antidepresiva (0), homosexualita (0), korespondence (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: jih (11), fet (10), krk (10), liz (10), rum (10), rys (10), sos (10), tep (10), vír (10), yin (10), zip (10), šup/sup (10), běh (9), krb (9), lev (9), lup (9), mír (9), prd (9), pyl (9), sex (9)

### common_nouns · diakritika=merged,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,44 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ex (3), op (3), oj (2), um (2), du (1) |
| 8 | 571 | 571 | 0,88 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 346 | 347 | 0,61 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | brambůrky (2), dobrodruh (2), důstojník (2), filozofie (2), hollywood (2) |
| 10 | 191 | 191 | 0,45 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | alchymista (2), angličanka (2), angličtina (2), arcibiskup (2), disciplína (2) |
| 11 | 71 | 71 | 0,20 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), afghánistán (1), alkoholička (1), harmonogram (1), komunikátor (1) |
| 12 | 33 | 33 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hospodářství (1), naslouchátko (1), poddůstojník (1), podplukovník (1), přitažlivost (1) |
| 13 | 14 | 14 | 0,14 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), zdravotnictví (1), antidepresiva (0), homosexualita (0), korespondence (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: bojovník (3), domovník (3), ex (3), instinkt (3), institut (3), krucifix (3), op (3), pobočník (3), prognóza (3), prototyp (3), publikum (3), punčochy (3), striptýz (3), tlusťoch (3), uprchlík (3), vrtulník (3), výhrůžka (3), alchymista (2), angličanka (2), angličtina (2)

### common_nouns · diakritika=merged,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,44 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ex (3), op (3), oj (2), um (2), du (1) |
| 3 | 242 | 251 | 5,36 | 5 | 12 | 35,1 % | 22,3 % | 12,0 % | 2,5 % | 0,8 % | o | tep (12), vír (12), jih (11), mech (11), sex (11) |
| 4 | 621 | 633 | 3,81 | 4 | 9 | 8,5 % | 3,1 % | 0,3 % | 0,0 % | 0,0 % | a | mnich (9), páka/paka (9), džíp (8), hala (8), klip (8) |
| 5 | 1048 | 1059 | 2,96 | 3 | 8 | 0,9 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | hanka (8), buben (7), facka (7), fotka (7), jazyk (7) |
| 6 | 967 | 978 | 1,96 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | biftek (5), důvtip (5), humbuk (5), hybrid (5), kostým (5) |
| 7 | 855 | 859 | 1,41 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), konkurz (4), lidičky (4), mužstvo (4), patrona (4) |
| 8 | 567 | 567 | 0,91 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | domovník (4), instinkt (3), institut (3), krucifix (3), mikrofon (3) |
| 9 | 334 | 335 | 0,59 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bohatství (2), brambůrky (2), chloroform (2), dobrodruh (2), důstojník (2) |
| 10 | 186 | 186 | 0,42 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instruktor (2), komunismus (2), konstrukce (2), optimismus (2), pittsburgh (2) |
| 11 | 70 | 70 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), afghánistán (1), alkoholička (1), harmonogram (1), komunikátor (1) |
| 12 | 27 | 27 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | heterosexuál (1), rekonstrukce (1), transformace (1), antikoncepce (0), antropologie (0) |
| 13 | 13 | 13 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), zdravotnictví (1), antidepresiva (0), homosexualita (0), korespondence (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: tep (12), vír (12), jih (11), mech (11), sex (11), vaz (11), fix (10), jen (10), krk (10), mág (10), rum (10), sos (10), šek (10), fax (9), gen (9), lev (9), liz (9), lux (9), mix (9), mnich (9)

Pořadí tipů u 5 nejtěžších:

- **tep** (12 chyb): `o- a- e+ d- z- l- c- f- v- b- n- s- ch- p+ t+`
- **vír** (12 chyb): `o- a- e- i+ t- d- n- s- c- m- z- f- h- r+ v+`
- **jih** (11 chyb): `o- a- e- i+ t- d- n- s- c- m- z- f- h+ j+`
- **mech** (11 chyb): `o- a- e+ d- z- l- c- f- v- b- n- s- ch+ m+`
- **sex** (11 chyb): `o- a- e+ d- z- l- c- f- v- b- n- s+ k- x+`

### common_nouns · diakritika=merged,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 13,56 | 12 | 23 | 88,9 % | 77,8 % | 77,8 % | 66,7 % | 66,7 % | a | ex (23), oj (22), fa (21), um (14), du (12) |
| 3 | 242 | 251 | 12,76 | 13 | 23 | 91,7 % | 84,7 % | 79,8 % | 63,6 % | 57,0 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 621 | 633 | 11,81 | 12 | 23 | 87,6 % | 80,4 % | 74,4 % | 57,2 % | 52,0 % | a | kiwi (23), jojo (22), text (22), esej (21), exil (21) |
| 5 | 1048 | 1059 | 11,55 | 12 | 23 | 84,4 % | 78,4 % | 73,6 % | 60,5 % | 52,3 % | a | tweet (23), twist (22), botox (21), jaffa (21), lexie (21) |
| 6 | 967 | 978 | 10,86 | 11 | 21 | 84,1 % | 77,4 % | 69,8 % | 54,5 % | 44,3 % | a | maxima (21), newton (21), antrax (20), elixír (20), expert (20) |
| 7 | 855 | 859 | 10,52 | 10 | 21 | 82,3 % | 77,2 % | 69,8 % | 48,9 % | 39,4 % | a | twitter (21), foxtrot (20), maximum (20), tequila (20), western (20) |
| 8 | 567 | 567 | 10,03 | 10 | 20 | 80,6 % | 73,5 % | 61,2 % | 42,7 % | 36,2 % | a | hardware (20), broadway (19), browning (19), expedice (19), firewall (19) |
| 9 | 334 | 335 | 9,78 | 10 | 20 | 81,7 % | 68,6 % | 61,4 % | 39,5 % | 30,2 % | a | excelence (20), hollywood (20), alexandra (18), existence (18), loajalita (18) |
| 10 | 186 | 186 | 9,25 | 9 | 17 | 74,2 % | 60,8 % | 51,1 % | 34,9 % | 29,6 % | a | alexandrie (17), exmanželka (17), experiment (17), filadelfie (17), fotoaparát (17) |
| 11 | 70 | 70 | 9,44 | 8,5 | 18 | 74,3 % | 60,0 % | 50,0 % | 42,9 % | 41,4 % | a | quarterback (18), toxikologie (17), trajektorie (16), afghánistán (15), harmonogram (15) |
| 12 | 27 | 27 | 8,96 | 9 | 15 | 66,7 % | 55,6 % | 51,9 % | 29,6 % | 29,6 % | a | heterosexuál (15), identifikace (14), poddůstojník (14), defibrilátor (13), transformace (13) |
| 13 | 13 | 13 | 8,15 | 7 | 14 | 61,5 % | 46,2 % | 38,5 % | 38,5 % | 30,8 % | a | homosexualita (14), francouzština (12), profesionálka (12), velvyslankyně (12), zaměstnankyně (11) |
| 14 | 6 | 6 | 5,83 | 6 | 10 | 33,3 % | 16,7 % | 16,7 % | 0,0 % | 0,0 % | a | vyšetřovatelka (10), administrativa (7), dělostřelectvo (6), roztleskávačka (6), představenstvo (3) |
| 15 | 1 | 1 | 5,00 | 5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (5) |

Nejtěžší slova celkově: ex (23), kiwi (23), tweet (23), wan (23), web (23), box (22), fax (22), fix (22), jojo (22), lux (22), mix (22), oj (22), sex (22), text (22), twist (22), botox (21), děj (21), esej (21), exil (21), fa (21)

### common_nouns · diakritika=merged,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 5,56 | 6 | 10 | 44,4 % | 33,3 % | 22,2 % | 0,0 % | 0,0 % | a | ex (10), ar (9), op (8), um (7), oj (6) |
| 3 | 242 | 251 | 12,26 | 12 | 23 | 84,3 % | 80,2 % | 74,4 % | 62,0 % | 56,2 % | o | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 621 | 633 | 11,61 | 11 | 23 | 85,7 % | 81,2 % | 74,4 % | 58,5 % | 49,4 % | a | kiwi (23), jojo (22), text (22), esej (21), exil (21) |
| 5 | 1048 | 1059 | 11,47 | 12 | 23 | 85,4 % | 82,3 % | 74,7 % | 60,3 % | 50,7 % | a | tweet (23), twist (22), botox (21), lexie (21), luxus (21) |
| 6 | 967 | 978 | 10,84 | 11 | 21 | 84,0 % | 77,6 % | 70,9 % | 53,9 % | 44,5 % | a | maxima (21), newton (21), antrax (20), elixír (20), expert (20) |
| 7 | 855 | 859 | 10,34 | 10 | 21 | 82,3 % | 74,4 % | 66,4 % | 46,0 % | 38,1 % | a | twitter (21), foxtrot (20), maximum (20), tequila (20), western (20) |
| 8 | 567 | 567 | 9,96 | 9 | 20 | 80,8 % | 71,6 % | 59,1 % | 42,3 % | 36,2 % | a | expedice (20), alexandr (19), exemplář (19), exmanžel (19), hardware (19) |
| 9 | 334 | 335 | 9,53 | 9 | 20 | 76,0 % | 68,3 % | 58,4 % | 39,2 % | 30,2 % | a | excelence (20), hollywood (20), alexandra (18), chloroform (18), existence (18) |
| 10 | 186 | 186 | 9,06 | 9 | 17 | 71,0 % | 58,6 % | 51,6 % | 36,0 % | 30,1 % | a | alexandrie (17), cholesterol (17), exmanželka (17), experiment (17), washington (17) |
| 11 | 70 | 70 | 8,81 | 9 | 18 | 70,0 % | 60,0 % | 51,4 % | 35,7 % | 22,9 % | e | toxikologie (18), quarterback (16), dehydratace (15), dobrovolník (15), předsedkyně (15) |
| 12 | 27 | 27 | 8,19 | 8 | 15 | 74,1 % | 59,3 % | 48,1 % | 25,9 % | 18,5 % | i | heterosexuál (15), poddůstojník (14), encyklopedie (12), synchronizace (12), vegetariánka (12) |
| 13 | 13 | 13 | 6,38 | 5 | 11 | 38,5 % | 30,8 % | 30,8 % | 15,4 % | 0,0 % | e | homosexualita (11), velvyslankyně (11), obdivovatelka (10), zaměstnankyně (10), francouzština (7) |
| 14 | 6 | 6 | 4,83 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | roztleskávačka (7), vyšetřovatelka (7), administrativa (6), představenstvo (4), spolupracovník (4) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: kiwi (23), tweet (23), wan (23), web (23), box (22), fax (22), fix (22), jojo (22), lux (22), mix (22), sex (22), text (22), twist (22), botox (21), ego (21), esej (21), exil (21), gel (21), gen (21), gin (21)

### common_nouns · diakritika=merged,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 14,11 | 12 | 23 | 88,9 % | 88,9 % | 88,9 % | 66,7 % | 55,6 % | a | ex (23), oj (22), fa (21), um (15), du (12) |
| 3 | 242 | 251 | 13,45 | 13,5 | 23 | 96,7 % | 92,1 % | 88,8 % | 72,3 % | 61,6 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 621 | 633 | 12,40 | 12 | 23 | 93,1 % | 87,8 % | 81,0 % | 63,3 % | 55,4 % | a | kiwi (23), jojo (22), text (22), esej (21), exil (21) |
| 5 | 1048 | 1059 | 12,23 | 12 | 23 | 94,4 % | 88,7 % | 79,5 % | 65,2 % | 57,7 % | a | tweet (23), twist (22), botox (21), jaffa (21), lexie (21) |
| 6 | 967 | 978 | 11,57 | 12 | 21 | 91,7 % | 85,0 % | 78,2 % | 60,3 % | 51,7 % | a | maxima (21), newton (21), antrax (20), elixír (20), expert (20) |
| 7 | 855 | 859 | 11,18 | 11 | 21 | 90,8 % | 83,6 % | 77,2 % | 56,6 % | 44,0 % | a | twitter (21), foxtrot (20), maximum (20), tequila (20), western (20) |
| 8 | 567 | 567 | 10,68 | 10 | 20 | 89,8 % | 84,0 % | 72,7 % | 46,0 % | 37,6 % | a | hardware (20), broadway (19), browning (19), expedice (19), firewall (19) |
| 9 | 334 | 335 | 10,38 | 10 | 20 | 88,3 % | 80,8 % | 66,2 % | 46,7 % | 34,1 % | a | excelence (20), hollywood (20), alexandra (18), existence (18), loajalita (18) |
| 10 | 186 | 186 | 9,85 | 9 | 17 | 81,2 % | 72,6 % | 58,6 % | 36,6 % | 30,6 % | a | alexandrie (17), exmanželka (17), experiment (17), filadelfie (17), fotoaparát (17) |
| 11 | 70 | 70 | 9,99 | 9 | 18 | 78,6 % | 71,4 % | 57,1 % | 40,0 % | 40,0 % | a | quarterback (18), toxikologie (17), trajektorie (16), afghánistán (15), harmonogram (15) |
| 12 | 27 | 27 | 9,52 | 9 | 15 | 85,2 % | 63,0 % | 51,9 % | 37,0 % | 29,6 % | a | heterosexuál (15), identifikace (14), poddůstojník (14), defibrilátor (13), transformace (13) |
| 13 | 13 | 13 | 8,38 | 8 | 14 | 76,9 % | 53,8 % | 38,5 % | 23,1 % | 23,1 % | a | homosexualita (14), francouzština (12), profesionálka (12), obdivovatelka (9), zaměstnankyně (9) |
| 14 | 6 | 6 | 6,00 | 6 | 8 | 50,0 % | 16,7 % | 0,0 % | 0,0 % | 0,0 % | a | administrativa (8), dělostřelectvo (7), roztleskávačka (7), představenstvo (5), vyšetřovatelka (5) |
| 15 | 1 | 1 | 6,00 | 6 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (6) |

Nejtěžší slova celkově: ex (23), kiwi (23), tweet (23), wan (23), web (23), box (22), fax (22), fix (22), jojo (22), lux (22), mix (22), oj (22), sex (22), text (22), twist (22), botox (21), děj (21), esej (21), exil (21), fa (21)

### common_nouns · diakritika=merged,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,44 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ex (3), op (3), oj (2), um (2), du (1) |
| 3 | 242 | 251 | 5,37 | 5 | 11 | 35,5 % | 23,6 % | 14,0 % | 1,2 % | 0,0 % | o | jih (11), mech (11), vaz (11), fet (10), liz (10) |
| 4 | 621 | 633 | 3,92 | 4 | 9 | 8,7 % | 3,1 % | 0,2 % | 0,0 % | 0,0 % | a | páka/paka (9), dluh (8), hala (8), hnus (8), just (8) |
| 5 | 1048 | 1059 | 2,99 | 3 | 8 | 0,6 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | hanka (8), buben (7), facka (7), fotka (7), sigma (7) |
| 6 | 967 | 978 | 1,96 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | biftek (5), důvtip (5), humbuk (5), hybrid (5), kostým (5) |
| 7 | 855 | 859 | 1,41 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), konkurz (4), lidičky (4), položka (4), princip (4) |
| 8 | 567 | 567 | 0,90 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 334 | 335 | 0,59 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | brambůrky (2), chloroform (2), dobrodruh (2), důstojník (2), filozofie (2) |
| 10 | 186 | 186 | 0,42 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instruktor (2), komunismus (2), konstrukce (2), optimismus (2), pittsburgh (2) |
| 11 | 70 | 70 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), afghánistán (1), alkoholička (1), harmonogram (1), komunikátor (1) |
| 12 | 27 | 27 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | heterosexuál (1), rekonstrukce (1), transformace (1), antikoncepce (0), antropologie (0) |
| 13 | 13 | 13 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), zdravotnictví (1), antidepresiva (0), homosexualita (0), korespondence (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: jih (11), mech (11), vaz (11), fet (10), liz (10), mix (10), mág (10), puch (10), sos (10), tep (10), věž (10), yin (10), zip (10), šup/sup (10), běh (9), dům (9), fax (9), fix (9), lev (9), lux (9)

### common_nouns · diakritika=merged,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 9 | 9 | 1,44 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ex (3), op (3), oj (2), um (2), du (1) |
| 8 | 567 | 567 | 0,92 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 334 | 335 | 0,59 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | brambůrky (2), chloroform (2), dobrodruh (2), důstojník (2), filozofie (2) |
| 10 | 186 | 186 | 0,42 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instruktor (2), komunismus (2), konstrukce (2), optimismus (2), pittsburgh (2) |
| 11 | 70 | 70 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), afghánistán (1), alkoholička (1), harmonogram (1), komunikátor (1) |
| 12 | 27 | 27 | 0,11 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | heterosexuál (1), rekonstrukce (1), transformace (1), antikoncepce (0), antropologie (0) |
| 13 | 13 | 13 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), zdravotnictví (1), antidepresiva (0), homosexualita (0), korespondence (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: bojovník (3), domovník (3), ex (3), instinkt (3), institut (3), krucifix (3), mikrofon (3), op (3), pobočník (3), prognóza (3), prototyp (3), publikum (3), striptýz (3), vrtulník (3), výhrůžka (3), beatrice (2), benzínka (2), blahobyt (2), borovice (2), bouračka (2)

### common_top2000 · diakritika=separate,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 133 | 133 | 5,26 | 5 | 15 | 31,6 % | 22,6 % | 15,0 % | 6,8 % | 3,8 % | o | síť (15), ráj (14), zub (13), nůž (12), sun (12) |
| 4 | 301 | 301 | 3,52 | 3 | 10 | 7,6 % | 2,7 % | 1,0 % | 0,0 % | 0,0 % | a | zpěv (10), hněv (9), spis (9), déšť (8), hnus (8) |
| 5 | 489 | 489 | 2,86 | 3 | 8 | 3,3 % | 0,6 % | 0,0 % | 0,0 % | 0,0 % | a | třída (8), výběr (8), čtvrť (8), bitva (7), budík (7) |
| 6 | 401 | 401 | 2,10 | 2 | 7 | 1,2 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (7), scénář (7), systém (7), vzduch (7), věřící (7) |
| 7 | 326 | 326 | 1,49 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chirurg (5), princip (5), průšvih (5), zápěstí (5), dětství (4) |
| 8 | 187 | 187 | 0,91 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | impérium (4), uprchlík (4), zápisník (4), instinkt (3), násilník (3) |
| 9 | 95 | 95 | 0,57 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), christina (2), důstojník (2), kamarádka (2), manhattan (2) |
| 10 | 47 | 47 | 0,34 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministryně (2), zástupkyně (2), homosexuál (1), informátor (1), katastrofa (1) |
| 11 | 13 | 13 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | občerstvení (1), inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: síť (15), ráj (14), zub (13), nůž (12), sun (12), běh (11), fór (11), věž (11), šéf (11), myš (10), míč (10), sir (10), věc (10), zpěv (10), gól (9), hněv (9), mír (9), pás (9), sex (9), spis (9)

Pořadí tipů u 5 nejtěžších:

- **síť** (15 chyb): `o- e- a- k- i- d- t- l- p- m- ě- f- n- b- j- s+ í+ ť+`
- **ráj** (14 chyb): `o- e- a- k- i- d- t- l- p- m- ě- f- n- b- j+ r+ á+`
- **zub** (13 chyb): `o- e- a- k- i- d- t- l- p- m- ě- f- n- b+ u+ z+`
- **nůž** (12 chyb): `o- e- a- k- i- d- t- l- p- m- ě- f- n+ ů+ ž+`
- **sun** (12 chyb): `o- e- a- k- i- d- t- l- p- m- ě- f- n+ s+ u+`

### common_top2000 · diakritika=separate,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 17,75 | 16 | 33 | 75,0 % | 75,0 % | 75,0 % | 75,0 % | 75,0 % | a | ex (33), du (16), um (16), la (6) |
| 3 | 133 | 133 | 17,05 | 16 | 37 | 90,2 % | 88,0 % | 85,0 % | 69,9 % | 66,9 % | a | loď (37), zeď (37), web (36), fór (35), gól (35) |
| 4 | 301 | 301 | 16,13 | 15 | 34 | 89,4 % | 84,7 % | 82,1 % | 74,4 % | 70,8 % | a | sólo (34), zóna (34), déšť (33), oběť (33), trať (33) |
| 5 | 489 | 489 | 16,29 | 15 | 33 | 93,0 % | 90,0 % | 86,7 % | 77,7 % | 70,3 % | a | balón (33), pečeť (33), skóre (33), taťka (33), špión (33) |
| 6 | 401 | 401 | 15,46 | 14 | 34 | 91,3 % | 87,5 % | 84,3 % | 78,1 % | 73,1 % | a | tvrďák (34), milión (33), pódium (32), sezóna (32), kampaň (31) |
| 7 | 326 | 326 | 14,63 | 14 | 32 | 89,6 % | 85,0 % | 79,8 % | 68,7 % | 62,6 % | a | bowling (32), šampión (31), děťátko (30), maximum (30), skříňka (30) |
| 8 | 187 | 187 | 14,07 | 14 | 34 | 89,8 % | 87,2 % | 80,7 % | 66,3 % | 63,1 % | a | náklaďák (34), software (31), pochodeň (29), útočiště (27), impérium (26) |
| 9 | 95 | 95 | 14,13 | 13 | 33 | 92,6 % | 87,4 % | 83,2 % | 71,6 % | 64,2 % | a | hollywood (33), excelence (30), existence (28), atmosféra (24), džentlmen (23) |
| 10 | 47 | 47 | 13,87 | 14 | 30 | 87,2 % | 85,1 % | 83,0 % | 70,2 % | 59,6 % | a | washington (30), experiment (27), homosexuál (26), sebevražda (22), fotografie (21) |
| 11 | 13 | 13 | 14,85 | 13 | 28 | 100,0 % | 92,3 % | 92,3 % | 69,2 % | 69,2 % | a | mimozemšťan (28), inteligence (22), technologie (20), psychologie (19), profesionál (17) |
| 12 | 3 | 3 | 11,67 | 12 | 18 | 66,7 % | 66,7 % | 66,7 % | 66,7 % | 66,7 % | a | identifikace (18), společenství (12), ministerstvo (5) |
| 13 | 1 | 1 | 9,00 | 9 | 9 | 100,0 % | 100,0 % | 100,0 % | 0,0 % | 0,0 % | a | viceprezident (9) |

Nejtěžší slova celkově: loď (37), zeď (37), web (36), fór (35), gól (35), kód (35), tón (35), náklaďák (34), síť (34), sólo (34), tvrďák (34), zóna (34), balón (33), daň (33), déšť (33), ex (33), hollywood (33), kůň (33), milión (33), oběť (33)

### common_top2000 · diakritika=separate,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 3,25 | 3,5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (5), um (4), la (3), du (1) |
| 3 | 133 | 133 | 16,14 | 15 | 36 | 88,7 % | 85,7 % | 79,7 % | 72,2 % | 69,2 % | o | síť (36), web (35), daň (34), kůň (34), loď (33) |
| 4 | 301 | 301 | 15,88 | 15 | 34 | 90,7 % | 87,0 % | 83,1 % | 73,1 % | 67,4 % | a | tkáň (34), rýže (33), výše (33), sólo (32), text (32) |
| 5 | 489 | 489 | 16,15 | 15 | 33 | 93,9 % | 89,8 % | 86,5 % | 77,1 % | 72,2 % | a | balón (33), luxus (33), skóre (33), špión (33), kodex (32) |
| 6 | 401 | 401 | 15,27 | 15 | 33 | 90,5 % | 87,8 % | 85,0 % | 76,3 % | 71,3 % | a | expert (33), tvrďák (33), parťák (31), spoušť (31), milión (30) |
| 7 | 326 | 326 | 14,56 | 14 | 32 | 88,7 % | 85,0 % | 79,8 % | 68,7 % | 63,5 % | a | šampión (32), bowling (31), děťátko (30), skříňka (30), čtvrťák (30) |
| 8 | 187 | 187 | 13,75 | 13 | 28 | 89,3 % | 86,1 % | 82,9 % | 67,4 % | 61,5 % | a | náklaďák (28), pochodeň (28), obžaloba (26), útočiště (26), stížnost (25) |
| 9 | 95 | 95 | 13,48 | 13 | 26 | 88,4 % | 83,2 % | 77,9 % | 70,5 % | 62,1 % | e | excelence (26), hollywood (26), atmosféra (25), důstojník (25), existence (24) |
| 10 | 47 | 47 | 12,60 | 13 | 24 | 85,1 % | 76,6 % | 70,2 % | 66,0 % | 59,6 % | e | sebevražda (24), nadporučík (21), washington (21), experiment (19), objednávka (19) |
| 11 | 13 | 13 | 11,31 | 12 | 20 | 76,9 % | 69,2 % | 69,2 % | 53,8 % | 53,8 % | i | mimozemšťan (20), prostitutka (16), psychologie (16), čarodějnice (16), kriminálník (13) |
| 12 | 3 | 3 | 6,00 | 7 | 8 | 66,7 % | 33,3 % | 0,0 % | 0,0 % | 0,0 % | e | společenství (8), ministerstvo (7), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: síť (36), web (35), daň (34), kůň (34), tkáň (34), balón (33), expert (33), loď (33), luxus (33), rýže (33), skóre (33), tvrďák (33), výše (33), zeď (33), špión (33), býk (32), kodex (32), praxe (32), sólo (32), taxík (32)

### common_top2000 · diakritika=separate,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 23,25 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | ex (34), um (22), du (20), la (17) |
| 3 | 133 | 133 | 22,71 | 22 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | loď (37), zeď (37), web (36), síť (35), daň (34) |
| 4 | 301 | 301 | 21,18 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | déšť (34), oběť (34), trať (34), text (33), tkáň (33) |
| 5 | 489 | 489 | 21,64 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | pečeť (34), taťka (34), feťák (33), foťák (33), plášť (33) |
| 6 | 401 | 401 | 20,89 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | tvrďák (34), kampaň (32), parťák (32), spoušť (32), drsňák (31) |
| 7 | 326 | 326 | 20,33 | 20 | 32 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,7 % | a | bowling (32), děťátko (31), maximum (31), skříňka (31), čtvrťák (31) |
| 8 | 187 | 187 | 20,21 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | náklaďák (34), software (31), obžaloba (30), pochodeň (30), stížnost (29) |
| 9 | 95 | 95 | 20,37 | 20 | 33 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 97,9 % | a | hollywood (33), excelence (31), existence (29), džentlmen (28), peněženka (28) |
| 10 | 47 | 47 | 19,77 | 19 | 30 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 97,9 % | a | washington (30), experiment (28), homosexuál (27), sebevražda (27), fotografie (26) |
| 11 | 13 | 13 | 20,46 | 20 | 29 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | mimozemšťan (29), inteligence (27), technologie (25), psychologie (24), profesionál (22) |
| 12 | 3 | 3 | 19,00 | 19 | 23 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | identifikace (23), společenství (19), ministerstvo (15) |
| 13 | 1 | 1 | 17,00 | 17 | 17 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezident (17) |

Nejtěžší slova celkově: loď (37), zeď (37), web (36), síť (35), daň (34), déšť (34), ex (34), kůň (34), náklaďák (34), oběť (34), pečeť (34), taťka (34), trať (34), tvrďák (34), box (33), feťák (33), foťák (33), hollywood (33), plášť (33), poušť (33)

### common_top2000 · diakritika=separate,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 133 | 133 | 4,99 | 5 | 13 | 26,3 % | 18,8 % | 12,8 % | 5,3 % | 2,3 % | d | míč (13), nůž (13), man (12), běh (11), vaz (11) |
| 4 | 301 | 301 | 3,67 | 3 | 9 | 9,6 % | 4,0 % | 1,0 % | 0,0 % | 0,0 % | s | upír (9), zpěv (9), čáry (9), déšť (8), hněv (8) |
| 5 | 489 | 489 | 2,92 | 3 | 8 | 3,5 % | 0,4 % | 0,0 % | 0,0 % | 0,0 % | a | výběr (8), čtvrť (8), bitva (7), budík (7), cesta (7) |
| 6 | 401 | 401 | 2,13 | 2 | 7 | 1,2 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (7), scénář (7), systém (7), vzduch (7), věřící (7) |
| 7 | 326 | 326 | 1,48 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chirurg (5), princip (5), průšvih (5), zápěstí (5), dětství (4) |
| 8 | 187 | 187 | 0,93 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | impérium (4), uprchlík (4), zápisník (4), instinkt (3), násilník (3) |
| 9 | 95 | 95 | 0,67 | 1 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | džentlmen (2), excelence (2), existence (2), frekvence (2), instrukce (2) |
| 10 | 47 | 47 | 0,34 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministryně (2), zástupkyně (2), homosexuál (1), informátor (1), katastrofa (1) |
| 11 | 13 | 13 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | občerstvení (1), inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: míč (13), nůž (13), man (12), běh (11), vaz (11), věž (11), zub (11), věc (10), věk (10), šéf (10), šíp (10), hák (9), myš (9), pár (9), sex (9), upír (9), zpěv (9), čip (9), čáry (9), šup (9)

### common_top2000 · diakritika=separate,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 9 | 95 | 95 | 0,67 | 1 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | džentlmen (2), excelence (2), existence (2), frekvence (2), instrukce (2) |
| 10 | 47 | 47 | 0,34 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministryně (2), zástupkyně (2), homosexuál (1), informátor (1), katastrofa (1) |
| 11 | 13 | 13 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | občerstvení (1), inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: džentlmen (2), ex (2), excelence (2), existence (2), frekvence (2), instrukce (2), investice (2), ministryně (2), prezident (2), právnička (2), prázdniny (2), zástupkyně (2), železnice (2), životopis (2), žárlivost (2), bohatství (1), christina (1), dopoledne (1), důstojník (1), filozofie (1)

### common_top2000 · diakritika=separate,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 140 | 140 | 5,01 | 5 | 14 | 27,9 % | 17,9 % | 12,1 % | 4,3 % | 3,6 % | o | jih (14), šéf (13), míč (12), síť (12), čas (12) |
| 4 | 313 | 313 | 3,63 | 3 | 11 | 9,3 % | 3,5 % | 1,6 % | 0,3 % | 0,0 % | a | zpěv (11), déšť (10), hněv (9), hřích (9), pusa (9) |
| 5 | 501 | 501 | 2,84 | 3 | 9 | 2,6 % | 0,6 % | 0,2 % | 0,0 % | 0,0 % | a | džíny (9), výběr (8), čtvrť (8), hudba (7), limit (7) |
| 6 | 393 | 393 | 2,07 | 2 | 7 | 0,8 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hvězdy (7), mluvčí (7), věřící (7), byznys (6), hvězda (6) |
| 7 | 316 | 316 | 1,44 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | princip (5), průšvih (5), zápěstí (5), cizinec (4), dětství (4) |
| 8 | 184 | 184 | 0,90 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | impérium (4), zápisník (4), instinkt (3), násilník (3), návštěva (3) |
| 9 | 86 | 86 | 0,52 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), důstojník (2), kamarádka (2), manhattan (2), poradkyně (2) |
| 10 | 48 | 48 | 0,35 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministryně (2), zástupkyně (2), homosexuál (1), informátor (1), katastrofa (1) |
| 11 | 11 | 11 | 0,09 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | občerstvení (1), inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: jih (14), šéf (13), míč (12), síť (12), čas (12), myš (11), zpěv (11), běh (10), déšť (10), sun (10), vaz (10), věž (10), zub (10), džíny (9), hněv (9), hřích (9), man (9), pusa (9), pár (9), sex (9)

Pořadí tipů u 5 nejtěžších:

- **jih** (14 chyb): `o- d- t- e- l- r- p- k- n- v- b- m- s- f- h+ i+ j+`
- **šéf** (13 chyb): `o- d- t- e- l- r- p- k- n- v- b- m- s- f+ é+ š+`
- **míč** (12 chyb): `o- d- t- e- l- r- p- k- n- v- b- m+ y- í+ č+`
- **síť** (12 chyb): `o- d- t- e- l- r- p- k- n- v- b- m- s+ í+ ť+`
- **čas** (12 chyb): `o- d- t- e- l- r- p- k- n- v- b- m- s+ a+ č+`

### common_top2000 · diakritika=separate,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 17,00 | 14 | 34 | 75,0 % | 75,0 % | 75,0 % | 75,0 % | 75,0 % | a | ex (34), du (14), um (14), la (6) |
| 3 | 140 | 140 | 17,54 | 17 | 38 | 90,7 % | 88,6 % | 85,7 % | 71,4 % | 68,6 % | a | loď (38), zeď (38), web (37), fór (36), gól (36) |
| 4 | 313 | 313 | 16,77 | 16 | 35 | 89,8 % | 85,3 % | 82,7 % | 75,4 % | 71,2 % | a | sólo (35), zóna (35), déšť (34), oběť (34), trať (34) |
| 5 | 501 | 501 | 16,96 | 16 | 34 | 93,2 % | 90,2 % | 87,0 % | 76,0 % | 73,1 % | a | balón (34), pečeť (34), skóre (34), taťka (34), špión (34) |
| 6 | 393 | 393 | 15,80 | 15 | 35 | 91,1 % | 87,3 % | 84,0 % | 74,8 % | 70,5 % | a | tvrďák (35), milión (34), pódium (33), sezóna (33), kampaň (32) |
| 7 | 316 | 316 | 15,28 | 15 | 33 | 89,2 % | 84,5 % | 77,8 % | 70,9 % | 66,8 % | a | bowling (33), šampión (32), děťátko (31), maximum (31), pochodeň (31) |
| 8 | 184 | 184 | 14,67 | 14 | 35 | 89,7 % | 84,8 % | 77,7 % | 71,2 % | 66,3 % | a | náklaďák (35), software (32), útočiště (28), impérium (27), reportér (27) |
| 9 | 86 | 86 | 15,07 | 14 | 34 | 91,9 % | 89,5 % | 88,4 % | 81,4 % | 72,1 % | a | hollywood (34), excelence (31), existence (29), atmosféra (25), džentlmen (24) |
| 10 | 48 | 48 | 15,02 | 14,5 | 31 | 91,7 % | 89,6 % | 85,4 % | 83,3 % | 75,0 % | a | washington (31), experiment (28), homosexuál (27), sebevražda (23), fotografie (22) |
| 11 | 11 | 11 | 14,36 | 12 | 29 | 100,0 % | 81,8 % | 81,8 % | 72,7 % | 63,6 % | a | mimozemšťan (29), inteligence (23), profesionál (18), čarodějnice (16), veličenstvo (13) |
| 12 | 3 | 3 | 12,00 | 12 | 19 | 66,7 % | 66,7 % | 66,7 % | 66,7 % | 66,7 % | a | identifikace (19), společenství (12), ministerstvo (5) |
| 13 | 1 | 1 | 10,00 | 10 | 10 | 100,0 % | 100,0 % | 100,0 % | 0,0 % | 0,0 % | a | viceprezident (10) |

Nejtěžší slova celkově: loď (38), zeď (38), web (37), fór (36), gól (36), kód (36), tón (36), náklaďák (35), síť (35), sólo (35), tvrďák (35), zóna (35), balón (34), daň (34), déšť (34), ex (34), hollywood (34), kůň (34), milión (34), oběť (34)

### common_top2000 · diakritika=separate,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 3,25 | 3,5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (5), um (4), la (3), du (1) |
| 3 | 140 | 140 | 16,58 | 15 | 37 | 89,3 % | 85,0 % | 82,1 % | 73,6 % | 70,7 % | o | síť (37), web (36), daň (35), kůň (35), loď (34) |
| 4 | 313 | 313 | 16,47 | 16 | 35 | 91,1 % | 87,5 % | 84,0 % | 74,1 % | 70,0 % | a | tkáň (35), sólo (34), text (34), zóna (34), taxi (33) |
| 5 | 501 | 501 | 16,68 | 15 | 34 | 94,0 % | 90,0 % | 86,8 % | 77,8 % | 73,1 % | a | balón (34), luxus (34), skóre (34), špión (34), kodex (33) |
| 6 | 393 | 393 | 15,69 | 15 | 34 | 90,3 % | 87,5 % | 85,2 % | 75,8 % | 69,7 % | a | tvrďák (34), expert (33), úroveň (33), kampaň (31), parťák (31) |
| 7 | 316 | 316 | 15,10 | 15 | 33 | 88,6 % | 83,5 % | 77,2 % | 70,6 % | 65,5 % | a | šampión (33), bowling (32), děťátko (31), čtvrťák (31), pochodeň (30) |
| 8 | 184 | 184 | 14,15 | 14 | 29 | 89,1 % | 85,9 % | 80,4 % | 69,0 % | 62,5 % | a | náklaďák (29), obžaloba (27), útočiště (27), stížnost (26), impérium (25) |
| 9 | 86 | 86 | 13,58 | 13 | 27 | 87,2 % | 82,6 % | 79,1 % | 66,3 % | 61,6 % | e | hollywood (27), atmosféra (26), důstojník (26), excelence (26), chemikálie (25) |
| 10 | 48 | 48 | 12,92 | 13,5 | 25 | 87,5 % | 77,1 % | 70,8 % | 66,7 % | 60,4 % | e | sebevražda (25), nadporučík (22), washington (22), experiment (20), objednávka (20) |
| 11 | 11 | 11 | 10,64 | 11 | 18 | 72,7 % | 72,7 % | 63,6 % | 54,5 % | 36,4 % | i | mimozemšťan (18), inteligence (15), prostitutka (15), čarodějnice (14), kriminálník (11) |
| 12 | 3 | 3 | 6,00 | 7 | 8 | 66,7 % | 33,3 % | 0,0 % | 0,0 % | 0,0 % | e | společenství (8), ministerstvo (7), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: síť (37), web (36), daň (35), kůň (35), tkáň (35), balón (34), loď (34), luxus (34), skóre (34), sólo (34), text (34), tvrďák (34), zeď (34), zóna (34), špión (34), býk (33), expert (33), kodex (33), praxe (33), taxi (33)

### common_top2000 · diakritika=separate,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 23,50 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | ex (35), um (22), du (20), la (17) |
| 3 | 140 | 140 | 23,09 | 22 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | loď (38), zeď (38), web (37), síť (36), daň (35) |
| 4 | 313 | 313 | 21,61 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | déšť (35), oběť (35), trať (35), text (34), tkáň (34) |
| 5 | 501 | 501 | 22,08 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | pečeť (35), taťka (35), feťák (34), foťák (34), plášť (34) |
| 6 | 393 | 393 | 21,14 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | tvrďák (35), kampaň (33), parťák (33), spoušť (33), drsňák (32) |
| 7 | 316 | 316 | 20,76 | 20 | 33 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,7 % | a | bowling (33), děťátko (32), maximum (32), pochodeň (32), skříňka (32) |
| 8 | 184 | 184 | 20,73 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | náklaďák (35), software (32), obžaloba (31), stížnost (30), biologie (29) |
| 9 | 86 | 86 | 21,03 | 20,5 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 97,7 % | a | hollywood (34), excelence (32), existence (30), džentlmen (29), peněženka (29) |
| 10 | 48 | 48 | 20,46 | 20 | 31 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 97,9 % | a | washington (31), experiment (29), homosexuál (28), sebevražda (28), fotografie (27) |
| 11 | 11 | 11 | 20,09 | 19 | 30 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | mimozemšťan (30), inteligence (28), profesionál (23), čarodějnice (21), veličenstvo (20) |
| 12 | 3 | 3 | 19,33 | 19 | 24 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | identifikace (24), společenství (19), ministerstvo (15) |
| 13 | 1 | 1 | 17,00 | 17 | 17 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezident (17) |

Nejtěžší slova celkově: loď (38), zeď (38), web (37), síť (36), daň (35), déšť (35), ex (35), kůň (35), náklaďák (35), oběť (35), pečeť (35), taťka (35), trať (35), tvrďák (35), box (34), feťák (34), foťák (34), hollywood (34), plášť (34), poušť (34)

### common_top2000 · diakritika=separate,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 140 | 140 | 5,00 | 5 | 14 | 27,1 % | 17,1 % | 12,1 % | 4,3 % | 3,6 % | o | jih (14), šéf (13), míč (12), síť (12), čas (12) |
| 4 | 313 | 313 | 4,04 | 4 | 10 | 13,4 % | 5,8 % | 2,2 % | 0,0 % | 0,0 % | d | upír (10), zpěv (10), čáry (10), hněv (9), mnich (9) |
| 5 | 501 | 501 | 3,08 | 3 | 8 | 3,6 % | 0,4 % | 0,0 % | 0,0 % | 0,0 % | r | kytky (8), páteř (8), chudák (7), hudba (7), jizva (7) |
| 6 | 393 | 393 | 2,16 | 2 | 7 | 0,8 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | hvězdy (7), mluvčí (7), věřící (7), byznys (6), průměr (6) |
| 7 | 316 | 316 | 1,41 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | princip (5), průšvih (5), zápěstí (5), cizinec (4), dětství (4) |
| 8 | 184 | 184 | 0,88 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | impérium (4), zápisník (4), instinkt (3), násilník (3), publikum (3) |
| 9 | 86 | 86 | 0,52 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), důstojník (2), kamarádka (2), manhattan (2), poradkyně (2) |
| 10 | 48 | 48 | 0,35 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministryně (2), zástupkyně (2), homosexuál (1), informátor (1), katastrofa (1) |
| 11 | 11 | 11 | 0,09 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | občerstvení (1), inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: jih (14), šéf (13), míč (12), síť (12), čas (12), myš (11), běh (10), sun (10), upír (10), vaz (10), věž (10), zpěv (10), zub (10), čáry (10), hněv (9), man (9), mnich (9), pusa (9), pár (9), sex (9)

### common_top2000 · diakritika=separate,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 9 | 86 | 86 | 0,52 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), důstojník (2), kamarádka (2), manhattan (2), poradkyně (2) |
| 10 | 48 | 48 | 0,35 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministryně (2), zástupkyně (2), homosexuál (1), informátor (1), katastrofa (1) |
| 11 | 11 | 11 | 0,09 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | občerstvení (1), inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: prázdniny (3), důstojník (2), ex (2), kamarádka (2), manhattan (2), ministryně (2), poradkyně (2), právnička (2), skladiště (2), zahraničí (2), zástupkyně (2), záznamník (2), adrenalin (1), alkoholik (1), atmosféra (1), bohatství (1), hollywood (1), homosexuál (1), informátor (1), instrukce (1)

### common_top2000 · diakritika=merged,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 131 | 133 | 4,47 | 5 | 10 | 17,6 % | 7,6 % | 3,1 % | 0,0 % | 0,0 % | o | šíp (10), liz (9), tep (9), vaz (9), jih (8) |
| 4 | 298 | 301 | 3,08 | 3 | 8 | 2,0 % | 0,3 % | 0,0 % | 0,0 % | 0,0 % | a | šaty (8), golf (7), jazz (7), plyn (7), zisk (7) |
| 5 | 487 | 489 | 2,40 | 2 | 7 | 0,2 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úsměv (7), firma (6), košík (6), nápis (6), pivko (6) |
| 6 | 400 | 401 | 1,64 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (5), postup (5), vzduch (5), výstup (5), zmínka (5) |
| 7 | 325 | 326 | 1,13 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), strejda (4), chirurg (3) |
| 8 | 187 | 187 | 0,66 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | guvernér (3), mercedes (3), reverend (3), definice (2), detektiv (2) |
| 9 | 95 | 95 | 0,46 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hollywood (3), důstojník (2), kamarádka (2), laboratoř (2), manhattan (2) |
| 10 | 47 | 47 | 0,17 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | informátor (1), katastrofa (1), komunikace (1), ministryně (1), nadporučík (1) |
| 11 | 13 | 13 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0), občerstvení (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: šíp (10), liz (9), tep (9), vaz (9), jih (8), krk (8), man (8), vlk (8), věk (8), zoe (8), šaty (8), blb (7), dům (7), gin (7), golf (7), jazz (7), jen (7), kat (7), moc/moč (7), myš (7)

Pořadí tipů u 5 nejtěžších:

- **šíp** (10 chyb): `o- e- a- i+ t- d- c- r- g- h- l- p+ s+`
- **liz** (9 chyb): `o- e- a- i+ t- d- c- r- g- h- l+ z+`
- **tep** (9 chyb): `o- e+ d- l- z- c- s- b- j- k- p+ t+`
- **vaz** (9 chyb): `o- e- a+ d- l- r- h- s- k- m- v+ z+`
- **jih** (8 chyb): `o- e- a- i+ t- d- c- r- g- h+ j+`

### common_top2000 · diakritika=merged,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 14,25 | 13,5 | 22 | 100,0 % | 100,0 % | 75,0 % | 75,0 % | 75,0 % | a | ex (22), um (14), du (13), la (8) |
| 3 | 131 | 133 | 11,82 | 12 | 22 | 87,0 % | 82,4 % | 71,0 % | 59,5 % | 51,1 % | a | web (22), box (21), sex (21), ego (20), gin (20) |
| 4 | 298 | 301 | 11,23 | 11 | 21 | 83,6 % | 77,9 % | 71,5 % | 59,4 % | 46,3 % | a | text (21), gang (20), taxi (20), alfa (19), blog (19) |
| 5 | 487 | 489 | 11,32 | 12 | 20 | 88,5 % | 80,9 % | 72,9 % | 60,4 % | 51,5 % | a | luxus (20), garáž (19), kodex (19), praxe (19), taxík (19) |
| 6 | 400 | 401 | 10,62 | 11 | 19 | 84,2 % | 78,2 % | 73,0 % | 57,2 % | 46,5 % | a | expert (19), graham (18), granát (18), afrika (17), anglie (17) |
| 7 | 325 | 326 | 9,94 | 10 | 19 | 81,5 % | 72,6 % | 62,2 % | 46,2 % | 34,2 % | a | maximum (19), bowling (18), energie (18), exploze (18), galaxie (18) |
| 8 | 187 | 187 | 9,75 | 10 | 17 | 79,7 % | 68,4 % | 59,9 % | 41,7 % | 31,0 % | a | biologie (17), fotograf (17), generace (17), guvernér (17), software (17) |
| 9 | 95 | 95 | 9,33 | 9 | 19 | 71,6 % | 62,1 % | 56,8 % | 40,0 % | 26,3 % | a | excelence (19), hollywood (19), existence (17), filozofie (16), generátor (16) |
| 10 | 47 | 47 | 9,06 | 9 | 16 | 74,5 % | 63,8 % | 51,1 % | 34,0 % | 27,7 % | a | experiment (16), washington (16), fotografie (15), homosexuál (15), katastrofa (15) |
| 11 | 13 | 13 | 9,54 | 9 | 16 | 76,9 % | 69,2 % | 53,8 % | 38,5 % | 38,5 % | a | inteligence (16), technologie (14), psychologie (13), profesionál (12), čarodějnice (12) |
| 12 | 3 | 3 | 8,00 | 7 | 13 | 66,7 % | 33,3 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (13), ministerstvo (7), společenství (4) |
| 13 | 1 | 1 | 7,00 | 7 | 7 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (7) |

Nejtěžší slova celkově: ex (22), web (22), box (21), sex (21), text (21), ego (20), gang (20), gin (20), gól (20), luxus (20), taxi (20), alfa (19), blog (19), dong (19), excelence (19), expert (19), fór (19), garáž (19), gauč (19), golf (19)

### common_top2000 · diakritika=merged,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 3,25 | 3,5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (5), um (4), la (3), du (1) |
| 3 | 131 | 133 | 11,51 | 12 | 22 | 80,9 % | 77,1 % | 71,0 % | 60,3 % | 52,7 % | o | web (22), box (21), sex (21), fór (20), šéf (20) |
| 4 | 298 | 301 | 10,94 | 11 | 21 | 82,6 % | 77,9 % | 69,5 % | 53,4 % | 44,6 % | a | jojo (21), text (21), esej (20), jana (20), jazz (20) |
| 5 | 487 | 489 | 11,23 | 11 | 20 | 88,5 % | 80,9 % | 75,2 % | 59,8 % | 49,7 % | a | luxus (20), garáž (19), kodex (19), praxe (19), taxík (19) |
| 6 | 400 | 401 | 10,56 | 11 | 19 | 85,0 % | 77,0 % | 70,8 % | 54,5 % | 44,2 % | a | expert (19), graham (18), granát (18), afrika (17), anglie (17) |
| 7 | 325 | 326 | 9,83 | 10 | 19 | 81,2 % | 72,3 % | 62,8 % | 42,5 % | 33,8 % | a | maximum (19), bowling (18), exploze (18), fanynka (18), galaxie (18) |
| 8 | 187 | 187 | 9,66 | 9 | 18 | 82,4 % | 71,7 % | 58,8 % | 38,0 % | 32,6 % | a | prototyp (18), brambory (17), obhajoba (17), kalhotky (16), kolegyně (16) |
| 9 | 95 | 95 | 9,03 | 9 | 19 | 73,7 % | 58,9 % | 52,6 % | 34,7 % | 28,4 % | e | excelence (19), hollywood (19), existence (17), filozofie (16), frekvence (15) |
| 10 | 47 | 47 | 8,70 | 8 | 16 | 74,5 % | 55,3 % | 44,7 % | 36,2 % | 25,5 % | e | washington (16), experiment (15), objednávka (15), fotografie (14), homosexuál (14) |
| 11 | 13 | 13 | 8,31 | 8 | 13 | 61,5 % | 53,8 % | 46,2 % | 23,1 % | 23,1 % | i | prostitutka (13), psychologie (13), čarodějnice (12), profesionál (10), občerstvení (9) |
| 12 | 3 | 3 | 5,00 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministerstvo (7), společenství (5), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: web (22), box (21), jojo (21), sex (21), text (21), esej (20), fór (20), jana (20), jazz (20), luxus (20), taxi (20), šéf (20), alfa (19), ego (19), excelence (19), expert (19), garáž (19), gin (19), gól (19), hollywood (19)

### common_top2000 · diakritika=merged,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 14,50 | 13 | 22 | 100,0 % | 100,0 % | 100,0 % | 75,0 % | 50,0 % | a | ex (22), um (15), du (11), la (10) |
| 3 | 131 | 133 | 12,68 | 13 | 22 | 96,9 % | 90,8 % | 83,2 % | 64,9 % | 56,5 % | a | web (22), box (21), sex (21), ego (20), gin (20) |
| 4 | 298 | 301 | 11,77 | 12 | 21 | 91,3 % | 85,2 % | 75,8 % | 59,1 % | 52,7 % | a | text (21), gang (20), taxi (20), alfa (19), blog (19) |
| 5 | 487 | 489 | 12,14 | 12 | 20 | 95,7 % | 91,4 % | 84,8 % | 66,5 % | 59,3 % | a | luxus (20), garáž (19), kodex (19), praxe (19), taxík (19) |
| 6 | 400 | 401 | 11,43 | 12 | 19 | 92,5 % | 87,2 % | 79,8 % | 63,7 % | 54,5 % | a | expert (19), graham (18), granát (18), afrika (17), anglie (17) |
| 7 | 325 | 326 | 10,75 | 11 | 19 | 92,3 % | 86,5 % | 76,0 % | 52,9 % | 41,2 % | a | maximum (19), bowling (18), energie (18), exploze (18), galaxie (18) |
| 8 | 187 | 187 | 10,68 | 11 | 17 | 90,9 % | 84,5 % | 73,3 % | 51,3 % | 39,6 % | a | biologie (17), fotograf (17), generace (17), guvernér (17), software (17) |
| 9 | 95 | 95 | 10,08 | 10 | 19 | 83,2 % | 76,8 % | 65,3 % | 45,3 % | 34,7 % | a | excelence (19), hollywood (19), existence (17), filozofie (16), generátor (16) |
| 10 | 47 | 47 | 9,57 | 9 | 16 | 83,0 % | 76,6 % | 53,2 % | 36,2 % | 27,7 % | a | experiment (16), washington (16), fotografie (15), homosexuál (15), katastrofa (15) |
| 11 | 13 | 13 | 10,15 | 10 | 16 | 92,3 % | 76,9 % | 69,2 % | 38,5 % | 38,5 % | a | inteligence (16), technologie (14), psychologie (13), profesionál (12), čarodějnice (12) |
| 12 | 3 | 3 | 9,00 | 8 | 13 | 66,7 % | 66,7 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (13), ministerstvo (8), společenství (6) |
| 13 | 1 | 1 | 8,00 | 8 | 8 | 100,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (8) |

Nejtěžší slova celkově: ex (22), web (22), box (21), sex (21), text (21), ego (20), gang (20), gin (20), gól (20), luxus (20), taxi (20), alfa (19), blog (19), dong (19), excelence (19), expert (19), fór (19), garáž (19), gauč (19), golf (19)

### common_top2000 · diakritika=merged,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 131 | 133 | 4,47 | 5 | 10 | 17,6 % | 7,6 % | 3,1 % | 0,0 % | 0,0 % | o | šíp (10), liz (9), tep (9), vaz (9), jih (8) |
| 4 | 298 | 301 | 3,18 | 3 | 7 | 1,7 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | jazz (7), plyn (7), táta (7), zisk (7), zmrd (7) |
| 5 | 487 | 489 | 2,84 | 3 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | taťka (6), úsměv (6), čtvrť (6), balón (5), banka (5) |
| 6 | 400 | 401 | 1,65 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (5), vzduch (5), výstup (5), hvězda (4), junior (4) |
| 7 | 325 | 326 | 1,13 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), chirurg (3), chřipka (3) |
| 8 | 187 | 187 | 0,66 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | guvernér (3), mercedes (3), reverend (3), definice (2), detektiv (2) |
| 9 | 95 | 95 | 0,52 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | důstojník (2), hollywood (2), kompromis (2), obchodník (2), plukovník (2) |
| 10 | 47 | 47 | 0,17 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | informátor (1), katastrofa (1), komunikace (1), ministryně (1), nadporučík (1) |
| 11 | 13 | 13 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0), občerstvení (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: šíp (10), liz (9), tep (9), vaz (9), jih (8), krk (8), man (8), vlk (8), věk (8), zoe (8), blb (7), dům (7), gin (7), jazz (7), jen (7), kat (7), moc/moč (7), myš (7), pas/pás (7), plyn (7)

### common_top2000 · diakritika=merged,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 7 | 325 | 326 | 1,13 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), chirurg (3), chřipka (3) |
| 8 | 187 | 187 | 0,66 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | guvernér (3), mercedes (3), reverend (3), definice (2), detektiv (2) |
| 9 | 95 | 95 | 0,45 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | důstojník (2), hollywood (2), kompromis (2), obchodník (2), plukovník (2) |
| 10 | 47 | 47 | 0,17 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | informátor (1), katastrofa (1), komunikace (1), ministryně (1), nadporučík (1) |
| 11 | 13 | 13 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0), občerstvení (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: ministr (4), průmysl (4), průzkum (4), chirurg (3), chřipka (3), guvernér (3), hrudník (3), konkurz (3), kultura (3), lidičky (3), mercedes (3), mluvení (3), myšlení (3), princip (3), průchod (3), průšvih (3), přístup (3), přízvuk (3), reverend (3), rozruch (3)

### common_top2000 · diakritika=merged,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 138 | 140 | 4,56 | 5 | 10 | 18,8 % | 8,7 % | 4,3 % | 0,0 % | 0,0 % | o | vaz (10), šíp (10), liz (9), man (9), tep (9) |
| 4 | 310 | 313 | 3,15 | 3 | 7 | 2,9 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | koza (7), mnich (7), plyn (7), vliv (7), vtip (7) |
| 5 | 499 | 501 | 2,39 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | firma (6), košík (6), nápis (6), smůla (6), výzva (6) |
| 6 | 392 | 393 | 1,61 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | postup (5), výstup (5), boston (4), byznys (4), kostým (4) |
| 7 | 315 | 316 | 1,07 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), hrudník (3), konkurz (3) |
| 8 | 184 | 184 | 0,67 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), publikum (3), vrtulník (3), brambory (2), definice (2) |
| 9 | 86 | 86 | 0,40 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | hollywood (3), důstojník (2), kamarádka (2), laboratoř (2), manhattan (2) |
| 10 | 48 | 48 | 0,19 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | informátor (1), katastrofa (1), komunikace (1), nadporučík (1), prokurátor (1) |
| 11 | 11 | 11 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0), občerstvení (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: vaz (10), šíp (10), liz (9), man (9), tep (9), zoe (9), hoch (8), jih (8), kat (8), krk (8), vlk (8), věk (8), blb (7), dům (7), gin (7), jen (7), koza (7), mnich (7), moc/moč (7), myš (7)

Pořadí tipů u 5 nejtěžších:

- **vaz** (10 chyb): `o- e- a+ d- l- p- h- r- c- k- m- v+ z+`
- **šíp** (10 chyb): `o- e- a- i+ t- d- c- r- g- h- l- p+ s+`
- **liz** (9 chyb): `o- e- a- i+ t- d- c- r- g- h- l+ z+`
- **man** (9 chyb): `o- e- a+ d- l- p- h- r- c- k- m+ n+`
- **tep** (9 chyb): `o- e+ d- l- z- c- s- b- j- k- p+ t+`

### common_top2000 · diakritika=merged,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 14,00 | 12,5 | 23 | 100,0 % | 100,0 % | 75,0 % | 75,0 % | 75,0 % | a | ex (23), um (13), du (12), la (8) |
| 3 | 138 | 140 | 12,17 | 12 | 23 | 87,7 % | 83,3 % | 72,5 % | 58,0 % | 52,2 % | a | web (23), box (22), sex (22), ego (21), gin (21) |
| 4 | 310 | 313 | 11,51 | 11 | 22 | 84,2 % | 78,7 % | 72,6 % | 54,8 % | 49,4 % | a | text (22), gang (21), taxi (21), alfa (20), blog (20) |
| 5 | 499 | 501 | 11,66 | 12 | 21 | 88,8 % | 81,4 % | 75,8 % | 62,1 % | 52,9 % | a | luxus (21), garáž (20), kodex (20), praxe (20), taxík (20) |
| 6 | 392 | 393 | 10,77 | 11 | 20 | 83,9 % | 77,6 % | 70,7 % | 54,6 % | 42,9 % | a | expert (20), chirurg (19), graham (19), granát (19), afrika (18) |
| 7 | 315 | 316 | 10,25 | 10 | 20 | 80,6 % | 72,1 % | 67,3 % | 46,7 % | 36,5 % | a | maximum (20), bowling (19), energie (19), exploze (19), galaxie (19) |
| 8 | 184 | 184 | 10,27 | 10 | 18 | 79,3 % | 72,8 % | 66,3 % | 43,5 % | 35,3 % | a | biologie (18), fotograf (18), generace (18), guvernér (18), software (18) |
| 9 | 86 | 86 | 9,86 | 9,5 | 20 | 77,9 % | 73,3 % | 61,6 % | 37,2 % | 27,9 % | a | excelence (20), hollywood (20), existence (18), filozofie (17), generátor (17) |
| 10 | 48 | 48 | 9,67 | 10 | 17 | 79,2 % | 68,8 % | 58,3 % | 35,4 % | 29,2 % | a | experiment (17), washington (17), fotografie (16), homosexuál (16), katastrofa (16) |
| 11 | 11 | 11 | 9,27 | 8 | 17 | 81,8 % | 72,7 % | 36,4 % | 27,3 % | 27,3 % | a | inteligence (17), profesionál (13), čarodějnice (13), specialista (9), klimatizace (8) |
| 12 | 3 | 3 | 9,00 | 7 | 14 | 66,7 % | 33,3 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (14), společenství (7), ministerstvo (6) |
| 13 | 1 | 1 | 7,00 | 7 | 7 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (7) |

Nejtěžší slova celkově: ex (23), web (23), box (22), sex (22), text (22), ego (21), gang (21), gin (21), gól (21), luxus (21), taxi (21), alfa (20), blog (20), dong (20), excelence (20), expert (20), fór (20), garáž (20), gauč (20), golf (20)

### common_top2000 · diakritika=merged,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 3,25 | 3,5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (5), um (4), la (3), du (1) |
| 3 | 138 | 140 | 11,88 | 12 | 23 | 81,9 % | 78,3 % | 72,5 % | 60,9 % | 55,1 % | o | web (23), box (22), sex (22), fór (21), šéf (21) |
| 4 | 310 | 313 | 11,32 | 11 | 22 | 83,2 % | 78,7 % | 70,6 % | 55,2 % | 46,8 % | a | jojo (22), text (22), esej (21), jana (21), jazz (21) |
| 5 | 499 | 501 | 11,54 | 12 | 21 | 89,4 % | 81,2 % | 75,8 % | 59,5 % | 50,7 % | a | luxus (21), garáž (20), kodex (20), praxe (20), taxík (20) |
| 6 | 392 | 393 | 10,74 | 11 | 20 | 84,7 % | 76,5 % | 70,2 % | 52,8 % | 42,6 % | a | expert (20), chirurg (19), graham (19), granát (19), afrika (18) |
| 7 | 315 | 316 | 10,04 | 9 | 20 | 80,3 % | 72,4 % | 62,5 % | 42,9 % | 35,6 % | a | maximum (20), bowling (19), exploze (19), fanynka (19), galaxie (19) |
| 8 | 184 | 184 | 9,96 | 9 | 19 | 81,5 % | 71,2 % | 58,2 % | 42,9 % | 35,3 % | a | obhajoba (19), bojovník (17), charakter (17), prodejce (17), prototyp (17) |
| 9 | 86 | 86 | 9,01 | 9 | 20 | 69,8 % | 58,1 % | 53,5 % | 34,9 % | 30,2 % | e | hollywood (20), excelence (19), chemikálie (18), existence (17), filozofie (15) |
| 10 | 48 | 48 | 8,98 | 8 | 17 | 77,1 % | 56,2 % | 45,8 % | 35,4 % | 27,1 % | e | washington (17), experiment (16), objednávka (16), homosexuál (15), technologie (15) |
| 11 | 11 | 11 | 7,45 | 7 | 12 | 54,5 % | 36,4 % | 27,3 % | 27,3 % | 18,2 % | i | inteligence (12), prostitutka (12), čarodějnice (11), profesionál (8), občerstvení (7) |
| 12 | 3 | 3 | 5,00 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministerstvo (7), společenství (5), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: web (23), box (22), jojo (22), sex (22), text (22), esej (21), fór (21), jana (21), jazz (21), luxus (21), taxi (21), šéf (21), alfa (20), ego (20), expert (20), garáž (20), gin (20), gól (20), hollywood (20), jang (20)

### common_top2000 · diakritika=merged,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 14,50 | 12,5 | 23 | 100,0 % | 100,0 % | 100,0 % | 75,0 % | 50,0 % | a | ex (23), um (14), du (11), la (10) |
| 3 | 138 | 140 | 12,99 | 13 | 23 | 97,1 % | 91,3 % | 84,1 % | 66,7 % | 58,7 % | a | web (23), box (22), sex (22), ego (21), gin (21) |
| 4 | 310 | 313 | 12,05 | 12 | 22 | 91,6 % | 85,8 % | 76,8 % | 60,6 % | 52,6 % | a | text (22), gang (21), taxi (21), alfa (20), blog (20) |
| 5 | 499 | 501 | 12,38 | 12 | 21 | 95,8 % | 91,6 % | 85,2 % | 68,5 % | 59,3 % | a | luxus (21), garáž (20), kodex (20), praxe (20), taxík (20) |
| 6 | 392 | 393 | 11,52 | 12 | 20 | 92,3 % | 87,0 % | 79,3 % | 62,0 % | 50,8 % | a | expert (20), chirurg (19), graham (19), granát (19), afrika (18) |
| 7 | 315 | 316 | 10,96 | 11 | 20 | 92,1 % | 86,0 % | 75,2 % | 54,3 % | 41,0 % | a | maximum (20), bowling (19), energie (19), exploze (19), galaxie (19) |
| 8 | 184 | 184 | 11,10 | 11 | 18 | 90,8 % | 85,9 % | 74,5 % | 54,3 % | 41,3 % | a | biologie (18), fotograf (18), generace (18), guvernér (18), software (18) |
| 9 | 86 | 86 | 10,50 | 10 | 20 | 86,0 % | 79,1 % | 70,9 % | 46,5 % | 33,7 % | a | excelence (20), hollywood (20), existence (18), filozofie (17), generátor (17) |
| 10 | 48 | 48 | 10,15 | 9,5 | 17 | 85,4 % | 72,9 % | 62,5 % | 43,8 % | 29,2 % | a | experiment (17), washington (17), fotografie (16), homosexuál (16), katastrofa (16) |
| 11 | 11 | 11 | 9,91 | 9 | 17 | 90,9 % | 81,8 % | 72,7 % | 27,3 % | 27,3 % | a | inteligence (17), profesionál (13), čarodějnice (13), specialista (10), klimatizace (9) |
| 12 | 3 | 3 | 9,67 | 8 | 14 | 100,0 % | 66,7 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (14), společenství (8), ministerstvo (7) |
| 13 | 1 | 1 | 8,00 | 8 | 8 | 100,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (8) |

Nejtěžší slova celkově: ex (23), web (23), box (22), sex (22), text (22), ego (21), gang (21), gin (21), gól (21), luxus (21), taxi (21), alfa (20), blog (20), dong (20), excelence (20), expert (20), fór (20), garáž (20), gauč (20), golf (20)

### common_top2000 · diakritika=merged,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 3 | 138 | 140 | 4,56 | 5 | 10 | 18,8 % | 8,7 % | 4,3 % | 0,0 % | 0,0 % | o | vaz (10), šíp (10), liz (9), man (9), tep (9) |
| 4 | 310 | 313 | 3,21 | 3 | 7 | 1,9 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | mnich (7), plyn (7), vliv (7), vtip (7), zisk (7) |
| 5 | 499 | 501 | 2,44 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | čtvrť (6), žízeň (6), balík (5), blbec (5), bonus (5) |
| 6 | 392 | 393 | 1,62 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | biskup (4), boston (4), chirurg (4), cirkus (4), kufřík (4) |
| 7 | 315 | 316 | 1,06 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), hrudník (3), konkurz (3) |
| 8 | 184 | 184 | 0,67 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), publikum (3), vrtulník (3), definice (2), detektiv (2) |
| 9 | 86 | 86 | 0,50 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | excelence (2), filozofie (2), frekvence (2), hollywood (2), kompromis (2) |
| 10 | 48 | 48 | 0,19 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | informátor (1), katastrofa (1), komunikace (1), nadporučík (1), prokurátor (1) |
| 11 | 11 | 11 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0), občerstvení (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: vaz (10), šíp (10), liz (9), man (9), tep (9), zoe (9), hoch (8), jih (8), kat (8), krk (8), vlk (8), věk (8), blb (7), dům (7), gin (7), jen (7), mnich (7), moc/moč (7), myš (7), nůž (7)

### common_top2000 · diakritika=merged,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 4 | 4 | 0,75 | 0,5 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | ex (2), la (1), du (0), um (0) |
| 8 | 184 | 184 | 0,67 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), publikum (3), vrtulník (3), definice (2), detektiv (2) |
| 9 | 86 | 86 | 0,40 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | důstojník (2), kamarádka (2), manhattan (2), právnička (2), prázdniny (2) |
| 10 | 48 | 48 | 0,19 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | informátor (1), katastrofa (1), komunikace (1), nadporučík (1), prokurátor (1) |
| 11 | 11 | 11 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | inteligence (0), klimatizace (0), kriminálník (0), mimozemšťan (0), občerstvení (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), společenství (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: instinkt (3), publikum (3), vrtulník (3), definice (2), detektiv (2), doktorka (2), důstojník (2), epidemie (2), ex (2), guvernér (2), impérium (2), incident (2), internet (2), kamarádka (2), kontrola (2), kukuřice (2), manhattan (2), mercedes (2), monstrum (2), neštěstí (2)

### common_hunspell · diakritika=separate,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,38 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (3), du (2), op (2), um (2), la (1) |
| 3 | 203 | 203 | 5,65 | 5 | 14 | 37,4 % | 28,1 % | 19,2 % | 7,4 % | 4,4 % | o | mys (14), býk (13), běh (12), fén (12), mág (12) |
| 4 | 539 | 539 | 4,17 | 4 | 12 | 15,0 % | 8,0 % | 3,7 % | 0,6 % | 0,2 % | a | číča (12), mříž (11), sova (11), džus (10), husa (10) |
| 5 | 902 | 902 | 3,27 | 3 | 10 | 5,1 % | 1,6 % | 0,7 % | 0,0 % | 0,0 % | a | tříšť (10), citát (9), hřích (9), sigma (9), sázka (9) |
| 6 | 871 | 871 | 2,40 | 2 | 8 | 1,5 % | 0,2 % | 0,0 % | 0,0 % | 0,0 % | a | nárůst (8), přítěž (8), bulvár (7), byznys (7), humbuk (7) |
| 7 | 766 | 766 | 1,72 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), výsměch (6), brigáda (5), družice (5), portrét (5) |
| 8 | 506 | 506 | 1,26 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | sídliště (5), tvářička (5), bludiště (4), bydliště (4), domovník (4) |
| 9 | 299 | 299 | 0,80 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | prázdniny (3), předtucha (3), rychlovka (3), strážkyně (3), ultimátum (3) |
| 10 | 166 | 166 | 0,61 | 0 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chloroform (4), vzducholoď (4), informátor (3), ministryně (3), nástupiště (3) |
| 11 | 63 | 63 | 0,33 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | kriminalita (2), kriminálník (2), přístaviště (2), španělština (2), alkoholička (1) |
| 12 | 30 | 30 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | naslouchátko (1), poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0) |
| 13 | 11 | 11 | 0,18 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), viceprezident (1), francouzština (0), homosexualita (0), obdivovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: mys (14), býk (13), běh (12), fén (12), mág (12), síť (12), věž (12), číča (12), řiť (12), šéf (12), mříž (11), sex (11), sir (11), sova (11), síň (11), tón (11), věk (11), řád (11), děs (10), džus (10)

Pořadí tipů u 5 nejtěžších:

- **mys** (14 chyb): `o- a- e- i- r- u- á- l- d- t- í- ě- f- b- m+ s+ y+`
- **býk** (13 chyb): `o- a- e- i- r- u- á- l- d- t- í- ě- f- b+ k+ ý+`
- **běh** (12 chyb): `o- a- e- i- r- u- á- l- d- t- í- ě+ v- b+ h+`
- **fén** (12 chyb): `o- a- e- i- r- u- á- l- d- t- í- ě- f+ n+ é+`
- **mág** (12 chyb): `o- a- e- i- r- u- á+ k- p- l- z- c- d- g+ m+`

### common_hunspell · diakritika=separate,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 16,38 | 14 | 32 | 75,0 % | 75,0 % | 75,0 % | 62,5 % | 62,5 % | a | úl (32), oj (27), fa (26), du (14), um (14) |
| 3 | 203 | 203 | 17,16 | 16 | 37 | 92,6 % | 88,2 % | 84,2 % | 73,9 % | 70,0 % | a | wan (37), web (37), loď (36), píď (36), záď (36) |
| 4 | 539 | 539 | 16,57 | 15 | 35 | 92,2 % | 87,0 % | 83,5 % | 75,3 % | 72,0 % | a | méďa (35), příď (35), pouť (34), trať (34), jóga (33) |
| 5 | 902 | 902 | 16,45 | 15 | 37 | 91,7 % | 88,0 % | 85,6 % | 79,3 % | 74,4 % | a | tweet (37), twist (36), swing (35), loďka (34), pečeť (34) |
| 6 | 871 | 871 | 15,61 | 15 | 35 | 91,8 % | 87,9 % | 84,8 % | 75,9 % | 70,3 % | a | newton (35), bonbón (33), tvrďák (33), absťák (32), milión (32) |
| 7 | 766 | 766 | 15,17 | 14 | 34 | 90,7 % | 88,3 % | 82,9 % | 72,2 % | 67,2 % | a | tequila (34), western (34), bowling (33), koťátko (33), loďstvo (33) |
| 8 | 506 | 506 | 14,79 | 14 | 34 | 90,7 % | 88,1 % | 81,4 % | 69,4 % | 64,8 % | a | hardware (34), browning (33), firewall (33), náklaďák (33), obchoďák (32) |
| 9 | 299 | 299 | 13,68 | 13 | 31 | 93,0 % | 83,9 % | 77,3 % | 67,6 % | 61,5 % | a | křesťanka (31), excelence (30), projížďka (30), vězeňkyně (28), neviňátko (27) |
| 10 | 166 | 166 | 13,55 | 12 | 30 | 89,2 % | 82,5 % | 75,9 % | 60,2 % | 54,2 % | a | vzducholoď (30), pojišťovna (29), puberťačka (29), exmanželka (27), experiment (27) |
| 11 | 63 | 63 | 13,79 | 15 | 32 | 84,1 % | 74,6 % | 69,8 % | 60,3 % | 57,1 % | a | quarterback (32), mimozemšťan (29), toxikologie (27), kondicionér (23), transportér (23) |
| 12 | 30 | 30 | 13,30 | 14 | 25 | 83,3 % | 73,3 % | 70,0 % | 60,0 % | 56,7 % | a | heterosexuál (25), poddůstojník (23), severovýchod (23), identifikace (19), přemožitelka (19) |
| 13 | 11 | 11 | 14,09 | 16 | 24 | 81,8 % | 81,8 % | 81,8 % | 63,6 % | 63,6 % | a | homosexualita (24), velvyslankyně (18), zaměstnankyně (18), francouzština (17), profesionálka (16) |
| 14 | 6 | 6 | 11,50 | 11,5 | 17 | 83,3 % | 83,3 % | 83,3 % | 50,0 % | 50,0 % | a | vyšetřovatelka (17), dělostřelectvo (15), představenstvo (13), roztleskávačka (10), spolupracovník (9) |
| 15 | 1 | 1 | 8,00 | 8 | 8 | 100,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (8) |

Nejtěžší slova celkově: tweet (37), wan (37), web (37), loď (36), píď (36), twist (36), záď (36), méďa (35), newton (35), příď (35), swing (35), síť (35), řiť (35), fór (34), gól (34), hardware (34), kód (34), loďka (34), mód (34), pečeť (34)

### common_hunspell · diakritika=separate,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 5,25 | 5,5 | 9 | 37,5 % | 25,0 % | 12,5 % | 0,0 % | 0,0 % | a | úl (9), ar (8), op (7), um (6), oj (5) |
| 3 | 203 | 203 | 16,25 | 15 | 36 | 88,2 % | 83,7 % | 80,3 % | 72,4 % | 65,0 % | o | kůl (36), síť (35), řiť (35), daň (34), síň (34) |
| 4 | 539 | 539 | 16,06 | 15 | 35 | 91,8 % | 87,2 % | 81,8 % | 73,7 % | 68,3 % | a | pouť (35), trať (35), méďa (34), příď (34), text (34) |
| 5 | 902 | 902 | 16,13 | 15 | 36 | 90,9 % | 88,1 % | 84,5 % | 76,4 % | 71,6 % | a | tweet (36), loďka (35), twist (35), kanón (34), swing (34) |
| 6 | 871 | 871 | 15,53 | 15 | 34 | 91,0 % | 87,9 % | 84,7 % | 74,5 % | 71,4 % | a | newton (34), tvrďák (34), absťák (32), kampaň (32), parťák (32) |
| 7 | 766 | 766 | 15,11 | 15 | 34 | 90,2 % | 87,2 % | 83,8 % | 72,2 % | 67,1 % | a | loďstvo (34), tequila (34), blonďák (33), ďáblice (33), western (32) |
| 8 | 506 | 506 | 14,56 | 14 | 32 | 91,9 % | 88,1 % | 81,0 % | 70,0 % | 65,0 % | a | diagnóza (32), průstřel (32), výhrůžka (32), pochodeň (31), prognóza (31) |
| 9 | 299 | 299 | 13,41 | 13 | 30 | 89,0 % | 84,6 % | 77,9 % | 67,6 % | 61,5 % | a | křesťanka (30), důstojník (29), excelence (29), protiútok (28), projížďka (27) |
| 10 | 166 | 166 | 13,30 | 12 | 28 | 87,3 % | 77,7 % | 72,9 % | 60,2 % | 54,2 % | a | hospodyňka (28), vzducholoď (27), východisko (26), pojišťovna (25), puberťačka (25) |
| 11 | 63 | 63 | 11,95 | 11 | 25 | 81,0 % | 73,0 % | 69,8 % | 58,7 % | 44,4 % | e | mimozemšťan (25), psycholožka (25), toxikologie (24), quarterback (22), trojúhelník (22) |
| 12 | 30 | 30 | 11,13 | 10 | 22 | 90,0 % | 80,0 % | 73,3 % | 46,7 % | 36,7 % | e | poddůstojník (22), severovýchod (20), přemožitelka (19), šéfinspektor (19), encyklopedie (17) |
| 13 | 11 | 11 | 10,18 | 12 | 17 | 72,7 % | 63,6 % | 63,6 % | 63,6 % | 54,5 % | a | ošetřovatelka (17), homosexualita (13), obdivovatelka (13), profesionálka (13), velvyslankyně (12) |
| 14 | 6 | 6 | 9,50 | 9,5 | 14 | 83,3 % | 66,7 % | 66,7 % | 33,3 % | 33,3 % | v | vyšetřovatelka (14), dělostřelectvo (13), roztleskávačka (10), spolupracovník (9), administrativa (7) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: kůl (36), tweet (36), loďka (35), pouť (35), síť (35), trať (35), twist (35), řiť (35), daň (34), kanón (34), loďstvo (34), méďa (34), newton (34), příď (34), swing (34), síň (34), tequila (34), text (34), tvrďák (34), balón (33)

### common_hunspell · diakritika=separate,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 21,50 | 19,5 | 32 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | oj (32), fa (31), um (22), du (20), op (19) |
| 3 | 203 | 203 | 22,63 | 21 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | wan (37), web (37), loď (36), píď (36), záď (36) |
| 4 | 539 | 539 | 21,71 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | méďa (35), příď (35), pouť (34), trať (34), dlaň (33) |
| 5 | 902 | 902 | 21,67 | 21 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | tweet (37), twist (36), swing (35), loďka (34), pečeť (34) |
| 6 | 871 | 871 | 21,16 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,9 % | a | newton (35), tvrďák (33), absťák (32), kampaň (32), maxima (32) |
| 7 | 766 | 766 | 20,76 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,3 % | a | tequila (34), western (34), bowling (33), koťátko (33), loďstvo (33) |
| 8 | 506 | 506 | 20,21 | 20 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,8 % | a | hardware (34), browning (33), firewall (33), náklaďák (33), obchoďák (32) |
| 9 | 299 | 299 | 19,88 | 20 | 31 | 100,0 % | 100,0 % | 100,0 % | 99,7 % | 99,3 % | a | excelence (31), křesťanka (31), projížďka (30), vězeňkyně (29), džentlmen (28) |
| 10 | 166 | 166 | 19,33 | 18,5 | 30 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,2 % | a | vzducholoď (30), pojišťovna (29), puberťačka (29), exmanželka (28), experiment (28) |
| 11 | 63 | 63 | 19,02 | 18 | 32 | 100,0 % | 100,0 % | 100,0 % | 98,4 % | 96,8 % | a | quarterback (32), mimozemšťan (29), toxikologie (28), trajektorie (26), harmonogram (25) |
| 12 | 30 | 30 | 19,17 | 18,5 | 26 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | heterosexuál (26), identifikace (24), poddůstojník (24), přemožitelka (24), defibrilátor (23) |
| 13 | 11 | 11 | 18,82 | 18 | 25 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | homosexualita (25), francouzština (22), ošetřovatelka (22), profesionálka (21), zaměstnankyně (19) |
| 14 | 6 | 6 | 17,67 | 18,5 | 21 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | vyšetřovatelka (21), dělostřelectvo (20), představenstvo (20), roztleskávačka (17), administrativa (15) |
| 15 | 1 | 1 | 16,00 | 16 | 16 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezidentka (16) |

Nejtěžší slova celkově: tweet (37), wan (37), web (37), loď (36), píď (36), twist (36), záď (36), méďa (35), newton (35), příď (35), swing (35), síť (35), řiť (35), daň (34), hardware (34), loďka (34), pečeť (34), pouť (34), síň (34), taťka (34)

### common_hunspell · diakritika=separate,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,38 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (3), du (2), op (2), um (2), la (1) |
| 3 | 203 | 203 | 5,72 | 5 | 13 | 36,9 % | 29,1 % | 21,7 % | 9,9 % | 4,9 % | o | býk (13), kód (13), běh (12), fén (12), tyč (12) |
| 4 | 539 | 539 | 4,29 | 4 | 11 | 16,9 % | 9,6 % | 4,3 % | 0,6 % | 0,0 % | a | huba (11), mříž (11), póza (11), džus (10), jóga (10) |
| 5 | 902 | 902 | 3,76 | 4 | 9 | 7,4 % | 2,3 % | 0,8 % | 0,0 % | 0,0 % | i | chyba (9), džíny (9), spěch (9), sázka (9), tříšť (9) |
| 6 | 871 | 871 | 2,38 | 2 | 8 | 1,1 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | přítěž (8), byznys (7), hulvát (7), nárůst (7), přítrž (7) |
| 7 | 766 | 766 | 1,73 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), výsměch (6), brigáda (5), družice (5), průmysl (5) |
| 8 | 506 | 506 | 1,45 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dezertér (4), družstvo (4), guvernér (4), mercedes (4), monstrum (4) |
| 9 | 299 | 299 | 0,78 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | prázdniny (3), předtucha (3), strážkyně (3), ultimátum (3), blondýnka (2) |
| 10 | 166 | 166 | 0,67 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | návštěvník (3), průzkumník (3), příslušník (3), zástupkyně (3), alchymista (2) |
| 11 | 63 | 63 | 0,33 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | kriminalita (2), kriminálník (2), přístaviště (2), španělština (2), alkoholička (1) |
| 12 | 30 | 30 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | naslouchátko (1), poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0) |
| 13 | 11 | 11 | 0,18 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), viceprezident (1), francouzština (0), homosexualita (0), obdivovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: býk (13), kód (13), běh (12), fén (12), tyč (12), tón (12), věž (12), řiť (12), řád (12), šéf (12), byt (11), dík (11), huba (11), kůl (11), mříž (11), póza (11), sex (11), sir (11), síť (11), typ (11)

### common_hunspell · diakritika=separate,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,38 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (3), du (2), op (2), um (2), la (1) |
| 10 | 166 | 166 | 0,59 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chloroform (3), podporučík (3), prokurátor (3), vzducholoď (3), východisko (3) |
| 11 | 63 | 63 | 0,33 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | kriminalita (2), kriminálník (2), přístaviště (2), španělština (2), alkoholička (1) |
| 12 | 30 | 30 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | naslouchátko (1), poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0) |
| 13 | 11 | 11 | 0,18 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), viceprezident (1), francouzština (0), homosexualita (0), obdivovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: chloroform (3), podporučík (3), prokurátor (3), vzducholoď (3), východisko (3), úl (3), du (2), informátor (2), instruktor (2), konstrukce (2), kriminalita (2), kriminálník (2), ministryně (2), monsignore (2), nástupiště (2), návštěvník (2), op (2), poustevník (2), průzkumník (2), příslušník (2)

### common_hunspell · diakritika=separate,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,38 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (3), du (2), op (2), um (2), la (1) |
| 3 | 219 | 219 | 5,92 | 6 | 14 | 43,4 % | 31,5 % | 21,5 % | 8,2 % | 5,5 % | o | mys (14), býk (13), mág (13), řiť (13), běh (12) |
| 4 | 555 | 555 | 4,27 | 4 | 14 | 16,4 % | 8,8 % | 5,0 % | 1,6 % | 0,5 % | a | číča (14), husa (13), jóga (12), dudy (11), džus (11) |
| 5 | 926 | 926 | 3,28 | 3 | 10 | 4,8 % | 1,6 % | 0,9 % | 0,0 % | 0,0 % | a | břímě (10), hudba (9), sázka (9), tříšť (9), vzduch (9) |
| 6 | 860 | 860 | 2,41 | 2 | 8 | 1,3 % | 0,3 % | 0,0 % | 0,0 % | 0,0 % | a | dvířka (8), hulvát (8), přítěž (8), bulvár (7), nárůst (7) |
| 7 | 746 | 746 | 1,67 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), brigáda (5), družice (5), průmysl (5), průsmyk (5) |
| 8 | 504 | 504 | 1,24 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | umělkyně (5), zrádkyně (5), domovník (4), kluziště (4), lékárník (4) |
| 9 | 286 | 286 | 0,77 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | pistolník (3), prázdniny (3), strážkyně (3), ultimátum (3), vévodkyně (3) |
| 10 | 164 | 164 | 0,54 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | podporučík (3), prokurátor (3), informátor (2), instruktor (2), konstrukce (2) |
| 11 | 62 | 62 | 0,32 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | alkoholička (2), prostitutka (2), prostěradlo (2), přístaviště (2), dobrovolník (1) |
| 12 | 24 | 24 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0), defibrilátor (0) |
| 13 | 10 | 10 | 0,20 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), viceprezident (1), francouzština (0), homosexualita (0), obdivovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: mys (14), číča (14), býk (13), husa (13), mág (13), řiť (13), běh (12), fén (12), jóga (12), sex (12), sir (12), síť (12), věž (12), řád (12), šéf (12), chán (11), dudy (11), džus (11), mříž (11), smích (11)

Pořadí tipů u 5 nejtěžších:

- **mys** (14 chyb): `o- a- e- i- u- á- r- l- d- t- í- ě- f- b- m+ s+ y+`
- **číča** (14 chyb): `a+ m- o- l- d- á- t- p- n- r- b- ch- e- g- h- í+ č+`
- **býk** (13 chyb): `o- a- e- i- u- á- r- l- d- t- í- ě- f- b+ k+ ý+`
- **husa** (13 chyb): `a+ m- o- l- d- á- t- p- n- r- b- ch- e- g- h+ s+ u+`
- **mág** (13 chyb): `o- a- e- i- u- á+ p- k- r- l- z- c- ch- d- g+ m+`

### common_hunspell · diakritika=separate,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 16,50 | 13 | 33 | 75,0 % | 75,0 % | 75,0 % | 62,5 % | 62,5 % | a | úl (33), oj (28), fa (27), du (13), um (13) |
| 3 | 219 | 219 | 17,63 | 16 | 38 | 93,2 % | 89,0 % | 85,4 % | 75,8 % | 72,1 % | a | wan (38), web (38), loď (37), píď (37), záď (37) |
| 4 | 555 | 555 | 17,18 | 17 | 36 | 92,4 % | 87,4 % | 84,0 % | 76,0 % | 68,5 % | a | méďa (36), příď (36), pouť (35), trať (35), jóga (34) |
| 5 | 926 | 926 | 16,96 | 16 | 38 | 91,9 % | 88,3 % | 86,0 % | 78,2 % | 70,6 % | a | tweet (38), twist (37), swing (36), loďka (35), pečeť (35) |
| 6 | 860 | 860 | 16,05 | 15 | 36 | 91,7 % | 87,8 % | 84,7 % | 74,3 % | 70,1 % | a | newton (36), bonbón (34), tvrďák (34), absťák (33), milión (33) |
| 7 | 746 | 746 | 15,73 | 15 | 35 | 90,5 % | 87,9 % | 82,6 % | 75,1 % | 69,4 % | a | tequila (35), western (35), bowling (34), koťátko (34), loďstvo (34) |
| 8 | 504 | 504 | 15,38 | 14,5 | 35 | 90,7 % | 87,3 % | 81,7 % | 75,6 % | 71,6 % | a | hardware (35), browning (34), firewall (34), náklaďák (34), parťačka (33) |
| 9 | 286 | 286 | 14,41 | 13,5 | 32 | 92,0 % | 87,4 % | 82,5 % | 72,7 % | 61,2 % | a | křesťanka (32), vzducholoď (32), excelence (31), projížďka (31), vězeňkyně (29) |
| 10 | 164 | 164 | 14,47 | 13 | 30 | 92,7 % | 89,6 % | 84,1 % | 65,2 % | 59,8 % | a | pojišťovna (30), puberťačka (30), exmanželka (28), experiment (28), hospodyňka (28) |
| 11 | 62 | 62 | 14,65 | 15 | 33 | 85,5 % | 80,6 % | 74,2 % | 64,5 % | 58,1 % | a | quarterback (33), mimozemšťan (30), toxikologie (28), severovýchod (25), kondicionér (24) |
| 12 | 24 | 24 | 14,21 | 14,5 | 26 | 87,5 % | 87,5 % | 87,5 % | 66,7 % | 54,2 % | a | heterosexuál (26), poddůstojník (24), identifikace (20), přemožitelka (20), šéfinspektor (20) |
| 13 | 10 | 10 | 15,00 | 16,5 | 25 | 100,0 % | 90,0 % | 90,0 % | 60,0 % | 60,0 % | a | homosexualita (25), velvyslankyně (19), zaměstnankyně (19), francouzština (18), profesionálka (17) |
| 14 | 6 | 6 | 11,67 | 11,5 | 18 | 83,3 % | 83,3 % | 66,7 % | 50,0 % | 50,0 % | a | vyšetřovatelka (18), dělostřelectvo (16), představenstvo (13), roztleskávačka (10), spolupracovník (8) |
| 15 | 1 | 1 | 7,00 | 7 | 7 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (7) |

Nejtěžší slova celkově: tweet (38), wan (38), web (38), loď (37), píď (37), twist (37), záď (37), méďa (36), newton (36), příď (36), swing (36), síť (36), řiť (36), fór (35), gól (35), hardware (35), kód (35), loďka (35), mód (35), pečeť (35)

### common_hunspell · diakritika=separate,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 5,25 | 5,5 | 9 | 37,5 % | 25,0 % | 12,5 % | 0,0 % | 0,0 % | a | úl (9), ar (8), op (7), um (6), oj (5) |
| 3 | 219 | 219 | 16,68 | 16 | 37 | 89,0 % | 84,9 % | 81,7 % | 70,8 % | 67,6 % | o | kůl (37), síť (36), řiť (36), daň (35), síň (35) |
| 4 | 555 | 555 | 16,50 | 16 | 36 | 90,1 % | 87,7 % | 84,9 % | 74,4 % | 68,6 % | a | pouť (36), trať (36), méďa (35), příď (35), text (35) |
| 5 | 926 | 926 | 16,67 | 15 | 37 | 92,5 % | 88,0 % | 84,8 % | 77,0 % | 70,5 % | a | tweet (37), loďka (36), twist (36), kanón (35), swing (35) |
| 6 | 860 | 860 | 15,98 | 15 | 35 | 90,9 % | 87,8 % | 84,5 % | 74,2 % | 70,1 % | a | newton (35), tvrďák (35), absťák (33), parťák (33), pošťák (33) |
| 7 | 746 | 746 | 15,52 | 15 | 35 | 90,5 % | 87,9 % | 82,3 % | 72,3 % | 66,6 % | a | tequila (35), western (35), bowling (34), wolfram (34), maratón (33) |
| 8 | 504 | 504 | 14,92 | 14 | 33 | 92,3 % | 86,3 % | 82,1 % | 71,8 % | 64,3 % | a | náklaďák (33), průstřel (33), výhrůžka (33), štěňátko (33), jehňátko (32) |
| 9 | 286 | 286 | 13,74 | 13 | 31 | 88,1 % | 83,9 % | 76,9 % | 65,4 % | 58,0 % | a | excelence (31), křesťanka (31), důstojník (30), protiútok (30), vězeňkyně (27) |
| 10 | 164 | 164 | 13,85 | 14 | 27 | 87,8 % | 78,0 % | 73,8 % | 62,8 % | 58,5 % | a | hospodyňka (27), pojišťovna (26), puberťačka (26), exmanželka (25), experiment (25) |
| 11 | 62 | 62 | 12,44 | 11 | 27 | 79,0 % | 74,2 % | 66,1 % | 54,8 % | 48,4 % | e | mimozemšťan (27), severovýchod (27), toxikologie (25), quarterback (23), trojúhelník (23) |
| 12 | 24 | 24 | 10,67 | 9,5 | 22 | 79,2 % | 62,5 % | 58,3 % | 41,7 % | 41,7 % | e | poddůstojník (22), přemožitelka (19), šéfinspektor (19), heterosexuál (18), podplukovník (15) |
| 13 | 10 | 10 | 10,00 | 11 | 17 | 70,0 % | 70,0 % | 70,0 % | 60,0 % | 40,0 % | a | ošetřovatelka (17), homosexualita (13), profesionálka (13), obdivovatelka (12), velvyslankyně (11) |
| 14 | 6 | 6 | 9,50 | 9,5 | 14 | 83,3 % | 66,7 % | 66,7 % | 33,3 % | 33,3 % | v | vyšetřovatelka (14), dělostřelectvo (13), roztleskávačka (10), spolupracovník (9), administrativa (7) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: kůl (37), tweet (37), loďka (36), pouť (36), síť (36), trať (36), twist (36), řiť (36), daň (35), kanón (35), méďa (35), newton (35), příď (35), swing (35), síň (35), tequila (35), text (35), tvrďák (35), western (35), balón (34)

### common_hunspell · diakritika=separate,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 21,75 | 19,5 | 33 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | oj (33), fa (32), um (22), du (20), op (19) |
| 3 | 219 | 219 | 23,12 | 22 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | wan (38), web (38), loď (37), píď (37), záď (37) |
| 4 | 555 | 555 | 22,11 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | méďa (36), příď (36), pouť (35), trať (35), dlaň (34) |
| 5 | 926 | 926 | 22,07 | 21 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | tweet (38), twist (37), swing (36), loďka (35), pečeť (35) |
| 6 | 860 | 860 | 21,43 | 21 | 36 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,9 % | a | newton (36), tvrďák (34), absťák (33), kampaň (33), maxima (33) |
| 7 | 746 | 746 | 21,16 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,3 % | a | tequila (35), western (35), bowling (34), koťátko (34), loďstvo (34) |
| 8 | 504 | 504 | 20,67 | 20 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,8 % | a | hardware (35), browning (34), firewall (34), náklaďák (34), parťačka (33) |
| 9 | 286 | 286 | 20,39 | 20 | 32 | 100,0 % | 100,0 % | 100,0 % | 99,7 % | 99,3 % | a | excelence (32), křesťanka (32), vzducholoď (32), projížďka (31), vězeňkyně (30) |
| 10 | 164 | 164 | 20,02 | 19 | 30 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,2 % | a | pojišťovna (30), puberťačka (30), exmanželka (29), experiment (29), hospodyňka (29) |
| 11 | 62 | 62 | 19,84 | 19 | 33 | 100,0 % | 100,0 % | 100,0 % | 98,4 % | 96,8 % | a | quarterback (33), mimozemšťan (30), toxikologie (29), trajektorie (27), harmonogram (26) |
| 12 | 24 | 24 | 20,00 | 19 | 27 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | heterosexuál (27), identifikace (25), poddůstojník (25), přemožitelka (25), defibrilátor (24) |
| 13 | 10 | 10 | 19,30 | 18 | 26 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | homosexualita (26), francouzština (23), ošetřovatelka (23), profesionálka (22), korespondence (18) |
| 14 | 6 | 6 | 18,17 | 18,5 | 22 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | vyšetřovatelka (22), dělostřelectvo (20), představenstvo (20), roztleskávačka (17), administrativa (15) |
| 15 | 1 | 1 | 15,00 | 15 | 15 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezidentka (15) |

Nejtěžší slova celkově: tweet (38), wan (38), web (38), loď (37), píď (37), twist (37), záď (37), méďa (36), newton (36), příď (36), swing (36), síť (36), řiť (36), daň (35), hardware (35), loďka (35), pečeť (35), pouť (35), síň (35), taťka (35)

### common_hunspell · diakritika=separate,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,38 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (3), du (2), op (2), um (2), la (1) |
| 3 | 219 | 219 | 6,01 | 6 | 13 | 43,8 % | 33,3 % | 24,2 % | 9,6 % | 5,9 % | o | býk (13), běh (13), kód (13), věž (13), žár (13) |
| 4 | 555 | 555 | 4,30 | 4 | 12 | 16,4 % | 8,6 % | 4,7 % | 1,4 % | 0,2 % | r | číča (12), dudy (11), džus (11), jóga (11), mříž (11) |
| 5 | 926 | 926 | 3,36 | 3 | 10 | 4,8 % | 1,6 % | 0,8 % | 0,0 % | 0,0 % | a | břímě (10), hudba (9), tříšť (9), vzduch (9), vízum (9) |
| 6 | 860 | 860 | 2,46 | 2 | 8 | 1,2 % | 0,1 % | 0,0 % | 0,0 % | 0,0 % | a | přítěž (8), byznys (7), chřipka (7), dvířka (7), hulvát (7) |
| 7 | 746 | 746 | 1,69 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | námluvy (6), družice (5), průmysl (5), průsmyk (5), příslib (5) |
| 8 | 504 | 504 | 1,24 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | umělkyně (5), zrádkyně (5), kluziště (4), lékárník (4), příručka (4) |
| 9 | 286 | 286 | 0,77 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | pistolník (3), prázdniny (3), strážkyně (3), ultimátum (3), vévodkyně (3) |
| 10 | 164 | 164 | 0,54 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | podporučík (3), prokurátor (3), informátor (2), instruktor (2), konstrukce (2) |
| 11 | 62 | 62 | 0,32 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | alkoholička (2), prostitutka (2), prostěradlo (2), přístaviště (2), dobrovolník (1) |
| 12 | 24 | 24 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0), defibrilátor (0) |
| 13 | 10 | 10 | 0,20 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), viceprezident (1), francouzština (0), homosexualita (0), obdivovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: býk (13), běh (13), kód (13), věž (13), žár (13), dík (12), fén (12), sex (12), síť (12), věk (12), číča (12), řiť (12), řád (12), šéf (12), chán (11), dudy (11), děd (11), děs (11), džus (11), jóga (11)

### common_hunspell · diakritika=separate,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8, 9.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,38 | 1,5 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | úl (3), du (2), op (2), um (2), la (1) |
| 10 | 164 | 164 | 0,54 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | podporučík (3), prokurátor (3), informátor (2), instruktor (2), konstrukce (2) |
| 11 | 62 | 62 | 0,32 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | alkoholička (2), prostitutka (2), prostěradlo (2), přístaviště (2), dobrovolník (1) |
| 12 | 24 | 24 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0), defibrilátor (0) |
| 13 | 10 | 10 | 0,20 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | korespondence (1), viceprezident (1), francouzština (0), homosexualita (0), obdivovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | v | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: podporučík (3), prokurátor (3), úl (3), alkoholička (2), du (2), informátor (2), instruktor (2), konstrukce (2), ministryně (2), nástupiště (2), návštěvník (2), op (2), poustevník (2), prostitutka (2), prostěradlo (2), průzkumník (2), příslušník (2), přístaviště (2), sebedůvěra (2), um (2)

### common_hunspell · diakritika=merged,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,25 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | op (3), oj (2), um (2), du (1), la (1) |
| 3 | 198 | 203 | 4,96 | 5 | 12 | 27,8 % | 15,2 % | 6,6 % | 1,0 % | 0,5 % | o | vír (12), liz (11), gen (10), jih (10), sex (10) |
| 4 | 531 | 539 | 3,71 | 4 | 9 | 6,2 % | 1,3 % | 0,2 % | 0,0 % | 0,0 % | a | síra (9), džin (8), mříž (8), sova (8), táta (8) |
| 5 | 893 | 902 | 2,86 | 3 | 7 | 0,7 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | facka (7), fotka (7), půvab (7), sigma (7), výzva (7) |
| 6 | 860 | 871 | 1,96 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (5), důvtip (5), hybrid (5), kostým (5), morfin (5) |
| 7 | 762 | 766 | 1,44 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), lidičky (4), mužstvo (4), pojítko (4), položka (4) |
| 8 | 506 | 506 | 0,91 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | domovník (4), instinkt (3), institut (3), krucifix (3), pomocník (3) |
| 9 | 298 | 299 | 0,61 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | propustka (3), blondýnka (2), dobrodruh (2), důstojník (2), hospodyně (2) |
| 10 | 166 | 166 | 0,43 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chloroform (3), vzducholoď (3), instruktor (2), konstrukce (2), podporučík (2) |
| 11 | 63 | 63 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), alkoholička (1), harmonogram (1), komunikátor (1), konfrontace (1) |
| 12 | 30 | 30 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | naslouchátko (1), poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0) |
| 13 | 11 | 11 | 0,09 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), homosexualita (0), korespondence (0), obdivovatelka (0), ošetřovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: vír (12), liz (11), gen (10), jih (10), sex (10), fix (9), krk (9), rum (9), rys (9), síra (9), wan (9), yin (9), zip (9), šek (9), džin (8), fax (8), krb (8), lux (8), man (8), mix (8)

Pořadí tipů u 5 nejtěžších:

- **vír** (12 chyb): `o- a- e- i+ t- d- n- s- m- p- f- h- l- r+ v+`
- **liz** (11 chyb): `o- a- e- i+ t- d- n- s- m- p- f- h- l+ z+`
- **gen** (10 chyb): `o- a- e+ z- l- d- f- v- b- p- s- g+ n+`
- **jih** (10 chyb): `o- a- e- i+ t- d- n- s- m- p- f- h+ j+`
- **sex** (10 chyb): `o- a- e+ z- l- d- f- v- b- p- s+ k- x+`

### common_hunspell · diakritika=merged,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 12,12 | 12 | 21 | 87,5 % | 75,0 % | 75,0 % | 62,5 % | 62,5 % | a | oj (21), fa (20), um (14), du (12), úl (12) |
| 3 | 198 | 203 | 12,21 | 12 | 22 | 90,4 % | 82,8 % | 76,8 % | 61,6 % | 54,0 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 531 | 539 | 11,58 | 12 | 21 | 87,6 % | 80,2 % | 76,3 % | 59,7 % | 52,2 % | a | text (21), esej (20), exil (20), jazz (20), jáma (20) |
| 5 | 893 | 902 | 11,36 | 12 | 22 | 84,4 % | 80,0 % | 73,7 % | 61,5 % | 52,5 % | a | tweet (22), twist (21), botox (20), lexie (20), luxus (20) |
| 6 | 860 | 871 | 10,79 | 11 | 20 | 85,1 % | 79,4 % | 72,9 % | 56,0 % | 46,0 % | a | maxima (20), newton (20), antrax (19), elixír (19), expert (19) |
| 7 | 762 | 766 | 10,25 | 10 | 19 | 82,2 % | 74,7 % | 68,4 % | 49,5 % | 38,2 % | a | foxtrot (19), maximum (19), tequila (19), western (19), bowling (18) |
| 8 | 506 | 506 | 9,80 | 10 | 19 | 80,8 % | 73,5 % | 62,5 % | 42,5 % | 33,6 % | a | hardware (19), browning (18), expedice (18), firewall (18), obhajoba (18) |
| 9 | 298 | 299 | 9,30 | 9 | 19 | 78,9 % | 67,4 % | 61,1 % | 38,6 % | 27,5 % | a | excelence (19), reference (17), filozofie (16), kontejner (16), projektor (16) |
| 10 | 166 | 166 | 8,77 | 8 | 16 | 73,5 % | 56,6 % | 49,4 % | 30,7 % | 23,5 % | a | exmanželka (16), experiment (16), fotoaparát (16), chloroform (15), fotografka (15) |
| 11 | 63 | 63 | 8,78 | 8 | 17 | 73,0 % | 58,7 % | 47,6 % | 34,9 % | 30,2 % | a | quarterback (17), toxikologie (16), trajektorie (15), harmonogram (14), ingredience (14) |
| 12 | 30 | 30 | 9,17 | 9,5 | 14 | 76,7 % | 66,7 % | 60,0 % | 43,3 % | 30,0 % | a | heterosexuál (14), identifikace (13), poddůstojník (13), defibrilátor (12), neurochirurg (12) |
| 13 | 11 | 11 | 8,73 | 9 | 13 | 72,7 % | 63,6 % | 63,6 % | 45,5 % | 18,2 % | a | homosexualita (13), velvyslankyně (12), francouzština (11), profesionálka (11), zaměstnankyně (11) |
| 14 | 6 | 6 | 6,17 | 6 | 10 | 33,3 % | 16,7 % | 16,7 % | 0,0 % | 0,0 % | a | vyšetřovatelka (10), administrativa (7), dělostřelectvo (6), roztleskávačka (6), představenstvo (5) |
| 15 | 1 | 1 | 5,00 | 5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (5) |

Nejtěžší slova celkově: tweet (22), wan (22), web (22), box (21), fax (21), fix (21), lux (21), mix (21), oj (21), sex (21), text (21), twist (21), botox (20), esej (20), exil (20), fa (20), jas (20), jazz (20), jed (20), jev (20)

### common_hunspell · diakritika=merged,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 4,38 | 4,5 | 8 | 25,0 % | 12,5 % | 0,0 % | 0,0 % | 0,0 % | a | ar (8), op (7), um (6), oj (5), fa (4) |
| 3 | 198 | 203 | 11,64 | 12 | 22 | 82,8 % | 77,8 % | 70,7 % | 59,6 % | 53,0 % | o | wan (22), web (22), jas (21), jed (21), jev (21) |
| 4 | 531 | 539 | 11,28 | 11 | 21 | 85,9 % | 81,2 % | 71,9 % | 57,8 % | 49,5 % | a | text (21), esej (20), exil (20), jazz (20), jáma (20) |
| 5 | 893 | 902 | 11,10 | 12 | 22 | 84,2 % | 79,2 % | 72,2 % | 58,6 % | 50,1 % | a | tweet (22), twist (21), botox (20), lexie (20), luxus (20) |
| 6 | 860 | 871 | 10,74 | 11 | 20 | 84,9 % | 78,6 % | 72,0 % | 56,3 % | 46,3 % | a | maxima (20), newton (20), antrax (19), elixír (19), expert (19) |
| 7 | 762 | 766 | 10,16 | 10 | 19 | 82,2 % | 74,1 % | 66,8 % | 48,0 % | 38,2 % | a | foxtrot (19), maximum (19), tequila (19), western (19), bowling (18) |
| 8 | 506 | 506 | 9,75 | 10 | 19 | 81,0 % | 71,7 % | 59,9 % | 40,5 % | 33,0 % | a | expedice (19), alexandr (18), exmanžel (18), hardware (18), krucifix (18) |
| 9 | 298 | 299 | 9,18 | 9 | 19 | 74,8 % | 68,1 % | 57,4 % | 39,9 % | 28,2 % | a | excelence (19), reference (18), filozofie (17), frekvence (16), portfolio (16) |
| 10 | 166 | 166 | 8,70 | 8 | 16 | 69,9 % | 56,0 % | 48,8 % | 31,3 % | 25,3 % | a | exmanželka (16), experiment (16), fotoaparát (16), chloroform (15), fotografka (15) |
| 11 | 63 | 63 | 8,44 | 9 | 17 | 69,8 % | 58,7 % | 52,4 % | 33,3 % | 17,5 % | e | toxikologie (17), quarterback (15), dobrovolník (14), trajektorie (14), kvalifikace (13) |
| 12 | 30 | 30 | 8,90 | 9 | 14 | 80,0 % | 73,3 % | 56,7 % | 26,7 % | 23,3 % | e | heterosexuál (14), poddůstojník (13), severovýchod (13), encyklopedie (12), neurochirurg (12) |
| 13 | 11 | 11 | 7,27 | 7 | 11 | 54,5 % | 45,5 % | 36,4 % | 18,2 % | 0,0 % | e | homosexualita (11), obdivovatelka (11), zaměstnankyně (10), francouzština (9), velvyslankyně (8) |
| 14 | 6 | 6 | 4,83 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | roztleskávačka (7), vyšetřovatelka (7), administrativa (6), představenstvo (4), spolupracovník (4) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: tweet (22), wan (22), web (22), jas (21), jed (21), jev (21), jez (21), jih (21), text (21), twist (21), botox (20), box (20), esej (20), exil (20), fax (20), fix (20), jazz (20), jáma (20), lexie (20), lux (20)

### common_hunspell · diakritika=merged,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 12,88 | 12 | 21 | 87,5 % | 87,5 % | 87,5 % | 62,5 % | 50,0 % | a | oj (21), fa (20), um (15), du (13), op (11) |
| 3 | 198 | 203 | 12,98 | 13 | 22 | 92,9 % | 91,4 % | 87,9 % | 69,2 % | 63,6 % | a | wan (22), web (22), box (21), fax (21), fix (21) |
| 4 | 531 | 539 | 12,26 | 13 | 21 | 93,0 % | 88,3 % | 81,5 % | 66,5 % | 58,6 % | a | text (21), esej (20), exil (20), jazz (20), jáma (20) |
| 5 | 893 | 902 | 12,10 | 12 | 22 | 94,5 % | 89,4 % | 79,4 % | 66,1 % | 59,1 % | a | tweet (22), twist (21), botox (20), lexie (20), luxus (20) |
| 6 | 860 | 871 | 11,53 | 12 | 20 | 92,4 % | 85,9 % | 79,1 % | 63,4 % | 53,3 % | a | maxima (20), newton (20), antrax (19), elixír (19), expert (19) |
| 7 | 762 | 766 | 10,92 | 11 | 19 | 90,8 % | 83,3 % | 75,9 % | 56,7 % | 44,6 % | a | foxtrot (19), maximum (19), tequila (19), western (19), bowling (18) |
| 8 | 506 | 506 | 10,44 | 10 | 19 | 89,7 % | 80,8 % | 73,5 % | 46,8 % | 36,8 % | a | hardware (19), browning (18), expedice (18), firewall (18), obhajoba (18) |
| 9 | 298 | 299 | 9,97 | 10 | 19 | 85,2 % | 77,2 % | 65,8 % | 45,0 % | 32,6 % | a | excelence (19), reference (17), filozofie (16), kontejner (16), projektor (16) |
| 10 | 166 | 166 | 9,34 | 9 | 16 | 79,5 % | 68,7 % | 54,8 % | 34,9 % | 25,3 % | a | exmanželka (16), experiment (16), fotoaparát (16), chloroform (15), fotografka (15) |
| 11 | 63 | 63 | 9,33 | 9 | 17 | 82,5 % | 69,8 % | 55,6 % | 34,9 % | 28,6 % | a | quarterback (17), toxikologie (16), trajektorie (15), harmonogram (14), ingredience (14) |
| 12 | 30 | 30 | 9,57 | 10 | 14 | 83,3 % | 73,3 % | 63,3 % | 43,3 % | 33,3 % | a | heterosexuál (14), identifikace (13), poddůstojník (13), defibrilátor (12), napodobenina (12) |
| 13 | 11 | 11 | 8,73 | 8 | 13 | 81,8 % | 72,7 % | 45,5 % | 27,3 % | 9,1 % | a | homosexualita (13), francouzština (11), profesionálka (11), obdivovatelka (10), zaměstnankyně (9) |
| 14 | 6 | 6 | 6,33 | 6,5 | 8 | 50,0 % | 16,7 % | 0,0 % | 0,0 % | 0,0 % | a | administrativa (8), dělostřelectvo (7), roztleskávačka (7), představenstvo (6), vyšetřovatelka (6) |
| 15 | 1 | 1 | 6,00 | 6 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (6) |

Nejtěžší slova celkově: tweet (22), wan (22), web (22), box (21), fax (21), fix (21), lux (21), mix (21), oj (21), sex (21), text (21), twist (21), botox (20), esej (20), exil (20), fa (20), jas (20), jazz (20), jed (20), jev (20)

### common_hunspell · diakritika=merged,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,25 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | op (3), oj (2), um (2), du (1), la (1) |
| 3 | 198 | 203 | 5,10 | 5 | 11 | 29,3 % | 17,7 % | 8,1 % | 1,5 % | 0,0 % | k | jih (11), mix (11), sex (11), fix (10), gen (10) |
| 4 | 531 | 539 | 3,72 | 4 | 8 | 7,2 % | 1,3 % | 0,0 % | 0,0 % | 0,0 % | a | džin (8), mříž (8), sova (8), síra (8), táta (8) |
| 5 | 893 | 902 | 2,86 | 3 | 7 | 0,6 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | facka (7), půvab (7), sigma (7), výzva (7), župan (7) |
| 6 | 860 | 871 | 1,96 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (5), důvtip (5), hybrid (5), kostým (5), newton (5) |
| 7 | 762 | 766 | 1,45 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), lidičky (4), položka (4), princip (4), průmysl (4) |
| 8 | 506 | 506 | 0,90 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 298 | 299 | 0,61 | 1 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dobrodruh (2), důstojník (2), hospodyně (2), inkognito (2), knihovník (2) |
| 10 | 166 | 166 | 0,60 | 1 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | o | alchymista (2), angličtina (2), arcibiskup (2), disciplína (2), iniciativa (2) |
| 11 | 63 | 63 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), alkoholička (1), harmonogram (1), komunikátor (1), konfrontace (1) |
| 12 | 30 | 30 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | naslouchátko (1), poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0) |
| 13 | 11 | 11 | 0,09 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), homosexualita (0), korespondence (0), obdivovatelka (0), ošetřovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: jih (11), mix (11), sex (11), fix (10), gen (10), liz (10), síť (10), řev (10), hit (9), jev (9), lis (9), prd (9), rum (9), rys (9), trn (9), wan (9), blb (8), cit (8), div (8), džin (8)

### common_hunspell · diakritika=merged,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,25 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | op (3), oj (2), um (2), du (1), la (1) |
| 8 | 506 | 506 | 0,90 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 298 | 299 | 0,60 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | dobrodruh (2), důstojník (2), hospodyně (2), inkognito (2), knihovník (2) |
| 10 | 166 | 166 | 0,42 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | alchymista (2), angličtina (2), arcibiskup (2), disciplína (2), iniciativa (2) |
| 11 | 63 | 63 | 0,19 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), alkoholička (1), harmonogram (1), komunikátor (1), konfrontace (1) |
| 12 | 30 | 30 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | naslouchátko (1), poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0) |
| 13 | 11 | 11 | 0,09 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), homosexualita (0), korespondence (0), obdivovatelka (0), ošetřovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3), op (3), pobočník (3), prognóza (3), prototyp (3), publikum (3), striptýz (3), tlusťoch (3), uprchlík (3), vrtulník (3), výhrůžka (3), alchymista (2), angličtina (2), arcibiskup (2), benzínka (2), blahobyt (2)

### common_hunspell · diakritika=merged,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,25 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | op (3), oj (2), um (2), du (1), la (1) |
| 3 | 214 | 219 | 5,15 | 5 | 12 | 31,3 % | 18,2 % | 9,3 % | 1,4 % | 0,5 % | o | vír (12), gen (11), jih (11), fix (10), krk (10) |
| 4 | 547 | 555 | 3,74 | 4 | 9 | 6,4 % | 2,4 % | 0,4 % | 0,0 % | 0,0 % | a | síra (9), vtip (9), džíp (8), klip (8), mnich (8) |
| 5 | 917 | 926 | 2,85 | 3 | 7 | 0,5 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | facka (7), fotka (7), sigma (7), výzva (7), župan (7) |
| 6 | 849 | 860 | 1,94 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | biftek (5), důvtip (5), humbuk (5), hybrid (5), kostým (5) |
| 7 | 742 | 746 | 1,39 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), lidičky (4), mužstvo (4), pojítko (4), položka (4) |
| 8 | 504 | 504 | 0,91 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | domovník (4), instinkt (3), institut (3), krucifix (3), mikrofon (3) |
| 9 | 285 | 286 | 0,58 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chloroform (2), dobrodruh (2), důstojník (2), hospodyně (2), inkognito (2) |
| 10 | 164 | 164 | 0,40 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instruktor (2), konstrukce (2), podporučík (2), průzkumník (2), příslušník (2) |
| 11 | 62 | 62 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), alkoholička (1), harmonogram (1), komunikátor (1), koordinátor (1) |
| 12 | 24 | 24 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0), defibrilátor (0) |
| 13 | 10 | 10 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), homosexualita (0), korespondence (0), obdivovatelka (0), ošetřovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: vír (12), gen (11), jih (11), fix (10), krk (10), mech (10), mág (10), rum (10), sex (10), fax (9), liz (9), lux (9), mix (9), prd (9), pud (9), rys (9), sos (9), síra (9), vtip (9), yin (9)

Pořadí tipů u 5 nejtěžších:

- **vír** (12 chyb): `o- a- e- i+ t- d- n- s- c- m- z- f- h- r+ v+`
- **gen** (11 chyb): `o- a- e+ z- d- l- f- v- b- p- s- ch- g+ n+`
- **jih** (11 chyb): `o- a- e- i+ t- d- n- s- c- m- z- f- h+ j+`
- **fix** (10 chyb): `o- a- e- i+ t- d- n- s- c- m- z- f+ x+`
- **krk** (10 chyb): `o- a- e- i- u- y- r+ b- t- ch- d- k+`

### common_hunspell · diakritika=merged,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 12,12 | 11 | 22 | 87,5 % | 75,0 % | 75,0 % | 62,5 % | 37,5 % | a | oj (22), fa (21), um (14), du (11), úl (11) |
| 3 | 214 | 219 | 12,63 | 13 | 23 | 91,1 % | 84,1 % | 78,5 % | 61,7 % | 55,6 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 547 | 555 | 11,84 | 12 | 22 | 87,9 % | 80,8 % | 75,7 % | 59,0 % | 53,4 % | a | text (22), esej (21), exil (21), jazz (21), jáma (21) |
| 5 | 917 | 926 | 11,61 | 12 | 23 | 84,8 % | 78,4 % | 73,0 % | 61,7 % | 53,4 % | a | tweet (23), twist (22), botox (21), lexie (21), luxus (21) |
| 6 | 849 | 860 | 10,95 | 11 | 21 | 84,8 % | 78,3 % | 71,6 % | 55,5 % | 45,3 % | a | maxima (21), newton (21), antrax (20), elixír (20), expert (20) |
| 7 | 742 | 746 | 10,50 | 10 | 20 | 82,9 % | 77,6 % | 70,8 % | 48,2 % | 39,2 % | a | foxtrot (20), maximum (20), tequila (20), western (20), bowling (19) |
| 8 | 504 | 504 | 10,16 | 10 | 20 | 84,1 % | 75,8 % | 62,5 % | 42,7 % | 36,9 % | a | hardware (20), browning (19), expedice (19), firewall (19), obhajoba (19) |
| 9 | 285 | 286 | 9,58 | 9 | 20 | 81,1 % | 66,3 % | 59,6 % | 36,8 % | 28,1 % | a | excelence (20), reference (18), chloroform (17), filozofie (17), kontejner (17) |
| 10 | 164 | 164 | 9,09 | 8 | 17 | 73,2 % | 58,5 % | 48,8 % | 32,9 % | 26,8 % | a | exmanželka (17), experiment (17), fotoaparát (17), fotografka (16), homosexuál (16) |
| 11 | 62 | 62 | 9,34 | 8,5 | 18 | 74,2 % | 58,1 % | 50,0 % | 41,9 % | 40,3 % | a | quarterback (18), toxikologie (17), trajektorie (16), harmonogram (15), ingredience (15) |
| 12 | 24 | 24 | 9,29 | 9,5 | 15 | 66,7 % | 58,3 % | 54,2 % | 33,3 % | 33,3 % | a | heterosexuál (15), identifikace (14), poddůstojník (14), defibrilátor (13), transformace (13) |
| 13 | 10 | 10 | 9,30 | 9,5 | 14 | 70,0 % | 60,0 % | 50,0 % | 50,0 % | 40,0 % | a | homosexualita (14), francouzština (12), profesionálka (12), velvyslankyně (12), zaměstnankyně (11) |
| 14 | 6 | 6 | 6,00 | 6 | 10 | 33,3 % | 16,7 % | 16,7 % | 0,0 % | 0,0 % | a | vyšetřovatelka (10), administrativa (7), dělostřelectvo (6), roztleskávačka (6), představenstvo (4) |
| 15 | 1 | 1 | 5,00 | 5 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (5) |

Nejtěžší slova celkově: tweet (23), wan (23), web (23), box (22), fax (22), fix (22), lux (22), mix (22), oj (22), sex (22), text (22), twist (22), botox (21), esej (21), exil (21), fa (21), jas (21), jazz (21), jed (21), jev (21)

### common_hunspell · diakritika=merged,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 4,38 | 4,5 | 8 | 25,0 % | 12,5 % | 0,0 % | 0,0 % | 0,0 % | a | ar (8), op (7), um (6), oj (5), fa (4) |
| 3 | 214 | 219 | 12,14 | 12 | 23 | 84,1 % | 79,0 % | 72,4 % | 59,8 % | 54,7 % | o | wan (23), web (23), jas (22), jed (22), jev (22) |
| 4 | 547 | 555 | 11,61 | 12 | 22 | 86,1 % | 81,7 % | 72,8 % | 59,2 % | 50,1 % | a | text (22), esej (21), exil (21), jazz (21), jáma (21) |
| 5 | 917 | 926 | 11,46 | 11 | 23 | 85,6 % | 82,8 % | 74,8 % | 60,2 % | 49,7 % | a | tweet (23), twist (22), botox (21), lexie (21), luxus (21) |
| 6 | 849 | 860 | 10,90 | 11 | 21 | 84,7 % | 78,3 % | 71,6 % | 54,7 % | 44,9 % | a | maxima (21), newton (21), antrax (20), elixír (20), expert (20) |
| 7 | 742 | 746 | 10,32 | 10 | 20 | 82,2 % | 74,5 % | 66,0 % | 46,6 % | 39,2 % | a | foxtrot (20), maximum (20), tequila (20), western (20), bowling (19) |
| 8 | 504 | 504 | 10,00 | 9 | 20 | 81,0 % | 71,6 % | 59,7 % | 42,3 % | 36,9 % | a | expedice (20), alexandr (19), exmanžel (19), hardware (19), krucifix (19) |
| 9 | 285 | 286 | 9,26 | 9 | 20 | 73,7 % | 66,7 % | 56,5 % | 36,5 % | 27,7 % | a | excelence (20), chloroform (18), hierarchie (18), reference (18), chemikálie (17) |
| 10 | 164 | 164 | 8,93 | 8 | 17 | 69,5 % | 56,1 % | 48,8 % | 33,5 % | 28,0 % | a | exmanželka (17), experiment (17), cholesterol (16), fotoaparát (16), homosexuál (16) |
| 11 | 62 | 62 | 8,61 | 8 | 18 | 67,7 % | 59,7 % | 48,4 % | 32,3 % | 24,2 % | e | toxikologie (18), quarterback (16), dobrovolník (15), trajektorie (15), alkoholička (14) |
| 12 | 24 | 24 | 8,42 | 8 | 15 | 79,2 % | 54,2 % | 37,5 % | 29,2 % | 20,8 % | e | heterosexuál (15), poddůstojník (14), encyklopedie (12), rehabilitace (12), synchronizace (12) |
| 13 | 10 | 10 | 7,10 | 6 | 11 | 50,0 % | 40,0 % | 40,0 % | 20,0 % | 0,0 % | e | homosexualita (11), velvyslankyně (11), obdivovatelka (10), zaměstnankyně (10), francouzština (7) |
| 14 | 6 | 6 | 4,83 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | roztleskávačka (7), vyšetřovatelka (7), administrativa (6), představenstvo (4), spolupracovník (4) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (0) |

Nejtěžší slova celkově: tweet (23), wan (23), web (23), jas (22), jed (22), jev (22), jez (22), jih (22), text (22), twist (22), botox (21), box (21), esej (21), exil (21), fax (21), fix (21), jazz (21), jáma (21), lexie (21), lux (21)

### common_hunspell · diakritika=merged,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 13,00 | 11,5 | 22 | 87,5 % | 87,5 % | 87,5 % | 62,5 % | 50,0 % | a | oj (22), fa (21), um (15), du (12), op (11) |
| 3 | 214 | 219 | 13,36 | 13 | 23 | 93,5 % | 92,1 % | 88,8 % | 71,5 % | 60,3 % | a | wan (23), web (23), box (22), fax (22), fix (22) |
| 4 | 547 | 555 | 12,52 | 13 | 22 | 93,2 % | 88,7 % | 82,1 % | 64,9 % | 57,6 % | a | text (22), esej (21), exil (21), jazz (21), jáma (21) |
| 5 | 917 | 926 | 12,31 | 13 | 23 | 94,7 % | 89,6 % | 79,9 % | 65,4 % | 59,1 % | a | tweet (23), twist (22), botox (21), lexie (21), luxus (21) |
| 6 | 849 | 860 | 11,63 | 12 | 21 | 92,3 % | 85,7 % | 78,6 % | 61,0 % | 52,7 % | a | maxima (21), newton (21), antrax (20), elixír (20), expert (20) |
| 7 | 742 | 746 | 11,11 | 11 | 20 | 90,6 % | 83,2 % | 76,3 % | 55,5 % | 43,3 % | a | foxtrot (20), maximum (20), tequila (20), western (20), bowling (19) |
| 8 | 504 | 504 | 10,73 | 10 | 20 | 90,5 % | 84,5 % | 73,4 % | 46,0 % | 37,5 % | a | hardware (20), browning (19), expedice (19), firewall (19), obhajoba (19) |
| 9 | 285 | 286 | 10,18 | 10 | 20 | 87,7 % | 79,6 % | 63,5 % | 44,2 % | 31,6 % | a | excelence (20), reference (18), chloroform (17), filozofie (17), kontejner (17) |
| 10 | 164 | 164 | 9,67 | 9 | 17 | 81,1 % | 72,0 % | 56,7 % | 34,8 % | 28,7 % | a | exmanželka (17), experiment (17), fotoaparát (17), fotografka (16), homosexuál (16) |
| 11 | 62 | 62 | 9,87 | 9 | 18 | 79,0 % | 71,0 % | 54,8 % | 38,7 % | 38,7 % | a | quarterback (18), toxikologie (17), trajektorie (16), harmonogram (15), ingredience (15) |
| 12 | 24 | 24 | 9,71 | 9,5 | 15 | 87,5 % | 62,5 % | 54,2 % | 41,7 % | 33,3 % | a | heterosexuál (15), identifikace (14), poddůstojník (14), defibrilátor (13), transformace (13) |
| 13 | 10 | 10 | 9,10 | 8,5 | 14 | 90,0 % | 60,0 % | 50,0 % | 30,0 % | 30,0 % | a | homosexualita (14), francouzština (12), profesionálka (12), obdivovatelka (9), zaměstnankyně (9) |
| 14 | 6 | 6 | 6,00 | 6 | 8 | 50,0 % | 16,7 % | 0,0 % | 0,0 % | 0,0 % | a | administrativa (8), dělostřelectvo (7), roztleskávačka (7), představenstvo (5), vyšetřovatelka (5) |
| 15 | 1 | 1 | 6,00 | 6 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezidentka (6) |

Nejtěžší slova celkově: tweet (23), wan (23), web (23), box (22), fax (22), fix (22), lux (22), mix (22), oj (22), sex (22), text (22), twist (22), botox (21), esej (21), exil (21), fa (21), jas (21), jazz (21), jed (21), jev (21)

### common_hunspell · diakritika=merged,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,25 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | op (3), oj (2), um (2), du (1), la (1) |
| 3 | 214 | 219 | 5,34 | 5 | 11 | 36,4 % | 22,4 % | 13,1 % | 0,9 % | 0,0 % | o | gen (11), jih (11), liz (10), mech (10), mág (10) |
| 4 | 547 | 555 | 3,80 | 4 | 8 | 8,2 % | 2,7 % | 0,0 % | 0,0 % | 0,0 % | a | dluh (8), hňup (8), kvíz (8), prča (8), punk (8) |
| 5 | 917 | 926 | 2,90 | 3 | 7 | 0,2 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | facka (7), sigma (7), brzda (6), burka (6), burza (6) |
| 6 | 849 | 860 | 1,93 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | důvtip (5), humbuk (5), hybrid (5), kostým (5), morfin (5) |
| 7 | 742 | 746 | 1,38 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | klystýr (4), lidičky (4), položka (4), princip (4), průmysl (4) |
| 8 | 504 | 504 | 0,91 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 285 | 286 | 0,58 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chloroform (2), dobrodruh (2), důstojník (2), hospodyně (2), inkognito (2) |
| 10 | 164 | 164 | 0,40 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instruktor (2), konstrukce (2), podporučík (2), průzkumník (2), příslušník (2) |
| 11 | 62 | 62 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), alkoholička (1), harmonogram (1), komunikátor (1), koordinátor (1) |
| 12 | 24 | 24 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0), defibrilátor (0) |
| 13 | 10 | 10 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), homosexualita (0), korespondence (0), obdivovatelka (0), ošetřovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: gen (11), jih (11), liz (10), mech (10), mág (10), pyl (10), sex (10), vír (10), yin (10), zip (10), zub (10), šup/sup (10), býk (9), duch (9), fax (9), krk (9), lup (9), mír (9), puch (9), sir (9)

### common_hunspell · diakritika=merged,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 8 | 8 | 1,25 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | op (3), oj (2), um (2), du (1), la (1) |
| 8 | 504 | 504 | 0,91 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3) |
| 9 | 285 | 286 | 0,58 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | chloroform (2), dobrodruh (2), důstojník (2), hospodyně (2), inkognito (2) |
| 10 | 164 | 164 | 0,40 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instruktor (2), konstrukce (2), podporučík (2), průzkumník (2), příslušník (2) |
| 11 | 62 | 62 | 0,18 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | dobrovolník (2), alkoholička (1), harmonogram (1), komunikátor (1), koordinátor (1) |
| 12 | 24 | 24 | 0,08 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | poddůstojník (1), podplukovník (1), antikoncepce (0), antropologie (0), defibrilátor (0) |
| 13 | 10 | 10 | 0,10 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | francouzština (1), homosexualita (0), korespondence (0), obdivovatelka (0), ošetřovatelka (0) |
| 14 | 6 | 6 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | r | administrativa (0), dělostřelectvo (0), představenstvo (0), roztleskávačka (0), spolupracovník (0) |
| 15 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezidentka (0) |

Nejtěžší slova celkově: bojovník (3), domovník (3), instinkt (3), institut (3), krucifix (3), mikrofon (3), op (3), pobočník (3), prognóza (3), prototyp (3), publikum (3), striptýz (3), vrtulník (3), výhrůžka (3), benzínka (2), blahobyt (2), borovice (2), browning (2), chirurgie (2), chloroform (2)

### common_hunspell_top2000 · diakritika=separate,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 126 | 126 | 4,95 | 5 | 13 | 29,4 % | 19,8 % | 11,1 % | 2,4 % | 1,6 % | o | věž (13), šéf (12), řád (11), běh (10), sir (10) |
| 4 | 283 | 283 | 3,52 | 3 | 9 | 7,4 % | 3,5 % | 0,7 % | 0,0 % | 0,0 % | a | duch (9), zima (9), pláž (8), pusa (8), vůně (8) |
| 5 | 474 | 474 | 2,82 | 3 | 9 | 3,0 % | 0,8 % | 0,2 % | 0,0 % | 0,0 % | a | zátěž (9), chlup (8), pizza (8), úchyl (8), chyba (7) |
| 6 | 408 | 408 | 2,06 | 2 | 8 | 0,7 % | 0,2 % | 0,0 % | 0,0 % | 0,0 % | a | vzduch (8), přívěs (7), výbuch (7), byznys (6), nárůst (6) |
| 7 | 334 | 334 | 1,41 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | průmysl (5), přístup (5), chirurg (4), hrudník (4), lidičky (4) |
| 8 | 198 | 198 | 1,03 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bydliště (4), impérium (4), institut (4), zápisník (4), doprovod (3) |
| 9 | 104 | 104 | 0,62 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), vévodkyně (3), důstojník (2), kamarádka (2), právnička (2) |
| 10 | 51 | 51 | 0,43 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | katastrofa (2), nadporučík (2), prokurátor (2), zástupkyně (2), angličtina (1) |
| 11 | 15 | 15 | 0,13 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (1), trojúhelník (1), helikoptéra (0), inteligence (0), klimatizace (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: věž (13), šéf (12), řád (11), běh (10), sir (10), zub (10), šíp (10), duch (9), gól (9), mix (9), pád (9), tón (9), věk (9), zima (9), zátěž (9), řev (9), šup (9), blb (8), chlup (8), díl (8)

Pořadí tipů u 5 nejtěžších:

- **věž** (13 chyb): `o- a- e- i- k- r- s- t- l- p- b- d- f- v+ ě+ ž+`
- **šéf** (12 chyb): `o- a- e- i- k- r- s- t- l- p- b- d- f+ é+ š+`
- **řád** (11 chyb): `o- a- e- i- k- r- s- t- l- p- b- d+ á+ ř+`
- **běh** (10 chyb): `o- a- e- i- k- r- s- t- l- p- b+ h+ ě+`
- **sir** (10 chyb): `o- a- e- i+ t- d- n- p- h- l- m- r+ s+`

### common_hunspell_top2000 · diakritika=separate,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 11,33 | 14 | 14 | 66,7 % | 66,7 % | 66,7 % | 66,7 % | 66,7 % | a | du (14), um (14), la (6) |
| 3 | 126 | 126 | 16,77 | 15 | 37 | 91,3 % | 87,3 % | 83,3 % | 69,8 % | 66,7 % | a | loď (37), web (36), fór (35), gól (35), kód (35) |
| 4 | 283 | 283 | 15,80 | 15 | 34 | 90,1 % | 83,7 % | 80,9 % | 73,1 % | 69,3 % | a | móda (34), sólo (34), zóna (34), tkáň (33), pouť (32) |
| 5 | 474 | 474 | 16,47 | 15 | 33 | 93,0 % | 90,1 % | 86,3 % | 78,7 % | 74,1 % | a | balón (33), koňak (33), skóre (33), špión (33), báseň (32) |
| 6 | 408 | 408 | 15,39 | 14 | 34 | 91,9 % | 88,2 % | 84,8 % | 75,0 % | 70,6 % | a | tvrďák (34), milión (33), kampaň (32), pódium (32), sezóna (32) |
| 7 | 334 | 334 | 14,21 | 13 | 32 | 89,2 % | 85,0 % | 79,0 % | 65,3 % | 59,3 % | a | bowling (32), skříňka (31), šampión (31), mariňák (30), maximum (30) |
| 8 | 198 | 198 | 13,96 | 13 | 34 | 89,4 % | 86,4 % | 79,3 % | 65,7 % | 59,1 % | a | náklaďák (34), software (31), pochodeň (30), expedice (29), tlusťoch (28) |
| 9 | 104 | 104 | 13,68 | 13 | 30 | 92,3 % | 83,7 % | 77,9 % | 71,2 % | 64,4 % | a | excelence (30), důstojník (24), atmosféra (23), džentlmen (23), filozofie (23) |
| 10 | 51 | 51 | 14,18 | 13 | 27 | 88,2 % | 80,4 % | 78,4 % | 64,7 % | 60,8 % | a | experiment (27), pojišťovna (27), homosexuál (26), reportérka (23), striptérka (23) |
| 11 | 15 | 15 | 14,40 | 14 | 27 | 100,0 % | 86,7 % | 80,0 % | 66,7 % | 66,7 % | a | mimozemšťan (27), trojúhelník (23), helikoptéra (20), inteligence (18), psychologie (17) |
| 12 | 3 | 3 | 9,33 | 5 | 20 | 33,3 % | 33,3 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (20), ministerstvo (5), spisovatelka (3) |
| 13 | 1 | 1 | 9,00 | 9 | 9 | 100,0 % | 100,0 % | 100,0 % | 0,0 % | 0,0 % | a | viceprezident (9) |

Nejtěžší slova celkově: loď (37), web (36), fór (35), gól (35), kód (35), tón (35), daň (34), móda (34), náklaďák (34), síň (34), sólo (34), tvrďák (34), zóna (34), balón (33), koňak (33), milión (33), skóre (33), síť (33), tkáň (33), špión (33)

### common_hunspell_top2000 · diakritika=separate,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 2,00 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | um (3), la (2), du (1) |
| 3 | 126 | 126 | 15,60 | 14 | 35 | 87,3 % | 82,5 % | 78,6 % | 69,8 % | 63,5 % | o | síť (35), loď (34), web (33), daň (32), síň (32) |
| 4 | 283 | 283 | 15,45 | 15 | 34 | 90,1 % | 85,9 % | 79,5 % | 71,0 % | 67,8 % | a | tkáň (34), rýže (33), text (33), pouť (31), trať (31) |
| 5 | 474 | 474 | 16,03 | 15 | 33 | 92,6 % | 90,3 % | 84,2 % | 75,9 % | 70,9 % | a | balón (33), luxus (33), skóre (33), špión (33), boxer (32) |
| 6 | 408 | 408 | 15,18 | 14 | 33 | 90,9 % | 88,5 % | 85,8 % | 75,7 % | 70,6 % | a | expert (33), tvrďák (33), parťák (31), pošťák (31), spoušť (31) |
| 7 | 334 | 334 | 14,18 | 13 | 32 | 89,2 % | 84,4 % | 78,7 % | 64,1 % | 58,4 % | a | šampión (32), bowling (31), skříňka (31), mariňák (30), děťátko (29) |
| 8 | 198 | 198 | 13,69 | 13 | 29 | 89,4 % | 83,8 % | 79,3 % | 68,2 % | 60,1 % | a | náklaďák (29), pochodeň (29), tlusťoch (29), expedice (27), útočiště (27) |
| 9 | 104 | 104 | 13,08 | 13 | 27 | 88,5 % | 81,7 % | 76,0 % | 64,4 % | 59,6 % | e | excelence (27), důstojník (24), atmosféra (23), vévodkyně (23), džentlmen (22) |
| 10 | 51 | 51 | 13,57 | 14 | 25 | 88,2 % | 74,5 % | 74,5 % | 64,7 % | 58,8 % | e | pojišťovna (25), sebevražda (24), východisko (24), reportérka (23), striptérka (23) |
| 11 | 15 | 15 | 12,13 | 13 | 21 | 86,7 % | 80,0 % | 66,7 % | 60,0 % | 53,3 % | i | mimozemšťan (21), kriminálník (17), čarodějnice (17), trojúhelník (16), helikoptéra (15) |
| 12 | 3 | 3 | 5,00 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministerstvo (7), spisovatelka (5), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: síť (35), loď (34), tkáň (34), balón (33), expert (33), luxus (33), rýže (33), skóre (33), text (33), tvrďák (33), web (33), špión (33), boxer (32), daň (32), kodex (32), koňak (32), praxe (32), síň (32), taxík (32), šampión (32)

### common_hunspell_top2000 · diakritika=separate,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 19,67 | 20 | 22 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | um (22), du (20), la (17) |
| 3 | 126 | 126 | 22,72 | 21,5 | 37 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | loď (37), web (36), daň (35), síň (35), síť (34) |
| 4 | 283 | 283 | 21,16 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | tkáň (34), pouť (33), text (33), trať (33), alfa (31) |
| 5 | 474 | 474 | 21,86 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | koňak (34), báseň (33), pečeť (33), píseň (33), skříň (33) |
| 6 | 408 | 408 | 20,95 | 21 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | tvrďák (34), kampaň (33), drsňák (32), kuchyň (32), plíseň (32) |
| 7 | 334 | 334 | 20,10 | 19,5 | 32 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,7 % | a | bowling (32), skříňka (32), mariňák (31), maximum (31), děťátko (30) |
| 8 | 198 | 198 | 20,05 | 19 | 34 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | náklaďák (34), pochodeň (31), software (31), expedice (30), obžaloba (30) |
| 9 | 104 | 104 | 20,00 | 20 | 31 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,0 % | a | excelence (31), džentlmen (28), filozofie (28), peněženka (28), železnice (28) |
| 10 | 51 | 51 | 19,59 | 19 | 28 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,0 % | a | experiment (28), pojišťovna (28), homosexuál (27), katastrofa (27), konference (27) |
| 11 | 15 | 15 | 19,20 | 19 | 28 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | mimozemšťan (28), inteligence (24), technologie (22), psychologie (21), trojúhelník (21) |
| 12 | 3 | 3 | 17,67 | 15 | 25 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | identifikace (25), ministerstvo (15), spisovatelka (13) |
| 13 | 1 | 1 | 17,00 | 17 | 17 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezident (17) |

Nejtěžší slova celkově: loď (37), web (36), daň (35), síň (35), koňak (34), náklaďák (34), síť (34), tkáň (34), tvrďák (34), box (33), báseň (33), fax (33), kampaň (33), lux (33), mix (33), pečeť (33), pouť (33), píseň (33), sex (33), skříň (33)

### common_hunspell_top2000 · diakritika=separate,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 126 | 126 | 4,91 | 5 | 12 | 28,6 % | 19,8 % | 12,7 % | 4,0 % | 0,8 % | d | věž (12), gól (11), lux (11), šéf (11), šíp (11) |
| 4 | 283 | 283 | 3,49 | 3 | 9 | 7,1 % | 3,5 % | 0,4 % | 0,0 % | 0,0 % | a | duch (9), máma (8), pláž (8), pusa (8), vůně (8) |
| 5 | 474 | 474 | 3,06 | 3 | 8 | 2,7 % | 0,6 % | 0,0 % | 0,0 % | 0,0 % | l | hřích (8), pizza (8), zátěž (8), budík (7), břímě (7) |
| 6 | 408 | 408 | 2,39 | 2 | 7 | 1,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | n | hřiště (7), rituál (7), systém (7), vzduch (7), médium (6) |
| 7 | 334 | 334 | 1,41 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | průmysl (5), přístup (5), chirurg (4), hrudník (4), lidičky (4) |
| 8 | 198 | 198 | 1,06 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bydliště (4), impérium (4), institut (4), zápisník (4), doprovod (3) |
| 9 | 104 | 104 | 0,62 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), atmosféra (2), důstojník (2), kamarádka (2), právnička (2) |
| 10 | 51 | 51 | 0,43 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | katastrofa (2), nadporučík (2), prokurátor (2), zástupkyně (2), angličtina (1) |
| 11 | 15 | 15 | 0,13 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (1), trojúhelník (1), helikoptéra (0), inteligence (0), klimatizace (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: věž (12), gól (11), lux (11), šéf (11), šíp (11), man (10), mix (10), šup (10), blb (9), běh (9), duch (9), fax (9), liz (9), sun (9), vaz (9), zub (9), řev (9), hřích (8), jih (8), máma (8)

### common_hunspell_top2000 · diakritika=separate,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 9 | 104 | 104 | 0,62 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), atmosféra (2), důstojník (2), kamarádka (2), právnička (2) |
| 10 | 51 | 51 | 0,43 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | katastrofa (2), nadporučík (2), prokurátor (2), zástupkyně (2), angličtina (1) |
| 11 | 15 | 15 | 0,13 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (1), trojúhelník (1), helikoptéra (0), inteligence (0), klimatizace (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: prázdniny (3), atmosféra (2), důstojník (2), kamarádka (2), katastrofa (2), nadporučík (2), prokurátor (2), právnička (2), psychiatr (2), skladiště (2), struktura (2), ultrazvuk (2), vysílačka (2), vzpomínka (2), vévodkyně (2), zahradník (2), zástupkyně (2), záznamník (2), alkoholik (1), angličtina (1)

### common_hunspell_top2000 · diakritika=separate,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 134 | 134 | 5,02 | 5 | 12 | 30,6 % | 21,6 % | 13,4 % | 4,5 % | 0,7 % | o | věž (12), gól (11), lux (11), sir (11), šéf (11) |
| 4 | 296 | 296 | 3,59 | 3 | 9 | 9,1 % | 4,1 % | 1,7 % | 0,0 % | 0,0 % | a | mnich (9), pusa (9), zima (9), štáb (9), štít (9) |
| 5 | 485 | 485 | 2,76 | 3 | 8 | 2,1 % | 0,4 % | 0,0 % | 0,0 % | 0,0 % | a | břímě (8), zátěž (8), džíny (7), nákup (7), nůžky (7) |
| 6 | 402 | 402 | 2,05 | 2 | 7 | 0,2 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | přívěs (7), bohyně (6), byznys (6), hlídka (6), nárůst (6) |
| 7 | 321 | 321 | 1,36 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | průmysl (5), přístup (5), hrudník (4), lidičky (4), miminko (4) |
| 8 | 196 | 196 | 1,03 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bydliště (4), impérium (4), institut (4), umělkyně (4), zápisník (4) |
| 9 | 96 | 96 | 0,61 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), atmosféra (2), bratrstvo (2), důstojník (2), hospodyně (2) |
| 10 | 50 | 50 | 0,42 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | nadporučík (2), pojišťovna (2), připomínka (2), angličtina (1), homosexuál (1) |
| 11 | 13 | 13 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (1), trojúhelník (1), helikoptéra (0), inteligence (0), klimatizace (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: věž (12), gól (11), lux (11), sir (11), šéf (11), šíp (11), mix (10), sun (10), šup (10), blb (9), běh (9), liz (9), man (9), mnich (9), mír (9), pusa (9), sál (9), síť (9), zima (9), zub (9)

Pořadí tipů u 5 nejtěžších:

- **věž** (12 chyb): `o- a- d- t- k- e- i- r- s- b- š- l- v+ ě+ ž+`
- **gól** (11 chyb): `o- a- d- t- k- e- i- r- s- b- š- l+ g+ ó+`
- **lux** (11 chyb): `o- a- d- t- k- e- i- r- s- b- š- l+ u+ x+`
- **sir** (11 chyb): `o- a- d- t- k- e- i+ n- p- h- l- m- r+ s+`
- **šéf** (11 chyb): `o- a- d- t- k- e- i- r- s- b- š+ p- f+ é+`

### common_hunspell_top2000 · diakritika=separate,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 10,67 | 13 | 13 | 66,7 % | 66,7 % | 66,7 % | 66,7 % | 66,7 % | a | du (13), um (13), la (6) |
| 3 | 134 | 134 | 17,24 | 16 | 38 | 91,8 % | 88,1 % | 84,3 % | 71,6 % | 68,7 % | a | loď (38), web (37), fór (36), gól (36), kód (36) |
| 4 | 296 | 296 | 16,48 | 16 | 35 | 90,5 % | 84,5 % | 81,8 % | 74,3 % | 67,9 % | a | móda (35), sólo (35), zóna (35), tkáň (34), pouť (33) |
| 5 | 485 | 485 | 17,00 | 16 | 34 | 93,2 % | 90,3 % | 86,6 % | 78,6 % | 71,3 % | a | balón (34), koňak (34), skóre (34), špión (34), báseň (33) |
| 6 | 402 | 402 | 15,77 | 15 | 35 | 91,8 % | 88,1 % | 84,6 % | 73,4 % | 68,7 % | a | tvrďák (35), milión (34), kampaň (33), pódium (33), sezóna (33) |
| 7 | 321 | 321 | 14,91 | 14 | 33 | 88,8 % | 84,4 % | 78,8 % | 68,2 % | 65,7 % | a | bowling (33), pochodeň (32), skříňka (32), šampión (32), mariňák (31) |
| 8 | 196 | 196 | 14,68 | 14 | 35 | 89,3 % | 84,2 % | 78,1 % | 72,4 % | 67,3 % | a | náklaďák (35), software (32), expedice (30), útočiště (28), impérium (26) |
| 9 | 96 | 96 | 14,46 | 14 | 31 | 91,7 % | 88,5 % | 87,5 % | 77,1 % | 63,5 % | a | excelence (31), důstojník (25), východisko (25), atmosféra (24), džentlmen (24) |
| 10 | 50 | 50 | 15,30 | 14,5 | 28 | 90,0 % | 90,0 % | 86,0 % | 74,0 % | 68,0 % | a | experiment (28), pojišťovna (28), homosexuál (27), reportérka (24), striptérka (24) |
| 11 | 13 | 13 | 14,69 | 12 | 28 | 92,3 % | 84,6 % | 84,6 % | 76,9 % | 53,8 % | a | mimozemšťan (28), trojúhelník (24), helikoptéra (21), inteligence (19), čarodějnice (16) |
| 12 | 3 | 3 | 9,67 | 5 | 21 | 33,3 % | 33,3 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (21), ministerstvo (5), spisovatelka (3) |
| 13 | 1 | 1 | 9,00 | 9 | 9 | 100,0 % | 100,0 % | 100,0 % | 0,0 % | 0,0 % | a | viceprezident (9) |

Nejtěžší slova celkově: loď (38), web (37), fór (36), gól (36), kód (36), tón (36), daň (35), móda (35), náklaďák (35), síň (35), sólo (35), tvrďák (35), zóna (35), balón (34), koňak (34), milión (34), skóre (34), síť (34), tkáň (34), špión (34)

### common_hunspell_top2000 · diakritika=separate,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 2,00 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | um (3), la (2), du (1) |
| 3 | 134 | 134 | 16,03 | 15 | 36 | 86,6 % | 82,8 % | 79,9 % | 70,1 % | 65,7 % | o | síť (36), loď (35), web (34), daň (33), síň (33) |
| 4 | 296 | 296 | 16,00 | 15 | 35 | 87,5 % | 83,4 % | 80,7 % | 75,0 % | 68,2 % | a | text (35), tkáň (35), pouť (33), trať (33), pýcha (32) |
| 5 | 485 | 485 | 16,54 | 15 | 34 | 92,6 % | 90,5 % | 84,5 % | 76,7 % | 71,3 % | a | balón (34), luxus (34), skóre (34), špión (34), boxer (33) |
| 6 | 402 | 402 | 15,60 | 15 | 34 | 90,8 % | 88,3 % | 84,1 % | 73,6 % | 67,4 % | a | expert (34), tvrďák (34), úprava (33), úroveň (32), milión (31) |
| 7 | 321 | 321 | 14,72 | 14 | 33 | 88,8 % | 84,4 % | 76,9 % | 65,7 % | 59,2 % | a | šampión (33), bowling (32), pochodeň (31), průmysl (31), průzkum (31) |
| 8 | 196 | 196 | 14,16 | 14 | 30 | 89,8 % | 84,7 % | 79,6 % | 68,9 % | 62,2 % | a | náklaďák (30), expedice (28), útočiště (28), obžaloba (27), impérium (25) |
| 9 | 96 | 96 | 13,25 | 13 | 28 | 85,4 % | 78,1 % | 75,0 % | 64,6 % | 56,2 % | e | excelence (28), důstojník (26), východisko (26), šroubovák (24), atmosféra (23) |
| 10 | 50 | 50 | 13,74 | 15 | 25 | 88,0 % | 74,0 % | 74,0 % | 64,0 % | 60,0 % | e | pojišťovna (25), sebevražda (25), reportérka (24), striptérka (24), experiment (23) |
| 11 | 13 | 13 | 12,23 | 13 | 20 | 84,6 % | 76,9 % | 76,9 % | 61,5 % | 61,5 % | i | mimozemšťan (20), inteligence (16), kriminálník (16), čarodějnice (16), trojúhelník (15) |
| 12 | 3 | 3 | 5,00 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministerstvo (7), spisovatelka (5), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: síť (36), loď (35), text (35), tkáň (35), balón (34), expert (34), luxus (34), skóre (34), tvrďák (34), web (34), špión (34), boxer (33), daň (33), kodex (33), pečeť (33), pouť (33), praxe (33), síň (33), taxík (33), taťka (33)

### common_hunspell_top2000 · diakritika=separate,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 19,67 | 20 | 22 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | um (22), du (20), la (17) |
| 3 | 134 | 134 | 23,14 | 22 | 38 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | loď (38), web (37), daň (36), síň (36), síť (35) |
| 4 | 296 | 296 | 21,55 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | tkáň (35), pouť (34), text (34), trať (34), alfa (32) |
| 5 | 485 | 485 | 22,22 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | koňak (35), báseň (34), kuchyň (34), pečeť (34), píseň (34) |
| 6 | 402 | 402 | 21,22 | 21 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,8 % | a | tvrďák (35), kampaň (34), drsňák (33), plíseň (33), úroveň (33) |
| 7 | 321 | 321 | 20,63 | 20 | 33 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,7 % | a | bowling (33), pochodeň (33), skříňka (33), mariňák (32), maximum (32) |
| 8 | 196 | 196 | 20,61 | 20,5 | 35 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | náklaďák (35), software (32), expedice (31), obžaloba (31), artefakt (29) |
| 9 | 96 | 96 | 20,61 | 20 | 32 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 99,0 % | a | excelence (32), džentlmen (29), filozofie (29), peněženka (29), železnice (29) |
| 10 | 50 | 50 | 20,48 | 20 | 29 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 98,0 % | a | experiment (29), pojišťovna (29), homosexuál (28), katastrofa (28), konference (28) |
| 11 | 13 | 13 | 19,38 | 18 | 29 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | mimozemšťan (29), inteligence (25), trojúhelník (22), veličenstvo (22), čarodějnice (22) |
| 12 | 3 | 3 | 18,00 | 15 | 26 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | identifikace (26), ministerstvo (15), spisovatelka (13) |
| 13 | 1 | 1 | 17,00 | 17 | 17 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | a | viceprezident (17) |

Nejtěžší slova celkově: loď (38), web (37), daň (36), síň (36), koňak (35), náklaďák (35), síť (35), tkáň (35), tvrďák (35), box (34), báseň (34), fax (34), kampaň (34), kuchyň (34), lux (34), mix (34), pečeť (34), pouť (34), píseň (34), sex (34)

### common_hunspell_top2000 · diakritika=separate,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 134 | 134 | 5,02 | 5 | 12 | 30,6 % | 21,6 % | 13,4 % | 4,5 % | 0,7 % | o | věž (12), gól (11), lux (11), sir (11), šéf (11) |
| 4 | 296 | 296 | 3,60 | 3 | 9 | 9,1 % | 4,1 % | 1,7 % | 0,0 % | 0,0 % | a | mnich (9), pusa (9), zima (9), štáb (9), štít (9) |
| 5 | 485 | 485 | 2,76 | 3 | 8 | 1,9 % | 0,4 % | 0,0 % | 0,0 % | 0,0 % | a | břímě (8), zátěž (8), džíny (7), nákup (7), nůžky (7) |
| 6 | 402 | 402 | 2,39 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | p | byznys (6), nárůst (6), rituál (6), ručník (6), služba (6) |
| 7 | 321 | 321 | 1,36 | 1 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | průmysl (5), přístup (5), hrudník (4), lidičky (4), ministr (4) |
| 8 | 196 | 196 | 1,05 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | bydliště (4), impérium (4), institut (4), umělkyně (4), zápisník (4) |
| 9 | 96 | 96 | 0,61 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), atmosféra (2), bratrstvo (2), důstojník (2), hospodyně (2) |
| 10 | 50 | 50 | 0,42 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | nadporučík (2), pojišťovna (2), připomínka (2), angličtina (1), homosexuál (1) |
| 11 | 13 | 13 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (1), trojúhelník (1), helikoptéra (0), inteligence (0), klimatizace (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: věž (12), gól (11), lux (11), sir (11), šéf (11), šíp (11), mix (10), sun (10), šup (10), blb (9), běh (9), liz (9), man (9), mnich (9), mír (9), pusa (9), sál (9), síť (9), zima (9), zub (9)

### common_hunspell_top2000 · diakritika=separate,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7, 8.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 9 | 96 | 96 | 0,61 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | prázdniny (3), atmosféra (2), bratrstvo (2), důstojník (2), hospodyně (2) |
| 10 | 50 | 50 | 0,42 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | nadporučík (2), pojišťovna (2), připomínka (2), angličtina (1), homosexuál (1) |
| 11 | 13 | 13 | 0,15 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (1), trojúhelník (1), helikoptéra (0), inteligence (0), klimatizace (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: prázdniny (3), atmosféra (2), bratrstvo (2), důstojník (2), hospodyně (2), laboratoř (2), nadporučík (2), pojišťovna (2), policista (2), prohlídka (2), připomínka (2), transport (2), ultrazvuk (2), východisko (2), zahradník (2), šroubovák (2), životopis (2), alkoholik (1), angličtina (1), dobrovolník (1)

### common_hunspell_top2000 · diakritika=merged,ch=two · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 124 | 126 | 4,36 | 4 | 10 | 17,7 % | 8,1 % | 2,4 % | 0,0 % | 0,0 % | o | sir (10), liz (9), řev (9), gen (8), jih (8) |
| 4 | 280 | 283 | 3,09 | 3 | 8 | 1,4 % | 0,4 % | 0,0 % | 0,0 % | 0,0 % | a | vtip (8), dluh (7), duch (7), plyn (7), druh (6) |
| 5 | 472 | 474 | 2,39 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | pivko (6), smůla (6), válka (6), výzva (6), bunda (5) |
| 6 | 407 | 408 | 1,65 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (5), kostým (5), sprcha (5), vzduch (5), výstup (5) |
| 7 | 333 | 334 | 1,12 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), strejda (4), chirurg (3) |
| 8 | 198 | 198 | 0,72 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), institut (3), pomocník (3), publikum (3), uprchlík (3) |
| 9 | 104 | 104 | 0,51 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | důstojník (2), filozofie (2), kompromis (2), novinářka (2), obchodník (2) |
| 10 | 51 | 51 | 0,27 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | východisko (2), angličtina (1), informátor (1), katastrofa (1), komunikace (1) |
| 11 | 15 | 15 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (0), helikoptéra (0), inteligence (0), klimatizace (0), kriminálník (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: sir (10), liz (9), řev (9), gen (8), jih (8), man (8), mix (8), prd (8), rum (8), vtip (8), zip (8), blb (7), dluh (7), duch (7), let (7), lux (7), moč (7), mír (7), plyn (7), sex (7)

Pořadí tipů u 5 nejtěžších:

- **sir** (10 chyb): `o- a- e- i+ t- d- n- p- m- h- l- r+ s+`
- **liz** (9 chyb): `o- a- e- i+ t- d- n- p- m- h- l+ z+`
- **řev** (9 chyb): `o- a- e+ d- z- k- b- s- t- g- r+ v+`
- **gen** (8 chyb): `o- a- e+ d- z- k- b- s- t- g+ n+`
- **jih** (8 chyb): `o- a- e- i+ t- d- n- p- m- h+ j+`

### common_hunspell_top2000 · diakritika=merged,ch=two · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 11,33 | 12 | 14 | 100,0 % | 100,0 % | 66,7 % | 66,7 % | 66,7 % | a | um (14), du (12), la (8) |
| 3 | 124 | 126 | 11,89 | 12 | 22 | 85,5 % | 81,5 % | 75,8 % | 57,3 % | 51,6 % | a | web (22), box (21), fax (21), lux (21), mix (21) |
| 4 | 280 | 283 | 11,14 | 11 | 21 | 83,2 % | 76,8 % | 72,5 % | 55,4 % | 47,9 % | a | text (21), alfa (20), esej (19), fakt (19), film (19) |
| 5 | 472 | 474 | 11,48 | 12 | 20 | 87,3 % | 80,9 % | 75,0 % | 63,3 % | 53,8 % | a | luxus (20), boxer (19), efekt (19), facka (19), fanda (19) |
| 6 | 407 | 408 | 10,66 | 11 | 19 | 85,0 % | 79,6 % | 72,2 % | 57,0 % | 46,2 % | a | expert (19), frajer (18), kufřík (18), faktor (17), fazole (17) |
| 7 | 333 | 334 | 9,86 | 10 | 19 | 80,2 % | 72,1 % | 64,6 % | 45,0 % | 32,4 % | a | maximum (19), bowling (18), exploze (18), fanynka (18), galaxie (18) |
| 8 | 198 | 198 | 9,79 | 10 | 18 | 79,8 % | 71,2 % | 61,6 % | 40,9 % | 30,8 % | a | expedice (18), artefakt (17), definice (17), federace (17), fotograf (17) |
| 9 | 104 | 104 | 9,37 | 10 | 19 | 76,0 % | 67,3 % | 58,7 % | 40,4 % | 27,9 % | a | excelence (19), filozofie (17), frekvence (16), telefonát (16), atmosféra (15) |
| 10 | 51 | 51 | 8,94 | 9 | 16 | 76,5 % | 56,9 % | 51,0 % | 37,3 % | 25,5 % | a | experiment (16), katastrofa (16), konference (16), fotografie (15), homosexuál (15) |
| 11 | 15 | 15 | 9,00 | 8 | 14 | 80,0 % | 73,3 % | 46,7 % | 33,3 % | 20,0 % | a | inteligence (14), čarodějnice (13), technologie (12), psychologie (11), trojúhelník (11) |
| 12 | 3 | 3 | 8,67 | 7 | 14 | 66,7 % | 33,3 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (14), ministerstvo (7), spisovatelka (5) |
| 13 | 1 | 1 | 7,00 | 7 | 7 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (7) |

Nejtěžší slova celkově: web (22), box (21), fax (21), lux (21), mix (21), sex (21), text (21), alfa (20), fór (20), luxus (20), šéf (20), boxer (19), efekt (19), esej (19), excelence (19), expert (19), facka (19), fakt (19), fanda (19), farma (19)

### common_hunspell_top2000 · diakritika=merged,ch=two · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 2,00 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | um (3), la (2), du (1) |
| 3 | 124 | 126 | 11,40 | 11,5 | 22 | 83,1 % | 75,8 % | 67,7 % | 55,6 % | 50,0 % | o | web (22), jed (21), jez (21), jih (21), fax (20) |
| 4 | 280 | 283 | 10,96 | 11 | 21 | 82,9 % | 77,1 % | 70,7 % | 55,0 % | 46,1 % | a | text (21), esej (20), jazz (20), alfa (19), jang (19) |
| 5 | 472 | 474 | 11,21 | 11 | 20 | 86,4 % | 80,5 % | 74,8 % | 60,2 % | 49,4 % | a | luxus (20), boxer (19), garáž (19), kodex (19), legie (19) |
| 6 | 407 | 408 | 10,56 | 11 | 19 | 84,0 % | 79,1 % | 71,5 % | 55,0 % | 44,7 % | a | expert (19), graham (18), granát (18), cigáro (17), design (17) |
| 7 | 333 | 334 | 9,72 | 10 | 19 | 80,5 % | 70,0 % | 61,6 % | 39,9 % | 31,8 % | a | maximum (19), bowling (18), exploze (18), fanynka (18), galaxie (18) |
| 8 | 198 | 198 | 9,76 | 10 | 19 | 83,3 % | 70,7 % | 61,1 % | 40,4 % | 31,8 % | a | expedice (19), obhajoba (18), prototyp (17), bojovník (16), rejstřík (16) |
| 9 | 104 | 104 | 9,14 | 9 | 19 | 74,0 % | 63,5 % | 55,8 % | 36,5 % | 32,7 % | e | excelence (19), filozofie (16), kontejner (16), bojovnice (15), frekvence (15) |
| 10 | 51 | 51 | 8,57 | 8 | 16 | 68,6 % | 52,9 % | 49,0 % | 31,4 % | 25,5 % | e | experiment (16), angličtina (15), homosexuál (15), fotografie (14), katastrofa (14) |
| 11 | 15 | 15 | 8,27 | 8 | 12 | 80,0 % | 73,3 % | 46,7 % | 20,0 % | 13,3 % | i | dobrovolník (12), psychologie (12), veličenstvo (11), čarodějnice (10), klimatizace (9) |
| 12 | 3 | 3 | 5,00 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministerstvo (7), spisovatelka (5), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: web (22), jed (21), jez (21), jih (21), text (21), esej (20), fax (20), fór (20), jazz (20), luxus (20), šéf (20), alfa (19), boxer (19), ego (19), excelence (19), expedice (19), expert (19), garáž (19), gen (19), gin (19)

### common_hunspell_top2000 · diakritika=merged,ch=two · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 12,33 | 12 | 15 | 100,0 % | 100,0 % | 100,0 % | 66,7 % | 66,7 % | a | um (15), du (12), la (10) |
| 3 | 124 | 126 | 12,87 | 12,5 | 22 | 97,6 % | 91,1 % | 82,3 % | 70,2 % | 54,8 % | a | web (22), box (21), fax (21), lux (21), mix (21) |
| 4 | 280 | 283 | 11,83 | 12 | 21 | 91,8 % | 85,7 % | 76,4 % | 60,4 % | 53,9 % | a | text (21), alfa (20), esej (19), fakt (19), film (19) |
| 5 | 472 | 474 | 12,31 | 13 | 20 | 95,6 % | 91,3 % | 83,5 % | 68,6 % | 61,4 % | a | luxus (20), boxer (19), efekt (19), facka (19), fanda (19) |
| 6 | 407 | 408 | 11,44 | 12 | 19 | 92,4 % | 86,0 % | 78,9 % | 64,4 % | 54,5 % | a | expert (19), frajer (18), kufřík (18), faktor (17), fazole (17) |
| 7 | 333 | 334 | 10,70 | 11 | 19 | 91,9 % | 84,1 % | 74,8 % | 53,2 % | 40,5 % | a | maximum (19), bowling (18), exploze (18), fanynka (18), galaxie (18) |
| 8 | 198 | 198 | 10,54 | 10 | 18 | 89,9 % | 85,4 % | 70,7 % | 48,0 % | 37,4 % | a | expedice (18), artefakt (17), definice (17), federace (17), fotograf (17) |
| 9 | 104 | 104 | 10,03 | 10 | 19 | 84,6 % | 76,9 % | 65,4 % | 46,2 % | 33,7 % | a | excelence (19), filozofie (17), frekvence (16), telefonát (16), atmosféra (15) |
| 10 | 51 | 51 | 9,43 | 9 | 16 | 78,4 % | 74,5 % | 52,9 % | 35,3 % | 27,5 % | a | experiment (16), katastrofa (16), konference (16), fotografie (15), homosexuál (15) |
| 11 | 15 | 15 | 9,60 | 9 | 14 | 93,3 % | 80,0 % | 73,3 % | 40,0 % | 20,0 % | a | inteligence (14), čarodějnice (13), technologie (12), dobrovolník (11), psychologie (11) |
| 12 | 3 | 3 | 9,33 | 8 | 14 | 66,7 % | 66,7 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (14), ministerstvo (8), spisovatelka (6) |
| 13 | 1 | 1 | 8,00 | 8 | 8 | 100,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (8) |

Nejtěžší slova celkově: web (22), box (21), fax (21), lux (21), mix (21), sex (21), text (21), alfa (20), fór (20), luxus (20), šéf (20), boxer (19), efekt (19), esej (19), excelence (19), expert (19), facka (19), fakt (19), fanda (19), farma (19)

### common_hunspell_top2000 · diakritika=merged,ch=two · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 124 | 126 | 4,36 | 4 | 10 | 17,7 % | 8,1 % | 2,4 % | 0,0 % | 0,0 % | o | sir (10), liz (9), řev (9), gen (8), jih (8) |
| 4 | 280 | 283 | 3,36 | 3 | 7 | 2,9 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | t | hnus (7), plus (7), plyn (7), spis (7), zisk (7) |
| 5 | 472 | 474 | 2,51 | 3 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | válka (6), chlap (5), facka (5), firma (5), hajzl (5) |
| 6 | 407 | 408 | 1,65 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | byznys (5), vzduch (5), výstup (5), hvězda (4), junior (4) |
| 7 | 333 | 334 | 1,14 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), chirurg (3), chřipka (3) |
| 8 | 198 | 198 | 0,72 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), institut (3), pomocník (3), publikum (3), uprchlík (3) |
| 9 | 104 | 104 | 0,51 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | důstojník (2), filozofie (2), kompromis (2), novinářka (2), obchodník (2) |
| 10 | 51 | 51 | 0,27 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | východisko (2), angličtina (1), informátor (1), katastrofa (1), komunikace (1) |
| 11 | 15 | 15 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (0), helikoptéra (0), inteligence (0), klimatizace (0), kriminálník (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: sir (10), liz (9), řev (9), gen (8), jih (8), man (8), mix (8), prd (8), rum (8), zip (8), blb (7), hnus (7), let (7), lux (7), moč (7), mír (7), plus (7), plyn (7), sex (7), spis (7)

### common_hunspell_top2000 · diakritika=merged,ch=two · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 7 | 333 | 334 | 1,13 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), chirurg (3), chřipka (3) |
| 8 | 198 | 198 | 0,72 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), institut (3), pomocník (3), publikum (3), uprchlík (3) |
| 9 | 104 | 104 | 0,51 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | důstojník (2), filozofie (2), kompromis (2), novinářka (2), obchodník (2) |
| 10 | 51 | 51 | 0,27 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | východisko (2), angličtina (1), informátor (1), katastrofa (1), komunikace (1) |
| 11 | 15 | 15 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (0), helikoptéra (0), inteligence (0), klimatizace (0), kriminálník (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: ministr (4), průmysl (4), průzkum (4), chirurg (3), chřipka (3), hrudník (3), instinkt (3), institut (3), konkurz (3), kultura (3), lidičky (3), morfium (3), poledne (3), pomocník (3), princip (3), průchod (3), průšvih (3), publikum (3), přístup (3), přízvuk (3)

### common_hunspell_top2000 · diakritika=merged,ch=one · greedy (filtruje kandidáty, tipuje nejčastější token)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 132 | 134 | 4,45 | 4 | 10 | 18,9 % | 9,8 % | 3,8 % | 0,0 % | 0,0 % | o | sir (10), liz (9), man (9), rum (9), řev (9) |
| 4 | 293 | 296 | 3,20 | 3 | 8 | 2,4 % | 0,3 % | 0,0 % | 0,0 % | 0,0 % | a | vtip (8), gril (7), hnus (7), mnich (7), plus (7) |
| 5 | 483 | 485 | 2,38 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | smůla (6), válka (6), výzva (6), facka (5), firma (5) |
| 6 | 401 | 402 | 1,62 | 2 | 5 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | kostým (5), výstup (5), byznys (4), junior (4), kotník (4) |
| 7 | 320 | 321 | 1,07 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), hrudník (3), konkurz (3) |
| 8 | 196 | 196 | 0,73 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), institut (3), mikrofon (3), pomocník (3), publikum (3) |
| 9 | 96 | 96 | 0,54 | 0 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | životopis (3), bratrstvo (2), filozofie (2), laboratoř (2), policista (2) |
| 10 | 50 | 50 | 0,26 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | angličtina (1), informátor (1), katastrofa (1), komunikace (1), nadporučík (1) |
| 11 | 13 | 13 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (0), helikoptéra (0), inteligence (0), klimatizace (0), kriminálník (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: sir (10), liz (9), man (9), rum (9), řev (9), gen (8), hoch (8), jih (8), lux (8), mix (8), prd (8), tah (8), vtip (8), zip (8), blb (7), duch (7), fax (7), gril (7), hnus (7), let (7)

Pořadí tipů u 5 nejtěžších:

- **sir** (10 chyb): `o- a- e- i+ t- d- n- p- m- h- l- r+ s+`
- **liz** (9 chyb): `o- a- e- i+ t- d- n- p- m- h- l+ z+`
- **man** (9 chyb): `o- a+ d- k- r- s- v- ch- f- h- m+ n+`
- **rum** (9 chyb): `o- a- e- i- u+ s- k- b- ch- l- m+ r+`
- **řev** (9 chyb): `o- a- e+ d- z- k- b- s- t- g- r+ v+`

### common_hunspell_top2000 · diakritika=merged,ch=one · static (pevné pořadí podle četnosti v celém slovníku)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 10,67 | 11 | 13 | 100,0 % | 100,0 % | 66,7 % | 66,7 % | 33,3 % | a | um (13), du (11), la (8) |
| 3 | 132 | 134 | 12,27 | 12 | 23 | 86,4 % | 82,6 % | 77,3 % | 58,3 % | 51,5 % | a | web (23), box (22), fax (22), lux (22), mix (22) |
| 4 | 293 | 296 | 11,45 | 12 | 22 | 84,0 % | 77,8 % | 73,7 % | 57,0 % | 50,9 % | a | text (22), alfa (21), esej (20), fakt (20), film (20) |
| 5 | 483 | 485 | 11,71 | 12 | 21 | 87,6 % | 81,4 % | 76,2 % | 61,3 % | 52,4 % | a | luxus (21), boxer (20), efekt (20), facka (20), fanda (20) |
| 6 | 401 | 402 | 10,77 | 11 | 20 | 84,8 % | 77,8 % | 72,1 % | 53,4 % | 43,1 % | a | expert (20), frajer (19), kufřík (19), faktor (18), fazole (18) |
| 7 | 320 | 321 | 10,26 | 10 | 20 | 80,0 % | 74,7 % | 68,1 % | 46,2 % | 37,2 % | a | maximum (20), bowling (19), exploze (19), fanynka (19), galaxie (19) |
| 8 | 196 | 196 | 10,39 | 10 | 19 | 83,7 % | 76,0 % | 69,4 % | 43,4 % | 36,7 % | a | expedice (19), artefakt (18), definice (18), federace (18), fotograf (18) |
| 9 | 96 | 96 | 9,84 | 9 | 20 | 82,3 % | 75,0 % | 63,5 % | 36,5 % | 29,2 % | a | excelence (20), filozofie (18), frekvence (17), telefonát (17), atmosféra (16) |
| 10 | 50 | 50 | 9,78 | 10 | 17 | 78,0 % | 70,0 % | 60,0 % | 40,0 % | 34,0 % | a | experiment (17), katastrofa (17), konference (17), fotografie (16), homosexuál (16) |
| 11 | 13 | 13 | 9,08 | 9 | 15 | 84,6 % | 76,9 % | 53,8 % | 23,1 % | 23,1 % | a | inteligence (15), čarodějnice (14), trojúhelník (12), dobrovolník (9), helikoptéra (9) |
| 12 | 3 | 3 | 8,33 | 6 | 15 | 33,3 % | 33,3 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (15), ministerstvo (6), spisovatelka (4) |
| 13 | 1 | 1 | 7,00 | 7 | 7 | 100,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (7) |

Nejtěžší slova celkově: web (23), box (22), fax (22), lux (22), mix (22), sex (22), text (22), alfa (21), fór (21), luxus (21), šéf (21), boxer (20), efekt (20), esej (20), excelence (20), expert (20), facka (20), fakt (20), fanda (20), farma (20)

### common_hunspell_top2000 · diakritika=merged,ch=one · static_len (pevné pořadí podle četnosti ve slovech dané délky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 2,00 | 2 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | um (3), la (2), du (1) |
| 3 | 132 | 134 | 11,86 | 12 | 23 | 84,1 % | 77,3 % | 69,7 % | 58,3 % | 50,8 % | o | web (23), jed (22), jez (22), jih (22), fax (21) |
| 4 | 293 | 296 | 11,31 | 11 | 22 | 84,0 % | 78,2 % | 70,0 % | 57,0 % | 49,8 % | a | text (22), esej (21), jazz (21), alfa (20), jang (20) |
| 5 | 483 | 485 | 11,53 | 12 | 21 | 89,0 % | 82,2 % | 75,6 % | 58,8 % | 51,1 % | a | luxus (21), boxer (20), garáž (20), kodex (20), legie (20) |
| 6 | 401 | 402 | 10,73 | 11 | 20 | 83,8 % | 78,8 % | 71,1 % | 51,9 % | 43,4 % | a | expert (20), chirurg (19), graham (19), granát (19), cigáro (18) |
| 7 | 320 | 321 | 9,94 | 9 | 20 | 79,4 % | 70,6 % | 60,3 % | 40,6 % | 34,7 % | a | maximum (20), bowling (19), exploze (19), fanynka (19), galaxie (19) |
| 8 | 196 | 196 | 10,02 | 10 | 20 | 82,7 % | 70,9 % | 59,7 % | 41,3 % | 36,7 % | a | expedice (20), obhajoba (19), rozhovor (18), bojovník (17), kohoutek (17) |
| 9 | 96 | 96 | 9,09 | 9 | 20 | 71,9 % | 60,4 % | 53,1 % | 37,5 % | 28,1 % | e | excelence (20), chemikálie (17), chobotnice (16), filozofie (16), kontejner (16) |
| 10 | 50 | 50 | 8,64 | 8 | 17 | 68,0 % | 52,0 % | 46,0 % | 32,0 % | 32,0 % | e | experiment (17), homosexuál (16), objednávka (15), pojišťovna (15), sebeobrana (15) |
| 11 | 13 | 13 | 7,92 | 8 | 14 | 76,9 % | 53,8 % | 30,8 % | 15,4 % | 7,7 % | i | inteligence (14), dobrovolník (11), veličenstvo (10), čarodějnice (9), klimatizace (8) |
| 12 | 3 | 3 | 5,00 | 5 | 7 | 33,3 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | ministerstvo (7), spisovatelka (5), identifikace (3) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | c | viceprezident (0) |

Nejtěžší slova celkově: web (23), jed (22), jez (22), jih (22), text (22), esej (21), fax (21), fór (21), jazz (21), luxus (21), šéf (21), alfa (20), boxer (20), ego (20), excelence (20), expedice (20), expert (20), garáž (20), gen (20), gin (20)

### common_hunspell_top2000 · diakritika=merged,ch=one · vowels_first (nejdřív samohlásky, pak souhlásky)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 12,00 | 12 | 14 | 100,0 % | 100,0 % | 100,0 % | 66,7 % | 66,7 % | a | um (14), du (12), la (10) |
| 3 | 132 | 134 | 13,23 | 13 | 23 | 97,7 % | 91,7 % | 83,3 % | 72,0 % | 57,6 % | a | web (23), box (22), fax (22), lux (22), mix (22) |
| 4 | 293 | 296 | 12,16 | 12 | 22 | 92,2 % | 86,3 % | 77,5 % | 62,1 % | 55,6 % | a | text (22), alfa (21), esej (20), fakt (20), film (20) |
| 5 | 483 | 485 | 12,47 | 12 | 21 | 95,7 % | 91,5 % | 83,9 % | 68,5 % | 59,0 % | a | luxus (21), boxer (20), efekt (20), facka (20), fanda (20) |
| 6 | 401 | 402 | 11,50 | 12 | 20 | 92,3 % | 85,8 % | 78,6 % | 61,3 % | 50,4 % | a | expert (20), frajer (19), kufřík (19), faktor (18), fazole (18) |
| 7 | 320 | 321 | 10,94 | 11 | 20 | 91,6 % | 83,4 % | 73,8 % | 54,1 % | 41,6 % | a | maximum (20), bowling (19), exploze (19), fanynka (19), galaxie (19) |
| 8 | 196 | 196 | 11,01 | 11 | 19 | 89,8 % | 85,7 % | 73,0 % | 53,1 % | 39,3 % | a | expedice (19), artefakt (18), definice (18), federace (18), fotograf (18) |
| 9 | 96 | 96 | 10,42 | 10 | 20 | 87,5 % | 82,3 % | 72,9 % | 44,8 % | 32,3 % | a | excelence (20), filozofie (18), frekvence (17), telefonát (17), atmosféra (16) |
| 10 | 50 | 50 | 10,02 | 9,5 | 17 | 84,0 % | 74,0 % | 62,0 % | 42,0 % | 30,0 % | a | experiment (17), katastrofa (17), konference (17), fotografie (16), homosexuál (16) |
| 11 | 13 | 13 | 9,77 | 10 | 15 | 92,3 % | 84,6 % | 76,9 % | 23,1 % | 23,1 % | a | inteligence (15), čarodějnice (14), trojúhelník (12), dobrovolník (10), helikoptéra (10) |
| 12 | 3 | 3 | 9,00 | 7 | 15 | 66,7 % | 33,3 % | 33,3 % | 33,3 % | 33,3 % | a | identifikace (15), ministerstvo (7), spisovatelka (5) |
| 13 | 1 | 1 | 8,00 | 8 | 8 | 100,0 % | 100,0 % | 0,0 % | 0,0 % | 0,0 % | a | viceprezident (8) |

Nejtěžší slova celkově: web (23), box (22), fax (22), lux (22), mix (22), sex (22), text (22), alfa (21), fór (21), luxus (21), šéf (21), boxer (20), efekt (20), esej (20), excelence (20), expert (20), facka (20), fakt (20), fanda (20), farma (20)

### common_hunspell_top2000 · diakritika=merged,ch=one · rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 3 | 132 | 134 | 4,45 | 4 | 10 | 18,9 % | 9,8 % | 3,8 % | 0,0 % | 0,0 % | o | sir (10), liz (9), man (9), rum (9), řev (9) |
| 4 | 293 | 296 | 3,20 | 3 | 8 | 2,0 % | 0,3 % | 0,0 % | 0,0 % | 0,0 % | a | vtip (8), gril (7), mnich (7), plus (7), smích (7) |
| 5 | 483 | 485 | 2,37 | 2 | 6 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | válka (6), facka (5), firma (5), hajzl (5), košík (5) |
| 6 | 401 | 402 | 1,63 | 2 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | biskup (4), chirurg (4), cirkus (4), impuls (4), junior (4) |
| 7 | 320 | 321 | 1,07 | 1 | 4 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | ministr (4), průmysl (4), průzkum (4), hrudník (3), konkurz (3) |
| 8 | 196 | 196 | 0,73 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), institut (3), mikrofon (3), pomocník (3), publikum (3) |
| 9 | 96 | 96 | 0,49 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | excelence (2), filozofie (2), kompromis (2), služebník (2), středisko (2) |
| 10 | 50 | 50 | 0,26 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | angličtina (1), informátor (1), katastrofa (1), komunikace (1), nadporučík (1) |
| 11 | 13 | 13 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (0), helikoptéra (0), inteligence (0), klimatizace (0), kriminálník (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: sir (10), liz (9), man (9), rum (9), řev (9), gen (8), hoch (8), jih (8), lux (8), mix (8), prd (8), tah (8), vtip (8), zip (8), blb (7), duch (7), fax (7), gril (7), let (7), mnich (7)

### common_hunspell_top2000 · diakritika=merged,ch=one · minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)

Nedoběhlo v časovém limitu pro délky: 3, 4, 5, 6, 7.

| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 2 | 3 | 3 | 0,33 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | u | la (1), du (0), um (0) |
| 8 | 196 | 196 | 0,73 | 1 | 3 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | a | instinkt (3), institut (3), mikrofon (3), pomocník (3), publikum (3) |
| 9 | 96 | 96 | 0,51 | 0 | 2 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | důstojník (2), filozofie (2), kompromis (2), plukovník (2), podvodník (2) |
| 10 | 50 | 50 | 0,26 | 0 | 1 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | angličtina (1), informátor (1), katastrofa (1), komunikace (1), nadporučík (1) |
| 11 | 13 | 13 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | i | dobrovolník (0), helikoptéra (0), inteligence (0), klimatizace (0), kriminálník (0) |
| 12 | 3 | 3 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | e | identifikace (0), ministerstvo (0), spisovatelka (0) |
| 13 | 1 | 1 | 0,00 | 0 | 0 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | – | viceprezident (0) |

Nejtěžší slova celkově: instinkt (3), institut (3), mikrofon (3), pomocník (3), publikum (3), vrtulník (3), bojovník (2), chirurgie (2), detektor (2), dokument (2), doprovod (2), důstojník (2), filozofie (2), historie (2), impérium (2), kompromis (2), konflikt (2), kormidlo (2), letectvo (2), monstrum (2)

## Experiment „cizí slovník“ (greedy, pravidla separate/two)

Hadač zná slovník A, slovo je ze slovníku B. Když mu dojdou kandidáti, tipuje podle pevného pořadí static_len ze slovníku A.

| A (zná) | B (slova) | pravidla | slov B | průměr | ≥8 | ≥11 | slova i v A: průměr | slova mimo A: počet | průměr | ≥8 | ≥11 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| common_hunspell | hunspell_nouns | diakritika=separate,ch=two | 31032 | 13,53 | 74,7 % | 61,3 % | 2,46 | 26661 | 15,34 | 86,5 % | 71,2 % |
| common_hunspell | hunspell_nouns | diakritika=separate,ch=one | 31032 | 13,97 | 74,3 % | 61,9 % | 2,51 | 26661 | 15,85 | 85,9 % | 71,9 % |
| common_hunspell | hunspell_nouns | diakritika=merged,ch=two | 30473 | 9,05 | 64,8 % | 41,0 % | 2,08 | 26140 | 10,21 | 75,4 % | 47,8 % |
| common_hunspell | hunspell_nouns | diakritika=merged,ch=one | 30473 | 9,25 | 64,5 % | 41,4 % | 2,11 | 26140 | 10,44 | 75,0 % | 48,2 % |
| hunspell_nouns | common_hunspell | diakritika=separate,ch=two | 4371 | 3,25 | 5,7 % | 1,0 % | 3,25 | 0 | – | – | – |
| hunspell_nouns | common_hunspell | diakritika=separate,ch=one | 4371 | 3,29 | 5,9 % | 1,5 % | 3,29 | 0 | – | – | – |
| hunspell_nouns | common_hunspell | diakritika=merged,ch=two | 4333 | 2,74 | 2,4 % | 0,2 % | 2,74 | 0 | – | – | – |
| hunspell_nouns | common_hunspell | diakritika=merged,ch=one | 4333 | 2,81 | 2,7 % | 0,3 % | 2,81 | 0 | – | – | – |
| hunspell_nouns | hrubos_nouns | diakritika=separate,ch=two | 23560 | 3,87 | 12,7 % | 9,2 % | 2,19 | 2813 | 16,19 | 87,1 % | 74,1 % |
| hunspell_nouns | hrubos_nouns | diakritika=separate,ch=one | 23560 | 3,95 | 12,8 % | 9,3 % | 2,22 | 2813 | 16,70 | 87,0 % | 74,6 % |
| hunspell_nouns | hrubos_nouns | diakritika=merged,ch=two | 23051 | 2,88 | 9,9 % | 6,4 % | 1,83 | 2684 | 10,84 | 78,4 % | 54,8 % |
| hunspell_nouns | hrubos_nouns | diakritika=merged,ch=one | 23051 | 2,95 | 10,0 % | 6,6 % | 1,87 | 2684 | 11,09 | 78,6 % | 55,7 % |

Nejtěžší pro A=common_hunspell, B=hunspell_nouns (diakritika=separate,ch=two): watt (38, mimo A), swap (37, mimo A), whig (37, mimo A), kůr (36, mimo A), quasar (36, mimo A), růž (36, mimo A), squat (36, mimo A), squatt (36, mimo A), tůň (36, mimo A), čeleď (36, mimo A), aquapark (35, mimo A), aquavit (35, mimo A), ceďák (35, mimo A), drť (35, mimo A), hať (35, mimo A)

Nejtěžší pro A=common_hunspell, B=hunspell_nouns (diakritika=separate,ch=one): watt (39, mimo A), swap (38, mimo A), whig (38, mimo A), kůr (37, mimo A), quasar (37, mimo A), růž (37, mimo A), squat (37, mimo A), squatt (37, mimo A), tůň (37, mimo A), čeleď (37, mimo A), aquapark (36, mimo A), aquavit (36, mimo A), ceďák (36, mimo A), drť (36, mimo A), hať (36, mimo A)

Nejtěžší pro A=common_hunspell, B=hunspell_nouns (diakritika=merged,ch=two): watt (23, mimo A), swap (22, mimo A), whig (22, mimo A), báj (21, mimo A), jek (21, mimo A), jer (21, mimo A), jho (21, mimo A), jod/jód (21, mimo A), jíl (21, mimo A), quasar (21, mimo A), squat (21, mimo A), squatt (21, mimo A), taxa (21, mimo A), teletext (21, mimo A), afix (20, mimo A)

Nejtěžší pro A=common_hunspell, B=hunspell_nouns (diakritika=merged,ch=one): watt (24, mimo A), swap (23, mimo A), whig (23, mimo A), báj (22, mimo A), jek (22, mimo A), jer (22, mimo A), jho (22, mimo A), jod/jód (22, mimo A), jíl (22, mimo A), quasar (22, mimo A), squat (22, mimo A), squatt (22, mimo A), taxa (22, mimo A), teletext (22, mimo A), afix (21, mimo A)

Nejtěžší pro A=hunspell_nouns, B=common_hunspell (diakritika=separate,ch=two): věž (17), řiť (16), jóga (14), zvěř (14), zář (14), fix (13), micka (13), vaz (13), záď (13), číča (13), šváb (13), box (12), džíny (12), fax (12), gen (12)

Nejtěžší pro A=hunspell_nouns, B=common_hunspell (diakritika=separate,ch=one): býk (15), chyba (15), ústa (15), žák (15), gen (14), liga (14), mys (14), píď (14), táta (14), úcta (14), řiť (14), chán (13), fet (13), fén (13), lůza (13)

Nejtěžší pro A=hunspell_nouns, B=common_hunspell (diakritika=merged,ch=two): tep (14), liz (12), věk (12), fax (11), gen (11), jev (11), mix (11), typ (11), tíha (11), výzva (11), fet (10), fix (10), jih (10), lux (10), osoba (10)

Nejtěžší pro A=hunspell_nouns, B=common_hunspell (diakritika=merged,ch=one): tep (14), liz (13), věk (13), fax (12), gen (12), mix (12), tíha (12), fix (11), jev (11), jih (11), mech (11), puk (11), typ (11), duch (10), fet (10)

Nejtěžší pro A=hunspell_nouns, B=hrubos_nouns (diakritika=separate,ch=two): rúr (39, mimo A), úpa (38, mimo A), naďa (37, mimo A), aš (36, mimo A), kanaďanka (36, mimo A), kiwi (36, mimo A), ottawa (36, mimo A), quebec (36, mimo A), sleď (36, mimo A), žďas (36, mimo A), žďár (36, mimo A), aqualung (35, mimo A), dům (35, mimo A), erwin (35, mimo A), falklanďanka (35, mimo A)

Nejtěžší pro A=hunspell_nouns, B=hrubos_nouns (diakritika=separate,ch=one): rúr (40, mimo A), úpa (39, mimo A), naďa (38, mimo A), aš (37, mimo A), kanaďanka (37, mimo A), kiwi (37, mimo A), ottawa (37, mimo A), quebec (37, mimo A), sleď (37, mimo A), žďas (37, mimo A), žďár (37, mimo A), aqualung (36, mimo A), dům (36, mimo A), erwin (36, mimo A), falklanďanka (36, mimo A)

Nejtěžší pro A=hunspell_nouns, B=hrubos_nouns (diakritika=merged,ch=two): ex (22, mimo A), kiwi (22, mimo A), jojo (21, mimo A), ottawa (21, mimo A), quebec (21, mimo A), agáta (20, mimo A), aqualung (20, mimo A), erwin (20, mimo A), jaffa (20, mimo A), jana (20, mimo A), java/jáva (20, mimo A), míč (20, mimo A), priwin (20, mimo A), rwanda (20, mimo A), taxi (20, mimo A)

Nejtěžší pro A=hunspell_nouns, B=hrubos_nouns (diakritika=merged,ch=one): ex (23, mimo A), kiwi (23, mimo A), jojo (22, mimo A), ottawa (22, mimo A), quebec (22, mimo A), agáta (21, mimo A), aqualung (21, mimo A), erwin (21, mimo A), jana (21, mimo A), java/jáva (21, mimo A), míč (21, mimo A), priwin (21, mimo A), rwanda (21, mimo A), taxi (21, mimo A), twitter (21, mimo A)

