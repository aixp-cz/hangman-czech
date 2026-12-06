"""Testy enginu šibenice. Spuštění: python src/test_hangman.py

Kontrolní hodnoty se počítají nad vývojovým seznamem src/_dev/dev_nouns.txt
(viz src/_dev/make_dev_list.py); pokud chybí, tyto testy se přeskočí.
"""
import os
import random
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hangman as h  # noqa: E402

DEV = os.path.join(HERE, '_dev', 'dev_nouns.txt')


class Tokenize(unittest.TestCase):
    def test_variants(self):
        self.assertEqual(h.tokenize('chřest'), tuple('chřest'))
        self.assertEqual(h.tokenize('chřest', ch='one'), ('ch', 'ř', 'e', 's', 't'))
        self.assertEqual(h.tokenize('chřest', 'merged', 'one'), ('ch', 'r', 'e', 's', 't'))
        self.assertEqual(h.tokenize('věž', 'merged'), ('v', 'e', 'z'))
        self.assertEqual(h.tokenize('kůň', 'merged'), ('k', 'u', 'n'))
        self.assertEqual(h.tokenize('chcha', ch='one'), ('ch', 'ch', 'a'))
        self.assertEqual(h.tokenize('schh', ch='one'), ('s', 'ch', 'h'))
        # „čh“ se po odstranění diakritiky nesmí slít do „ch“
        self.assertEqual(h.tokenize('čh', 'merged', 'one'), ('c', 'h'))

    def test_merged_dedup_keeps_originals(self):
        lex = h.Lexicon(['pec', 'peč', 'kos', 'koš', 'kos'], 'merged', 'two')
        self.assertEqual(len(lex.forms), 2)
        self.assertEqual(lex.n_words, 4)
        self.assertEqual(sorted(lex.originals[('p', 'e', 'c')]), ['pec', 'peč'])
        self.assertEqual(lex.label(('k', 'o', 's')), 'kos/koš')


class SmallGames(unittest.TestCase):
    def test_static_errors(self):
        # pořadí a,b,c,d,e; slovo „dab“: a(zásah) b(zásah) c(chyba) d(zásah) -> 1 chyba
        e, seq = h.static_errors(tuple('dab'), list('abcde'))
        self.assertEqual((e, seq), (1, list('abcd')))
        self.assertEqual(h.static_errors(tuple('ee'), list('abcde'))[0], 4)

    def test_greedy_by_hand(self):
        # slovník: mat, kat, rak. Četnosti: a=3, t=2, k=2, m=1, r=1.
        # 1. tip „a“ (všude, stejné místo) – zásah, nic nerozdělí.
        # 2. tip „k“ (2, remíza s t, abecedně k<t): kat (k na 0), rak (k na 2), mat (chyba).
        # mat: po chybě zbývá jen mat -> 1 chyba; kat i rak -> 0 chyb.
        forms = [tuple('mat'), tuple('kat'), tuple('rak')]
        e, paths = h.greedy_eval(forms, record_path=True)
        self.assertEqual(e, {tuple('mat'): 1, tuple('kat'): 0, tuple('rak'): 0})
        self.assertEqual(paths[tuple('mat')][:2], [('a', True), ('k', False)])

    def test_greedy_ab(self):
        # slovník: ab, ac, ad. Nejdřív „a“ (ve všech), pak remíza b,c,d -> abecedně.
        # ab: 0 chyb; ac: chyba b -> 1; ad: chyby b, c -> 2.
        forms = [tuple('ab'), tuple('ac'), tuple('ad')]
        e, _ = h.greedy_eval(forms)
        self.assertEqual(e, {tuple('ab'): 0, tuple('ac'): 1, tuple('ad'): 2})

    def test_minimax_small(self):
        forms = [tuple('ab'), tuple('ac'), tuple('ad')]
        e, first = h.minimax_eval(forms)
        self.assertEqual(max(e.values()), 2)  # tři slova lišící se jedním písmenem
        forms = [tuple(w) for w in ('mat', 'kat', 'rak', 'rok')]
        e, _ = h.minimax_eval(forms)
        g, _ = h.greedy_eval(forms)
        self.assertLessEqual(max(e.values()), max(g.values()))

    def test_minimax_vs_bruteforce(self):
        # naivní úplné prohledávání bez prořezávání a mezí
        from functools import lru_cache

        @lru_cache(maxsize=None)
        def naive(C):
            if len(C) <= 1:
                return 0
            best = None
            for g in sorted({t for f in C for t in f}):
                parts = h._split(sorted(C), g)
                if len(parts) == 1:
                    continue
                v = max((0 if p else 1) + naive(frozenset(s)) for p, s in parts.items())
                best = v if best is None else min(best, v)
            return best

        rng = random.Random(3)
        alphabet = 'abcde'
        for _ in range(150):
            L = rng.randint(2, 3)
            forms = list({tuple(rng.choice(alphabet) for _ in range(L))
                          for _ in range(rng.randint(2, 18))})
            e, _ = h.minimax_eval(forms)
            self.assertEqual(max(e.values()), naive(frozenset(forms)), forms)
            g, _ = h.greedy_eval(forms)
            self.assertLessEqual(max(e.values()), max(g.values()))
            r, _ = h.rollout_eval(forms)
            self.assertEqual(set(r), set(forms))
            self.assertLessEqual(max(r.values()), max(g.values()))
            self.assertGreaterEqual(max(r.values()), max(e.values()))
            for f in forms:
                errs, _ = h.play(f, h.MinimaxPlayer(forms))
                self.assertEqual(errs, e[f])

    def test_foreign_pattern_fallback(self):
        # A = kos, kas, vor, vir; slovo z B: „kor“. Pořadí static_len z A:
        # k o r s v a i (četnost 2,2,2,2,2,1,1; remíza podle kódu znaku).
        # Greedy: k (4 kandidáti, remíza) zásah k__ -> kos, kas; s (2) chyba -> nic.
        # static:  další nezkoušené podle pořadí: o zásah, r zásah  => 1 chyba.
        # pattern: slova z A s „k“ na 1. místě: kos, kas; nezkoušené o, a po 1
        #          -> „a“ (kód a < o) chyba, „o“ zásah; pak ko_ -> kos, nezkoušené
        #          nic -> pořadí static_len: r zásah  => 2 chyby.
        A = [tuple(w) for w in ('kos', 'kas', 'vor', 'vir')]
        order = h.complete_order(h.freq_order(A), 'aikorsvl')
        self.assertEqual(order[:7], list('korsvai'))
        word = tuple('kor')
        for fb, exp, seq in (('static', 1, 'ksor'), ('pattern', 2, 'ksaor')):
            e, sw = h.foreign_eval(A, [word], order, fb)
            self.assertEqual(e[word], exp, fb)
            self.assertTrue(sw[word])
            errs, played = h.play(word, h.GreedyPlayer(A, 3, order, fb))
            self.assertEqual(errs, exp)
            self.assertEqual(''.join(t for t, _ in played), seq)

    def test_foreign(self):
        # A zná jen „mat“; B obsahuje „mat“ a „pes“.
        A = [tuple('mat')]
        B = [tuple('mat'), tuple('pes')]
        order = h.complete_order(h.freq_order(A), 'pesmat')
        e, sw = h.foreign_eval(A, B, order)
        self.assertEqual(e[tuple('mat')], 0)
        self.assertFalse(sw[tuple('mat')])
        # pes: greedy z A tipne „a“ (chyba, jediný kandidát remíza a<m<t -> a),
        # kandidáti došli; pořadí A: a, m, t, pak e, p, s -> m,t chyby, e,p,s zásahy
        self.assertEqual(e[tuple('pes')], 3)
        self.assertTrue(sw[tuple('pes')])
        p = h.GreedyPlayer(A, 3, order)
        self.assertEqual(h.play(tuple('pes'), p)[0], 3)


