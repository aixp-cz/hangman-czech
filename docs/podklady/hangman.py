"""Šibenice – analytický engine.

Slovo se převede na n-tici tokenů (podle pravidel `diacritics` a `ch`) a celý
zbytek enginu pracuje jen s tokeny. Hadači:

* ``greedy``       – tipne token obsažený v nejvíce zbývajících kandidátech
                     (remíza: nejmenší token podle kódu znaku, tj. Python ``sorted``),
                     kandidáty průběžně filtruje podle odkrytého vzoru a chyb.
* ``static``       – pevné pořadí podle počtu slov slovníku (všech délek) s tokenem.
* ``static_len``   – totéž, ale četnosti jen ze slov dané délky.
* ``vowels_first`` – samohlásky podle četnosti, pak souhlásky podle četnosti.
* ``minimax``      – minimalizuje nejhorší počet chyb (s memoizací a časovým limitem).

Počet chyb = počet tipů, které ve slově nejsou, než je slovo celé odkryté.
Jen standardní knihovna, Python 3.13.
"""
from __future__ import annotations

import statistics
import time
from collections import Counter, defaultdict
from dataclasses import dataclass, field

# ---------------------------------------------------------------- tokenizace

STRIP = str.maketrans('áčďéěíňóřšťúůýž', 'acdeeinorstuuyz')
VOWELS = frozenset('aeiouyáéěíóúůý')
RULES = [(d, c) for d in ('separate', 'merged') for c in ('two', 'one')]


def rules_name(diacritics: str, ch: str) -> str:
    return f'diakritika={diacritics},ch={ch}'


def tokenize(word: str, diacritics: str = 'separate', ch: str = 'two') -> tuple[str, ...]:
    """Převede slovo na n-tici tokenů.

    ch="one": dvojice „ch“ je jeden token (hledá se zleva doprava, nepřekrývá se).
    diacritics="merged": každý token se zbaví diakritiky (až po rozdělení na
    tokeny, takže „čh“ se nikdy nestane tokenem „ch“).
    """
    word = word.lower()
    toks: list[str] = []
    i = 0
    while i < len(word):
        if ch == 'one' and word[i] == 'c' and i + 1 < len(word) and word[i + 1] == 'h':
            toks.append('ch')
            i += 2
        else:
            toks.append(word[i])
            i += 1
    if diacritics == 'merged':
        toks = [t.translate(STRIP) for t in toks]
    elif diacritics != 'separate':
        raise ValueError(diacritics)
    if ch not in ('one', 'two'):
        raise ValueError(ch)
    return tuple(toks)


def is_vowel(tok: str) -> bool:
    return tok in VOWELS


def form_str(form: tuple[str, ...]) -> str:
    """Čitelný zápis tvaru; vícepísmenný token se uzávorkuje, např. '[ch]leba'."""
    return ''.join(t if len(t) == 1 else f'[{t}]' for t in form)


class Lexicon:
    """Slovník převedený do tokenů: deduplikované tvary + původní slova."""

    def __init__(self, words, diacritics='separate', ch='two'):
        self.diacritics, self.ch = diacritics, ch
        originals: dict[tuple, list[str]] = defaultdict(list)
        seen = set()
        for w in words:
            if w in seen:
                continue
            seen.add(w)
            originals[tokenize(w, diacritics, ch)].append(w)
        self.originals = dict(originals)          # tvar -> [původní slova]
        self.forms = sorted(self.originals)
        self.by_len: dict[int, list[tuple]] = defaultdict(list)
        for f in self.forms:
            self.by_len[len(f)].append(f)
        self.n_words = len(seen)

    def label(self, form) -> str:
        return '/'.join(self.originals.get(form, [form_str(form)]))


# ---------------------------------------------------------------- pořadí (statické hadače)

def freq_order(forms) -> list[str]:
    """Tokeny podle počtu tvarů, které je obsahují (sestupně; remíza abecedně)."""
    cnt = Counter()
    for f in forms:
        cnt.update(set(f))
    return sorted(cnt, key=lambda t: (-cnt[t], t))


