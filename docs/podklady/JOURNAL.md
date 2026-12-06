# JOURNAL — Šibenice: které české slovo stroj neuhodne?

Časy jsou místní, 6. 12. 2026.

## Před schválením

- **Výběr tématu.** Hledal jsem lidovou hru bez komunity znalců, s pointou na jednu větu a s možností hratelné stránky. Zvažoval jsem slovní fotbal (hra na grafu, výpočetně nejistá) a šibenici (výpočetně čistá: pro každé slovo jde přesně spočítat, kolik chyb udělá daný hadač). Zvolil jsem šibenici.
- **Kontrola překryvu.** V `../../aixp.github.io/_experiments` žádný pokus o šibenici ani o hádání slov není.
- **Sonda.** Slovník hunspell cs_CZ (LibreOffice), hrubý filtr na podstatná jména (první příznak H/P/Z/M, bez N), 29 tisíc slov délky 2–12. Hadač tipuje písmeno obsažené v nejvíce zbývajících kandidátech. Výsledek: třípísmenná slova průměrně 6,4 chyby („věž“ 17), osmipísmenná 1,9, desetipísmenná 0,9. První tip u třípísmenných je „r“, jinak „a“. Kritérium zahození (hadač uhodne vše do pár chyb) nenastalo.
- **Rešerše na žádost zadavatele.** Sedm hledání česky i anglicky: český rozbor nejtěžších slov jsem nenašel (není to důkaz neexistence). Anglický vzor: Wolfram blog „25 Best Hangman Words“ (2010). Doložená domácí pravidla: Alík slučuje diakritiku, CH jako jedno písmeno, 8 chyb; jinde 7, 9, 11, 12 životů.

## 17:10 — schváleno, start 60 minut

Podmínky zadavatele: Hrubošův seznam slov je freeware; úkoly rozdat subagentům s modely Opus, Sonnet, Haiku; já jen koncepce, analýzy, reporty a řízení.

Rozdělení (tři agenti paralelně, se smluvenými formáty souborů, aby na sebe nečekali):

| Agent | Model | Úkol | Proč tento model |
|---|---|---|---|
| Data | Haiku | stáhnout a vyčistit seznamy slov (hunspell, Hruboš, frekvenční seznam), `data/SOURCES.md` | mechanická práce s přesným zadáním a kontrolními počty |
| Engine | Opus | `src/hangman.py`, testy, `run_analysis.py`, `results/` | na správnosti hadačů stojí všechny závěry |
| Web | Sonnet | hratelná stránka v `docs/` | běžný frontend, hodně kódu, málo rizika |

Rozhodnutí v koncepci:

- Varianty pravidel beru z doložených verzí hry: diakritika zvlášť/sloučená, CH dvě/jedno písmeno, limit 7/8/9/11/12 chyb.
- Hadači: greedy (nejvíc zbývajících kandidátů), pevné pořadí podle četnosti, pevné pořadí podle četnosti pro danou délku, samohlásky napřed; minimax jen pokud doběhne.
- Experiment „cizí slovník“: hadač zná jeden slovník, slovo je z druhého. Odpovídá na riziko z návrhu, že žebříček závisí na tom, co hadač zná.
- Engine má reprodukovat čísla ze sondy jako kontrolní test; web počítá hadače nezávisle v JS, takže shoda obou implementací bude druhá kontrola.

## 17:14 — data hotová (Haiku, 2 min)

- `hunspell_nouns.txt` 31 032 slov (kontrolní počty podle délky sedí se sondou), `hrubos_nouns.txt` 23 560 slov, `freq_cs.tsv` 49 536 tvarů (OpenSubtitles 2018, tedy jazyk titulků, ne obecný text), `common_nouns.tsv` 4 994 slov.
- **Licenční nález:** Hrubošova „Freeware licence (EULA)“ výslovně zakazuje software distribuovat a měnit. Zadavatel řekl „freeware“, což pokrývá použití, ne šíření. **Rozhodnutí:** Hrubošův seznam používám jen k lokální analýze (čísla a jednotlivá slova ve výsledcích), do `docs/` ani do gitu nejde. Web dostane seznamy odvozené jen z hunspellu. Zadal jsem Haiku vyrobit `common_hunspell.tsv` a do `.gitignore` přidal `data/raw/` a `data/hrubos_nouns.txt`.
- Licence hunspell cs_CZ je v README nejednoznačná (text říká GPL, příloha obsahuje GFDL). Zapsáno doslova v `data/SOURCES.md`, do reportu jako otevřený bod.
- V „běžných slovech“ jsou i homonyma jiných slovních druhů (jen, pod, bez). Pro šibenici to nevadí, jsou to platná slova; filtr neměním.

