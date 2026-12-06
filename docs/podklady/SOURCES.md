# Zdroje dat – Šibenice

Datum stažení všech zdrojů: 2026-12-06.

Výstupy jsou v UTF-8, malá písmena, jedno slovo na řádek, seřazeno, bez duplicit. Platný tvar slova: pouze písmena a-z a áčďéěíňóřšťúůýž, délka 2–15 znaků.

Společný regex pro všechny filtry: `^[a-záčďéěíňóřšťúůýž]+$` (u frekvenčního seznamu a průniku navíc délka 2–15).

## 1. Hunspell cs_CZ (podstatná jména)

- **URL zdroje:** https://github.com/LibreOffice/dictionaries/tree/master/cs_CZ (soubor `cs_CZ.dic`, `README_cs.txt`)
- **Soubor v projektu:** `raw/hunspell/cs_CZ.dic` (kopie souboru stažené do scratchpadu; SHA-256 `d8e8c88c006fdae72dac8c85df11b0c99a773e05a4ab0fcbe92244876668ca74` shodný se souborem v repozitáři LibreOffice/dictionaries, ověřeno 2026-12-06)
- **Licence (opsáno z `README_cs.txt`, sekce Kontrola pravopisu):** „Slovník je licencován pod licencí GNU/GPL licencí, která je k dispozici v Příloze B.“ Poznámka: ve stejném souboru Příloha B obsahuje text GNU Free Documentation License 1.1 (u slovníku synonym) a GPL v2 je uvedena v Příloze A (u dělení slov). Licenční údaje v README tedy nejsou jednoznačné; před publikací je nutné ověřit.
- **Filtr:** řádky `slovo/PŘÍZNAKY` nebo `slovo`; slovo musí vyhovovat regexu (začíná malým písmenem), příznaky musí existovat, první znak příznaků musí být H, P, Z nebo M, příznaky nesmí obsahovat N. Nakonec délka 2–15.
- **Skript:** `tools/filter_hunspell.py`
- **Výstup:** `hunspell_nouns.txt` – 31 032 slov

## 2. Hruboš – Šibenice (podstatná jména)

- **URL stránky:** https://martinhrubos.cz/hra-sibenice
- **Odkaz ke stažení:** `zip-soubory/Hra Šibenice.zip` (na stránce přes tlačítko s JS, stažen přímo: https://martinhrubos.cz/zip-soubory/Hra%20%C5%A0ibenice.zip)
- **Soubor v projektu:** `raw/hrubos/hra_sibenice.zip` (rozbalen pouze soubor `Hra Šibenice/slova.txt` do `raw/hrubos/slova.txt`; spustitelný soubor a zvuky se nerozbalovaly)
- **Licence:** autor na stránce uvádí, že hru lze stáhnout zdarma. Licenční ujednání (https://martinhrubos.cz/licence-eula, „Freeware licence (EULA)“) mimo jiné říká: „Souhlasíte s tím, že nebudete software prodávat, licencovat, distribuovat, měnit, přizpůsobovat…“. Seznam slov je součástí zipu, takže jeho odvozenina je z pohledu EULA šedá zóna. Před zveřejněním výstupu je nutné posoudit s autorem.
- **Kódování:** soubor `slova.txt` je již UTF-8 (ověřeno dekódováním), nebyla potřeba konverze. Slova jsou oddělena čárkami, soubor nemá konce řádků. Obsahuje 23 567 tokenů (shoda s údajem na stránce). Diakritika je v pořádku (`věž`, `žába`).
- **Filtr:** rozdělení podle čárek a bílých znaků, převod na malá písmena, regex, délka 2–15. Vyřazeno 7 tokenů obsahujících písmena mimo český výběr (düsseldorf, göteborg, jüan, lübeck, ľubochňa, ľupča, maelström).
- **Skript:** `tools/filter_hrubos.py`
- **Výstup:** `hrubos_nouns.txt` – 23 560 slov

## 3. FrequencyWords – čeština 2018 (50k)

- **URL zdroje:** https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/cs/cs_50k.txt
- **Soubor v projektu:** `raw/freqwords/cs_50k.txt` (50 000 řádků, formát `slovo počet`)
- **Licence (opsáno z `raw/freqwords/README.md`, sekce License):** „MIT License for code.<br>CC-by-sa-4.0 for content.“ Obsah pochází z korpusu titulků OpenSubtitles2018 (http://opus.nlpl.eu/OpenSubtitles2018.php).
- **Filtr:** regex, délka 2–15; počty stejných slov se sčítají; řazeno sestupně podle počtu.
- **Skript:** `tools/filter_freq.py`
- **Výstup:** `freq_cs.tsv` – 49 536 slov (formát `slovo<TAB>počet`)

## 4. Průnik (common nouns)

- **Vstup:** (hunspell_nouns ∪ hrubos_nouns) ∩ freq_cs.tsv; celkem 33 845 unikátních podstatných jmen v unii.
- **Filtr:** ponecháno slovo, které je v unii a zároveň ve frekvenčním seznamu; řazeno sestupně podle počtu.
- **Pozor:** hunspell obsahuje i homonyma s jiným slovním druhem, která mají příznak podstatného jména (např. `jen`, `pod`, `bez`, `pár`). Ve výstupu se tedy objevují i tato slova. Filtr nebyl měněn.
- **Skript:** `tools/common_nouns.py`
- **Výstup:** `common_nouns.tsv` – 4 994 slov (formát `slovo<TAB>počet`)

## 5. Běžná slova jen z hunspellu

- **Vstup:** `hunspell_nouns.txt` ∩ `freq_cs.tsv`. Seznam `hrubos_nouns.txt` se nečte.
- **Filtr:** ponecháno slovo, které je v hunspellu a zároveň ve frekvenčním seznamu, a vyhovuje regexu a délce 2–15; řazeno sestupně podle počtu, při shodě abecedně. Slovo, které je v hunspellu i v Hrubošově seznamu, zůstává (zdrojem je hunspell). Vyřazena jsou jen slova, která hunspell nemá (pocházejí jen z Hrubošova seznamu).
- **Důvod:** seznam určený pro web nesmí obsahovat slova převzatá jen z Hrubošova seznamu, jehož EULA zakazuje distribuci. Výstup proto obsahuje jen slova z hunspellu.
- **Skript:** `tools/make_common_hunspell.py`
- **Výstup:** `common_hunspell.tsv` – 4 371 slov (formát `slovo<TAB>počet`)
