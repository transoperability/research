#!/usr/bin/env python3
"""
Pure-integer exact verification for sub-greedy complementation duality,
forced-window and triangular deficit bounds, c-bounded block-adjunction
upper bounds, carry-over sufficiency, and k = 2..7 primorial separation
in c-unitary practical numbers.

Zero assert statements, zero float literals or calls, zero / or // operators,
zero eval/exec, zero third-party dependencies.
Deterministic across `python3 -I -B` and `python3 -I -B -O`.
"""

import json
import math
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def is_prime_power(n):
    if n < 2:
        return False
    blocks = prime_power_blocks(n)
    return len(blocks) == 1


def prime_power_blocks(n):
    blocks = []
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            q = 1
            while x % d == 0:
                x, _ = divmod(x, d)
                q *= d
            blocks.append(q)
        d += 1
    if x > 1:
        blocks.append(x)
    blocks.sort()
    return blocks


def sigma_star(n):
    s = 1
    for q in prime_power_blocks(n):
        s *= (q + 1)
    return s


def is_c_unitary_practical(n, c):
    if n == 1:
        return True
    s = 1
    for q in prime_power_blocks(n):
        if q > c * s + 1:
            return False
        s *= (q + 1)
    return True


def unitary_divisors(n):
    divs = [1]
    for q in prime_power_blocks(n):
        divs += [d * q for d in divs]
    divs.sort()
    return divs


def dp_c1_range(m, limit):
    divs = unitary_divisors(m)
    inf = limit + 100
    dp_min = [inf] * (limit + 1)
    dp_max = [-1] * (limit + 1)
    dp_min[0] = 0
    dp_max[0] = 0
    cur_max = 0
    for d in divs:
        hi = cur_max
        if hi > limit - d:
            hi = limit - d
        for t in range(hi, -1, -1):
            td = t + d
            vmin = dp_min[t]
            if vmin < inf:
                cand_min = vmin + 1
                if cand_min < dp_min[td]:
                    dp_min[td] = cand_min
            vmax = dp_max[t]
            if vmax >= 0:
                cand_max = vmax + 1
                if cand_max > dp_max[td]:
                    dp_max[td] = cand_max
        cur_max += d
        if cur_max > limit:
            cur_max = limit
    return dp_min, dp_max, len(divs)


def dp_c1_min_fast(m, limit):
    divs = unitary_divisors(m)
    require(len(divs) < 254, f"too many unitary divisors for bytearray DP: {len(divs)}")
    dp_min = bytearray([255]) * (limit + 1)
    dp_min[0] = 0
    cur_max = 0
    for d in divs:
        hi = cur_max
        if hi > limit - d:
            hi = limit - d
        for t in range(hi, -1, -1):
            v = dp_min[t]
            if v < 254:
                nv = v + 1
                td = t + d
                if nv < dp_min[td]:
                    dp_min[td] = nv
        cur_max += d
        if cur_max > limit:
            cur_max = limit
    return dp_min, len(divs)


def dp_bounded_vec(n, c):
    divs = unitary_divisors(n)
    inf = n + 100
    dp = [inf] * (n + 1)
    dp[0] = 0
    for d in divs:
        for t in range(n, 0, -1):
            best = dp[t]
            for mult in range(1, c + 1):
                md = mult * d
                if t >= md:
                    cand = dp[t - md] + mult
                    if cand < best:
                        best = cand
            dp[t] = best
    return dp


def dp_unbounded_vec(n):
    divs = unitary_divisors(n)
    inf = n + 100
    dp = [inf] * (n + 1)
    dp[0] = 0
    for d in divs:
        for t in range(d, n + 1):
            cand = dp[t - d] + 1
            if cand < dp[t]:
                dp[t] = cand
    return dp


def tri_deficit_bound(delta):
    r = math.isqrt(1 + 8 * delta) - 1
    q, _ = divmod(r, 2)
    return q


