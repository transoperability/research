"""Check 3: is the package's dominating test psi~ = psi + eta * 1_A really level alpha under
i.i.d. mean-zero (and mean-negative) laws, and strictly more powerful under alternatives?

A = permutation orbit of the delta-box around c (each sorted entry within delta of the
sorted entries of c). Laws are discrete i.i.d. on a support containing the witness values,
jittered copies inside the boxes (so A is hit by samples that are not c itself) and extra
random points. Every expectation is an exact rational sum over all multisets.
Random laws + laws chosen by numerical optimisation to make E[psi~] - alpha as large as
possible (then evaluated exactly). Also checks E[alpha*Wealth_max] = alpha exactly
(Proposition 8(b) with equality for mean 0).
"""
import sys, os, random, math, itertools
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zd_rand_core import psi
import numpy as np
from scipy.optimize import minimize

random.seed(20261226)
np.random.seed(20261226)


def multisets(k, n):
    return list(itertools.combinations_with_replacement(range(k), n))


def mult_coef(ms, n):
    from collections import Counter
    c = Counter(ms)
    r = math.factorial(n)
    for v in c.values():
        r //= math.factorial(v)
    return r, c


def setup(alpha, m, z, B, n, delta, extra):
    pad = [F(0)] * (n - 5)
    c = sorted([F(-1), m, m, z, B] + pad)
    y1 = [F(-1), F(-1), z, z, B] + pad
    y2 = [m, m, m, m, B] + pad
    pc, _ = psi(c, alpha); _, a1 = psi(y1, alpha); _, a2 = psi(y2, alpha)
    W1, W2 = a1 - 1, a2 - 1
    cn2 = F((n - 3) * (n - 4), (n - 1) * (n - 2)) if m == 0 else F(1, 6)
    # eta: half of the bound, so that the box version keeps a margin
    bound = math.sqrt(float(cn2 * W1 * W2))
    eta = F(bound / 2).limit_denominator(10 ** 12)
    eta = min(eta, (1 - pc) / 2)
    assert eta > 0 and eta ** 2 <= cn2 * W1 * W2 and pc + eta < 1
    base = sorted(set([F(-1), m, z, B, F(0)] if n > 5 or m == 0 else [F(-1), m, z, B]))
    jit = [m + delta / 2, z - delta / 2, B + delta / 3, F(-1) + delta / 4]
    pts = sorted(set(base + jit + extra))
    return c, eta, pts, W1, W2, pc


def in_A(sample, c, delta):
    s = sorted(sample)
    return all(abs(a - b) < delta for a, b in zip(s, c))


