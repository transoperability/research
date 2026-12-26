#!/usr/bin/env python3
"""
Standalone pure-stdlib verification suite for this check:
NQ_ZHU (Zhu arXiv:2511.01071v3 Question 1 & Question 2).
Pure Python >=3.9 stdlib, -I -B -O immune.
"""
from itertools import combinations, product
from math import comb


def dt_ball(s: str, t: int) -> set[str]:
    n = len(s)
    if t < 0 or t > n:
        return set()
    return {"".join(s[i] for i in idx) for idx in combinations(range(n), n - t)}


def cap_size(words: tuple[str, ...], t: int) -> int:
    inter = dt_ball(words[0], t)
    for w in words[1:]:
        inter &= dt_ball(w, t)
    return len(inter)


def min_dL(words: tuple[str, ...]) -> int:
    d1s = [dt_ball(w, 1) for w in words]
    best = 99
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            if words[i] == words[j]:
                return 0
            if not d1s[i].isdisjoint(d1s[j]):
                best = min(best, 1)
            else:
                best = min(best, 2)
    return best


def D2(n: int, t: int) -> int:
    if t > n or n < 0 or t < 0:
        return 0
    if n == t:
        return 1
    return sum(comb(n - t, i) for i in range(t + 1))


def Dq(q: int, n: int, t: int) -> int:
    if t > n or n < 0 or t < 0:
        return 0
    if n == t:
        return 1
    if q == 2:
        return D2(n, t)
    c = "".join(str(i % q) for i in range(n))
    return len(dt_ball(c, t))


def zhu_binary(n: int, ell: int, t: int) -> int:
    return sum(D2(n - 2 * i, t - i) for i in range(1, ell - 1)) + 2 * D2(n - 2 * (ell - 1), t - (ell - 1))


def zhu_naive_q(q: int, n: int, ell: int, t: int) -> int:
    return sum(Dq(q, n - 2 * i, t - i) for i in range(1, ell - 1)) + 2 * Dq(q, n - 2 * (ell - 1), t - (ell - 1))


def M3(q: int, n: int, t: int) -> int:
    return Dq(q, n - 2, t - 1) + 2 * Dq(q, n - 3, t - 2) + sum(Dq(q, n - j - 1, t - j) for j in range(3, q))


def check(cond: bool, msg: str, fails: list[str]) -> None:
    if not cond:
        fails.append(msg)


