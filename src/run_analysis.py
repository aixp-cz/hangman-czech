"""Spustí celou analýzu šibenice a zapíše results/results.json, results/summary.md
a results/web_words.json (jen seznamy z hunspellu: common_hunspell, hunspell_nouns).

Použití (z kořene projektu):
    python src/run_analysis.py                # seznamy z data/
    python src/run_analysis.py --dev          # vývojový seznam src/_dev/dev_nouns.txt
    python src/run_analysis.py --no-minimax --no-rollout   # rychlý běh jen se 4 základními hadači
Volby: --data DIR, --out DIR, --minimax-limit S (na jednu délku), --minimax-budget S (celkem),
       --rollout-limit S (na jednu délku).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import hangman as h  # noqa: E402

WORD_RE = re.compile(r'^[a-záčďéěíňóřšťúůýž]+$')
TOP_PER_LEN = 15
TOP_OVERALL = 50


def warn(msg):
    print('VAROVÁNÍ:', msg, file=sys.stderr)


def clean(words, name):
    out, seen, bad = [], set(), 0
    for w in words:
        w = w.strip().lower()
        if not w:
            continue
        if not WORD_RE.match(w):
            bad += 1
            continue
        if w not in seen:
            seen.add(w)
            out.append(w)
    if bad:
        warn(f'{name}: vynecháno {bad} položek s nepovolenými znaky')
    return out


def read_plain(path):
    with open(path, encoding='utf-8-sig') as f:
        return f.read().split('\n')


def read_tsv(path):
    words = []
    with open(path, encoding='utf-8-sig') as f:
        for line in f:
            line = line.rstrip('\n')
            if line:
                words.append(line.split('\t')[0])
    return words


def load_lists(data_dir, dev):
    """Vrací dict název -> (popis, [slova]) v pořadí výpisu."""
    lists = {}
    if dev:
        p = os.path.join(HERE, '_dev', 'dev_nouns.txt')
        lists['dev_hunspell_filtr'] = (
            'VÝVOJOVÝ seznam: hunspell cs_CZ.dic, filtr HPZM bez N (src/_dev/make_dev_list.py)',
            clean(read_plain(p), 'dev'))
        return lists
    for name in ('hunspell_nouns', 'hrubos_nouns'):
        p = os.path.join(data_dir, name + '.txt')
        if os.path.exists(p):
            lists[name] = (f'data/{name}.txt', clean(read_plain(p), name))
        else:
            warn(f'chybí {p}, přeskakuji')
    for name in ('common_nouns', 'common_hunspell'):
        p = os.path.join(data_dir, name + '.tsv')
        if os.path.exists(p):
            words = clean(read_tsv(p), name)
            lists[name] = (f'data/{name}.tsv (celý, seřazený podle četnosti)', words)
            if len(words) > 2000:
                short = name.replace('_nouns', '')
                lists[f'{short}_top2000'] = (f'data/{name}.tsv, prvních 2000', words[:2000])
        else:
            warn(f'chybí {p}, přeskakuji')
    return lists


def seq_str(path):
    return ' '.join(f'{t}{"+" if hit else "-"}' for t, hit in path)


def summarize(lex, res, guesser):
    errors = res['errors']
    paths = res['paths']

    def item(f):
        d = {'word': lex.label(f), 'errors': errors[f]}
        if guesser == 'greedy' and f in paths:
            d['guesses'] = seq_str(paths[f])
        return d

    by_len = {}
    for L in sorted(lex.by_len):
        forms = [f for f in lex.by_len[L] if f in errors]
        if not forms:
            continue
        st = h.stats(errors[f] for f in forms)
        st['n_words'] = sum(len(lex.originals[f]) for f in forms)
        hardest = sorted(forms, key=lambda f: (-errors[f], lex.label(f)))[:TOP_PER_LEN]
        st['hardest'] = [item(f) for f in hardest]
        st['first_guess'] = res['first_guess'].get(L)
        by_len[str(L)] = st
    allf = [f for f in lex.forms if f in errors]
    overall = h.stats(errors[f] for f in allf)
    overall['n_words'] = sum(len(lex.originals[f]) for f in allf)
    hardest = sorted(allf, key=lambda f: (-errors[f], lex.label(f)))[:TOP_OVERALL]
    out = {'overall': overall, 'by_length': by_len, 'hardest': [item(f) for f in hardest]}
    if res['skipped']:
        out['skipped_lengths'] = res['skipped']
    return out


def foreign(lexA, lexB, fallback='static'):
    tokens_all = {t for f in lexA.forms for t in f} | {t for f in lexB.forms for t in f}
    setA = set(lexA.forms)
    out_len = {}
    all_in, all_out = [], []
    worst = []
    for L in sorted(lexB.by_len):
        B = lexB.by_len[L]
        A = lexA.by_len.get(L, [])
        order = h.complete_order(h.freq_order(A), tokens_all) if A else \
            h.complete_order(h.freq_order(lexA.forms), tokens_all)
        e, sw = h.foreign_eval(A, B, order, fallback)
        ins = [e[f] for f in B if f in setA]
        outs = [e[f] for f in B if f not in setA]
        all_in += ins
        all_out += outs
        st = h.stats(e.values())
        st['known_in_A'] = h.stats(ins)
        st['unknown_in_A'] = h.stats(outs)
        st['switched_to_static'] = sum(sw.values())
        out_len[str(L)] = st
        worst += [(e[f], lexB.label(f), f in setA) for f in B]
    worst.sort(key=lambda x: (-x[0], x[1]))
    return {
        'overall': h.stats(all_in + all_out),
        'known_in_A': h.stats(all_in),
        'unknown_in_A': h.stats(all_out),
        'by_length': out_len,
        'hardest': [{'word': w, 'errors': e, 'in_A': i} for e, w, i in worst[:TOP_OVERALL]],
        'hardest_unknown': [{'word': w, 'errors': e} for e, w, i in worst if not i][:TOP_OVERALL],
    }


# ---------------------------------------------------------------- markdown

def pct(x):
    return f'{100 * x:.1f} %'.replace('.', ',')


def num(x, d=2):
    return f'{x:.{d}f}'.replace('.', ',')


def med(x):
    return str(int(x)) if float(x).is_integer() else num(x, 1)


GUESSER_CZ = {
    'greedy': 'greedy (filtruje kandidáty, tipuje nejčastější token)',
    'static': 'static (pevné pořadí podle četnosti v celém slovníku)',
    'static_len': 'static_len (pevné pořadí podle četnosti ve slovech dané délky)',
    'vowels_first': 'vowels_first (nejdřív samohlásky, pak souhlásky)',
    'minimax': 'minimax (přesně minimalizuje nejhorší případ; jen délky, které doběhly)',
    'rollout': 'rollout (minimalizuje nejhorší případ s výhledem: další tahy hraje greedy)',
}


def write_md(path, data):
    L = []
    w = L.append
    w('# Šibenice – které české slovo stroj neuhodne: výsledky\n')
    w(f'Vygenerováno {data["generated"]}, výpočet trval {num(data["runtime_s"], 1)} s.\n')
    if data.get('dev'):
        w('> **Pozor: běh nad VÝVOJOVÝM seznamem** (hunspell cs_CZ.dic s hrubým filtrem), '
          'ne nad finálními daty.\n')
    w('## Jak číst\n')
    w('- Chyba = tip písmena (tokenu), které ve slově není. Měříme chyby do úplného odkrytí slova.')
    w('- Prohra při limitu N = slovo stálo N a více chyb. Klasická šibenice má 7–12 chyb podle obrázku.')
    w('- Pravidla: `diakritika=separate` – á je jiné písmeno než a; `merged` – hraje se bez diakritiky '
      '(tip „r“ odkryje r i ř), slova se stejným tvarem splývají (statistiky jsou počítané přes '
      'tvary, u slov se ukazují všechny původní podoby oddělené lomítkem).')
    w('- `ch=two` – c a h zvlášť; `ch=one` – ch je jedno písmeno a jedno políčko (v tipech jako [ch]).')
    w('- Greedy i static_len znají jen slova stejné délky; static a vowels_first počítají četnost '
      'přes všechna slova seznamu a kandidáty nefiltrují.')
    w('- Remízy se rozhodují podle kódu znaku (a < b < … < z < á < č …).')
    w('- U greedy je u nejtěžších slov posloupnost tipů: `+` zásah, `-` chyba.\n')
    w('## Seznamy\n')
    w('| seznam | zdroj | slov |')
    w('|---|---|---:|')
    for name, info in data['lists'].items():
        w(f'| {name} | {info["source"]} | {info["n_words"]} |')
    w('')

    # přehledová tabulka
    w('## Přehled: průměr chyb a podíl proher (limit 8 / 11)\n')
    w('| seznam | pravidla | hadač | tvarů | průměr | medián | max | prohra ≥8 | prohra ≥11 |')
    w('|---|---|---|---:|---:|---:|---:|---:|---:|')
    for r in data['results']:
        o = r['overall']
        if not o.get('n'):
            continue
        gname = r['guesser']
        if r.get('skipped_lengths'):
            gname += f' (jen délky {", ".join(r["by_length"])})'
        w(f'| {r["list"]} | {r["rules"]} | {gname} | {o["n"]} | {num(o["mean"])} | '
          f'{med(o["median"])} | {o["max"]} | {pct(o["loss_rate"]["8"])} | {pct(o["loss_rate"]["11"])} |')
    w('')

    # detail
    w('## Detail podle seznamu, pravidel a hadače\n')
    for r in data['results']:
        w(f'### {r["list"]} · {r["rules"]} · {GUESSER_CZ[r["guesser"]]}\n')
        if r.get('skipped_lengths'):
            w(f'Nedoběhlo v časovém limitu pro délky: {", ".join(map(str, r["skipped_lengths"]))}.\n')
        w('| délka | tvarů | slov | průměr | medián | max | ≥7 | ≥8 | ≥9 | ≥11 | ≥12 | 1. tip | nejtěžší |')
        w('|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|')
        for Ls, s in r['by_length'].items():
            lr = s['loss_rate']
            hard = ', '.join(f'{x["word"]} ({x["errors"]})' for x in s['hardest'][:5])
            w(f'| {Ls} | {s["n"]} | {s["n_words"]} | {num(s["mean"])} | {med(s["median"])} | {s["max"]} | '
              f'{pct(lr["7"])} | {pct(lr["8"])} | {pct(lr["9"])} | {pct(lr["11"])} | {pct(lr["12"])} | '
              f'{s["first_guess"] or "–"} | {hard} |')
        w('')
        w('Nejtěžší slova celkově: ' + ', '.join(
            f'{x["word"]} ({x["errors"]})' for x in r['hardest'][:20]) + '\n')
        if r['guesser'] == 'greedy':
            w('Pořadí tipů u 5 nejtěžších:\n')
            for x in r['hardest'][:5]:
                w(f'- **{x["word"]}** ({x["errors"]} chyb): `{x.get("guesses", "")}`')
            w('')

    if data['foreign']:
        w('## Experiment „cizí slovník“ (greedy, pravidla separate/two)\n')
        w('Hadač zná slovník A, slovo je ze slovníku B. Když mu dojdou kandidáti, tipuje podle '
          'pevného pořadí static_len ze slovníku A.\n')
        w('| A (zná) | B (slova) | pravidla | slov B | průměr | ≥8 | ≥11 | slova i v A: průměr | '
          'slova mimo A: počet | průměr | ≥8 | ≥11 |')
        w('|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
        for f in data['foreign']:
            o, k, u = f['overall'], f['known_in_A'], f['unknown_in_A']
            w(f'| {f["A"]} | {f["B"]} | {f["rules"]} | {o["n"]} | {num(o["mean"])} | '
              f'{pct(o["loss_rate"]["8"])} | {pct(o["loss_rate"]["11"])} | '
              f'{num(k["mean"]) if k.get("n") else "–"} | {u.get("n", 0)} | '
              f'{num(u["mean"]) if u.get("n") else "–"} | '
              f'{pct(u["loss_rate"]["8"]) if u.get("n") else "–"} | '
              f'{pct(u["loss_rate"]["11"]) if u.get("n") else "–"} |')
        w('')
        for f in data['foreign']:
            w(f'Nejtěžší pro A={f["A"]}, B={f["B"]} ({f["rules"]}): ' + ', '.join(
                f'{x["word"]} ({x["errors"]}{"" if x["in_A"] else ", mimo A"})'
                for x in f['hardest'][:15]) + '\n')
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(L) + '\n')


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default=os.path.join(ROOT, 'data'))
    ap.add_argument('--out', default=os.path.join(ROOT, 'results'))
    ap.add_argument('--dev', action='store_true', help='použij vývojový seznam src/_dev/dev_nouns.txt')
    ap.add_argument('--no-minimax', action='store_true')
    ap.add_argument('--no-rollout', action='store_true')
    ap.add_argument('--minimax-limit', type=float, default=5.0, help='s na jednu délku')
    ap.add_argument('--minimax-budget', type=float, default=400.0, help='s celkem na minimax')
    ap.add_argument('--rollout-limit', type=float, default=120.0, help='s na jednu délku')
    args = ap.parse_args()

    t0 = time.monotonic()
    lists = load_lists(args.data, args.dev)
    if not lists:
        warn('žádný seznam slov nenalezen; zkuste --dev')
        return 1
    os.makedirs(args.out, exist_ok=True)

    guessers = (list(h.GUESSERS) + ([] if args.no_rollout else ['rollout'])
                + ([] if args.no_minimax else ['minimax']))
    results = []
    mm_spent = 0.0
    lexicons = {}
    for name, (src, words) in lists.items():
        for d, c in h.RULES:
            lex = h.Lexicon(words, d, c)
            lexicons[(name, d, c)] = lex
            for g in guessers:
                t = time.monotonic()
                if g == 'minimax':
                    left = args.minimax_budget - mm_spent
                    if left <= 0:
                        continue
                    res = h.evaluate(lex, g, minimax_limit=min(args.minimax_limit, left))
                    mm_spent += time.monotonic() - t
                elif g == 'rollout':
                    res = h.evaluate(lex, g, minimax_limit=args.rollout_limit)
                else:
                    res = h.evaluate(lex, g, record_path=(g == 'greedy'))
                r = {'list': name, 'rules': h.rules_name(d, c), 'diacritics': d, 'ch': c,
                     'guesser': g, 'n_words': lex.n_words, 'n_forms': len(lex.forms)}
                r.update(summarize(lex, res, g))
                r['runtime_s'] = round(time.monotonic() - t, 2)
                results.append(r)
                print(f'{name:20s} {d:8s} {c:3s} {g:12s} průměr {r["overall"].get("mean", "-")}'
                      f'  {r["runtime_s"]} s', flush=True)

    foreign_res = []
    pairs = [('common_hunspell', 'hunspell_nouns'), ('hunspell_nouns', 'common_hunspell'),
             ('hunspell_nouns', 'hrubos_nouns')]
    for a, b in pairs:
        if a in lists and b in lists:
            for d, c in h.RULES:
                t = time.monotonic()
                fr = foreign(lexicons[(a, d, c)], lexicons[(b, d, c)])
                fr.update({'A': a, 'B': b, 'rules': h.rules_name(d, c), 'diacritics': d, 'ch': c,
                           'runtime_s': round(time.monotonic() - t, 2)})
                foreign_res.append(fr)
                print(f'cizí slovník A={a} B={b} {d} {c}: průměr {fr["overall"]["mean"]}', flush=True)
        else:
            warn(f'experiment cizí slovník A={a}, B={b} přeskočen (chybí seznam)')

    data = {
        'generated': time.strftime('%Y-%m-%d %H:%M:%S'),
        'dev': args.dev,
        'runtime_s': round(time.monotonic() - t0, 1),
        'limits': list(h.LIMITS),
        'notes': {
            'stats_unit': 'statistiky jsou přes deduplikované tvary (u merged mohou slova splynout)',
            'loss': 'prohra při limitu N = počet chyb >= N',
            'tie_break': 'remízy podle kódu znaku (Python sorted)',
            'rollout': f'limit {args.rollout_limit} s na délku',
            'minimax': f'limit {args.minimax_limit} s na délku, rozpočet {args.minimax_budget} s celkem; '
                       'délky, které nedoběhly, jsou ve skipped_lengths',
        },
        'lists': {n: {'source': s, 'n_words': len(ws)} for n, (s, ws) in lists.items()},
        'results': results,
        'foreign': foreign_res,
    }
    with open(os.path.join(args.out, 'results.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    write_md(os.path.join(args.out, 'summary.md'), data)

    # Licence: na web jen seznamy odvozené z hunspellu (Hrubošův seznam se nesmí šířit).
    web = {}
    for n in ('common_hunspell', 'hunspell_nouns', 'dev_hunspell_filtr'):
        if n in lists:
            web[n] = lists[n][1]
    with open(os.path.join(args.out, 'web_words.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'lists': web}, f, ensure_ascii=False, separators=(',', ':'))
    print(f'Hotovo za {data["runtime_s"]} s -> {args.out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