def run(alpha, m, z, B, n, delta, label, n_random=25, n_opt=6):
    extra = [F(random.randint(-90, -10), 100), F(random.randint(1, 40), 10)]
    c, eta, pts, W1, W2, pc = setup(alpha, m, z, B, n, delta, extra)
    k = len(pts)
    MS = multisets(k, n)
    table = []
    for ms in MS:
        sample = [pts[i] for i in ms]
        p, aw = psi(sample, alpha)
        coef, cnt = mult_coef(ms, n)
        table.append((cnt, coef, p, aw, F(1) if in_A(sample, c, delta) else F(0)))
    npA = sum(1 for r in table if r[4] == 1)
    vals = [float(x) for x in pts]

    def exact_E(prob):
        E_psi = E_aw = E_A = F(0)
        for cnt, coef, p, aw, a in table:
            w = F(coef)
            for i, e in cnt.items():
                w *= prob[i] ** e
            E_psi += w * p; E_aw += w * aw; E_A += w * a
        return E_psi, E_aw, E_A

    def to_mean(prob, target):
        mu = sum(pr * v for pr, v in zip(prob, pts))
        if mu > target:   # mix in mass at -1
            lam = (mu - target) / (mu + 1)
            prob = [(1 - lam) * pr for pr in prob]; prob[0] += lam
        elif mu < target:  # mix in mass at the largest point
            lam = (target - mu) / (pts[-1] - mu)
            prob = [(1 - lam) * pr for pr in prob]; prob[-1] += lam
        return prob

    worst = None; aw_ok = True; laws = 0
    cands = []
    for _ in range(n_random):
        raw = [F(random.randint(1, 1000)) for _ in range(k)]
        tot = sum(raw); cands.append([r / tot for r in raw])
    # numerical optimisation of E[psi~] - alpha over mean-zero laws
    Ppsi = np.array([float(r[2]) for r in table]); PA = np.array([float(r[4]) for r in table])
    coefs = np.array([float(r[1]) for r in table])
    expo = np.zeros((len(table), k))
    for j, r in enumerate(table):
        for i, e in r[0].items():
            expo[j, i] = e
    V = np.array(vals)

    def obj(q):
        q = np.clip(q, 1e-15, 1)
        w = coefs * np.exp(expo @ np.log(q))
        return -(w @ Ppsi + float(eta) * (w @ PA))
    for _ in range(n_opt):
        q0 = np.random.dirichlet(np.ones(k))
        res = minimize(obj, q0, method='SLSQP', bounds=[(0, 1)] * k,
                       constraints=[{'type': 'eq', 'fun': lambda q: q.sum() - 1},
                                    {'type': 'eq', 'fun': lambda q: q @ V}],
                       options={'maxiter': 300})
        q = np.clip(res.x, 0, 1)
        qq = [F(float(x)).limit_denominator(10 ** 9) for x in q]
        tot = sum(qq); cands.append([x / tot for x in qq])
    for target in (F(0), F(-1, 10)):
        for prob in cands:
            prob = to_mean(prob, target)
            assert sum(prob) == 1 and min(prob) >= 0 and sum(p * v for p, v in zip(prob, pts)) == target
            E_psi, E_aw, E_A = exact_E(prob)
            if target == 0 and E_aw != alpha:
                aw_ok = False
            if target < 0 and E_aw > alpha:
                aw_ok = False
            slack = alpha - (E_psi + eta * E_A)
            laws += 1
            if worst is None or slack < worst:
                worst = slack
    # alternatives: mean theta > 0
    gains = []
    for theta in (F(1, 100), F(1, 10), pts[-1] / 2):
        prob = to_mean(cands[0], theta)
        assert min(prob) >= 0 and sum(p * v for p, v in zip(prob, pts)) == theta
        E_psi, _, E_A = exact_E(prob)
        gains.append(eta * E_A)
    print(f"{label}: n={n} alpha={float(alpha):.4g} support={k} multisets={len(MS)} in-A={npA} "
          f"eta={float(eta):.3e} laws={laws} min(alpha-E[psi~])={float(worst):.3e} "
          f"{'LEVEL_OK' if worst >= 0 else 'LEVEL_VIOLATED'} E[aW]=alpha(mean0)/<=alpha(mean<0): {aw_ok} "
          f"power gain at theta=0.01,0.1,max/2: {[f'{float(g):.2e}' for g in gains]}")
    return worst >= 0 and aw_ok and all(g > 0 for g in gains)


ok = True
d = F(1, 10 ** 4)
ok &= run(F(1, 20), F(0), F(5, 2), F(39, 2), 5, d, "Regime1 canonical")
ok &= run(F(1, 20), F(0), F(5, 2), F(39, 2), 6, d, "Regime1 canonical")
ok &= run(F(1, 2), F(-9, 50), F(9, 10), F(9, 5), 5, d, "Regime2 canonical")
ok &= run(F(1, 2), F(-9, 50), F(9, 10), F(9, 5), 6, d, "Regime2 canonical")
# alpha = 0.9 point from the regime-2 curve (u = 3/4)
u = F(3, 4)
mq = -12 * u / (10 + 16 * u + 6 * u * u + 17 * u ** 3)
from zd_rand_core import T_bin
cfg = ([F(-1), mq, mq, u * u / 2, u * u], [F(-1), F(-1), u * u / 2, u * u / 2, u * u], [mq] * 4 + [u * u])
al = (max(T_bin(cfg[1]), T_bin(cfg[2])) + T_bin(cfg[0])) / 2
print("regime-2 point u=3/4: T(y1), T(y2), T(c) =", [float(T_bin(x)) for x in (cfg[1], cfg[2], cfg[0])], "alpha =", float(al))
ok &= run(al, mq, u * u / 2, u * u, 5, F(1, 10 ** 5), "Regime2 u=3/4")
print("ALL_LEVEL_CHECKS_PASS" if ok else "SOME_CHECK_FAILED")
