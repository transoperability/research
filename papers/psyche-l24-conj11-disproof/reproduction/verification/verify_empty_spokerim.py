#!/usr/bin/env python3
"""
Standalone verifier (-I -B -O immune, zero assert) proving that NO tuple
failing P(iii)^o (empty spoke-rim intersection) can be a wheel W(i)+W(ii)+W(iii)
of either C* = C_24 + {35} or its 7-neuron cone D*_28.
"""
import sys
from fractions import Fraction

def mask(digits):
    m = 0
    for ch in digits:
        m |= 1 << (int(ch) - 1)
    return m

C_STAR = frozenset(mask(s) for s in [
    "123", "1246", "145", "356",
    "12", "14", "3", "5", "6", "", "35"
])
D_STAR = frozenset([c | (1 << 6) for c in C_STAR] + [0])

# Explicit 1D open-interval realizations U^(tau) realizing each nontrivial trunk in C*
# Inside U_tau = (0, M), every neuron restricted to (0, M) is at most ONE open interval.
TRUNK_CONFIGS = {
    "1":    {1:(0,5), 2:(0,3), 3:(0,1), 4:(2,5), 5:(4,5), 6:(2,3)},
    "3":    {3:(0,5), 1:(0,1), 2:(0,1), 5:(2,5), 6:(3,5)},
    "5":    {5:(0,5), 1:(0,1), 4:(0,1), 3:(2,5), 6:(3,5)},
    "2":    {1:(0,3), 2:(0,3), 3:(0,1), 4:(2,3), 6:(2,3)},
    "4":    {1:(0,3), 4:(0,3), 5:(0,1), 2:(2,3), 6:(2,3)},
    "6":    {6:(0,3), 1:(0,1), 2:(0,1), 4:(0,1), 3:(2,3), 5:(2,3)},
    "35":   {3:(0,3), 5:(0,3), 6:(2,3)},
    "123":  {1:(0,1), 2:(0,1), 3:(0,1)},
    "1246": {1:(0,1), 2:(0,1), 4:(0,1), 6:(0,1)},
    "145":  {1:(0,1), 4:(0,1), 5:(0,1)},
    "356":  {3:(0,1), 5:(0,1), 6:(0,1)},
}

def tk(code, s):
    return frozenset(w for w in code if (w & s) == s)

def intersect_ivs(ls1, ls2):
    out = []
    for a1, b1 in ls1:
        for a2, b2 in ls2:
            lo = a1 if a1 > a2 else a2
            hi = b1 if b1 < b2 else b2
            if lo < hi:
                out.append((lo, hi))
    return out

def check_realization(code, n, tau, ivs):
    if not tk(code, tau):
        return False, "tau not in complex"
    M = max(b for (_, b) in ivs.values())
    full = {i: ([ivs[i]] if i in ivs else []) for i in range(1, 7)}
    if n == 7:
        full[7] = [(0, M)]
    rest = sorted(w for w in code if w != 0 and (w & tau) != tau)
    for k, w in enumerate(rest):
        iv = (10 + 2 * k, 11 + 2 * k)
        for i in range(1, n + 1):
            if (w >> (i - 1)) & 1:
                full[i].append(iv)
    pts = sorted(set([-2, M + 2] + [x for ls in full.values() for iv in ls for x in iv]))
    got = set()
    for x in pts:
        w = 0
        for i in range(1, n + 1):
            if any(a < x < b for (a, b) in full[i]):
                w |= 1 << (i - 1)
        got.add(w)
    for a, b in zip(pts, pts[1:]):
        mid = Fraction(a + b, 2)
        w = 0
        for i in range(1, n + 1):
            if any(x < mid < y for (x, y) in full[i]):
                w |= 1 << (i - 1)
        got.add(w)
    if got != code:
        return False, f"code mismatch: symdiff={got ^ code}"
    u_tau = [(-1000, 1000)]
    for i in range(1, n + 1):
        if (tau >> (i - 1)) & 1:
            u_tau = intersect_ivs(u_tau, full[i])
    if u_tau != [(0, M)]:
        return False, f"U_tau not (0,M): {u_tau}"
    for s in range(1 << n):
        u_st = list(u_tau)
        for i in range(1, n + 1):
            if (s >> (i - 1)) & 1:
                u_st = intersect_ivs(u_st, full[i])
        if len(u_st) > 1:
            return False, f"non-convex U_sigma cap U_tau: {u_st}"
    return True, "ok"