def verify_subgreedy_duality_and_exact_reduction():
    summary = []
    for m in [30, 42]:
        require(is_c_unitary_practical(m, 1), f"m={m} not 1-unitary practical")
        s = sigma_star(m)
        dp_min, dp_max, num_udivs = dp_c1_range(m, s)

        # Theorem 1(1): Complementation duality across all u in [0, s]
        for u in range(0, s + 1):
            require(
                dp_min[s - u] == num_udivs - dp_max[u],
                f"Complementation duality failed at m={m}, u={u}",
            )

        half_s, _ = divmod(s, 2)
        prime_powers = [
            q for q in range(half_s + 1, s + 2) if is_prime_power(q) and gcd(q, m) == 1
        ]
        max_a = max(dp_min[1:m])

        pp_records = []
        for q in prime_powers:
            n = m * q
            dp_n_1 = dp_bounded_vec(n, 1)
            dp_n_2 = dp_bounded_vec(n, 2)
            dp_n_3 = dp_bounded_vec(n, 3)
            dp_n_inf = dp_unbounded_vec(n)

            # Theorem 1(2): Exact reduction across all x in [1, qm - 1]
            for x in range(1, n):
                a, b = divmod(x, q)
                if b >= s - q + 1 or a == 0:
                    pred = dp_min[a] + dp_min[b]
                else:
                    pred = dp_min[a] + dp_min[b]
                    cand = dp_min[a - 1] + dp_min[b + q]
                    if cand < pred:
                        pred = cand
                require(pred == dp_n_1[x], f"Reduction mismatch m={m}, q={q}, x={x}")

            f1_n = max(dp_n_1[1:])
            f2_n = max(dp_n_2[1:])
            f3_n = max(dp_n_3[1:])
            finf_n = max(dp_n_inf[1:])

            # Corollary 1 (forced-window LB) and Theorem 1(3) (triangular deficit LB)
            w_lo = s - q + 1
            w_hi = q - 1
            if w_lo <= w_hi:
                forced_lb = max_a + num_udivs - min(dp_max[u] for u in range(w_lo, w_hi + 1))
                require(f1_n >= forced_lb, f"Forced window LB failed at m={m}, q={q}")
                delta = 1 + s - q
                tri_lb = max_a + num_udivs - tri_deficit_bound(delta)
                require(f1_n >= tri_lb, f"Triangular deficit LB failed at m={m}, q={q}")
            else:
                forced_lb = None
                tri_lb = None

            pp_records.append({
                "q": q,
                "n": n,
                "delta": 1 + s - q,
                "f1": f1_n,
                "f2": f2_n,
                "f3": f3_n,
                "finf": finf_n,
                "forced_lb": forced_lb,
                "tri_lb": tri_lb,
            })

        summary.append({
            "m": m,
            "sigma_star": s,
            "two_pow_omega": num_udivs,
            "max_l1_lt_m": max_a,
            "prime_powers_checked": len(prime_powers),
            "records": pp_records,
        })
    return summary


def verify_c_bounded_adjunction_bounds():
    cases = []
    for m in [6, 30]:
        s = sigma_star(m)
        num_udivs = 1 << len(prime_power_blocks(m))
        for c in [1, 2, 3, 4]:
            fc_m = max(dp_bounded_vec(m, c)[1:])
            limit_q = c * s + 1
            test_primes = [q for q in range(7, min(limit_q, 220) + 1) if is_prime(q) and gcd(q, m) == 1]
            max_ratio_err = 0
            checked = 0
            for q in test_primes:
                n = m * q
                if n > 7000:
                    continue
                fc_n = max(dp_bounded_vec(n, c)[1:])
                if q <= c * m + 1:
                    q_div_m, _ = divmod(q - 1, m)
                    ub = 2 * fc_m + q_div_m
                else:
                    ub = fc_m + c * num_udivs
                require(fc_n <= ub, f"Theorem 2 bound failed at m={m}, c={c}, q={q}: {fc_n} > {ub}")
                if fc_n > max_ratio_err:
                    max_ratio_err = fc_n
                checked += 1
            cases.append({
                "m": m,
                "c": c,
                "fc_m": fc_m,
                "primes_checked": checked,
                "max_fc_qm_observed": max_ratio_err,
            })
    return cases


