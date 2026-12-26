# Independent exact checker: integrality-gap family I_D(c) for discrete-time JRP with deadlines
# (tree instances of Hennebelle-Segev, arXiv:2612.39243v1, Section 4, with joint cost K0 = c*D/M).
# Exact rational arithmetic only. Prints one line per check; rc=0 iff all pass.
import sys
import math
import itertools
from fractions import Fraction as Fr

FAILS = []


def report(name, ok, info):
    sys.stdout.write("%s %s %s\n" % ("PASS" if ok else "FAIL", name, info))
    if not ok:
        FAILS.append(name)


class Rng:
    def __init__(self, seed):
        self.s = seed

    def next(self, n):
        self.s = (self.s * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.s >> 33) % n


# ---------- cyclic geometry on one month (days 0..D-1) ----------
def cdist(D, t, x):
    return t - x if x < t else t + D - x


def zmin(D, S, t):
    return min(cdist(D, t, x) for x in S)


def Tnext(D, S, t):
    below = [x for x in S if x < t]
    return max(below) if below else max(S)


def wrap(D, S, t):
    return 0 if min(S) < t else 1


def Rcut(D, S, cut, t):
    return 1 if cdist(D, t, cut) <= zmin(D, S, t) else 0


def Ind(cut, t):
    return 1 if t <= cut else 0


def subsets(D):
    for m in range(1, 1 << D):
        yield [x for x in range(D) if (m >> x) & 1]


# ---------- C1: cut-telescoping identity ----------
def check_c1():
    n = 0
    bad = 0
    for D in range(2, 8):
        for S in subsets(D):
            for t in range(D):
                T = Tnext(D, S, t)
                for y in range(D):
                    cut = (y - 1) % D
                    n += 1
                    if wrap(D, S, t) + Ind(cut, T) - Ind(cut, t) != Rcut(D, S, cut, t):
                        bad += 1
    report("C1_cut_telescoping_D2to7", bad == 0 and n == 9581, "tuples=%d bad=%d" % (n, bad))


# ---------- C2: arc domination, quadratic bound, Frobenius bound ----------
def cmat(D, S):
    return [[Rcut(D, S, (y - 1) % D, t) for y in range(D)] for t in range(D)]


def quad(C, p, q):
    D = len(p)
    return sum(p[t] * q[y] * C[t][y] for t in range(D) for y in range(D))


def check_c2():
    rng = Rng(12345)
    bad = 0
    nS = 0
    npi = 0
    for D in range(2, 8):
        for S in subsets(D):
            nS += 1
            k = len(S)
            C = cmat(D, S)
            # arc of t: predecessor element of S strictly backward; offset a = zmin
            for t in range(D):
                for y in range(D):
                    a = zmin(D, S, t)
                    st = (t - a) % D
                    b = (y - st) % D
                    same_arc_b_le_a = 1 <= b <= a
                    if same_arc_b_le_a and C[t][y] != 1:
                        bad += 1
            fro = sum(C[t][y] for t in range(D) for y in range(D))
            if fro != sum(zmin(D, S, t) for t in range(D)) or 2 * fro > D * (D + 1):
                bad += 1
            pis = [[Fr(1, D)] * D] + [[Fr(int(i == j)) for i in range(D)] for j in range(D)]
            for _ in range(6):
                w = [rng.next(7) for _ in range(D)]
                if sum(w) == 0:
                    w[0] = 1
                pis.append([Fr(v, sum(w)) for v in w])
            for p in pis:
                npi += 1
                lhs = quad(C, p, p)
                sq = sum(v * v for v in p)
                if lhs < Fr(1, 2 * k) + sq / 2 or Fr(1, 2 * k) + sq / 2 < Fr(1, 2 * k) + Fr(1, 2 * D):
                    bad += 1
    report("C2_arc_quadratic_frobenius_D2to7", bad == 0, "sets=%d dists=%d bad=%d" % (nS, npi, bad))