def vowels_first_order(forms) -> list[str]:
    order = freq_order(forms)
    return [t for t in order if is_vowel(t)] + [t for t in order if not is_vowel(t)]


def complete_order(order, extra_tokens) -> list[str]:
    """Doplní na konec pořadí tokeny, které v něm chybí (abecedně)."""
    s = set(order)
    return list(order) + sorted(set(extra_tokens) - s)


def static_errors(form, order, guessed=frozenset()) -> tuple[int, list[str]]:
    """Chyby pevného pořadí pro jeden tvar. Vrací (chyby, posloupnost tipů)."""
    need = set(form) - set(guessed)
    errors = 0
    seq = []
    for t in order:
        if not need:
            break
        if t in guessed:
            continue
        seq.append(t)
        if t in need:
            need.discard(t)
        else:
            errors += 1
    if need:
        raise ValueError(f'pořadí neobsahuje tokeny {need} slova {form}')
    return errors, seq


# ---------------------------------------------------------------- greedy

def _greedy_pick(cands, guessed):
    cnt = Counter()
    for f in cands:
        for t in set(f):
            if t not in guessed:
                cnt[t] += 1
    if not cnt:
        return None
    best = max(cnt.values())
    return min(t for t, c in cnt.items() if c == best)


def _split(cands, g):
    parts = defaultdict(list)
    for f in cands:
        parts[tuple(i for i, t in enumerate(f) if t == g)].append(f)
    return parts


def greedy_eval(forms, record_path=False):
    """Vyhodnotí greedy pro všechny tvary jedné délky naráz.

    Vrací (chyby: dict tvar->int, cesty: dict tvar->[(token, zásah)] nebo None).
    Hadač zná přesně `forms` (všechny musí mít stejnou délku).
    """
    errors: dict = {}
    paths: dict | None = {} if record_path else None
    # explicitní zásobník místo rekurze
    stack = [(list(forms), frozenset(), 0, ())]
    while stack:
        cands, guessed, miss, path = stack.pop()
        if len(cands) == 1:
            errors[cands[0]] = miss
            if record_path:
                f = cands[0]
                rest = tuple((t, True) for t in sorted(set(f) - guessed))
                paths[f] = list(path + rest) if rest else list(path)
            continue
        g = _greedy_pick(cands, guessed)
        if g is None:  # nemůže nastat u deduplikovaných tvarů
            for f in cands:
                errors[f] = miss
                if record_path:
                    paths[f] = list(path)
            continue
        ng = guessed | {g}
        for pat, sub in _split(cands, g).items():
            hit = bool(pat)
            stack.append((sub, ng, miss + (0 if hit else 1),
                          path + ((g, hit),) if record_path else ()))
    return errors, paths


class GreedyPlayer:
    """Hraje greedy hru tah po tahu (pro ověření hromadného vyhodnocení)."""

    def __init__(self, known_forms, length, fallback_order=None, fallback='static'):
        self.known = [f for f in known_forms if len(f) == length]
        self.cands = list(self.known)
        self.pattern = [None] * length
        self.guessed: set[str] = set()
        self.fallback = fallback_order or []
        self.mode = fallback

    def guess(self) -> str:
        g = _greedy_pick(self.cands, self.guessed) if self.cands else None
        if g is None and self.mode == 'pattern':
            loose = [f for f in self.known
                     if all(p is None or f[i] == p for i, p in enumerate(self.pattern))]
            g = _greedy_pick(loose, self.guessed)
        if g is None:
            for t in self.fallback:
                if t not in self.guessed:
                    return t
            raise RuntimeError('hadači došly tipy')
        return g

    def feedback(self, tok, positions):
        self.guessed.add(tok)
        for i in positions:
            self.pattern[i] = tok
        pos = set(positions)
        self.cands = [f for f in self.cands
                      if all((f[i] == tok) == (i in pos) for i in range(len(f)))]


