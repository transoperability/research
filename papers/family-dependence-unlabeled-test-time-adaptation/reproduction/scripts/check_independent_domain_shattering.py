"""Independent exact checker for the domain-shattering note
(target: Dwork, Hu, Shao, arXiv:2506.16704v3).

Usage: python3 -I -B check_independent_domain_shattering.py [--mutation 1|2|3]

Without a flag every check must PASS (exit 0).  Each --mutation N breaks one
hypothesis on purpose; the run must then report FAIL (exit 1).
Exact rational arithmetic (fractions) everywhere except the two logarithm
bounds marked LOG, which only use math.log with a safety margin.
Domains are finite dicts {(x, y): mass}; hypotheses are dicts {x: label}.
"""
import itertools
import math
import sys
from fractions import Fraction as F

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutation" and sys.argv[2] in ("1", "2", "3"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stdout.write("usage: python3 -I -B check_independent_domain_shattering.py [--mutation 1|2|3]\n")
    sys.exit(2)

RESULTS = []


def check(name, ok):
    RESULTS.append((name, bool(ok)))


def err(D, h):
    return sum((m for (x, y), m in D.items() if h[x] != y), F(0))


def marginal(D):
    out = {}
    for (x, _y), m in D.items():
        out[x] = out.get(x, F(0)) + m
    return {x: m for x, m in out.items() if m != 0}


def mix(a, D0, b, D1):
    out = {}
    for D, w in ((D0, a), (D1, b)):
        for k, m in D.items():
            out[k] = out.get(k, F(0)) + w * m
    return {k: m for k, m in out.items() if m != 0}


def negate(D):
    return {(x, 1 - y): m for (x, y), m in D.items()}


def shattered(S, H, tau, alpha):
    for bits in itertools.product((0, 1), repeat=len(S)):
        if not any(all((err(D, h) < tau - alpha) if b else (err(D, h) > tau)
                       for D, b in zip(S, bits)) for h in H):
            return False
    return True


def gdim(G, H, tau, alpha):
    best = 0
    for r in range(1, len(G) + 1):
        if any(shattered(list(S), H, tau, alpha) for S in itertools.combinations(G, r)):
            best = r
        else:
            break
    return best


GRID = [(F(1, 2), F(1, 100)), (F(1, 2), F(1, 4)), (F(1, 2), F(49, 100)),
        (F(3, 10), F(1, 10)), (F(1, 4), F(1, 8)), (F(1, 10), F(9, 100)), (F(2, 5), F(1, 5))]

# ---- A. Paper identities (Theorem 4.4 / Claim 4.5, PDF p.11-12) -------------
for tau, alpha in GRID:
    lam = (tau - alpha) / (1 - tau)
    check("A_lambda_range", F(0) < lam <= 1)
    check("A_claim45_value", lam / (1 + lam) == (tau - alpha) / (1 - alpha)
          == tau - (1 - tau) / (1 - alpha) * alpha)
    check("A_one_minus_lambda", 1 - lam == (1 - 2 * tau + alpha) / (1 - tau) >= alpha / (1 - tau) > 0)
    lam_used = lam + F(1, 1000) if MUT == 1 else lam
    e = tau + F(1, 10 ** 6)                      # an h just above tau on D_i
    check("A_flip_good_only_up_to_lambda_max", lam_used * (1 - e) < tau - alpha)

