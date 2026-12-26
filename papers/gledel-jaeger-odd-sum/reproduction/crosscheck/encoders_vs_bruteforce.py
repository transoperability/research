#!/usr/bin/env python3
"""Compare both CNF encoders with a brute-force search that uses no symmetry.

For each triple 2 <= a <= b <= c <= 4 other than (4,4,4) (the nine smallest),
the brute force computes f = least size of a resolving set of questions by
trying every set of k distinct questions for k = 1, 2, ...; then each encoder
is built at k = f (must be satisfiable) and at k = f - 1 (must be
unsatisfiable).  The SAT check needs the `python-sat` package; without it the
script prints the brute-force values and says that the SAT part was skipped.
Usage: python3 -B crosscheck/encoders_vs_bruteforce.py [bundle_dir]
"""

import sys
from itertools import combinations, product
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
sys.path.insert(0, str(ROOT))
from encoders import encoding_a, encoding_b  # noqa: E402

TRIPLES = [(a, b, c) for a in range(2, 5) for b in range(a, 5) for c in range(b, 5)
           if (a, b, c) != (4, 4, 4)]


def brute_force_f(dims):
    words = list(product(*(range(d) for d in dims)))
    score = {(q, x): sum(u == v for u, v in zip(q, x)) for q in words for x in words}
    for k in range(1, len(words) + 1):
        for qs in combinations(words, k):
            if len({tuple(score[q, x] for q in qs) for x in words}) == len(words):
                return k


def satisfiable(nvars, clauses):
    from pysat.solvers import Cadical195
    with Cadical195(bootstrap_with=clauses) as solver:
        return solver.solve()


def main():
    try:
        import pysat  # noqa: F401
        have_sat = True
    except ImportError:
        have_sat = False
    bad = 0
    for dims in TRIPLES:
        f = brute_force_f(dims)
        line = f"{dims}: brute-force f = {f}"
        if have_sat:
            for name, build in (("A", encoding_a.build), ("B", encoding_b.cnf)):
                sat_f = satisfiable(*build(*dims, f))
                sat_below = satisfiable(*build(*dims, f - 1)) if f > 1 else False
                ok = sat_f and not sat_below
                bad += not ok
                line += f"; {name}: k={f} {'SAT' if sat_f else 'UNSAT'}, k={f-1} {'SAT' if sat_below else 'UNSAT'}"
        print(line, flush=True)
    if not have_sat:
        print("SKIP: python-sat not installed; SAT comparison not run")
    print("FAIL" if bad else "PASS: both encoders agree with brute force on all nine triples" if have_sat else "PARTIAL")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
