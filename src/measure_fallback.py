"""Proč fallback `pattern` nepomáhá: rozpad tipů a chyb podle fází.

A=common_hunspell, B=hunspell_nouns, separate/two, vzorek 3000 slov z B mimo A (seed 1).
Použití: python src/measure_fallback.py  -> results/fallback_why.md
"""
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hangman as h  # noqa: E402
import run_analysis as ra  # noqa: E402


def phase_play(form, A_L, order, mode):
    """Odehraje hru; vrací dict fáze -> [tipů, chyb]."""
    p = h.GreedyPlayer(A_L, len(form), order, mode)
    hidden = set(range(len(form)))
    stats = {'greedy': [0, 0], 'pattern': [0, 0], 'static_len': [0, 0]}
    while hidden:
        if p.cands and h._greedy_pick(p.cands, p.guessed) is not None:
            ph = 'greedy'
        elif mode == 'pattern' and h._greedy_pick(
                [f for f in p.known if all(q is None or f[i] == q for i, q in enumerate(p.pattern))],
                p.guessed) is not None:
            ph = 'pattern'
        else:
            ph = 'static_len'
        g = p.guess()
        pos = [i for i, t in enumerate(form) if t == g]
        p.feedback(g, pos)
        hidden -= set(pos)
        stats[ph][0] += 1
        stats[ph][1] += 0 if pos else 1
    return stats


def main():
    lists = ra.load_lists(os.path.join(ra.ROOT, 'data'), False)
    A = h.Lexicon(lists['common_hunspell'][1])
    B = h.Lexicon(lists['hunspell_nouns'][1])
    setA = set(A.forms)
    tokens_all = {t for f in A.forms for t in f} | {t for f in B.forms for t in f}
    unknown = [f for f in B.forms if f not in setA]
    sample = random.Random(1).sample(unknown, 3000)
    orders = {}
    res = {'static': [], 'pattern': []}
    bound, actual_static = [], []
    for f in sample:
        L = len(f)
        if L not in orders:
            base = A.by_len.get(L) or A.forms
            orders[L] = h.complete_order(h.freq_order(base), tokens_all)
        order = orders[L]
        A_L = A.by_len.get(L, [])
        for mode in res:
            res[mode].append(phase_play(f, A_L, order, mode))
        idx = {t: i for i, t in enumerate(order)}
        bound.append(max(idx[t] for t in set(f)) + 1 - len(set(f)))
        actual_static.append(sum(v[1] for v in res['static'][-1].values()))
    n = len(sample)
    out = ['# Proč fallback `pattern` nepomáhá\n',
           'A=common_hunspell, B=hunspell_nouns, diakritika=separate, ch=two; náhodný vzorek '
           f'{n} slov z B, která nejsou v A (random.Random(1).sample).\n',
           '| varianta | fáze | tipů na slovo | chyb na slovo |', '|---|---|---:|---:|']
    for mode, rows in res.items():
        for ph in ('greedy', 'pattern', 'static_len'):
            if mode == 'static' and ph == 'pattern':
                continue
            out.append(f'| {mode} | {ph} | {ra.num(sum(r[ph][0] for r in rows) / n)} | '
                       f'{ra.num(sum(r[ph][1] for r in rows) / n)} |')
        out.append(f'| {mode} | **celkem** | {ra.num(sum(sum(v[0] for v in r.values()) for r in rows) / n)} | '
                   f'{ra.num(sum(sum(v[1] for v in r.values()) for r in rows) / n)} |')
    corr = statistics.correlation(bound, actual_static)
    out += ['',
            f'„Spodní mez abecedy“ (chyby hadače, který jede jen podle static_len(A, délka) od začátku): '
            f'průměr {ra.num(statistics.fmean(bound))}; skutečné chyby varianty static: průměr '
            f'{ra.num(statistics.fmean(actual_static))}; Pearsonova korelace {ra.num(corr, 3)}.']
    path = os.path.join(ra.ROOT, 'results', 'fallback_why.md')
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
