#!/usr/bin/env python3
"""Decide 'does J(n,k) have a dominating set of size <= K?' as a CNF (Sinz sequential counter).
UNSAT => gamma > K ; SAT => gamma <= K (verify the witness with verify_dom.py before quoting).
Usage: johnson_atmost.py n k K out.cnf
"""
import sys
from itertools import combinations


def build_graph(n, k):
    V = [frozenset(c) for c in combinations(range(n), k)]
    N = len(V)
    adj = [[] for _ in range(N)]
    for i in range(N):
        a = V[i]
        for j in range(i + 1, N):
            if len(a & V[j]) == k - 1:
                adj[i].append(j)
                adj[j].append(i)
    return V, adj


class CNF:
    def __init__(self):
        self.n = 0
        self.cl = []

    def new(self):
        self.n += 1
        return self.n

    def add(self, lits):
        self.cl.append(lits)


def at_most_k(cnf, xs, K):
    """Sinz sequential counter: sum(xs) <= K. s[i][j] = 'at least j+1 of x_0..x_i'."""
    n = len(xs)
    if K >= n:
        return
    s = [[cnf.new() for _ in range(K)] for _ in range(n)]
    for i in range(n):
        cnf.add([-xs[i], s[i][0]])
    for i in range(1, n):
        for j in range(K):
            cnf.add([-s[i - 1][j], s[i][j]])                 # monotone (all j, incl j=0)
        for j in range(1, K):
            cnf.add([-xs[i], -s[i - 1][j - 1], s[i][j]])     # count up
        cnf.add([-xs[i], -s[i - 1][K - 1]])                  # already K -> forbid
    for i in range(1, n):
        for j in range(i + 1, K):
            cnf.add([-s[i][j]])                              # cannot have j+1 among i+1 vars


def main():
    n, k, K, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    V, adj = build_graph(n, k)
    N = len(V)
    cnf = CNF()
    x = [cnf.new() for _ in range(N)]
    for v in range(N):
        cnf.add([x[v]] + [x[u] for u in adj[v]])
    at_most_k(cnf, x, K)
    with open(out, "w") as f:
        f.write("p cnf %d %d\n" % (cnf.n, len(cnf.cl)))
        for c in cnf.cl:
            f.write(" ".join(str(l) for l in c) + " 0\n")
    print("J(%d,%d) N=%d K=%d vars=%d clauses=%d -> %s" % (n, k, N, K, cnf.n, len(cnf.cl), out))
    # paper §3: at N=210 and K=10 the unrestricted generator writes 2,310 variables and 4,636 clauses
    if (n, k, K) == (10, 4, 10) and (N, cnf.n, len(cnf.cl)) != (210, 2310, 4636):
        print("AT_MOST_K_MISMATCH N=%d vars=%d clauses=%d" % (N, cnf.n, len(cnf.cl)))
        sys.exit(1)


if __name__ == "__main__":
    main()