class MinimaxPlayer(GreedyPlayer):
    """Hraje minimaxovou strategii tah po tahu (přepočítává z aktuálních kandidátů)."""

    def __init__(self, known_forms, time_limit=60.0):
        super().__init__(known_forms, len(known_forms[0]))
        self.time_limit = time_limit

    def guess(self) -> str:
        if len(self.cands) == 1:
            return min(t for t in self.cands[0] if t not in self.guessed)
        return minimax_eval(self.cands, self.time_limit)[1]


def play(form, player, max_steps=200) -> tuple[int, list[tuple[str, bool]]]:
    """Odehraje hru: vrací (chyby, [(tip, zásah)])."""
    hidden = set(range(len(form)))
    errors = 0
    seq = []
    while hidden:
        g = player.guess()
        pos = [i for i, t in enumerate(form) if t == g]
        player.feedback(g, pos)
        hidden -= set(pos)
        seq.append((g, bool(pos)))
        if not pos:
            errors += 1
        if len(seq) > max_steps:
            raise RuntimeError('hra se zacyklila')
    return errors, seq


# ---------------------------------------------------------------- cizí slovník

def _loose_match(forms, word, guessed):
    """Slova z `forms`, která mají odkryté tokeny slova `word` na stejných místech."""
    rev = [(i, t) for i, t in enumerate(word) if t in guessed]
    return [f for f in forms if all(f[i] == t for i, t in rev)]


def foreign_eval(known_forms, target_forms, fallback_order, fallback='static'):
    """Greedy zná `known_forms` (jedna délka), slova jsou z `target_forms` (stejná délka).

    Dokud jsou kandidáti z A (vyhovují vzoru i chybám), hraje greedy. Když dojdou:
    * fallback="static":  tipuje nezkoušené tokeny podle `fallback_order`
      (static_len z A, doplněné o ostatní tokeny) a odkrytý vzor ignoruje;
    * fallback="pattern": vezme slova z A, která mají odkryté tokeny na svých
      místech (chyby a „token jinde“ se ignorují), a tipne nezkoušený token
      obsažený v nejvíce z nich (remíza podle kódu znaku); když žádné takové
      slovo nebo token není, pokračuje podle `fallback_order`.
    Vrací (chyby: dict tvar->int, přepnul: dict tvar->bool).
    """
    errors, switched = {}, {}
    # položka: (striktní kandidáti, slova B, tipnuto, chyby, přepnuto)
    stack = [(list(known_forms), list(target_forms), frozenset(), 0, False)]
    while stack:
        cands, words, guessed, miss, sw = stack.pop()
        if not words:
            continue
        if len(words) == 1 and set(words[0]) <= guessed:
            errors[words[0]] = miss
            switched[words[0]] = sw
            continue
        g = _greedy_pick(cands, guessed) if cands else None
        if g is None:
            sw = True
            if fallback == 'static':
                for w in words:
                    e, _ = static_errors(w, fallback_order, guessed)
                    errors[w] = miss + e
                    switched[w] = True
                continue
            # všechna slova ve skupině sdílí odkrytý vzor
            g = _greedy_pick(_loose_match(known_forms, words[0], guessed), guessed)
            if g is None:
                g = next(t for t in fallback_order if t not in guessed)
        ng = guessed | {g}
        cp = _split(cands, g) if cands else {}
        for pat, sub in _split(words, g).items():
            stack.append((cp.get(pat, []), sub, ng, miss + (0 if pat else 1), sw))
    return errors, switched


# ---------------------------------------------------------------- minimax

class Timeout(Exception):
    pass