# ---- B. Claim 1A: point anchor, n = 0, two-hypothesis switching rule --------
# X = {0 (anchor), 1, 2}; H = all h with h(0) = 0; D_1, D_2 identical marginals.
X1 = [0, 1, 2]
H1 = [dict(zip(X1, (0,) + t)) for t in itertools.product((0, 1), repeat=2)]
for tau, alpha in GRID:
    lam = (tau - alpha) / (1 - tau)
    p1 = (tau - alpha) / 2                       # D_1 on x=1: h(1)=0 errs p1, h(1)=1 errs 1-p1
    Da = {(1, 1): p1, (1, 0): 1 - p1}
    D0 = {(0, 0): F(1)}
    G = [Da]
    if not shattered(G, H1, tau, alpha):
        check("B_base_shattered", False)
        continue
    h_all = [h for h in H1 if err(Da, h) < tau - alpha][0]
    h_none = [h for h in H1 if err(Da, h) > tau][0]
    Dp = mix(1 - lam, D0, lam, negate(Da))
    check("B_tv_equals_1_minus_lambda", Dp.get((0, 0), F(0)) == 1 - lam and marginal(Da).get(0) is None)
    check("B_rule_on_Di", err(Da, h_all) < tau - alpha)
    check("B_rule_on_Dprime", err(Dp, h_none) < tau - alpha)
    check("B_rule_on_D0", err(D0, h_all) == 0 and err(D0, h_none) == 0)
    check("B_gdim_extended_still_1", gdim([Da, D0, Dp], H1, tau, alpha) == 1)
    gamma = F(1, 20)
    u = math.ceil(math.log(1 / gamma) / (1 - lam))        # LOG
    check("B_miss_prob_le_gamma", lam ** u <= gamma)

# ---- C. Claim 1B: marginal-matched point-mass family, threshold tau ---------
for d in (1, 2, 3):
    Xd = list(range(d + 1))
    Hd = [dict(zip(Xd, (0,) + t)) for t in itertools.product((0, 1), repeat=d)]
    D0 = {(0, 0): F(1)}
    pairs = []
    for i in range(1, d + 1):
        a = {(i, 0): F(1)}
        if MUT == 2:                                 # paper-style companion: marginal moves
            lam = F(1, 2)
            b = mix(1 - lam, D0, lam, {(i, 1): F(1)})
        else:
            b = {(i, 1): F(1)}
        pairs.append((a, b))
    check("C_marginals_match", all(marginal(a) == marginal(b) for a, b in pairs))
    tau, alpha = F(1, 2), F(1, 4)
    Gm = [D0] + [p for ab in pairs for p in ab]
    check("C_gdim_equals_d", gdim(Gm, Hd, tau, alpha) == d)
    check("C_pair_errors_sum_to_one", all(err(a, h) + err(b, h) == 1 for a, b in pairs for h in Hd))

# The 1B statement and proof both give ln(1/(2 delta))/(8n) (not /(4n)):
# exhibit (gamma, delta, n) meeting the proof's inequality (1-4g)^n <= 2 delta
# with gamma < ln(1/(2 delta))/(4n).   LOG
g, dl, n = F(3, 25), F(7, 50), 2
check("C_constant_4n_not_implied", (1 - 4 * g) ** n <= 2 * dl and dl < F(1, 4) and g < F(1, 8)
      and float(g) * 4 * n < math.log(1 / (2 * float(dl))) - 1e-6)
check("C_constant_8n_implied", float(g) * 8 * n >= math.log(1 / (2 * float(dl))))

# ---- D. Theorem 2: single-marginal fiber -----------------------------------
# (d) majority-vote witness, exact errors.
for k in range(4):
    dm = 2 * k + 1
    pts = list(itertools.product((0, 1), repeat=dm))
    Bk = F(math.comb(2 * k, k), 2 ** (2 * k + 1))
    ok = True
    for sig in itertools.product((1, -1), repeat=dm):
        hx = {x: (1 if sum(s * (1 - 2 * xi) for s, xi in zip(sig, x)) < 0 else 0) for x in pts}
        for i in range(dm):
            e = F(sum(1 for x in pts if hx[x] != x[i]), len(pts))
            ok = ok and e == ((F(1, 2) - Bk) if sig[i] == 1 else (F(1, 2) + Bk))
    check("D_majority_exact_k%d" % k, ok)
    a = Bk * F(99, 100)
    check("D_bound_a_respected_k%d" % k, dm * a * a < 1)
    if dm >= 3:
        r = F(1, 2) - a
        check("D_bound_b_respected_k%d" % k, (dm - 2) * a * a < 4 * r * (1 - r))
