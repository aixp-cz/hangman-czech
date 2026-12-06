# REPORT — Šibenice: které české slovo stroj neuhodne?

6. 12. 2026, 60 minut samostatné práce od 17:10.

## Co jsem si vybral a proč

Šibenici hrál každý, nemá komunitu znalců a dá se přesně spočítat: pro každé slovo a každého hadače vyjde jedno číslo – kolik chyb udělá, než slovo odkryje. Chtěl jsem vědět, které české slovo je nejtěžší, kterým písmenem začít a jak moc záleží na domácích pravidlech.

Před návrhem jsem udělal sondu (třípísmenná slova stála hadače průměrně 6,4 chyby, desetipísmenná 0,9). Na žádost zadavatele jsem hledal, jestli český rozbor už existuje; nenašel jsem ho. Metoda vychází z anglického rozboru [25 Best Hangman Words](https://blog.wolfram.com/2010/08/13/25-best-hangman-words/) (Wolfram, 2010).

## Co vzniklo

- **`docs/`** – hratelná stránka: stroj hádá vaše slovo a ukazuje, kolik kandidátů mu zbývá; v druhém režimu hádáte vy a stroj umí vybrat těžké slovo. Přepínače pravidel (diakritika, CH, počet chyb) a dva slovníky. Pod hrou výsledky a popis metody.
- **`src/hangman.py`, `src/run_analysis.py`, `src/run_foreign_v2.py`, `src/test_hangman.py`** – engine v Pythonu, 16 testů (prošly, spustil jsem je sám), hromadná analýza. Hadač v JavaScriptu na stránce je nezávislá implementace a nad stejným slovníkem dává stejná čísla (průměr, maximum, pořadí tipů u „věže“ a „mysu“).
- **`results/summary.md`, `results/results.json`** – všechny tabulky: 6 seznamů slov × 4 varianty pravidel × 6 hadačů.
- **`results/foreign_v2.md`** – dodatečný přepočet experimentu se slovy, která stroj nezná.
- **`data/`** – seznamy slov a `SOURCES.md` se zdroji a licencemi.
- **`JOURNAL.md`** – rozhodnutí a změny směru.

## Výsledky

Hadač „hladový“: tipne písmeno, které je v nejvíce slovech, jež ještě připadají v úvahu. Pravidla, pokud není uvedeno jinak: diakritika zvlášť, CH jako dvě písmena. „Běžná slova“ je 4 371 podstatných jmen, která jsou zároveň mezi 50 000 nejčastějšími tvary ve filmových titulcích; „velký slovník“ je 31 032 podstatných jmen z kontroly pravopisu.

**1. Krátké slovo je těžší než dlouhé.** Běžná slova:

| Délka | Slov | Průměr chyb | Prohra při 8 chybách | Nejtěžší |
|---|---|---|---|---|
| 3 | 203 | 5,65 | 28,1 % | mys (14), býk (13), běh, fén, mág (12) |
| 4 | 539 | 4,17 | 8,0 % | číča (12), mříž, sova (11) |
| 5 | 902 | 3,27 | 1,6 % | tříšť (10), citát, hřích (9) |
| 6 | 871 | 2,40 | 0,2 % | nárůst, přítěž (8) |
| 8 | 506 | 1,26 | 0 % | sídliště, tvářička (5) |
| 10 | 166 | 0,61 | 0 % | chloroform, vzducholoď (4) |

**2. Nejtěžší slovo velkého slovníku je „věž“: 17 chyb.** Hadač zkusí r, l, k, s, d, e, t, n, p, m, b, h, f, z, í, a, i – vše vedle – a teprve pak v, ě, ž. Následují řiť (16), gag a říš (15).

**3. Těžké slovo nemusí mít vzácná písmena, stačí hodně sousedů.** „Sova“ stojí 11 chyb, protože vzoru _o_a odpovídá 16 běžných slov (voda, doba, noha, hora, kosa, koza…).

**4. První tip:** od čtyř písmen výš „a“; u třípísmenných „o“ (běžná slova), ve velkém slovníku „r“.

**5. Sloučená diakritika pomáhá hadači, CH skoro nic nemění.** Běžná slova: průměr 2,46 → 2,08 chyby, prohry při osmi chybách 2,7 % → 0,9 %. S CH jako jedním písmenem 2,51 a 3,1 %.

**6. Velikost šibenice.** Podíl třípísmenných běžných slov, která hadač neuhodne: 37 % při 7 chybách, 28 % při 8, 19 % při 9, 7 % při 11, 4 % při 12. U pětipísmenných je to 5 % při 7 chybách a nula od 11.

**7. Větší slovník stroji na běžných slovech škodí.** Se slovníkem běžných slov udělá na nich 2,46 chyby, s velkým slovníkem 3,25 a prohrává dvakrát častěji (5,7 % proti 2,7 %). Tohle jsem nečekal.

**8. Slovo, které stroj nezná, je skoro jistá výhra zadavatele:** 87 % proher při osmi chybách, průměrně 15 chyb. Podezíral jsem to číslo, že je nadsazené, protože hadač po vyčerpání kandidátů přestal využívat odkryté pozice. Nechal jsem proto dopsat variantu, která je využívá dál. Nepomohlo to: 86,3 % místo 86,5 % (stroj s běžnými slovy proti velkému slovníku), průměr 15,2 místo 15,3. Důvod jsem nechal změřit na vzorku 3 000 neznámých slov: kandidáti stroji dojdou průměrně po čtyřech tipech a přes 70 % tipů i chyb pak padne podle pevného pořadí četnosti písmen. Počet chyb je skoro přesně dán tím, jak daleko v tom pořadí leží nejvzácnější písmeno slova (odhad jen z pořadí písmen dává 15,49 chyby, skutečnost 15,41, korelace 0,98). Podrobnosti v `results/fallback_why.md`.

## Co nefungovalo a čemu nevěřit

- **Přesný minimax nedoběhl.** Pro slova o 3–5 písmenech se nedopočítal ani za minutu. Nevím tedy, kolik chyb vynutí zadavatel proti dokonalému hadači; všechna čísla platí pro hladového hadače. Náhradní hadač s výhledem (rollout) stáhl maximum ze 17 na 14 chyb, průměr nezlepšil (2,11 proti 2,04).
- **Pevné hadače jsou slaměný panák.** „Samohlásky napřed“ a „podle četnosti písmen“ jsem zadal bez vyřazování nemožných slov, takže vycházejí na 15–21 chyb. O lidech to neříká nic; plyne z toho jen, že rozhoduje vyřazování kandidátů, ne pořadí písmen. Na stránku jsem je nedal.
- **Číslo 87 % u neznámých slov platí jen pro stroj, který zná seznam slov a nic víc.** Oprava hadače ho nezměnila (viz bod 8), ale člověk nebo model, který zná jazyk (dvojice písmen, tvoření slov), by dopadl lépe. To jsem neměřil. Hadač na stránce používá původní, jednodušší variantu.
- **Velký slovník má díry.** Podstatná jména vybírám z hunspellu hrubým filtrem podle příznaků; chybějí i běžná slova jako „den“, „práce“, „věc“, „dům“. Zároveň obsahuje slova, která nikdo nezná („micka“, „fouňa“).
- **Četnosti jsou z filmových titulků**, takže „běžná slova“ odpovídají mluvenému filmovému jazyku.
- **Rozpočet:** analýza běžela 14 minut, většinu kvůli rolloutu, který agent přidal nad rámec zadání. Bez něj trvá 35 s.

## Licence – před zveřejněním k rozhodnutí

- **Hrubošův seznam slov:** jeho „Freeware licence (EULA)“ zakazuje software distribuovat a měnit. Použil jsem ho jen k lokální analýze (v `results/` jsou čísla a jednotlivá slova). Na webu není a v `.gitignore` je vyřazený i s adresářem `data/raw/`.
- **Hunspell cs_CZ:** README je nejednoznačné – text mluví o GPL, příloha obsahuje GFDL. Stránka z něj šíří seznam 31 tisíc slov; přesné znění je v `data/SOURCES.md`.
- **FrequencyWords:** licence opsaná v `data/SOURCES.md`; na webu je z něj jen výběr slov, ne četnosti.

Během hodiny jsem nic necommitoval ani nezveřejnil; zveřejnění proběhlo až potom na pokyn zadavatele (viz dodatek).

## Jak se pracovalo

| Agent | Model | Práce | Čas |
|---|---|---|---|
| Data | Haiku | stažení a čištění tří zdrojů, `SOURCES.md`, webový slovník | 2 + 6 min |
| Engine | Opus | knihovna, testy, analýza; pak přepočet neznámých slov | 31 + 6 min |
| Web | Sonnet | stránka; integrace dat a výsledků; vizuální kontrola | 7 + 2 + 1,5 min |
| Texty | Haiku | dvě opravy vět na stránce | – |

Sám jsem dělal sondu, rešerši, zadání, kontrolu výstupů, závěry, deník a tento report. Jedno zadání pro Haiku jsem napsal dvojznačně a musel ho vrátit k opravě.

## Kdybych měl další hodinu

1. Dopočítat přesný minimax pro krátká slova (lepší ořezávání, případně jen běžná slova), aby šlo říct, které slovo je nejtěžší proti jakémukoli hadači.
2. Model člověka: hadač, který zná jen část slovníku podle četnosti a u neznámého slova hádá podle dvojic a trojic písmen v češtině. Teprve tím by se dalo říct, jak moc pomáhá vybrat slovo, které soupeř nezná.
3. Opravit výběr podstatných jmen (morfologický slovník místo příznaků hunspellu) a vzít četnosti z obecného korpusu.
4. Zlomyslný zadavatel, který slovo během hry mění, dokud může – a kolik chyb tím získá navíc.

## Dodatek: popularizační stránka

Po skončení hodiny vznikla na pokyn zadavatele popularizační stránka `docs/index.html` (jeden soubor, funguje i z disku). Původní hra je v `docs/hra.html`, podklady v `docs/podklady/`. Stránku generuje skript v `src/web/` ze šablony, slovníku běžných slov a `docs/engine.js`.

## Dodatek: zveřejnění

Na pokyn zadavatele je experiment zveřejněn v repozitáři `aixp-cz/hangman-czech` a na adrese https://aixp.cz/hangman-czech/. V repozitáři není Hrubošův seznam slov, stažené zdroje ani průnik `data/common_nouns.tsv`, který z Hrubošova seznamu zčásti vychází. Licence slovníku hunspell zůstává nejednoznačná; zdroj a znění jsou v `data/SOURCES.md`.