def minimax_eval(forms, time_limit=60.0):
    """Hadač minimalizující nejhorší počet chyb.

    Přesný výpočet iterativním prohlubováním: solvable(C, k) = „lze množinu
    kandidátů C dohrát s nejvýš k chybami?“, s memoizací po množinách.
    Stav hry je plně určen množinou kandidátů (už tipnuté tokeny jsou buď ve
    všech kandidátech na stejných místech, nebo v žádném, takže je nemá smysl
    tipovat znovu). Strategie: v každém stavu se zvolí tip, který dosáhne
    optimální hodnoty v tomto stavu (remíza: četnější token, pak abecedně).

    Vrací (chyby: dict tvar->int, první tip), nebo vyhodí Timeout.
    """
    deadline = time.monotonic() + time_limit
    fail: dict = {}    # stav -> největší k, pro které víme, že to nejde
    ok: dict = {}      # stav -> (nejmenší k, pro které to jde, tip)
    calls = 0

    def options(C):
        cnt = Counter()
        for f in C:
            cnt.update(set(f))
        n = len(C)
        res = []
        for g in sorted(cnt, key=lambda t: (-cnt[t], t)):
            parts = _split(C, g)
            if len(parts) == 1 and cnt[g] == n:
                continue          # žádná nová informace
            miss = parts.pop((), None)
            res.append((g, frozenset(miss) if miss else None,
                        [frozenset(p) for p in parts.values()]))
        return res

    opts_cache: dict = {}
    lb_cache: dict = {}

    def lower_bound(C):
        # Slova, která se liší jen na jedné pozici i (zbytek společný) a jejichž
        # písmeno na pozici i se ve společném zbytku nevyskytuje, lze odlišit jen
        # tipem právě toho písmene; protivník odpovídá „není“, dokud zbývá víc
        # než jedno, takže m takových slov stojí v nejhorším případě >= m-1 chyb.
        v = lb_cache.get(C)
        if v is None:
            best = 1
            n = len(next(iter(C)))
            for i in range(n):
                c = Counter()
                for f in C:
                    rest = f[:i] + f[i + 1:]
                    if f[i] not in rest:
                        c[rest] += 1
                if c:
                    best = max(best, max(c.values()))
            v = lb_cache[C] = best - 1
        return v

    def solvable(C, k):
        nonlocal calls
        if len(C) <= 1:
            return True
        if k < 0:
            return False
        if C in ok and ok[C][0] <= k:
            return True
        if fail.get(C, -1) >= k:
            return False
        if lower_bound(C) > k:
            return False
        calls += 1
        if calls & 1023 == 0 and time.monotonic() > deadline:
            raise Timeout
        opts = opts_cache.get(C)
        if opts is None:
            opts = opts_cache[C] = options(C)
        for g, miss, hits in opts:
            if miss is not None and k == 0:
                continue
            if miss is not None and not solvable(miss, k - 1):
                continue
            if all(solvable(p, k) for p in hits):
                if C not in ok or ok[C][0] > k:
                    ok[C] = (k, g)
                return True
        if fail.get(C, -1) < k:
            fail[C] = k
        return False

    def value(C):
        k = max(fail.get(C, -1) + 1, lower_bound(C) if len(C) > 1 else 0)
        while not solvable(C, k):
            k += 1
        return k

    def best_guess(C):
        v = value(C)
        for g, miss, hits in opts_cache[C]:
            if miss is not None and (v == 0 or value(miss) > v - 1):
                continue
            if all(value(p) <= v for p in hits):
                return g
        raise AssertionError('nenalezen optimální tip')

    errors = {}
    first = None
    stack = [(frozenset(forms), 0)]
    while stack:
        C, miss = stack.pop()
        if len(C) == 1:
            errors[next(iter(C))] = miss
            continue
        g = best_guess(C)
        if first is None:
            first = g
        for pat, sub in _split(sorted(C), g).items():
            stack.append((frozenset(sub), miss + (0 if pat else 1)))
    return errors, first