def verify_code_no_empty_wheels(code, n):
    # Case 1: tau = 0 never satisfies P(i)+P(ii) (S in Delta <=> S|0 in Delta)
    # Case 2: tau not in Delta => U_tau = U_{s_j} cap U_tau = empty (convex) while no segment exists.
    # Case 3 (n=7): tau = {7} never satisfies P(i)+P(ii) because every nonempty codeword contains 7.
    checked = 0
    for tau in range(1, 1 << n):
        t = tk(code, tau)
        if not t:
            continue
        if n == 7 and tau == (1 << 6):
            for s in range(1 << n):
                if tk(code, s) and not tk(code, s | tau):
                    return False, 0, "tau={7} broke P(i)+P(ii) invariant"
            checked += 1
            continue
        c_tau = tau & 63
        if c_tau == 0:
            return False, 0, "unexpected tau&63==0"
        c_t = tk(C_STAR, c_tau)
        matches = [
            ivs for rep_s, ivs in TRUNK_CONFIGS.items()
            if tk(C_STAR, mask(rep_s)) == c_t
        ]
        if len(matches) != 1:
            return False, 0, f"unique trunk config missing for tau={tau}"
        ok, msg = check_realization(code, n, tau, matches[0])
        if not ok:
            return False, 0, msg
        checked += 1
    return True, checked, "ok"

def run_neg_controls():
    # NEGCTRL 1: Drop 35 from C* (breaks trunk match / code realization)
    bad1 = dict(TRUNK_CONFIGS["3"])
    bad1[5] = (3, 5)
    ok1, _ = check_realization(C_STAR, 6, mask("3"), bad1)
    if ok1:
        return False, "NEGCTRL1 failed"
    # NEGCTRL 2: Add spurious forbidden atom 124 inside tau="1" config
    bad2 = dict(TRUNK_CONFIGS["1"])
    bad2[6] = (Fraction(5, 2), 3)
    ok2, _ = check_realization(C_STAR, 6, mask("1"), bad2)
    if ok2:
        return False, "NEGCTRL2 failed"
    # NEGCTRL 3: Drop neuron 7 from one codeword in D*_28 so tau={7} no longer blocks P(i)+P(ii)
    bad_d = set(D_STAR)
    bad_d.add(mask("123"))
    # Now tau={7} and S=123 satisfies S in Delta (without 7)?? Wait: 123|7 IS in D_STAR; drop 1237 instead!
    bad_d.remove(mask("1237"))
    ok3, _, _ = verify_code_no_empty_wheels(frozenset(bad_d), 7)
    if ok3:
        return False, "NEGCTRL3 failed"
    return True, 3

def main():
    ok_c, n_c, msg_c = verify_code_no_empty_wheels(C_STAR, 6)
    if not ok_c or n_c != 27:
        print(f"FAIL C*: {ok_c} {n_c} {msg_c}")
        sys.exit(1)
    ok_d, n_d, msg_d = verify_code_no_empty_wheels(D_STAR, 7)
    if not ok_d or n_d != 55:
        print(f"FAIL D*: {ok_d} {n_d} {msg_d}")
        sys.exit(1)
    ok_neg, neg_cnt = run_neg_controls()
    if not ok_neg:
        print(f"FAIL NEGCTRL: {neg_cnt}")
        sys.exit(1)
    print(f"EMPTY SPOKE-RIM WHEELS ELIMINATED (-O IMMUNE): c24_35_trunks={n_c}/27 d28_357_trunks={n_d}/55 negctrl={neg_cnt}/3")

if __name__ == "__main__":
    main()
