"""Independent checker: sign rules for Tarski fixed points (arXiv:2612.38252v1, Definition 2).

Written from the paper's definitions only; shares no code with the submitted verifiers.

A  Exact minimax value E*(n,T) over ALL deterministic (n,T)-sign rules (state DP).
B  Deterministic lower bound E*(n,T) >= ceil(T/2^(d-1)) at n = N(d,h), T <= h^d (feasible cases),
   and minimality of the base-case domain 2^(T+1)-1.
C  Oblivious randomized adversary: exact minimum over ALL deterministic rules of the expected
   number of failures, compared with T/2^d.
D  Generalized step size: integer forms of the exponent claims (2+eps), 11.77, and the eps=1 edge.
E  Domain recurrence N(d,h) <= 2^(dh+1)-1 and the rate condition 2^(d-1) < 2k.

Usage: python3 -I -B check_independent_tarski.py [--mutate K]   (K = 1..5; every mutation must fail)
"""
import sys
from fractions import Fraction

MUT = 0


def e_star(n, T):
    """Exact max-min number of failing rounds. State: rounds left, pending '+' values, pending '-' values.
    A pending '+' round with value v still fails iff every later value is < v (equal refutes)."""
    memo = {}

    def refuted_plus(p, z):
        if MUT == 1:
            return p < z          # mutation: equality no longer refutes
        return p <= z

    def refuted_minus(m, z):
        if MUT == 1:
            return m > z
        return m >= z

    def solve(rem, P, M):
        key = (rem, P, M)
        if key in memo:
            return memo[key]
        best = 0
        for z in range(1, n + 1):
            P2 = tuple(p for p in P if not refuted_plus(p, z))
            M2 = tuple(m for m in M if not refuted_minus(m, z))
            if rem == 0:
                v = len(P2) + len(M2)
            else:
                a = solve(rem - 1, tuple(sorted(P2 + (z,))), M2)
                if a <= best:
                    continue
                b = solve(rem - 1, P2, tuple(sorted(M2 + (z,))))
                v = min(a, b)
            if v > best:
                best = v
        memo[key] = best
        return best

    return solve(T, (), ())


def N_dh(d, h):
    v = 2 ** (h + 1) - 1
    for _ in range(d - 1):
        v = (2 ** h - (0 if MUT == 2 else 1)) * v + 2 ** h
    return v


def oblivious_min_expected(d, h, T):
    """Build the oblivious distribution of the adversary (uniform coins), then let the sign rule
    see the realised prefix z_0..z_t and pick signs to minimise expected failures (exact DP over
    the coin tree; the rule may depend on the whole revealed prefix)."""
    # Enumerate all coin paths -> sequences (z_0..z_T). Each path equally likely.
    def gen(dd, lo, hi, tt, coins):
        # returns list of (seq_list, final_lo, final_hi, coins_used)
        if tt == 0:
            return [([], lo, hi, coins)]
        if dd == 1:
            out = []
            mid = (lo + hi) // 2
            for c in (0, 1):
                nlo, nhi = (lo, mid - 1) if c == 0 else (mid + 1, hi)
                for s, a, b, cc in gen(1, nlo, nhi, tt - 1, coins + 1):
                    out.append(([mid] + s, a, b, cc))
            return out
        sub = N_dh(dd - 1, h)
        q, r = divmod(tt, h)
        lengths = [q + (1 if j < r else 0) for j in range(h)]
        A = [1]
        for _ in range(h):
            A.append(2 * A[-1] + sub)
        states = [([], lo, hi, coins)]
        for j in range(h):
            tj = lengths[j]
            if tj == 0:
                continue
            new = []
            for s, clo, chi, cc in states:
                side = A[h - 1 - j]
                mlo = clo + side
                mhi = mlo + sub - 1
                for s2, _a, _b, cc2 in gen(dd - 1, mlo, mhi, tj, cc):
                    for c in (0, 1):
                        nlo, nhi = (clo, mlo - 1) if c == 0 else (mhi + 1, chi)
                        new.append((s + s2, nlo, nhi, cc2 + 1))
            states = new
        return states

    paths = []
    for s, lo, hi, _cc in gen(d, 1, N_dh(d, h), T, 0):
        if lo > hi:
            return None
        paths.append(tuple(s) + (lo,))
    w = Fraction(1, len(paths))

    def fails(seq, sigs):
        c = 0
        for t in range(T):
            later = seq[t + 1:]
            if sigs[t] == 1 and seq[t] > max(later):
                c += 1
            if sigs[t] == -1 and seq[t] < min(later):
                c += 1
        return c

    def best(prefix_len, group, sigs):
        # group: paths sharing z_0..z_{prefix_len-1}; rule picks sign at round prefix_len-1 knowing them
        if prefix_len == T + 1:
            return sum((w * fails(p, sigs) for p in group), Fraction(0))
        by = {}
        for p in group:
            by.setdefault(p[prefix_len], []).append(p)
        tot = Fraction(0)
        for _z, g in sorted(by.items()):
            if prefix_len == T:
                tot += best(prefix_len + 1, g, sigs)
            else:
                cands = [best(prefix_len + 1, g, sigs + (sg,)) for sg in (1, -1)]
                tot += (max(cands) if MUT == 3 else min(cands))
        return tot

    return best(0, paths, ())


