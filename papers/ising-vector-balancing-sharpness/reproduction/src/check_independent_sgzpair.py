"""Independent exact checker (Fractions only) for arXiv:2610.18639v2, distribution (1).

Checks:
 A. Lemma 10 (approximate tensorization of variance, constant 1/alpha0) as an exact
    PSD statement on small instances with external fields.
 B. The indicator-covariance consequence Cov(x) <= (1/alpha0) diag(p) on the same instances.
 C. Sharpness: two parallel vectors of squared norm 1-alpha0 give equality in Lemma 10
    for f = s1 - s2, and P f = (1 - alpha0/n) f; disjoint parallel pairs (plus an optional
    zero vector) give an eigenvalue 1 - alpha0/n for every n, so gap(P) = alpha0/n exactly
    (the matching lower bound is Theorem 2 of the paper).
 D. Parallel family: 1/mu(all +) >= R^floor(n^2/4) and the conditional marginal
    mu(s_i=+ | rest +) = 1/(1+R^(n-1)), R = (2-alpha0)/alpha0.
Exit code 0 only if every check passes.
"""
import sys
from fractions import Fraction as F
from itertools import product


def psd(A):
    """Exact semidefinite test by symmetric elimination."""
    n = len(A)
    M = [row[:] for row in A]
    for k in range(n):
        if M[k][k] < 0:
            return False
        if M[k][k] == 0:
            for j in range(k + 1, n):
                if M[k][j] != 0 or M[j][k] != 0:
                    return False
            continue
        p = M[k][k]
        for i in range(k + 1, n):
            if M[i][k] == 0:
                continue
            r = M[i][k] / p
            for j in range(k, n):
                M[i][j] -= r * M[k][j]
    return True


def model(G, lam):
    n = len(G)
    states = list(product((1, -1), repeat=n))
    w = []
    for s in states:
        x = F(1)
        for i in range(n):
            if s[i] == 1:
                x *= lam[i]
            for j in range(i + 1, n):
                x *= 1 - s[i] * s[j] * G[i][j]
        w.append(x)
    Z = sum(w)
    mu = [x / Z for x in w]
    idx = {}
    for k in range(len(states)):
        idx[states[k]] = k
    Ps = []
    for i in range(n):
        Pi = [[F(0)] * len(states) for _ in states]
        for a in range(len(states)):
            t = list(states[a])
            t[i] = -t[i]
            b = idx[tuple(t)]
            Pi[a][a] = mu[a] / (mu[a] + mu[b])
            Pi[a][b] = mu[b] / (mu[a] + mu[b])
        Ps.append(Pi)
    return states, mu, Ps


def alpha0(G):
    return 1 - max(G[i][i] for i in range(len(G)))


def lemma10_matrix(G, lam):
    states, mu, Ps = model(G, lam)
    N = len(states)
    a0 = alpha0(G)
    A = [[F(0)] * N for _ in range(N)]
    for Pi in Ps:
        D = [[(1 if r == c else 0) - Pi[r][c] for c in range(N)] for r in range(N)]
        for r in range(N):
            for c in range(N):
                acc = F(0)
                for k in range(N):
                    if D[k][r] != 0 and D[k][c] != 0:
                        acc += D[k][r] * mu[k] * D[k][c]
                A[r][c] += acc / a0
    for r in range(N):
        for c in range(N):
            A[r][c] -= (mu[r] if r == c else 0) - mu[r] * mu[c]
    return A


def cov_matrix(G, lam):
    states, mu, Ps = model(G, lam)
    n = len(G)
    a0 = alpha0(G)
    m = 2 * n
    X = []
    for s in states:
        X.append([1 if s[i] == (1 if t == 0 else -1) else 0 for i in range(n) for t in range(2)])
    p = [sum(mu[k] * X[k][u] for k in range(len(states))) for u in range(m)]
    B = [[F(0)] * m for _ in range(m)]
    for u in range(m):
        for v in range(m):
            e = sum(mu[k] * X[k][u] * X[k][v] for k in range(len(states)))
            B[u][v] = (p[u] / a0 if u == v else 0) - (e - p[u] * p[v])
    return B


def gram_ok(G):
    n = len(G)
    sym = all(G[i][j] == G[j][i] for i in range(n) for j in range(n))
    return sym and psd(G) and all(0 <= G[i][i] < 1 for i in range(n))