@unittest.skipUnless(os.path.exists(DEV), 'chybí vývojový seznam')
class ControlValues(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(DEV, encoding='utf-8') as f:
            cls.lex = h.Lexicon(f.read().split())
        cls.res = {L: h.greedy_eval(cls.lex.by_len[L])[0] for L in (3, 4, 8)}

    def check(self, L, n, mean, mx=None):
        v = list(self.res[L].values())
        self.assertEqual(len(v), n)
        self.assertEqual(round(sum(v) / len(v), 2), mean)
        if mx is not None:
            self.assertEqual(max(v), mx)

    def test_len3(self):
        self.check(3, 350, 6.36)
        self.assertEqual(self.res[3][tuple('věž')], 17)

    def test_len4(self):
        self.check(4, 1180, 5.09)

    def test_len8(self):
        self.check(8, 4858, 1.90, 7)

    def test_simulation_matches_bulk(self):
        rng = random.Random(42)
        for L in (3, 4, 8):
            forms = self.lex.by_len[L]
            for f in rng.sample(forms, 40):
                errs, _ = h.play(f, h.GreedyPlayer(forms, L))
                self.assertEqual(errs, self.res[L][f], (L, f))

    def test_simulation_matches_bulk_other_rules(self):
        rng = random.Random(7)
        words = rng.sample(sorted(self.lex.originals[f][0] for f in self.lex.forms), 3000)
        for d, c in h.RULES:
            lex = h.Lexicon(words, d, c)
            for L in (4, 6):
                forms = lex.by_len[L]
                bulk, paths = h.greedy_eval(forms, record_path=True)
                for f in rng.sample(forms, min(20, len(forms))):
                    errs, seq = h.play(f, h.GreedyPlayer(forms, L))
                    self.assertEqual(errs, bulk[f], (d, c, f))
                    self.assertEqual(seq, paths[f], (d, c, f))

    def test_static_simulation(self):
        forms = self.lex.by_len[5]
        order = h.freq_order(forms)
        for f in forms[:200]:
            e, seq = h.static_errors(f, order)
            self.assertEqual(e, sum(1 for t in seq if t not in f))
            self.assertTrue(set(f) <= set(seq))

    def test_foreign_matches_simulation(self):
        rng = random.Random(1)
        words = sorted(self.lex.originals[f][0] for f in self.lex.forms)
        A = h.Lexicon(rng.sample(words, 4000))
        B = h.Lexicon(rng.sample(words, 4000))
        for L in (5, 7):
            order = h.complete_order(h.freq_order(A.by_len[L]),
                                     {t for f in B.forms for t in f})
            for fb in ('static', 'pattern'):
                bulk, sw = h.foreign_eval(A.by_len[L], B.by_len[L], order, fb)
                self.assertEqual(len(bulk), len(B.by_len[L]))
                for f in rng.sample(B.by_len[L], 60):
                    errs, _ = h.play(f, h.GreedyPlayer(A.by_len[L], L, order, fb))
                    self.assertEqual(errs, bulk[f], (fb, f))
            # slova, která A zná, musí dopadnout stejně jako v čistém greedy jen tehdy,
            # pokud by A byl úplný – tady jen kontrola, že nepřepnula
            for f in B.by_len[L]:
                if f in set(A.by_len[L]):
                    self.assertFalse(sw[f])


if __name__ == '__main__':
    unittest.main(verbosity=2)