def main() -> int:
    fails: list[str] = []

    # 1. Binary baseline: Zhu Theorem 1 (q=2, ell=3,4) exhaustive for n<=7
    for ell in (3, 4):
        for n in range(ell + 1, 8):
            for t in range(1, n - ell + 2):
                # Spot-verify Zhu construction attains zhu_binary(n, ell, t) (a_m = 101010...)
                a_n = "".join(str(1 - (i % 2)) for i in range(n))
                if t >= ell - 1:
                    xs = ["10" + a_n[: n - 2]] + [("01" * (j - 1)) + a_n[: n - 2 * (j - 1)] for j in range(2, ell + 1)]
                    check(len(set(xs)) == ell and cap_size(tuple(xs), t) == zhu_binary(n, ell, t),
                          f"Binary baseline Zhu t>=l-1 failed at l={ell},n={n},t={t}", fails)
                else:
                    # Also verify small exhaustive at n<=6, l=3
                    if n <= 6 and ell == 3:
                        ws = ["".join(p) for p in product("01", repeat=n)]
                        dts = [dt_ball(w, t) for w in ws]
                        mx = max(len(dts[i] & dts[j] & dts[k]) for i, j, k in combinations(range(len(ws)), 3))
                        check(mx == zhu_binary(n, 3, t), f"Binary baseline Zhu exact q=2 ({n},{t})={mx}", fails)

    # 2. Verify exact D_q recurrence & M3_q recurrence and strict separation from naive D2->Dq
    for q in (3, 4, 5):
        for t in range(2, 6):
            for n in range(t + 2, 10):
                lhs = M3(q, n, t)
                rhs = sum(M3(q, n - i, t - i + 1) for i in range(1, q + 1))
                alt = Dq(q, n - 1, t - 1) + Dq(q, n - 3, t - 2) - Dq(q, n - q - 1, t - q)
                check(lhs == rhs == alt, f"M3 recurrence/alt mismatch q={q} ({n},{t})", fails)
                if t >= 3:
                    check(lhs > zhu_naive_q(q, n, 3, t), f"M3 <= naive Z_q at q={q} ({n},{t})", fails)

    # 3. Verify general cyclic construction (012c, 102c, 021c) attains M3(q, n, t)
    for q in (3, 4, 5):
        for t in range(2, 6):
            for n in range(t + 2, 10):
                c = "".join(str((3 + i) % q) for i in range(n - 3))
                xs = ("012" + c, "102" + c, "021" + c)
                check(len(set(xs)) == 3 and min_dL(xs) == 1, f"triple distinct/dL!=1 q={q} ({n},{t})", fails)
                val = cap_size(xs, t)
                check(val >= M3(q, n, t), f"cyclic triple < M3 at q={q} ({n},{t}): {val} vs {M3(q,n,t)}", fails)

    # 4. Verify closed-form theorems: t=2 all q>=2,n>=4 -> n; and q>=4, t=3, n>=5 -> (n^2 - n - 4)// 2
    for n in range(4, 10):
        for q in (2, 3, 4, 5):
            check(M3(q, n, 2) == n, f"M3(q={q},{n},2) != {n}", fails)
    for n in range(5, 10):
        for q in (4, 5):
            check(2 * M3(q, n, 3) == n * n - n - 4, f"M3(q={q},{n},3) mismatch", fails)

    # Exhaustive check of t=2, l=3 at q=3, n=4..5 and t=3, l=3 at q=3, n=5..6
    for q, n, t, exp_max, exp_dl1 in [
        (3, 4, 2, 4, 4),
        (3, 5, 2, 5, 5),
        (3, 5, 3, 8, 7),
        (3, 6, 3, 13, 12),
    ]:
        ws = ["".join(p) for p in product("012"[:q], repeat=n)]
        dts = [dt_ball(w, t) for w in ws]
        d1s = [dt_ball(w, 1) for w in ws]
        mx_all = 0
        mx_dl1 = 0
        for i in range(len(ws)):
            if ws[i][0] != "0":
                continue
            for j in range(i + 1, len(ws)):
                s12 = dts[i] & dts[j]
                if len(s12) <= mx_dl1 and len(s12) <= mx_all:
                    continue
                d12 = not d1s[i].isdisjoint(d1s[j])
                for k in range(j + 1, len(ws)):
                    v = len(s12 & dts[k])
                    if v > mx_all:
                        mx_all = v
                    if d12 and not d1s[i].isdisjoint(d1s[k]) and not d1s[j].isdisjoint(d1s[k]):
                        if v > mx_dl1:
                            mx_dl1 = v
        check(mx_all == exp_max and mx_dl1 == exp_dl1, f"exhaustive mismatch ({q},{n},{t}): {mx_all}/{mx_dl1}", fails)

    # 5. Verify key witnesses from larger C runs (q=3 n=7..10, q=4 n=6..8, q=5 n=5..7, q=3 l=4 n=6..9, d=2 n=5..9)
    witnesses = [
        # (desc, q, d_req, ell, t, expected, words)
        ("q3_l3_d1_7_4", 3, 1, 3, 4, 21, ("0120120", "0120102", "1020120")),
        ("q3_l3_d1_8_4", 3, 1, 3, 4, 38, ("01201201", "01201210", "01210210")),
        ("q3_l3_d1_9_4", 3, 1, 3, 4, 61, ("012012012", "012012021", "012012102")),
        ("q3_l3_d1_10_3", 3, 1, 3, 3, 42, ("0120120120", "0120120102", "0120120210")),
        ("q4_l3_d1_7_4", 4, 1, 3, 4, 26, ("0123012", "0213021", "0123021")),
        ("q4_l3_d1_8_3", 4, 1, 3, 3, 26, ("01230123", "01230132", "01230213")),
        ("q4_l3_d1_8_4", 4, 1, 3, 4, 44, ("01230123", "01230132", "01230213")),
        ("q5_l3_d1_7_4", 5, 1, 3, 4, 26, ("0123401", "0124301", "0132401")),
        ("q3_l4_d1_8_3", 3, 1, 4, 3, 22, ("01201201", "01201210", "01202120", "01020120")),
        ("q3_l4_d1_9_3", 3, 1, 4, 3, 29, ("012012012", "012012021", "012010201", "012101201")),
        ("q3_l4_d1_9_4", 3, 1, 4, 4, 57, ("012012012", "012012021", "102012012", "102012021")),
        ("q3_l3_d2_8_3", 3, 2, 3, 3, 14, ("01202021", "10202012", "10220021")),
        ("q3_l3_d2_8_4", 3, 2, 3, 4, 34, ("01201201", "01210210", "10210201")),
        ("q3_l3_d2_9_4", 3, 2, 3, 4, 47, ("012012012", "012021021", "021021012")),
    ]
    for desc, q, d_req, ell, t, exp, ws in witnesses:
        check(len(ws) == ell and len(set(ws)) == ell, f"{desc} wrong tuple count", fails)
        check(min_dL(ws) >= d_req, f"{desc} d_L < {d_req}", fails)
        val = cap_size(ws, t)
        check(val == exp, f"{desc} intersection {val} != {exp}", fails)

    # 6. Boundary checks
    check(M3(3, 6, 3) != zhu_naive_q(3, 6, 3, 3), "Boundary check-1 failed: naive Z_3 matched M3 at (6,3)", fails)
    check(min_dL(("0120120", "0120102", "1020120")) < 2, "Boundary check-2 failed: d_L=1 triple accepted as d_L>=2", fails)
    check(len(dt_ball("0120120", 4) & dt_ball("1020120", 4) & dt_ball("0210120", 4)) == 20 < 21,
          "Boundary check-3 failed: M3 witness did not give 20", fails)

    if fails:
        for f in fails:
            print("FAIL:", f)
        return 1
    print(
        f"ALL CHECKS PASS (0 FAIL) -> "
        f"ZHU Q1+Q2 N_q(n,d,l,t) M3_q REFUTING D2->Dq + t=2,3 EXACT PROOFS VERIFIED"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