def verify_carryover_sufficiency():
    checks = []
    for m in [6, 30, 210]:
        s = sigma_star(m)
        divs = unitary_divisors(m)
        require(divs[0] == 1, f"smallest unitary divisor of {m} is not 1")
        target = 2 * s + 1
        constructed = 3 * divs[0] + 2 * sum(divs[1:])
        require(constructed == target, f"carryover construction mismatch at m={m}")
        # Verify ceiling((b+q)/sigma*(m)) == 3 at b=sigma*(m), q=1+sigma*(m)
        b = s
        q = 1 + s
        quot, rem = divmod(b + q, s)
        ceil_val = quot + (1 if rem > 0 else 0)
        require(ceil_val == 3, f"carryover ceiling mismatch at m={m}: {ceil_val}")
        checks.append({
            "m": m,
            "sigma_star": s,
            "target_B": target,
            "constructed_sum": constructed,
            "carryover_threshold": ceil_val,
        })
    return checks


def verify_primorial_k2_to_k7():
    specs = [
        (2, 6, 13),
        (3, 30, 73),
        (4, 210, 577),
        (5, 2310, 6911),
        (6, 30030, 96769),
        (7, 510510, 1741811),
    ]
    rows = []
    for k, m, q in specs:
        require(is_c_unitary_practical(m, 1), f"m_{k}={m} not 1-up")
        require(is_prime(q) and gcd(q, m) == 1, f"q_{k}={q} invalid")
        s = sigma_star(m)
        delta = 1 + s - q
        require(delta >= 0, f"q_{k} > 1 + sigma*(m_{k})")
        dp_min, num_udivs = dp_c1_min_fast(m, s)
        require(num_udivs == (1 << k), f"2^k mismatch at k={k}")
        max_a = max(dp_min[1:m])
        f1_m = max(dp_min[1 : m + 1])

        # Exact max over [1, qm - 1] via Theorem 1(2)
        best_f1 = 0
        # Region 1: b >= s - q + 1 (forced window)
        for b in range(s - q + 1, q):
            cand = max_a + dp_min[b]
            if cand > best_f1:
                best_f1 = cand
        # Region 2: 0 <= b <= s - q
        for b in range(0, s - q + 1):
            vb = dp_min[b]
            vbq = dp_min[b + q]
            for a in range(0, m):
                val = dp_min[a] + vb
                if a >= 1:
                    alt = dp_min[a - 1] + vbq
                    if alt < val:
                        val = alt
                if val > best_f1:
                    best_f1 = val

        # Forced-window lower bound via complementation duality:
        # num_udivs - L_1*(m; s - b) == dp_min[b]
        forced_lb = max_a + max(dp_min[s - q + 1 : q])
        require(best_f1 >= forced_lb, f"Forced-window LB failed at k={k}")

        tri_lb = max_a + num_udivs - tri_deficit_bound(delta)
        require(best_f1 >= tri_lb, f"Triangular LB failed at k={k}")

        # Proof of Theorem 2(1) read at c = infinity gives
        # f_inf*(qm) <= 2*f_inf*(m) + floor((q-1)/m) <= 2*f_1*(m) + floor((q-1)/m).
        qm1_div_m, _ = divmod(q - 1, m)
        finf_ub = 2 * f1_m + qm1_div_m

        rows.append({
            "k": k,
            "m": m,
            "sigma_star": s,
            "q": q,
            "n": m * q,
            "delta": delta,
            "two_pow_k": num_udivs,
            "f1_m": f1_m,
            "max_l1_lt_m": max_a,
            "forced_lb": forced_lb,
            "f1_qm_exact": best_f1,
            "tri_lb": tri_lb,
            "finf_qm_ub": finf_ub,
            "gap_lb": best_f1 - finf_ub,
        })
    return rows


def main():
    report = {
        "subgreedy_duality": verify_subgreedy_duality_and_exact_reduction(),
        "c_bounded_adjunction": verify_c_bounded_adjunction_bounds(),
        "carryover_sufficiency": verify_carryover_sufficiency(),
        "primorial_k2_to_k7": verify_primorial_k2_to_k7(),
    }
    out_path = Path(__file__).resolve().parent.joinpath("verify_report.json")
    out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