# exhaustive fiber check: mu uniform on 4 points, all labels in {0,1/2,1}, H = all 16 maps.
P4 = [0, 1, 2, 3]
H4 = [dict(zip(P4, t)) for t in itertools.product((0, 1), repeat=4)]
FIB = []
for eta in itertools.product((0, 1, 2), repeat=4):
    D = {}
    for x, e in zip(P4, eta):
        if e != 1:
            D[(x, e // 2)] = F(1, 4)
        else:
            D[(x, 0)] = F(1, 8)
            D[(x, 1)] = F(1, 8)
    FIB.append(D)
for tau, alpha in ((F(1, 2), F(1, 8)), (F(1, 2), F(1, 4)), (F(3, 8), F(1, 4))):
    # Precompute exact 16-bit good/bad masks over H4 (deduplicating identical signatures
    # is exact because disjoint good/bad sets prevent two identical domains from both
    # belonging to any shattered subset).
    sig_seen = set()
    masks = []
    lo = tau - alpha
    for D in FIB:
        gm = 0
        bm = 0
        for j, h in enumerate(H4):
            e = err(D, h)
            if e < lo:
                gm |= 1 << j
            elif e > tau:
                bm |= 1 << j
        if gm and bm and (gm, bm) not in sig_seen:
            sig_seen.add((gm, bm))
            masks.append((gm, bm))

    def shat_masks(S):
        m0 = masks[S[0]]
        if len(S) == 1:
            return True
        if len(S) == 2:
            m1 = masks[S[1]]
            return bool((m0[0] & m1[0]) and (m0[0] & m1[1]) and (m0[1] & m1[0]) and (m0[1] & m1[1]))
        # Maintain bitmasks of hypotheses compatible with all sign patterns on S.
        pats = [m0[0], m0[1]]
        for idx in S[1:]:
            gm, bm = masks[idx]
            nxt = []
            for pm in pats:
                a = pm & gm
                if not a:
                    return False
                b = pm & bm
                if not b:
                    return False
                nxt.append(a)
                nxt.append(b)
            pats = nxt
        return True

    # Build shattered subsets level by level (downward closure pruning).
    cur = [(i,) for i in range(len(masks))]
    gd = 1 if cur else 0
    for rr in (2, 3, 4):
        nxt_level = []
        valid = set(cur)
        if rr == 2:
            for i in range(len(masks)):
                for j in range(i + 1, len(masks)):
                    if shat_masks((i, j)):
                        nxt_level.append((i, j))
        else:
            for prev in cur:
                last = prev[-1]
                for k in range(last + 1, len(masks)):
                    cand = prev + (k,)
                    if all((cand[:p] + cand[p + 1:]) in valid for p in range(rr - 1)) and shat_masks(cand):
                        nxt_level.append(cand)
        if nxt_level:
            gd = rr
            cur = nxt_level
        else:
            break
    check("D_fiber_gdim_lt_inv_alpha_sq", gd * alpha * alpha < 1 and gd >= 1)
    c4 = 4 * (tau - alpha) * (1 - tau + alpha)
    check("D_fiber_balanced_slice", all((dd - 1) * alpha * alpha < c4 for dd in range(2, gd + 1, 2)))

# ---- E. Claim 3C: three-region family ---------------------------------------
def build3(d, tau, alpha):
    M = -(-d * alpha.denominator // alpha.numerator)        # ceil(d / alpha)
    eps = min(tau - alpha, alpha / M) / 4
    X = ["x0"] + [p for i in range(d) for p in (("a", i), ("c", i))] + \
        [("b", i, t) for i in range(d) for t in range(M)]
    H = {}
    for E in itertools.product((0, 1), repeat=d):
        h = {x: 0 for x in X}
        for i in range(d):
            for t in range(M):
                h[("b", i, t)] = 0 if E[i] else 1
        H[E] = h
    pA, pB, pC = 2 * (tau - alpha - eps), alpha + 2 * eps, 1 - 2 * tau + alpha
    G = []
    for i in range(d):
        D = {(("a", i), 0): pA / 2, (("a", i), 1): pA / 2, (("c", i), 0): pC}
        for t in range(M):
            D[(("b", i, t), 0)] = pB / M
        G.append(D)
    return X, H, G, M, eps, (pA, pB, pC)


def hat_from(base, comps, d, M):
    h = dict(base)
    for i in range(d):
        tot = [sum(Dj.get((("b", i, t), 0), F(0)) + Dj.get((("b", i, t), 1), F(0)) for Dj in comps)
               for t in range(M)]
        if MUT != 3:
            t0 = tot.index(min(tot))
            if h[("b", i, t0)] == 1:
                h[("b", i, t0)] = 0
    return h


for d, tau, alpha in ((1, F(1, 2), F(1, 4)), (2, F(1, 2), F(1, 4)), (2, F(3, 10), F(1, 10)),
                      (3, F(1, 3), F(1, 6)), (1, F(1, 4), F(1, 8))):
    X, H, G, M, eps, ps = build3(d, tau, alpha)
    Hl = list(H.values())
    check("E_simplex", all(p > 0 for p in ps) and sum(ps) == 1)
    check("E_G_shattered", shattered(G, Hl, tau, alpha))
    empty = H[(0,) * d]
    # several companion families keeping h_empty (tau-alpha)-good
    for seed in range(3):
        comps = []
        for j in range(d):
            Dj = {("x0", 0): F(1, 2)}
            w = [(1 + (seed + j + 2 * i + 3 * t) % 7) for i in range(d) for t in range(M)]
            budget = (tau - alpha) * F(9, 10)
            # mass with label 0 on B (h_empty errs) limited by budget; rest label 1
            keys = [("b", i, t) for i in range(d) for t in range(M)]
            for key, wt in zip(keys, w):
                share = F(wt, sum(w)) / 2
                bad = min(share, budget * F(wt, sum(w)))
                Dj[(key, 0)] = Dj.get((key, 0), F(0)) + bad
                Dj[(key, 1)] = Dj.get((key, 1), F(0)) + share - bad
            Dj = {k: m for k, m in Dj.items() if m}
            comps.append(Dj)
        okc = all(sum(Dj.values()) == 1 and err(Dj, empty) < tau - alpha for Dj in comps)
        hh = hat_from(empty, comps, d, M)
        allD = [{("x0", 0): F(1)}] + G + comps
        check("E_improper_hat_below_tau", okc and all(err(D, hh) < tau for D in allD))
    # the stated 'necessary condition' (h_empty good on all companions) is not necessary:
    # companions on which h_empty is bad but h_{[d]} is good on all of them.
    comps2 = [{(("b", j, 0), 0): F(1)} for j in range(d)]
    full = H[(1,) * d]
    check("E_hempty_not_needed", all(err(Dj, empty) > tau for Dj in comps2)
          and all(err(Dj, full) < tau - alpha for Dj in comps2))
    hh2 = hat_from(full, comps2, d, M)
    check("E_generalised_hat_from_h_F", all(err(D, hh2) < tau for D in [{("x0", 0): F(1)}] + G + comps2))
    # proper lower-bound companion Unif(B_i) x delta_1
    compsP = [{(("b", i, t), 1): F(1, M) for t in range(M)} for i in range(d)]
    check("E_proper_pair_max_gt_tau", all(max(err(G[i], h), err(compsP[i], h)) >= tau + eps
                                          for h in Hl for i in range(d)))
    if d <= 2:
        check("E_gdim_augmented_equals_d",
              gdim([{("x0", 0): F(1)}] + G + compsP, Hl, tau, alpha) == d)

bad = [n for n, ok in RESULTS if not ok]
sys.stdout.write("checks=%d pass=%d fail=%d mutation=%d\n" % (len(RESULTS), len(RESULTS) - len(bad), len(bad), MUT))
for n in sorted(set(bad)):
    sys.stdout.write("FAIL " + n + "\n")
sys.stdout.write("RESULT " + ("PASS" if not bad else "FAIL") + "\n")
sys.exit(0 if not bad else 1)
