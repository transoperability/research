#!/usr/bin/env python3
"""Second, independently written check of the V07 permanent values (independent, 2026-12-09).

What it does:
  (0) it validates its own rank-3 permanent routine against the permutation
      definition of the permanent on random integer frames of orders 4 to 8;
  (1) it recomputes per(V^T V) for the three witnesses V32_10, V32_20, V27_15
      from the arrays in verify_v07_bapat_sunder_amplified.py, read as data with
      ast (the program itself is never imported or executed here);
  (2) it recomputes the integer inequalities rho(y) > 1032/1000, 1047/1000,
      10046/10000 from the y vectors and the recomputed per(A) plus the values
      y^T F y printed in the paper, so that the published integers are checked
      against independently recomputed permanents.

What it does not do: it does not recompute y^T F_A y itself. F_A is built by the
first program from products of the one-vector-deleted polynomials; a second
implementation of that step is not included in this record, and the paper says so.

usage: python3 -I -B independent_recheck.py [path to verify_v07_bapat_sunder_amplified.py]
"""
import ast
import itertools
import math
import random
import sys
import time

SRC = sys.argv[1] if len(sys.argv) > 1 else "verify_v07_bapat_sunder_amplified.py"
T0 = time.time()


def arrays(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    got = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            nm = node.targets[0].id
            if nm.startswith(("V32", "V27", "w32", "w27")):
                try:
                    got[nm] = ast.literal_eval(node.value)
                except Exception:
                    pass
    return got


def gram(V):
    r, n = len(V), len(V[0])
    return [[sum(V[d][i] * V[d][j] for d in range(r)) for j in range(n)] for i in range(n)]


def per_permutations(M):
    n = len(M)
    tot = 0
    for sig in itertools.permutations(range(n)):
        p = 1
        for i in range(n):
            p *= M[i][sig[i]]
        tot += p
    return tot


def per_rank3(vecs):
    """per(V^T V) = sum_e (e_1! e_2! e_3!) c_e^2, where c_e are the coefficients of
    prod_k (v_k . t). Written here from the multinomial expansion, not from the
    Q_i-product form used by the first program."""
    r = len(vecs)
    n = len(vecs[0])
    C = {(0,) * r: 1}
    for k in range(n):
        col = [vecs[d][k] for d in range(r)]
        nxt = {}
        for exp, val in C.items():
            for d in range(r):
                if col[d]:
                    e2 = list(exp)
                    e2[d] += 1
                    key = tuple(e2)
                    nxt[key] = nxt.get(key, 0) + val * col[d]
        C = nxt
    return sum(math.factorial(e[0]) * math.factorial(e[1]) * math.factorial(e[2]) * c * c
               for e, c in C.items())


def main():
    got = arrays(SRC)
    random.seed(7)
    for n in (4, 5, 6, 7, 8):
        V = [[random.randint(-3, 3) for _ in range(n)] for _ in range(3)]
        bf = per_permutations(gram(V))
        fk = per_rank3(V)
        if bf != fk:
            print("FAIL validation n=" + str(n), bf, fk)
            sys.exit(1)
    print("VALIDATION PASS: rank-3 routine equals the permutation definition at n=4,5,6,7,8 (random frames).")

    published = {
        "V32_10": ("w32_10", 1032, 1000,
                   1042512858333725162463773275877518476086354119033721974958949040600083300656087040000,
                   2573824,
                   2771358383553682709653182961740991442226059367236748572353246850579577406830209107230720000),
        "V32_20": ("w32_20", 1047, 1000,
                   19641767638867535729964133493174831578006348006012615587872601251062305817274507243283379372645416960000,
                   2547712,
                   52421190837905913858486317997956260398773855527589659354755763122214917311603062569659146783925576977612800000),
        "V27_15": ("w27_15", 10046, 10000,
                   5386410962178002712035050115580608410727299056232805380799397869578616832000000,
                   1827576,
                   9889501067176784070034597962009457725681846983068777666320381063911167187170099200000),
    }
    for Vn, (wn, num, den, per_pub, yy_pub, yfy_pub) in published.items():
        V, w = got[Vn], got[wn]
        n = len(V[0])
        perA = per_rank3(V)
        if perA != per_pub:
            print("FAIL per(A) mismatch", Vn)
            sys.exit(1)
        sw = sum(w)
        y = [n * wi - sw for wi in w]
        yy = sum(t * t for t in y)
        yfy = int(yfy_pub)
        if yy != yy_pub:
            print("FAIL ||y||^2 mismatch", Vn)
            sys.exit(1)
        if not yfy * den > num * perA * yy:
            print("FAIL ratio", Vn)
            sys.exit(1)
        excess = (yfy - perA * yy) * 10 ** 12 // (perA * yy) if False else 0
        print("  " + Vn + ": per(A) recomputed = " + str(perA) + " (matches the paper)")
        print("      ||y||^2 = " + str(yy) + ", y^T F y = " + str(yfy) + ", rho(y) = " + str(yfy / (perA * yy)) + " > " + str(num) + "/" + str(den))
    print("INDEPENDENT RECHECK PASSED in %.2f s (python %s)" % (time.time() - T0, sys.version.split()[0]))


if __name__ == "__main__":
    main()
