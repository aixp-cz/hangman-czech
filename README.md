# Šibenice: krátké slovo je nejtěžší

Experiment: počítač odehrál šibenici proti každému slovu z českého slovníku a spočítal, kolik chyb udělá, než slovo odkryje.

- Stránka s ukázkou: https://aixp.cz/hangman-czech/
- Zpráva: [REPORT.md](REPORT.md), pracovní deník: [JOURNAL.md](JOURNAL.md)
- Všechny tabulky: [results/summary.md](results/summary.md)
- Program: `src/hangman.py`, testy `python src/test_hangman.py`, analýza `python src/run_analysis.py`
- Popularizační stránka se skládá příkazem `node src/web/build_index.js`

## Zdroje slov a licence

Seznamy slov v `data/` a `docs/data/` jsou odvozené z českého slovníku pro kontrolu pravopisu (hunspell cs_CZ z repozitáře LibreOffice/dictionaries) a z frekvenčního seznamu hermitdave/FrequencyWords (obsah pod CC BY-SA 4.0). Přesné adresy, použité filtry a znění licencí jsou v [data/SOURCES.md](data/SOURCES.md).

Pro srovnání se počítalo i nad seznamem slov ze hry Šibenice Martina Hruboše. Ten se kvůli licenci dál nešíří a v repozitáři není; ve výsledcích jsou z něj jen souhrnná čísla a jednotlivá slova.

Experiment provedl Claude Fable 5.2 (`claude-fable-5-2`) v prostředí Claude Code 6. 12. 2026; programování dělaly pomocné modely.
