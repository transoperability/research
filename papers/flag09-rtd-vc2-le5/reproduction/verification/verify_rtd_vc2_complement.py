"""Gift verifier for "Recursive teaching in VC dimension two" (record 25325909, v1.0.0).

What it adds over the archive's unified verifier:

  A. The 3-coordinate exhaustive check is run over *every* nonempty subclass of
     {0,1}^3 with VCD <= 2 (254 classes), not only over the 246 classes with
     |C| <= 6.  The seven-concept row |C| = 7 is the row the corollary needs
     (|X| = 3 forces |D| <= 8), and it is currently untested by the archive.

  B. Lemma 4.1 (parity collapse) is re-checked at *set level*: instead of
     testing only the maximal trace {t : t uses <= 2 pair colours}, it quantifies
     over all subsets of the seven nonzero triples.  Same count: 24 colourings
     satisfy condition (2), each admits the canonical trace and no other.

Standard library only, exact integer arithmetic, no floats, no assert.
Exit status 0 and the single line RTD_VC2_COMPLEMENT_OK on success.
"""

import itertools

TRIPLES = [t for t in itertools.product((0, 1), repeat=3) if t != (0, 0, 0)]
PAIR_IDX = ((0, 1), (0, 2), (1, 2))
PATS = ((0, 0), (0, 1), (1, 0), (1, 1))
CANON = frozenset(((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)))


def proj(t, pair):
    a, b = PAIR_IDX[pair]
    return (t[a], t[b])


def trace_size(rows, S):
    return len({tuple((x >> k) & 1 for k in S) for x in rows})


def p3(rows):
    return max(trace_size(rows, S) for S in itertools.combinations(range(3), 3))


def teaches(rows, c, S):
    m = tuple((c >> k) & 1 for k in S)
    return all(tuple((d >> k) & 1 for k in S) != m for d in rows if d != c)


def ts_min(rows):
    best = 3
    for c in rows:
        for k in range(0, 3):
            if any(teaches(rows, c, S) for S in itertools.combinations(range(3), k)):
                best = min(best, k)
                break
    return best


def check_exhaustive_n3():
    """254 classes: every nonempty subclass of {0,1}^3 with VCD <= 2."""
    checked = 0
    max_ts = -1
    argmax = None
    for r in range(1, 9):
        for rows in itertools.combinations(range(8), r):
            if p3(rows) > 7:
                continue
            checked += 1
            t = ts_min(rows)
            if t > max_ts:
                max_ts, argmax = t, rows
    if checked != 254:
        raise ValueError("expected 254 VCD<=2 classes, got %d" % checked)
    if max_ts != 2:
        raise ValueError("max TS_min over VCD<=2 classes on 3 coordinates is %d" % max_ts)
    attained = 0
    for r in range(1, 9):
        for rows in itertools.combinations(range(8), r):
            if p3(rows) <= 7 and ts_min(rows) == 2:
                attained += 1
    return "exhaustive_vcd2_n3=%d/%d max_ts=%d n_attaining=%d e.g.=%s" % (
        checked, 254, max_ts, attained, list(argmax))


def cond2(col):
    for i in (1, 2, 3, 4):
        for pr in range(3):
            for p in PATS:
                if col[pr][p] == i:
                    continue
                ok = False
                for t in TRIPLES:
                    if proj(t, pr) != p:
                        continue
                    if any(col[q][proj(t, q)] == i for q in range(3)):
                        continue
                    ok = True
                    break
                if not ok:
                    return False
    return True


def check_parity_set_level():
    survivors = 0
    traces = set()
    perms = list(itertools.permutations((1, 2, 3, 4)))
    for a in perms:
        for b in perms:
            for c in perms:
                col = [{PATS[j]: a[j] for j in range(4)},
                       {PATS[j]: b[j] for j in range(4)},
                       {PATS[j]: c[j] for j in range(4)}]
                if not cond2(col):
                    continue
                survivors += 1
                good = []
                for r in range(0, 8):
                    for tau in itertools.combinations(TRIPLES, r):
                        if any(len({proj(t, q) for t in tau}) != 4 for q in range(3)):
                            continue
                        if any(len({col[q][proj(t, q)] for q in range(3)}) > 2 for t in tau):
                            continue
                        good.append(frozenset(tau))
                if not good:
                    raise ValueError("surviving colouring with no admissible trace")
                traces.update(good)
                if any(t != CANON for t in good):
                    raise ValueError("non-canonical trace admitted")
    if survivors != 24 or traces != {CANON}:
        raise ValueError("set-level parity count mismatch: %d / %d traces"
                         % (survivors, len(traces)))
    return "parity_set_level=(surviving=24,violations=0,traces=1)"


def main():
    a = check_exhaustive_n3()
    b = check_parity_set_level()
    print("RTD_VC2_COMPLEMENT_OK")
    print("  " + a)
    print("  " + b)


main()
