#!/usr/bin/env python3
"""Exact-integer verifier for the PJR+/EJR+ bridge (Proposition 8).

Checks:
1. Minimal separation at (k=2, m=2, n=2): W=[a,b] satisfies PJR+/EJR+ but not PJR/EJR.
2. Exact inclusion hierarchy F_EJR <= F_PJR <= F_PJR+ <= F_JR and
   F_EJR <= F_EJR+ <= F_PJR+ <= F_JR across all 3,984 anonymous profiles in
   (2,4,4) (3,060 profiles) and (3,3,6) (924 profiles), counting strict separations.
3. Exact behavior of PJR+-CCAV and EJR+-CCAV on the 6-voter and 9-voter elections
   of Proposition 7 (both manipulations disappear under the unseated-witness axioms).
4. Negative control mode (--negative): 3 tampered checks must be rejected (exit 2).

Pure standard library (itertools, sys); exact integer arithmetic only; zero floats,
zero asserts, zero true division, zero dynamic evaluation.
"""

from itertools import combinations, combinations_with_replacement
import sys


def all_committees(k, m):
    out = []
    for comb in combinations_with_replacement(range(m), k):
        vec = [0] * m
        for p in comb:
            vec[p] += 1
        out.append(tuple(vec))
    return out


def coverage_score(w, profile):
    total = 0
    for ballot in profile:
        seats = 0
        for p in ballot:
            seats += w[p]
        if seats > 0:
            total += 1
    return total


def satisfies_jr(w, profile, k, m):
    n = len(profile)
    for x in range(m):
        approvers = [i for i, b in enumerate(profile) if x in b]
        if len(approvers) * k < n:
            continue
        need = (n + k - 1) // k
        for group in combinations(approvers, need):
            covered = False
            for j in group:
                for p in profile[j]:
                    if w[p] > 0:
                        covered = True
                        break
                if covered:
                    break
            if not covered:
                return False
    return True


def satisfies_cohesive(w, profile, k, m, unseated_only, ejr_mode):
    n = len(profile)
    for x in range(m):
        if unseated_only and w[x] > 0:
            continue
        approvers = [i for i, b in enumerate(profile) if x in b]
        max_l = (len(approvers) * k) // n
        for ell in range(1, max_l + 1):
            need = (ell * n + k - 1) // k
            if len(approvers) < need:
                continue
            for group in combinations(approvers, need):
                if ejr_mode:
                    ok = False
                    for j in group:
                        s = 0
                        for p in profile[j]:
                            s += w[p]
                        if s >= ell:
                            ok = True
                            break
                    if not ok:
                        return False
                else:
                    union = set()
                    for j in group:
                        for p in profile[j]:
                            union.add(p)
                    s = 0
                    for p in union:
                        s += w[p]
                    if s < ell:
                        return False
    return True


def ccav_winner(profile, k, m, predicate):
    feas = [w for w in all_committees(k, m) if predicate(w, profile)]
    if not feas:
        raise RuntimeError("Empty feasible set")
    best = max(feas, key=lambda w: (coverage_score(w, profile), w))
    return best, coverage_score(best, profile), feas


def nonempty_ballots(m):
    out = []
    for mask in range(1, 1 << m):
        b = tuple(p for p in range(m) if (mask >> p) & 1)
        out.append(b)
    return out


def check_minimal_separation(tamper):
    profile = [(0,), (0,)]
    w = (1, 1)
    pjr = satisfies_cohesive(w, profile, 2, 2, False, False)
    ejr = satisfies_cohesive(w, profile, 2, 2, False, True)
    pjr_plus = satisfies_cohesive(w, profile, 2, 2, True, False)
    ejr_plus = satisfies_cohesive(w, profile, 2, 2, True, True)
    if tamper == 1:
        pjr = True
    if pjr or ejr or (not pjr_plus) or (not ejr_plus):
        raise RuntimeError("MIN_SEPARATION_FAILED")