def block_gram(blocks):
    n = sum(len(b) for b in blocks)
    G = [[F(0)] * n for _ in range(n)]
    o = 0
    for b in blocks:
        for i in range(len(b)):
            for j in range(len(b)):
                G[o + i][o + j] = b[i][j]
        o += len(b)
    return G


results = []


def rec(name, ok):
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name)


# A/B: instances (Gram from rational vectors; fields as positive rational tilts)
inst = []
c = F(3, 4)
inst.append(("parallel2", [[c, c], [c, c]], [F(1), F(1)]))
inst.append(("parallel2_field", [[c, c], [c, c]], [F(5), F(1, 3)]))
d = F(4, 5)
inst.append(("parallel3_field", [[d] * 3 for _ in range(3)], [F(2), F(1), F(1, 7)]))
s = F(4, 5)
inst.append(("simplex3_field", [[s if i == j else -s / 2 for j in range(3)] for i in range(3)], [F(3), F(1, 2), F(1)]))
U = [(2, 0), (1, 1), (-1, 2)]
G6 = [[F(U[i][0] * U[j][0] + U[i][1] * U[j][1], 6) for j in range(3)] for i in range(3)]
inst.append(("generic3_field", G6, [F(1, 2), F(3), F(2, 3)]))
V = [(1, 1, 0), (1, -1, 1), (0, 1, 1), (1, 0, -1)]
G4 = [[F(sum(V[i][k] * V[j][k] for k in range(3)), 4) for j in range(4)] for i in range(4)]
inst.append(("generic4_field", G4, [F(2), F(1, 3), F(1), F(5, 2)]))
for name, G, lam in inst:
    rec("gram " + name, gram_ok(G))
    rec("lemma10 psd " + name, psd(lemma10_matrix(G, lam)))
    rec("cov<=diag(p)/a0 " + name, psd(cov_matrix(G, lam)))

# C: sharpness of Lemma 10 / Theorem 2
for a0 in (F(1, 2), F(1, 5), F(1, 10), F(3, 7)):
    q = 1 - a0
    pair = [[q, q], [q, q]]
    zero = [[F(0)]]
    for blocks in ([pair], [pair, zero], [pair, pair], [pair, pair, zero], [pair, pair, pair]):
        G = block_gram(blocks)
        n = len(G)
        states, mu, Ps = model(G, [F(1)] * n)
        N = len(states)
        f = [F(st[0] - st[1]) for st in states]
        Pf = [sum(Ps[i][r][k] * f[k] for i in range(n) for k in range(N)) / n for r in range(N)]
        eig = all(Pf[r] == (1 - a0 / n) * f[r] for r in range(N))
        ef = sum(mu[k] * f[k] for k in range(N))
        var = sum(mu[k] * f[k] * f[k] for k in range(N)) - ef * ef
        dsum = F(0)
        for i in range(n):
            for r in range(N):
                Dif = f[r] - sum(Ps[i][r][k] * f[k] for k in range(N))
                dsum += mu[r] * Dif * Dif
        eq = var == dsum / a0
        rec("sharp n=%d a0=%s eigen(1-a0/n) & lemma10 equality" % (n, a0), eig and eq and alpha0(G) == a0)

# D: parallel family, integer form
for a in (2, 3, 4, 10):
    R = 2 * a - 1
    for n in (4, 5, 6, 9, 12):
        Zr = 0
        for k in range(n + 1):
            b = 1
            for t in range(k):
                b = b * (n - t) // (t + 1)
            Zr += b * R ** (k * (n - k))
        rec("parallel a0=1/%d n=%d 1/mu(+)>=R^floor(n^2/4)" % (a, n), Zr >= R ** ((n * n) // 4))
    q = 1 - F(1, a)
    for n in (3, 4, 5):
        G = [[q] * n for _ in range(n)]
        states, mu, Ps = model(G, [F(1)] * n)
        top = mu[0]
        flip = mu[1]
        rec("parallel a0=1/%d n=%d marginal=1/(1+R^(n-1))" % (a, n), top / (top + flip) == F(1, 1 + R ** (n - 1)))

bad = [r for r in results if not r[1]]
print("CHECKS=%d FAILED=%d" % (len(results), len(bad)))
sys.exit(1 if bad else 0)
