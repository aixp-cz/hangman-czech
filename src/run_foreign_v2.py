"""Jen experiment „cizí slovník“ se dvěma variantami fallbacku (static, pattern).

Použití: python src/run_foreign_v2.py   -> results/foreign_v2.json, results/foreign_v2.md
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hangman as h  # noqa: E402
import run_analysis as ra  # noqa: E402

PAIRS = [('common_hunspell', 'hunspell_nouns'), ('hunspell_nouns', 'common_hunspell'),
         ('hunspell_nouns', 'hrubos_nouns')]
RULES = [('separate', 'two'), ('merged', 'two')]
FALLBACKS = ('static', 'pattern')


def main():
    t0 = time.monotonic()
    lists = ra.load_lists(os.path.join(ra.ROOT, 'data'), False)
    out = []
    for d, c in RULES:
        lex = {n: h.Lexicon(lists[n][1], d, c) for n in {x for p in PAIRS for x in p} if n in lists}
        for a, b in PAIRS:
            if a not in lex or b not in lex:
                ra.warn(f'přeskakuji A={a}, B={b}')
                continue
            for fb in FALLBACKS:
                t = time.monotonic()
                r = ra.foreign(lex[a], lex[b], fb)
                r.update({'A': a, 'B': b, 'rules': h.rules_name(d, c), 'fallback': fb,
                          'runtime_s': round(time.monotonic() - t, 2)})
                out.append(r)
                u = r['unknown_in_A']
                print(f'A={a:16s} B={b:16s} {d:8s} {fb:8s} mimo A: {u.get("n", 0)} '
                      f'průměr {u.get("mean", "-")}', flush=True)
    data = {'generated': time.strftime('%Y-%m-%d %H:%M:%S'),
            'runtime_s': round(time.monotonic() - t0, 1),
            'notes': {
                'static': 'po vyčerpání kandidátů pevné pořadí static_len z A, vzor se ignoruje',
                'pattern': 'po vyčerpání kandidátů slova z A se shodnými odkrytými pozicemi '
                           '(chyby a „token jinde“ ignorovány), tip nejčastějšího nezkoušeného '
                           'tokenu; když není, static_len z A',
                'loss': 'prohra při limitu N = počet chyb >= N'},
            'foreign': out}
    res = os.path.join(ra.ROOT, 'results')
    with open(os.path.join(res, 'foreign_v2.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    L = ['# Experiment „cizí slovník“ – dvě varianty fallbacku\n',
         f'Vygenerováno {data["generated"]}, výpočet {ra.num(data["runtime_s"], 1)} s.\n',
         'Hadač greedy zná slovník A, slovo je ze slovníku B. Když mu dojdou kandidáti z A:',
         '- **static** – tipuje podle pevného pořadí static_len z A a odkrytý vzor ignoruje;',
         '- **pattern** – vezme slova z A, která mají odkrytá písmena na stejných místech '
         '(netrefená písmena ignoruje), a tipne nezkoušené písmeno, které je v nejvíce z nich; '
         'když žádné není, pokračuje podle static_len.\n',
         'Prohra při limitu N = slovo stálo N a více chyb.\n',
         '| A (zná) | B (slova) | pravidla | fallback | slov B | průměr B | slov mimo A | '
         'průměr mimo A | medián | prohra ≥8 | prohra ≥11 |',
         '|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for r in out:
        o, u = r['overall'], r['unknown_in_A']
        if u.get('n'):
            L.append(f'| {r["A"]} | {r["B"]} | {r["rules"]} | {r["fallback"]} | {o["n"]} | '
                     f'{ra.num(o["mean"])} | {u["n"]} | {ra.num(u["mean"])} | {ra.med(u["median"])} | '
                     f'{ra.pct(u["loss_rate"]["8"])} | {ra.pct(u["loss_rate"]["11"])} |')
        else:
            L.append(f'| {r["A"]} | {r["B"]} | {r["rules"]} | {r["fallback"]} | {o["n"]} | '
                     f'{ra.num(o["mean"])} | 0 | – | – | – | – |')
    L.append('\n## 10 nejtěžších slov mimo A\n')
    for r in out:
        if r['hardest_unknown']:
            L.append(f'- A={r["A"]}, B={r["B"]}, {r["rules"]}, {r["fallback"]}: ' + ', '.join(
                f'{x["word"]} ({x["errors"]})' for x in r['hardest_unknown'][:10]))
    with open(os.path.join(res, 'foreign_v2.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(L) + '\n')
    print(f'Hotovo za {data["runtime_s"]} s')


if __name__ == '__main__':
    main()