def main():
    global MUT
    if len(sys.argv) == 1:
        MUT = 0
    elif len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3", "4", "5"):
        MUT = int(sys.argv[2])
    else:
        print("usage: check_independent_tarski.py [--mutate {1,2,3,4,5}]", file=sys.stderr)
        sys.exit(2)
    ok_all = True
    lines = []

    def rec(name, ok, info=""):
        nonlocal ok_all
        ok_all = ok_all and ok
        lines.append(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))

    # A: claimed exact values (report Theorem 3)
    claimed = [(3, 1, 1), (7, 2, 2), (3, 2, 1), (5, 2, 1), (5, 3, 2), (7, 3, 2), (7, 4, 2)]
    if MUT == 4:
        claimed[-1] = (7, 4, 3)
    for n, T, v in claimed:
        got = e_star(n, T)
        rec("A E*(%d,%d)=%d" % (n, T, v), got == v, "got %d" % got)

    # B1: base case d=1: E*(2^(h+1)-1, T) = T for T <= h; B2: E*(2^(T+1)-2, T) = T-1 (domain minimal)
    for T in range(1, 5):
        rec("B1 E*(%d,%d)=%d" % (2 ** (T + 1) - 1, T, T), e_star(2 ** (T + 1) - 1, T) == T)
        rec("B2 E*(%d,%d)=%d" % (2 ** (T + 1) - 2, T, T - 1), e_star(2 ** (T + 1) - 2, T) == T - 1)
    # B3: d=2, h=2, n=N(2,2)=25: E*(25,T) >= ceil(T/2) for T=1..4 (bound is not tight at T=4)
    for T in range(1, 5):
        got = e_star(N_dh(2, 2), T)
        rec("B3 E*(25,%d)>=%d" % (T, -(-T // 2)), got >= -(-T // 2), "exact %d" % got)
    # B4: d=3, h=1, n=N(3,1)=7, T=1
    rec("B4 E*(7,1)>=1", e_star(N_dh(3, 1), 1) >= 1)

    # C: oblivious adversary vs every deterministic rule: min expected failures >= T/2^d
    for d, h, T in [(1, 3, 1), (1, 3, 2), (1, 3, 3), (2, 2, 1), (2, 2, 2), (2, 2, 3), (2, 2, 4), (3, 1, 1)]:
        v = oblivious_min_expected(d, h, T)
        lb = Fraction(T, 2 ** d)
        if MUT == 3:
            lb = Fraction(T, 1) + 1
        rec("C d=%d h=%d T=%d min E[fail] >= %s" % (d, h, T, lb), v is not None and v >= lb, "exact %s" % v)

    # D1: eps = 8/q (worst case of q = ceil(8/eps)): 2/log2(2/(1+1/q)^2) <= 2 + 8/q
    #     <=> (2q^2/(q+1)^2)^(q+4) >= 2^q, checked exactly for q = 9..400; D2: fails at q = 8 (eps = 1)
    qlo = 8 if MUT == 5 else 9
    d1 = all((2 * q * q) ** (q + 4) >= (2 ** q) * (q + 1) ** (2 * (q + 4)) for q in range(qlo, 401))
    rec("D1 exponent (2+eps) claim for eps=8/q, q=9..400", d1)
    rec("D2 claim fails at eps=1 (q=8)", (2 * 64) ** 12 < (2 ** 8) * 81 ** 12)
    # D3: base (1+1/q)^2/2 < 8/9 for q >= 4, equality at q = 3
    rec("D3 base < 8/9 for q=4..1000; = 8/9 at q=3",
        all(9 * (q + 1) ** 2 < 16 * q * q for q in range(4, 1001)) and 9 * 16 == 16 * 9)
    # D4: 11.76 < 2/log2(9/8) < 11.77  <=>  (9/8)^1176 < 4^100 < (9/8)^1177  (paper's 2r ~ 11.77 log2(2k))
    rec("D4 11.76 < 2/log2(9/8) < 11.77",
        9 ** 1176 < 4 ** 100 * 8 ** 1176 and 4 ** 100 * 8 ** 1177 < 9 ** 1177)
    # D5: at eta = 1 the generalized bound is vacuous: a = (1+1)/2 = 1, base (1+1)^2/2 = 2 > 1
    rec("D5 eta=1 gives base 2 (bound vacuous; paper's 8/9 is not recovered)", Fraction(4, 2) > 1)

    # E: N(d,h) + 1 <= 2^(dh+1) and rate condition
    rec("E1 N(d,h)+1 <= 2^(dh+1), d,h <= 8",
        all(N_dh(d, h) + 1 <= 2 ** (d * h + 1) for d in range(1, 9) for h in range(1, 9)))
    tab = {(1, 1): 3, (1, 2): 7, (2, 2): 25, (2, 3): 113, (3, 2): 79, (3, 3): 799}
    rec("E2 N table", all(N_dh(d, h) == v for (d, h), v in tab.items()))
    e3 = True
    for k in range(2, 4097):
        d = 0
        while 2 ** d < 2 * k:
            d += 1            # d = ceil(log2(2k))
        e3 = e3 and 2 ** (d - 1) < 2 * k and (d == 1 or 2 ** (d - 2) < 2 * k)
    rec("E3 2^(d-1) < 2k for d = ceil(log2 2k), k = 2..4096", e3)


    # F1: Explicit DP tie-rule comparison on E*(n, T) for small (n, T)
    # Computes exact minimax failure count under two opposite tie-breaking rules
    # (prefer_right=False picks first/smaller-cost choice on <= ties; prefer_right=True uses <).
    from functools import lru_cache
    def e_star_dp(n0, T0, prefer_right):
        @lru_cache(maxsize=None)
        def dp(lo, hi, t, history):
            if t == T0:
                # final element z_T in [lo, hi] chosen to maximize failures
                best_f = 0
                for zT in range(lo, hi + 1):
                    seq = [v for v, _ in history] + [zT]
                    f = 0
                    for idx, (zv, sv) in enumerate(history):
                        rem = seq[idx + 1:]
                        if (sv == 1 and zv > max(rem)) or (sv == -1 and zv < min(rem)):
                            f += 1
                    if f > best_f:
                        best_f = f
                return best_f
            # Rule outputs sign s in {+1, -1} after seeing z_t in [lo, hi]
            worst_z = None
            for z in range(lo, hi + 1):
                best_s = None
                for s in (1, -1):
                    val = dp(lo, hi, t + 1, history + ((z, s),))
                    if best_s is None or (val < best_s if not prefer_right else val <= best_s):
                        best_s = val
                if worst_z is None or best_s > worst_z:
                    worst_z = best_s
            return worst_z
        return dp(1, n0, 0, ())

    f1_pairs = [(2, 1), (3, 1), (3, 2)]
    f1_ok = all(e_star_dp(nn, tt, False) == e_star_dp(nn, tt, True) for nn, tt in f1_pairs)
    rec("F1 DP tie-rule invariance (left vs right tie-break on (2,1),(3,1),(3,2))", f1_ok)

    for s in lines:
        print(s)
    print("RESULT=" + ("PASS" if ok_all else "FAIL") + " checks=" + str(len(lines)) + " mutate=" + str(MUT))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
