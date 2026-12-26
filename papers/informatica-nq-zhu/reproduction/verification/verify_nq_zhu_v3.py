#!/usr/bin/env python3
"""
Standalone pure-stdlib verification suite v3 for NQ_ZHU:
Adds general-t (q >= t + 1) closed form M3(q,n,t) = comb(n-1,t-1) + comb(n-3,t-2),
M2(q,m,s) = comb(m-2,s-1) + comb(m-1,s-1), D_q(m,s) = comb(m,s) for s < q,
t = 1..6 checks, and q = 4, t = 4, n >= 8 exact base/witness/Case-B checks.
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
    if n == t or t == 0:
        return 1
    if q == 2:
        return D2(n, t)
    c = "".join(str(i % q) for i in range(n))
    return len(dt_ball(c, t))


def zhu_binary(n: int, ell: int, t: int) -> int:
    return sum(D2(n - 2 * i, t - i) for i in range(1, ell - 1)) + 2 * D2(n - 2 * (ell - 1), t - (ell - 1))


def zhu_naive_q(q: int, n: int, ell: int, t: int) -> int:
    return sum(Dq(q, n - 2 * i, t - i) for i in range(1, ell - 1)) + 2 * Dq(q, n - 2 * (ell - 1), t - (ell - 1))


def M2(q: int, m: int, s: int) -> int:
    return 2 * Dq(q, m - 2, s - 1) + sum(Dq(q, m - j - 1, s - j) for j in range(2, q))


def M3(q: int, n: int, t: int) -> int:
    return Dq(q, n - 2, t - 1) + 2 * Dq(q, n - 3, t - 2) + sum(Dq(q, n - j - 1, t - j) for j in range(3, q))


def check(cond: bool, msg: str, fails: list[str]) -> None:
    if not cond:
        fails.append(msg)


def main() -> int:
    fails: list[str] = []

    # 1. Binary baseline: Zhu Theorem 1 (q=2, ell=3,4)
    for ell in (3, 4):
        for n in range(ell + 1, 8):
            for t in range(1, n - ell + 2):
                a_n = "".join(str(1 - (i % 2)) for i in range(n))
                if t >= ell - 1:
                    xs = ["10" + a_n[: n - 2]] + [("01" * (j - 1)) + a_n[: n - 2 * (j - 1)] for j in range(2, ell + 1)]
                    check(len(set(xs)) == ell and cap_size(tuple(xs), t) == zhu_binary(n, ell, t),
                          f"Binary baseline Zhu t>=l-1 failed at l={ell},n={n},t={t}", fails)
                elif n <= 6 and ell == 3:
                    ws = ["".join(p) for p in product("01", repeat=n)]
                    dts = [dt_ball(w, t) for w in ws]
                    mx = max(len(dts[i] & dts[j] & dts[k]) for i, j, k in combinations(range(len(ws)), 3))
                    check(mx == zhu_binary(n, 3, t), f"Binary baseline Zhu exact q=2 ({n},{t})={mx}", fails)

    # 2. D_q(m, s) = comb(m, s) for s < q, Hockey-stick closed forms for M2 and M3 (q >= t + 1)
    for q in (3, 4, 5, 6):
        for s in range(0, min(q, 5)):
            for m in range(s, 10):
                check(Dq(q, m, s) == comb(m, s), f"Dq({q},{m},{s}) != comb({m},{s})", fails)
        for s in range(2, q):
            for m in range(s + 1, 10):
                check(M2(q, m, s) == comb(m - 2, s - 1) + comb(m - 1, s - 1),
                      f"M2({q},{m},{s}) closed form mismatch", fails)
        for t in range(2, min(q, 6)):
            for n in range(t + 2, 10):
                closed = comb(n - 1, t - 1) + comb(n - 3, t - 2)
                check(M3(q, n, t) == closed, f"M3({q},{n},{t}) != {closed}", fails)
                check(M3(q, n, t) == Dq(q, n - 2, t - 1) + M2(q, n - 1, t - 1),
                      f"M3 Case B q>=t+1 mismatch ({q},{n},{t})", fails)
                if n == t + 2:
                    check((t + 1) + M3(q, t + 1, t - 1) == M3(q, t + 2, t),
                          f"M3 Case C base mismatch ({q},{n},{t})", fails)
                else:
                    check(M3(q, n - 1, t) + M3(q, n - 1, t - 1) == M3(q, n, t),
                          f"M3 Case C step mismatch ({q},{n},{t})", fails)

    # 3. q = 4, t = 4 closed form M3(4, n, 4) = comb(n-1, 3) + comb(n-3, 2) - 1 & Case B/C checks
    for n in range(6, 12):
        m3_44 = comb(n - 1, 3) + comb(n - 3, 2) - 1
        if n <= 10:
            check(M3(4, n, 4) == m3_44, f"M3(4,{n},4) != {m3_44}", fails)
        check(m3_44 == (comb(n - 2, 3) + comb(n - 3, 2) + comb(n - 2, 2) - 1),
              f"q=4 t=4 identity mismatch n={n}", fails)
        if n >= 8:
            forced = (comb(n - 5, 2) + comb(n - 4, 2) + (2 * n - 9) + 2) + (comb(n - 4, 2) + comb(n - 3, 2)) + (2 * n - 7)
            check(forced <= m3_44, f"q=4 t=4 forced 0123 failed n={n}", fails)

    # 4. General cyclic construction (012c, 102c, 021c) attains M3(q, n, t) and beats naive D2->Dq
    for q in (3, 4, 5):
        for t in range(2, 6):
            for n in range(t + 2, 10):
                c = "".join(str((3 + i) % q) for i in range(n - 3))
                xs = ("012" + c, "102" + c, "021" + c)
                check(len(set(xs)) == 3 and min_dL(xs) == 1, f"triple distinct/dL!=1 q={q} ({n},{t})", fails)
                val = cap_size(xs, t)
                check(val >= M3(q, n, t), f"cyclic triple < M3 at q={q} ({n},{t}): {val} vs {M3(q,n,t)}", fails)
                if t >= 3:
                    check(M3(q, n, t) > zhu_naive_q(q, n, 3, t), f"M3 <= naive Z_q at q={q} ({n},{t})", fails)

    # 5. Exhaustive check of N_3(m,1,2,2)=2m-3 (m=3..6), N_2(m,1,2,2)=2m-4 (m=3..7), and q=4 small exact cells
    for m in range(3, 7):
        ws = ["".join(p) for p in product("012", repeat=m)]
        d2s = [dt_ball(w, 2) for w in ws]
        mx = 0
        for i in range(len(ws)):
            if ws[i][0] != "0":
                continue
            for j in range(i + 1, len(ws)):
                mx = max(mx, len(d2s[i] & d2s[j]))
        check(mx == 2 * m - 3, f"N_3({m},1,2,2)={mx} != {2*m-3}", fails)
    for m in range(3, 8):
        ws = ["".join(p) for p in product("01", repeat=m)]
        d2s = [dt_ball(w, 2) for w in ws]
        mx = max(len(d2s[i] & d2s[j]) for i, j in combinations(range(len(ws)), 2))
        check(mx == 2 * m - 4, f"N_2({m},1,2,2)={mx} != {2*m-4}", fails)

    # Exhaustive q=3 (4..6, 2..3) and q=4 (5, 2..3)
    for q, n, t, exp_max, exp_dl1 in [
        (3, 4, 2, 4, 4),
        (3, 5, 2, 5, 5),
        (3, 5, 3, 8, 7),
        (3, 6, 3, 13, 12),
        (4, 5, 2, 5, 5),
        (4, 5, 3, 8, 8),
    ]:
        ws = ["".join(p) for p in product("0123"[:q], repeat=n)]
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

    # 6. Exhaustive check of critical q=3, n=8 Case B (01,01,102) subcase (max 23 <= 24 < 25)
    w01 = ["01" + "".join(p) for p in product("012", repeat=6)]
    w102 = ["102" + "".join(p) for p in product("012", repeat=5)]
    d3_01 = {w: dt_ball(w, 3) for w in w01}
    d3_102 = {w: dt_ball(w, 3) for w in w102}
    mx_sub = 0
    for x3 in w102:
        s3 = d3_102[x3]
        for i in range(len(w01)):
            s13 = d3_01[w01[i]] & s3
            if len(s13) <= mx_sub:
                continue
            for j in range(i + 1, len(w01)):
                mx_sub = max(mx_sub, len(s13 & d3_01[w01[j]]))
    check(mx_sub == 23 <= 5 * 8 - 16, f"n=8 (01,01,102) subcase max={mx_sub}", fails)

    # 7. Key verified witnesses including q=4 t=4 n=8 -> 44 and q=5 t=4 n=6 -> 13
    witnesses = [
        ("q3_l3_7_3", 3, 1, 3, 3, 18, ("0120120", "0210210", "0120210")),
        ("q3_l3_d1_7_3", 3, 1, 3, 3, 18, ("0120120", "1020120", "0210120")),
        ("q3_l3_d1_8_3", 3, 1, 3, 3, 25, ("01201201", "10201201", "02101201")),
        ("q3_l3_d1_7_4", 3, 1, 3, 4, 21, ("0120120", "0120102", "1020120")),
        ("q3_l3_d1_8_4", 3, 1, 3, 4, 38, ("01201201", "01201210", "01210210")),
        ("q3_l3_d1_9_4", 3, 1, 3, 4, 61, ("012012012", "012012021", "012012102")),
        ("q3_l3_d1_10_3", 3, 1, 3, 3, 42, ("0120120120", "0120120102", "0120120210")),
        ("q4_l3_d1_7_4", 4, 1, 3, 4, 26, ("0123012", "0213021", "0123021")),
        ("q4_l3_d1_8_3", 4, 1, 3, 3, 26, ("01230123", "01230132", "01230213")),
        ("q4_l3_d1_8_4", 4, 1, 3, 4, 44, ("01230123", "01230132", "01230213")),
        ("q5_l3_d1_6_4", 5, 1, 3, 4, 13, ("012340", "102340", "021340")),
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

    # 8. Boundary checks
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
        f"ZHU Q1+Q2 finite cells + arithmetic identities for general t (q>=t+1), q=4 t=4, q=3 t=3; general formulas remain conjectures (paper, Appendix A)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