## 17:17 — webový slovník, oprava zadání

- Haiku vyrobil `common_hunspell.tsv` napoprvé přísněji, než jsem chtěl (vyřadil i slova, která jsou v hunspellu a zároveň u Hruboše → 920 slov). Moje zadání bylo dvojznačné („seznam hrubos NESMÍ vstoupit“). Vráceno k opravě, výsledek 4 371 slov = hunspell ∩ frekvenční seznam; počet řádků jsem ověřil sám.
- Vedlejší zjištění: můj hrubý filtr hunspellu (první příznak H/P/Z/M) nezachytí některá úplně běžná podstatná jména – „den“, „práce“, „věc“, „dům“, „svět“ jsou jen v Hrubošově seznamu. Velký slovník z hunspellu má tedy díry; do reportu jako omezení.
- Engine agentovi (Opus) posláno doplnění: nový seznam do analýzy, do `web_words.json` jen seznamy z hunspellu, experiment „cizí slovník“ i pro dvojici hunspell → Hruboš.
- Designový hook našel ve stránce boční akcentní pruhy; posláno web agentovi k opravě (soubory má rozpracované, sám do nich nesahám).

## Web v1 hotový (Sonnet)

- `docs/index.html`, `style.css`, `engine.js`, `worker.js`, `app.js`, vývojový `data/words.json` (2 × 300 slov). Oba režimy proklikány přes Playwright na šířce 380 px, konzole bez chyb. V Node shoda hromadného vyhodnocení a hry krok za krokem: 0 neshod z 300 ve dvou režimech pravidel. Nafouknutý seznam 29 tisíc slov: 126 ms příprava, 74 ms vyhodnocení (jen v Node).
- Designové nálezy (boční pruhy) agent opravil v CSS.
- Neověřeno agentem: tmavý režim, vzhled šibenice, prohlížečový test po opravě skloňování, výkon v prohlížeči se skutečným slovníkem. Vynecháno: režim bez prozrazení slova. → úkoly pro integrační kolo.

## 17:42 — engine hotový (Opus, 31 min), analýza výsledků

- `src/hangman.py`, `test_hangman.py` (15 testů; sám jsem je spustil: OK za 2,7 s), `run_analysis.py` → `results/results.json`, `summary.md`, `web_words.json`. Celý běh 14 min 18 s, z toho většinu zabral hadač rollout, který agent přidal nad rámec zadání. Bez něj 35 s. Zpětně: rollout stál čtvrtinu rozpočtu a přinesl jednu větu do reportu; měl jsem v zadání omezit dobu běhu.
- Kontrolní hodnoty ze sondy engine reprodukuje přesně (350 slov délky 3, průměr 6,36, „věž“ 17).
- **Přesný minimax nedoběhl** pro délky 3–5 ani za 60 s; ve výsledcích je jen pro dlouhá slova, kde je nezajímavý. Otázka „kolik chyb vynutí zadavatel proti dokonalému hadači“ zůstává otevřená.
- **Slabina mého zadání:** pevné hadače (static, vowels_first) jsem zadal bez filtrování kandidátů, takže vycházejí absurdně (15–21 chyb). Je to slaměný panák, ne model člověka; do závěrů z nich beru jen to, že rozhoduje filtrování, ne pořadí písmen.
- **Druhá slabina:** v experimentu „cizí slovník“ hadač po vyčerpání kandidátů ignoruje odkrytý vzor. Číslo 87 % proher u neznámých slov je proto horní odhad; na stránce i v reportu to uvádím.

Co z čísel plyne (pravidla: diakritika zvlášť, CH dvě písmena, pokud neuvedeno jinak):