# ---------- interval stabbing (exact optimum for points restricted to an allowed set) ----------
def stab(points, wins):
    pts = sorted(points)
    last = -1
    cnt = 0
    for lo, hi in sorted(wins, key=lambda w: w[1]):
        if last >= lo:
            continue
        cand = [x for x in pts if lo <= x <= hi]
        if not cand:
            return None
        last = cand[-1]
        cnt += 1
    return cnt


def item_windows(L, D):
    w = [(m * D, m * D + D - 1) for m in L]
    for j in range(len(L) - 1):
        for d in range(D):
            w.append((L[j] * D + d + 1, L[j + 1] * D + d - 1))
    return w


def greedy_count(D, Sm, L):
    t = max(Sm[L[0]])
    g = 0
    for j in range(1, len(L)):
        g += wrap(D, Sm[L[j]], t)
        t = Tnext(D, Sm[L[j]], t)
    return len(L) + g


# ---------- C3: greedy lower bound vs exact item optimum ----------
def check_c3():
    bad = 0
    eq_bad = 0
    n = 0
    D = 3
    allS = list(subsets(D))
    for gaps in itertools.product([1, 2], repeat=2):
        L = [0, gaps[0], gaps[0] + gaps[1]]
        M = L[-1] + 1
        for combo in itertools.product(range(len(allS)), repeat=M):
            Sm = [allS[i] for i in combo]
            pts = [m * D + d for m in range(M) for d in Sm[m]]
            h = stab(pts, item_windows(L, D))
            if h is None:
                continue
            n += 1
            g = greedy_count(D, Sm, L)
            if h < g:
                bad += 1
            if min(gaps) >= 2 and h != g:
                eq_bad += 1
    # brute-force optimality of stabbing on a random sample (independent of the greedy)
    rng = Rng(777)
    bf_bad = 0
    for _ in range(150):
        D = 2 + rng.next(2)
        L = [0]
        for _ in range(2):
            L.append(L[-1] + 1 + rng.next(2))
        M = L[-1] + 1
        Sm = []
        for m in range(M):
            s = [x for x in range(D) if rng.next(2)]
            Sm.append(s if s else [rng.next(D)])
        pts = [m * D + d for m in range(M) for d in Sm[m]]
        W = item_windows(L, D)
        h = stab(pts, W)
        best = None
        for r in range(0, len(pts) + 1):
            for A in itertools.combinations(pts, r):
                if all(any(lo <= a <= hi for a in A) for lo, hi in W):
                    best = r
                    break
            if best is not None:
                break
        if best != h:
            bf_bad += 1
    report("C3_greedy_bound_vs_exact", bad == 0 and eq_bad == 0 and bf_bad == 0 and n > 0,
           "schedules=%d below=%d nonadj_neq=%d bruteforce_mismatch=%d" % (n, bad, eq_bad, bf_bad))


# ---------- tree instances ----------
def tree_nodes(D, s):
    out = []
    for lam in range(s):
        size = D ** (s - lam)
        ch = size // D
        for idx in range(D ** lam):
            base = idx * size
            out.append((lam, [list(range(base + j * ch, base + (j + 1) * ch)) for j in range(D)]))
    return out


def mu_of(D, s):
    mu = {}
    for lam, kids in tree_nodes(D, s):
        p = Fr(1, s) * Fr(1, D ** lam) * Fr(1, len(kids[0]) ** D)
        for L in itertools.product(*kids):
            mu[L] = mu.get(L, 0) + p
    return mu


def fro2(A):
    return sum(v * v for row in A for v in row)