def check_exhaustive_hierarchy(tamper):
    total_profiles = 0
    strict_pjr_sep = 0
    strict_ejr_sep = 0
    for k, m, n in ((2, 4, 4), (3, 3, 6)):
        ballots = nonempty_ballots(m)
        comms = all_committees(k, m)
        for prof in combinations_with_replacement(ballots, n):
            total_profiles += 1
            f_jr = set()
            f_pjr_p = set()
            f_ejr_p = set()
            f_pjr = set()
            f_ejr = set()
            for w in comms:
                if satisfies_jr(w, prof, k, m):
                    f_jr.add(w)
                if satisfies_cohesive(w, prof, k, m, True, False):
                    f_pjr_p.add(w)
                if satisfies_cohesive(w, prof, k, m, True, True):
                    f_ejr_p.add(w)
                if satisfies_cohesive(w, prof, k, m, False, False):
                    f_pjr.add(w)
                if satisfies_cohesive(w, prof, k, m, False, True):
                    f_ejr.add(w)
            if tamper == 2 and total_profiles == 1:
                f_pjr_p = set()
            if not (f_ejr <= f_pjr <= f_pjr_p <= f_jr):
                raise RuntimeError("HIERARCHY_PJR_FAILED")
            if not (f_ejr <= f_ejr_p <= f_pjr_p <= f_jr):
                raise RuntimeError("HIERARCHY_EJR_FAILED")
            if f_pjr < f_pjr_p:
                strict_pjr_sep += 1
            if f_ejr < f_ejr_p:
                strict_ejr_sep += 1
    if total_profiles != 3984:
        raise RuntimeError("UNEXPECTED_PROFILE_COUNT")
    return total_profiles, strict_pjr_sep, strict_ejr_sep


def check_prop7_under_plus(tamper):
    # 6-voter profile: k=3, m=4, n=6, order a>b>c>d -> 0,1,2,3
    a6 = [(0,), (1,), (2,), (3,), (3,), (2, 3)]
    a6p = [(0,), (1,), (3,), (3,), (3,), (2, 3)]
    for ejr_mode in (False, True):
        pred = lambda w, pr, em=ejr_mode: satisfies_cohesive(w, pr, 3, 4, True, em)
        w1, s1, _ = ccav_winner(a6, 3, 4, pred)
        w2, s2, f2 = ccav_winner(a6p, 3, 4, pred)
        if w1 != (1, 1, 0, 1) or s1 != 5:
            raise RuntimeError("SIX_VOTER_PLUS_A_FAILED")
        if (w1 not in f2) or w2 != (1, 1, 0, 1) or s2 != 6 or w2[2] != 0:
            raise RuntimeError("SIX_VOTER_PLUS_AP_FAILED")

    # 9-voter profile: k=3, m=5, n=9, order b1>b2>c>d>a -> 0=b1,1=b2,2=c,3=d,4=a
    a9 = [(4, 0, 1), (4, 0), (4, 0), (4, 1), (4, 1), (4,), (0, 3), (1, 3), (2,)]
    for ejr_mode in (False, True):
        pred = lambda w, pr, em=ejr_mode: satisfies_cohesive(w, pr, 3, 5, True, em)
        w1, s1, _ = ccav_winner(a9, 3, 5, pred)
        if tamper == 3:
            w1 = (1, 1, 1, 0, 0)
        if w1 != (0, 0, 1, 1, 1) or s1 != 9 or w1[4] != 1:
            raise RuntimeError("NINE_VOTER_PLUS_A_FAILED")


def run_all(tamper=0):
    check_minimal_separation(tamper)
    total_profiles, strict_pjr_sep, strict_ejr_sep = check_exhaustive_hierarchy(tamper)
    check_prop7_under_plus(tamper)
    return total_profiles, strict_pjr_sep, strict_ejr_sep


def main():
    if "--negative" in sys.argv[1:]:
        caught = 0
        for t in (1, 2, 3):
            try:
                run_all(tamper=t)
            except RuntimeError:
                caught += 1
        if caught != 3:
            sys.stdout.write("NEGATIVE_CONTROL_INCOMPLETE\n")
            sys.exit(1)
        sys.stdout.write("NEGATIVE_CONTROLS_CAUGHT: 3/3 (exit 2)\n")
        sys.exit(2)

    total_profiles, strict_pjr_sep, strict_ejr_sep = run_all(tamper=0)
    sys.stdout.write(
        "PASS PJR_PLUS_BRIDGE "
        f"profiles={total_profiles} "
        f"strict_pjr_sep={strict_pjr_sep} "
        f"strict_ejr_sep={strict_ejr_sep} "
        "min_sep=OK prop7_6v=BLOCKED prop7_9v=REP_AT_A\n"
    )


if __name__ == "__main__":
    main()