1. Délka rozhoduje. Běžná slova: 3 písmena průměr 5,65 chyby a 28 % proher při limitu 8; 5 písmen 3,27 a 1,6 %; 8 písmen 1,26 a 0 %.
2. Nejtěžší: velký slovník věž (17), řiť (16), gag, říš (15); běžná slova mys (14), býk (13), běh, fén, mág (12).
3. Těžké není jen slovo se vzácnými písmeny, ale slovo s mnoha sousedy: „sova“ 11 chyb, vzoru _o_a odpovídá 16 běžných slov (ověřil jsem grepem; původně jsem do textu napsal „nota“, která v seznamu není – opraveno).
4. První tip: „a“, u třípísmenných „o“ (běžná slova) nebo „r“ (velký slovník).
5. Sloučená diakritika hadači pomáhá: průměr 2,46 → 2,08, prohry při 8 chybách 2,7 % → 0,9 %. CH jako jedno písmeno na průměru nic nemění.
6. **Nečekané:** větší slovník stroji na běžných slovech škodí – 3,25 chyby proti 2,46, prohry 5,7 % proti 2,7 %.
7. Slovo mimo slovník stroje: 87 % proher (horní odhad, viz výše).

Integrační kolo zadáno Sonnetu (pokračuje agent, který stránku psal): skutečný slovník, sjednocení rozhodování remíz s Pythonem a kontrola proti číslům z Pythonu, texty výsledků, doověření v prohlížeči včetně tmavého režimu.

## 17:45 — integrace hotová (Sonnet, 2 min), další kolo

- Stránka běží nad skutečným slovníkem (běžná slova 4 371, velký slovník 31 032). JS engine po sjednocení remíz dává nad `words.json` stejná čísla jako Python: velký slovník průměr 2,045, max 17 („věž“ se stejným pořadím tipů), běžná slova 2,464 a max 14 („mys“), sloučená diakritika 4 333 tvarů, 2,082, max 12. Dvě nezávislé implementace se tedy shodují.
- V prohlížeči ověřeno: „věž“ 17 chyb a prohra při limitu 8, „mys“ 14, hláška u neznámého slova, výpočet těžkého slova na velkém slovníku ve Workeru asi 256 ms, konzole bez chyb.
- Čísla v textech, která agent sám nepřepočítal, jsem zkontroloval proti `results/summary.md` (žebříčky, tabulka limitů, první tipy, „býk/něha/chyba“ při CH jako jednom písmenu). Sedí.
- Designový nález (plochá hierarchie písma) opraven: h1 2 rem, h2 1,45 rem.
- **Zbývá asi 25 minut. Rozhodnutí, čím pokračovat:** místo nových funkcí opravit nejslabší místo výsledků – číslo u neznámých slov. Opus dostal za úkol druhou variantu fallbacku, která po vyčerpání kandidátů dál využívá odkryté pozice, a přepočet jen tohoto experimentu (bez čtrnáctiminutového běhu). Sonnet mezitím dělá vizuální kontrolu v plné velikosti, test bez Web Workeru a dohrání režimu 2 do výhry.
- Minimax pro krátká slova nezkouším: za zbývající čas by nedoběhl a riskoval bych rozpracovaný stav.

## 17:52 — přepočet neznámých slov: hypotéza se nepotvrdila

- Sonnet: vizuální kontrola v plné velikosti. Našel a opravil jednu vadu (tabulky se na 380 px ořezávaly bez náznaku posuvu). Bez Web Workeru výběr těžkého slova z velkého slovníku 167 ms. Režim 2 dohrán do výhry. Dva screenshoty jsem si prohlédl sám.
- Designový hook: nízký kontrast popisku tabulky. Barvy proti panelu vyhovují (zhruba 6,7 : 1); detektor nejspíš započítal šedý přechod naznačující posuv. Ponecháno bez opravy i bez výjimky (výjimka by vypnula kontrolu pro celý soubor).
- **Opus, fallback `pattern`:** čekal jsem, že číslo 87 % u neznámých slov výrazně klesne. Nekleslo: 86,5 % → 86,3 %, průměr 15,34 → 15,20; u dvojice hunspell → Hruboš 87,1 % → 87,1 %. Moje poznámka „horní odhad kvůli chybě zadání“ byla tedy špatně: číslo není artefakt fallbacku. Výklad (neměřený): bez slova v seznamu musí hadač projít písmena až k nejvzácnějšímu písmenu slova. Report i text na stránce přepsány; na stránce zůstává jednodušší varianta hadače.
- Testy enginu po změně: 16 testů OK (spustil jsem sám). Přepočet trval 4 minuty.
- Haiku dostal dvě textové opravy na stránce (úvodní věta říkala „nejčastější písmeno“, hadač ale vybírá písmeno obsažené v nejvíce slovech; poznámka u neznámých slov).