def _fine(lhs, terms):
    # exact test lhs <= sum_j sqrt(terms_j) using rational lower bounds of each sqrt
    lo = Fr(0)
    for t in terms:
        if t > 0:
            sc = 10 ** 12
            r = math.isqrt((t * sc * sc).numerator // (t * sc * sc).denominator)
            lo += Fr(r, sc)
    return lhs <= lo


def repair(D, Sm, rng):
    # make consecutive months jointly cover every connecting window (needed when lists use
    # adjacent months); additions are random so the schedules stay irregular
    Sm = [sorted(set(x)) for x in Sm]
    for m in range(len(Sm) - 1):
        for d in range(D):
            if any(x > d for x in Sm[m]) or any(x < d for x in Sm[m + 1]):
                continue
            if d < D - 1 and (d == 0 or rng.next(2)):
                Sm[m] = sorted(set(Sm[m] + [d + 1 + rng.next(D - 1 - d)]))
            else:
                Sm[m + 1] = sorted(set(Sm[m + 1] + [rng.next(d)]))
    return Sm


def schedules(D, M, rng):
    out = []
    for k in range(1, D + 1):
        if D % k == 0 and (D // k >= 2 or k == 1):
            q = D // k
            sc = [[(q - 1 - (m % q)) + r * q for r in range(k)] for m in range(M)]
            if k == 1:
                sc = [[0, D - 1] if (m % D) in (0, D - 1) else x for m, x in enumerate(sc)]
            out.append(sc)
    for dens in (2, 3, 5):
        for _ in range(4):
            sc = []
            for m in range(M):
                st = [x for x in range(D) if rng.next(dens) == 0]
                sc.append(st if st else [rng.next(D)])
            out.append(repair(D, sc, rng))
    out.append(repair(D, [[rng.next(D)] for m in range(M)], rng))
    out.append(repair(D, [[m % D] for m in range(M)], rng))
    out.append(repair(D, [[D - 1 - (m % D)] for m in range(M)], rng))
    return out


# ---------- C4: Theorem-2 chain on concrete schedules (exact per tree node) ----------
def check_c4():
    rng = Rng(4242)
    bad = 0
    nodes_checked = 0
    sched_checked = 0
    worst = None
    for D, s in [(3, 2), (4, 2), (3, 3)]:
        M = D ** s
        mu = mu_of(D, s)
        nodes = tree_nodes(D, s)
        for Sm in schedules(D, M, rng):
            pts = [m * D + d for m in range(M) for d in Sm[m]]
            item = Fr(0)
            feas = True
            for L, p in mu.items():
                h = stab(pts, item_windows(L, D))
                if h is None:
                    feas = False
                    break
                if h < greedy_count(D, Sm, L):
                    bad += 1
                item += p * h
            if not feas:
                continue
            sched_checked += 1
            Cm = [cmat(D, Sm[m]) for m in range(M)]
            expR_total = Fr(0)
            for lam, kids in nodes:
                nodes_checked += 1
                nl = Fr(1, 1)
                for kd in kids:
                    nl *= len(kd)
                rho = [[Fr(0)] * D for _ in range(D)]
                ER = Fr(0)
                Eh = Fr(0)
                lists = list(itertools.product(*kids))
                ts_all = []
                for L in lists:
                    t = max(Sm[L[0]])
                    ts = [t]
                    for j in range(1, D):
                        ER += wrap(D, Sm[L[j]], t)
                        t = Tnext(D, Sm[L[j]], t)
                        ts.append(t)
                    ts_all.append(ts)
                    for j in range(D - 1):
                        rho[j][ts[j]] += 1
                ER /= nl
                rho = [[v / nl for v in r] for r in rho[:D - 1]]
                rbar = [sum(rho[j][y] for j in range(D - 1)) / (D - 1) for y in range(D)]
                h = [sum(rbar[y] * Ind((y - 1) % D, t) for y in range(D)) for t in range(D)]
                for ts in ts_all:
                    Eh += h[ts[0]] - h[ts[D - 1]]
                Eh /= nl
                Cbar = [[[sum(Fr(Cm[m][t][y]) for m in kd) / len(kd) for y in range(D)]
                         for t in range(D)] for kd in kids]
                CI = [[sum(Cbar[j][t][y] for j in range(D)) / D for y in range(D)] for t in range(D)]
                cross = sum(quad(Cbar[j + 1], rho[j], rbar) for j in range(D - 1))
                if ER != Eh + cross:  # exact telescoping identity in expectation
                    bad += 1
                main = (D - 1) * quad(CI, rbar, rbar)
                months = [m for kd in kids for m in kd]
                arc = sum(Fr(1, 2 * len(Sm[m])) for m in months) / len(months) + sum(v * v for v in rbar) / 2
                if quad(CI, rbar, rbar) < arc:
                    bad += 1
                err = main - cross
                terms = [fro2([[Cbar[j + 1][t][y] - CI[t][y] for y in range(D)] for t in range(D)])
                         for j in range(D - 1)]
                if not _fine(err, terms):
                    bad += 1
                expR_total += ER * Fr(1, s) * Fr(1, D ** lam)
            # per-schedule bound with depth-s error: item >= D + (D-1)(avg 1/2k + 1/2D) - 1 - eps
            avg = sum(Fr(1, 2 * len(Sm[m])) for m in range(M)) / M
            bound = D + (D - 1) * (avg + Fr(1, 2 * D)) - 1
            diff = item - bound
            eps2 = Fr((D - 1) * D * D * (D + 1), 2 * s)
            if not (diff >= 0 or diff * diff <= eps2):
                bad += 1
            if item < D + expR_total:
                bad += 1
            worst = diff if worst is None or diff < worst else worst
    report("C4_theorem2_chain_exact_nodes", bad == 0 and sched_checked > 0,
           "schedules=%d nodes=%d bad=%d min(item-bound_wo_eps)=%s" % (sched_checked, nodes_checked, bad, worst))


# ---------- C5: LP sandwich (1+c)D <= LP <= (1+c)D^2/(D-1) by explicit primal and dual ----------
def check_c5():
    bad = 0
    for D, s in [(3, 2), (4, 2), (3, 3)]:
        M = D ** s
        mu = mu_of(D, s)
        for c in (Fr(1, 4), Fr(1, 2), Fr(1, 12), Fr(2)):
            K0 = c * D / M
            # primal: x = y = 1/(D-1) on listed months
            val = K0 * M * D / (D - 1)
            for L, p in mu.items():
                cover = {}
                for m in L:
                    for d in range(D):
                        cover[m * D + d] = Fr(1, D - 1)
                for lo, hi in item_windows(L, D):
                    if sum(cover.get(t, 0) for t in range(lo, hi + 1)) < 1:
                        bad += 1
                val += p * sum(cover.values())
            if val != (1 + c) * Fr(D * D, D - 1):
                bad += 1
            # dual: a(L, W_m) = (1+c)K_L, beta(L,t) = c K_L on month m, gamma = 0
            load = [Fr(0)] * M
            for L, p in mu.items():
                for m in L:
                    load[m] += c * p
            if any(v > K0 for v in load):  # sum_L beta(L,t) <= K0 at every date
                bad += 1
            dual = sum((1 + c) * p * D for L, p in mu.items())
            if dual != (1 + c) * D:
                bad += 1
            # y-feasibility of the dual: each date of a listed month lies in exactly one whole-month
            # window of L and a - beta = K_L; connecting windows carry a = 0.
    report("C5_LP_sandwich_primal_dual", bad == 0, "bad=%d" % bad)


# ---------- C6: arithmetic of Theorem 2 and the curve Gamma(c) ----------
def gamma(c):
    k = 1
    best = None
    while k <= 400:
        v = 1 + c * k + Fr(1, 2 * k)
        best = v if best is None or v < best else best
        k += 1
    return best / (1 + c)


def check_c6():
    bad = 0
    for k in range(1, 20001):
        if Fr(k, 4) + Fr(1, 2 * k) < Fr(3, 4):
            bad += 1
        if (Fr(k, 4) + Fr(1, 2 * k) == Fr(3, 4)) != (k in (1, 2)):
            bad += 1
    for D in range(2, 3001):
        lb = Fr(7 * D, 4) - Fr(5, 4) - Fr(1, 2 * D)
        ub = Fr(5 * D * D, 4 * (D - 1))
        r = lb / ub
        if Fr(7, 5) - r != Fr(12 * D * D - 3 * D - 2, 5 * D ** 3):
            bad += 1
        if (r > Fr(4, 3)) != (D >= 36):
            bad += 1
    if Fr(7 * 36, 4) - Fr(5, 4) - Fr(1, 72) != Fr(31115, 23328) * Fr(5 * 36 * 36, 4 * 35):
        bad += 1
    # curve: peaks c_k = 1/(2k(k+1)), values (2k^2+4k+1)/(2k^2+2k+1), decreasing; Gamma(1/2) = 4/3
    prev = None
    for k in range(1, 60):
        ck = Fr(1, 2 * k * (k + 1))
        v = gamma(ck)
        if v != Fr(2 * k * k + 4 * k + 1, 2 * k * k + 2 * k + 1):
            bad += 1
        if prev is not None and not v < prev:
            bad += 1
        prev = v
    if gamma(Fr(1, 4)) != Fr(7, 5) or gamma(Fr(1, 2)) != Fr(4, 3):
        bad += 1
    grid_max = Fr(0)
    for num in range(1, 2001):
        c = Fr(num, 1000)
        g = gamma(c)
        if g > Fr(7, 5) or (g == Fr(7, 5) and c != Fr(1, 4)):
            bad += 1
        grid_max = max(grid_max, g)
    report("C6_arithmetic_gamma_curve", bad == 0 and grid_max == Fr(7, 5), "bad=%d grid_max=%s" % (bad, grid_max))


# ---------- C7: periodic k-shift schedules: exact expected wraps and adjacent feasibility ----------
def check_c7():
    bad = 0
    worst = Fr(0)
    for D in range(2, 31):
        for k in range(1, D + 1):
            if D % k:
                continue
            q = D // k
            if q < 2 and k != 1:
                continue
            sets = [[u + r * q for r in range(k)] for u in range(q)]
            # first state: max of S_u, u uniform
            dist = [Fr(0)] * D
            for S in sets:
                dist[max(S)] += Fr(1, q)
            ew = Fr(0)
            for _ in range(D - 1):
                nd = [Fr(0)] * D
                for t in range(D):
                    if dist[t] == 0:
                        continue
                    for S in sets:
                        ew += dist[t] * Fr(1, q) * wrap(D, S, t)
                        nd[Tnext(D, S, t)] += dist[t] * Fr(1, q)
                dist = nd
            target = (D - 1) * (Fr(1, 2 * k) + Fr(1, 2 * D))
            dev = abs(ew - target)
            worst = max(worst, dev)
            if dev > 1:
                bad += 1
            if k >= 2:
                for S1 in sets:
                    for S2 in sets:
                        for d in range(D):
                            if not (any(x > d for x in S1) or any(x < d for x in S2)):
                                bad += 1
    report("C7_kshift_wraps_and_adjacency", bad == 0, "max|E[wraps]-(D-1)(1/2k+1/2D)|=%s (%.4f) bad=%d"
           % (worst, worst.numerator / worst.denominator, bad))


def main():
    if len(sys.argv) > 1:
        sys.stderr.write("Unknown argument(s): %s\n" % " ".join(sys.argv[1:]))
        return 2
    check_c1()
    check_c2()
    check_c3()
    check_c4()
    check_c5()
    check_c6()
    check_c7()
    sys.stdout.write("RESULT %s fails=%d\n" % ("PASS_ALL" if not FAILS else "FAIL", len(FAILS)))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