def rollout_eval(forms, time_limit=60.0, max_state=1500):
    """Hloubkově omezená náhrada minimaxu („rollout“): v každém stavu zvolí tip,
    který minimalizuje nejhorší počet chyb za předpokladu, že dál se hraje greedy
    (tj. min přes tipy max přes výsledky z [chyba + max chyb greedy na zbytku]).
    Nejhorší případ není nikdy horší než u greedy (zlepšení politiky rolloutem).
    Remíza: četnější token, pak abecedně. Ve stavech s více než `max_state`
    kandidáty se kvůli rychlosti tipuje jako greedy (záruka „ne hůř než greedy“
    v nejhorším případě tím zůstává). Vrací (chyby, první tip), nebo Timeout.
    """
    deadline = time.monotonic() + time_limit
    gmax: dict = {}

    def greedy_max(C):
        if len(C) <= 1:
            return 0
        v = gmax.get(C)
        if v is None:
            if time.monotonic() > deadline:
                raise Timeout
            v = gmax[C] = max(greedy_eval(list(C))[0].values())
        return v

    def pick(C):
        if len(C) > max_state:
            return _greedy_pick(C, frozenset())
        cnt = Counter()
        for f in C:
            cnt.update(set(f))
        best, best_g = None, None
        for g in sorted(cnt, key=lambda t: (-cnt[t], t)):
            parts = _split(sorted(C), g)
            if len(parts) == 1:
                continue
            worst = 0
            for pat, sub in sorted(parts.items(), key=lambda kv: -len(kv[1])):
                worst = max(worst, (0 if pat else 1) + greedy_max(frozenset(sub)))
                if best is not None and worst >= best:
                    break
            if best is None or worst < best:
                best, best_g = worst, g
        return best_g

    errors = {}
    first = None
    stack = [(frozenset(forms), 0)]
    while stack:
        C, miss = stack.pop()
        if len(C) == 1:
            errors[next(iter(C))] = miss
            continue
        g = pick(C)
        if first is None:
            first = g
        for pat, sub in _split(sorted(C), g).items():
            stack.append((frozenset(sub), miss + (0 if pat else 1)))
    return errors, first


# ---------------------------------------------------------------- statistiky

LIMITS = (7, 8, 9, 11, 12)


def stats(values) -> dict:
    v = list(values)
    if not v:
        return {'n': 0}
    return {
        'n': len(v),
        'mean': round(statistics.fmean(v), 4),
        'median': statistics.median(v),
        'max': max(v),
        'loss_rate': {str(L): round(sum(x >= L for x in v) / len(v), 6) for L in LIMITS},
    }


GUESSERS = ('greedy', 'static', 'static_len', 'vowels_first')


def evaluate(lex: Lexicon, guesser: str, record_path=False, minimax_limit=60.0):
    """Vyhodnotí hadače na celém slovníku.

    Vrací dict: errors (tvar->chyby), paths (tvar->[(tip,zásah)] jen u greedy
    s record_path), first_guess (délka->tok), skipped (délky, které nedoběhly).
    """
    errors, paths, first, skipped = {}, {}, {}, []
    if guesser == 'greedy':
        for L, forms in lex.by_len.items():
            e, p = greedy_eval(forms, record_path)
            errors.update(e)
            if p:
                paths.update(p)
            first[L] = _greedy_pick(forms, frozenset()) if len(forms) > 1 else None
    elif guesser in ('static', 'vowels_first'):
        order = freq_order(lex.forms) if guesser == 'static' else vowels_first_order(lex.forms)
        for f in lex.forms:
            errors[f] = static_errors(f, order)[0]
        for L in lex.by_len:
            first[L] = order[0]
    elif guesser == 'static_len':
        for L, forms in lex.by_len.items():
            order = freq_order(forms)
            for f in forms:
                errors[f] = static_errors(f, order)[0]
            first[L] = order[0]
    elif guesser in ('minimax', 'rollout'):
        fn = minimax_eval if guesser == 'minimax' else rollout_eval
        # Minimax: od nejdelších slov (ta jsou snadná); jakmile délka nedoběhne
        # v limitu, kratší délky (empiricky těžší) se už nezkoušejí, kromě velmi
        # malých množin (do 50 tvarů). Rollout: každá délka zvlášť s limitem.
        too_hard = False
        for L, forms in sorted(lex.by_len.items(), reverse=True):
            if guesser == 'minimax' and too_hard and len(forms) > 50:
                skipped.append(L)
                continue
            try:
                e, first[L] = fn(forms, minimax_limit)
                errors.update(e)
            except Timeout:
                skipped.append(L)
                too_hard = True
        skipped.sort()
    else:
        raise ValueError(guesser)
    return {'errors': errors, 'paths': paths, 'first_guess': first, 'skipped': skipped}