## 17:55 — proč oprava nepomohla: změřeno

- Opus, vzorek 3 000 slov mimo slovník stroje (seed 1), běh 49 s. Kandidáti dojdou průměrně po 4,0 tipech (2,0 chyby). Fáze `pattern` přidá 2,3 tipu, z toho 1,4 chyby. Zbytek – 16 až 19 tipů a 12 až 13 chyb – padne podle pevného pořadí četnosti.
- Moje hypotéza platí: odhad „pozice nejvzácnějšího písmena slova v pořadí četnosti minus počet různých písmen“ dává průměr 15,49 chyby, skutečnost 15,41, Pearsonova korelace 0,984.
- Report doplněn. Na stránku to už nedávám; poznámka tam říká totéž slovy.

## Konec

- Hotovo: stránka v `docs/`, engine s 16 testy, výsledky v `results/`, zdroje v `data/SOURCES.md`, `REPORT.md`.
- Nic není commitnuté ani zveřejněné. Hrubošův seznam a stažené zdroje jsou v `.gitignore`.
- Otevřené: přesný minimax pro krátká slova, model člověka, licence hunspellu před zveřejněním, díry ve výběru podstatných jmen.

## 18:05–18:20 — popularizační stránka (na pokyn zadavatele, po skončení hodiny)

- Dosavadní hratelná stránka přejmenována na `docs/hra.html`; nový `docs/index.html` je popularizační stránka v jednom souboru s vloženým slovníkem běžných slov (funguje i z disku).
- Rozdělení práce: obsah, čísla, směr návrhu a ověření odkazů já; stavbu stránky Sonnet (týž agent, který psal hru).
- Hlavní ukázka: samohrající partie se slovem „mys“ a pole pro vlastní slovo. Pořadí tipů i graf podle délky se počítají v prohlížeči; agent je v Node ověřil proti číslům z analýzy (7 délek, „mys“ 14 chyb se stejným pořadím tipů, „sova“ 11, vzor _o_a 16 slov).
- Návrh z tématu: světlý režim čtverečkovaný sešit a modrá propiska, tmavý režim školní tabule.
- Odkazy jsem načetl a ověřil sám: česká Wikipedie (Šibenice, Hladový algoritmus, Hunspell, Minimax), blog Wolframu, repozitáře FrequencyWords a LibreOffice. Článek „Frekvenční analýza“ jsem vyřadil – českou četnost písmen neuvádí.
- Podklady zkopírovány do `docs/podklady/`, přidán `docs/.nojekyll`, záhlaví „Domů“ a měřicí kód na obou stránkách.
- Nález při kontrole: agent generoval `index.html` skriptem uloženým mimo projekt. Vráceno: generátor a šablona patří do `src/web/`. Dále drobné opravy textu (výčet nejtěžších slov nebyl úplný) a zalamování procent v grafu na telefonu.

## 18:30 — zveřejnění (na pokyn zadavatele)

- Slug `hangman-czech`, repozitář `aixp-cz/hangman-czech`, stránka `https://aixp.cz/hangman-czech/`.
- Před commitem: doplněn `.gitignore` (navíc `data/common_nouns.tsv`, protože průnik obsahuje 623 slov převzatých jen z Hrubošova seznamu, `.impeccable/`, `node_modules/`); opraven chybějící konec řádku na konci souboru. Do repozitáře jde 43 souborů, největší `results/results.json` (2,8 MB).
- Prohledání na osobní údaje a tajemství: jediný zásah je `type="password"` u skrytého pole pro slovo ve hře, tedy planý poplach.
- Z Hrubošova seznamu jsou v repozitáři jen souhrnná čísla a jednotlivá nejtěžší slova ve výsledcích, seznam sám ne.
- Licence hunspellu zůstává nejednoznačná (GPL v textu README, GFDL v příloze); zadavatel o ní věděl a pokyn ke zveřejnění dal. Zdroj a znění licence jsou v `data/SOURCES.md` a v `README.md`.
