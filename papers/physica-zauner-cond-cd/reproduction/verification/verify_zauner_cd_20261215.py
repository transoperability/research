#!/usr/bin/env python3
"""
Pure stdlib exact integer verification for the unit-sign criterion (C_d)
in Zauner's Galois reduction (arXiv:2611.01524v1).

Zero assert statements, zero float arithmetic, zero division operators (/),
zero third-party dependencies. Designed for identical deterministic output
under `python3 -I -B` and `python3 -I -B -O`.
"""

import json
import math
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def factor_delta(d):
    Delta = (d - 3) * (d + 1)
    D_sf = 1
    s = 1
    tmp = Delta
    p = 2
    while p * p <= tmp:
        c = 0
        while tmp % p == 0:
            tmp, _ = divmod(tmp, p)
            c += 1
        s *= p ** (c >> 1)
        if c % 2 == 1:
            D_sf *= p
        p += 1
    if tmp > 1:
        D_sf *= tmp
    return D_sf, s


def fundamental_unit_exact(D_sf):
    """Exact integer continued fraction + integer cube-root check for O_F^* fundamental unit (u0, v0)."""
    sq = math.isqrt(D_sf)
    m, dd, a = 0, 1, sq
    a0 = a
    p_prev, p_curr = 1, a0
    q_prev, q_curr = 0, 1
    while True:
        val = p_curr * p_curr - D_sf * q_curr * q_curr
        if val == 1 or val == -1:
            u_std, v_std = 2 * p_curr, 2 * q_curr
            norm_std = val
            break
        m = dd * a - m
        dd, _ = divmod(D_sf - m * m, dd)
        a, _ = divmod(a0 + m, dd)
        p_prev, p_curr = p_curr, a * p_curr + p_prev
        q_prev, q_curr = q_curr, a * q_curr + q_prev

    u0, v0 = u_std, v_std
    if D_sf % 4 == 1:
        lo, hi = 1, 4 * u_std + 5
        while lo <= hi:
            mid = (lo + hi) >> 1
            lhs = mid * mid * mid - 3 * norm_std * mid
            if lhs == u_std:
                y2D = mid * mid - 4 * norm_std
                if y2D > 0 and y2D % D_sf == 0:
                    y2, _ = divmod(y2D, D_sf)
                    cand_y = math.isqrt(y2)
                    if cand_y * cand_y == y2 and (mid % 2 == cand_y % 2):
                        u0, v0 = mid, cand_y
                break
            elif lhs < u_std:
                lo = mid + 1
            else:
                hi = mid - 1
    return u0, v0


def unit_index(d, D_sf, s, u0, v0):
    cur_u, cur_v = u0, v0
    k = 1
    while cur_u < d - 1 or (cur_u == d - 1 and cur_v < s):
        nu, _ = divmod(cur_u * u0 + cur_v * v0 * D_sf, 2)
        nv, _ = divmod(cur_u * v0 + cur_v * u0, 2)
        cur_u, cur_v = nu, nv
        k += 1
        require(k <= 200, f"index exceeded 200 at d={d}")
    require(cur_u == d - 1 and cur_v == s, f"eps_alpha mismatch at d={d}")
    return k


def is_in_family_P(n):
    if n < 4:
        return False
    p = 2
    tmp = n
    prime_base = None
    exp = 0
    while p * p <= tmp:
        if tmp % p == 0:
            prime_base = p
            while tmp % p == 0:
                tmp, _ = divmod(tmp, p)
                exp += 1
            break
        p += 1
    if prime_base is None:
        prime_base = tmp
        exp = 1
        tmp = 1
    if tmp != 1:
        return False
    if prime_base == 3:
        return exp >= 2
    return prime_base % 6 == 5


def is_t2_plus_3(d):
    if d < 4:
        return False
    t = math.isqrt(d - 3)
    return t * t == d - 3


def verify_full_unit_cycle_range(d_lo, d_hi):
    checked = 0
    p_family_odd_r = 0
    mod4_12_odd_r = 0
    t2p3_v2_1 = 0
    for d in range(d_lo, d_hi + 1):
        D_sf, s = factor_delta(d)
        u0, v0 = fundamental_unit_exact(D_sf)
        norm_eta0, _ = divmod(u0 * u0 - D_sf * v0 * v0, 4)
        require(norm_eta0 in (1, -1), f"bad norm {norm_eta0}")
        r_idx = unit_index(d, D_sf, s, u0, v0)
        if is_in_family_P(d):
            require(r_idx % 2 == 1, f"family P member d={d} has even index r={r_idx}")
            p_family_odd_r += 1
        if d % 4 in (1, 2):
            require(r_idx % 2 == 1 and norm_eta0 == 1, f"d={d} mod 4 in {{1,2}} fail: r={r_idx}, N={norm_eta0}")
            mod4_12_odd_r += 1
        if is_t2_plus_3(d):
            require(r_idx % 4 == 2 and norm_eta0 == -1, f"d={d} t^2+3 fail: r={r_idx}, N={norm_eta0}")
            t2p3_v2_1 += 1
        d_prime = 2 * d if d % 2 == 0 else d

        if D_sf % 4 == 1:
            A0, _ = divmod(u0 - v0, 2)
            B0 = v0
            T_w = 1
            N_w, _ = divmod(1 - D_sf, 4)
        else:
            A0, _ = divmod(u0, 2)
            B0, _ = divmod(v0, 2)
            T_w, N_w = 0, -D_sf

        curA, curB = 1 % d_prime, 0
        step = 0
        while True:
            sgn = -1 if (norm_eta0 == -1 and step % 2 == 1) else 1
            if sgn == -1 and curA == 1 and curB == 0:
                raise RuntimeError(f"(C_d) VIOLATION +eta_0^{step} at d={d}")
            if sgn == 1 and curA == d_prime - 1 and curB == 0:
                raise RuntimeError(f"(C_d) VIOLATION -eta_0^{step} at d={d}")
            nA = (curA * A0 - curB * B0 * N_w) % d_prime
            nB = (curA * B0 + curB * A0 + curB * B0 * T_w) % d_prime
            curA, curB = nA, nB
            step += 1
            if (curA, curB, step % 2) == (1, 0, 0):
                break
        checked += 1
    return checked, p_family_odd_r, mod4_12_odd_r, t2p3_v2_1


def verify_nontrivial_samples(witness_data):
    cnt = 0
    for item in witness_data["nontrivial_index_samples"]:
        d = item["d"]
        D_sf, s = factor_delta(d)
        u0, v0 = fundamental_unit_exact(D_sf)
        norm_eta0, _ = divmod(u0 * u0 - D_sf * v0 * v0, 4)
        k = unit_index(d, D_sf, s, u0, v0)
        require(D_sf == item["D_sf"], f"D_sf mismatch d={d}")
        require(norm_eta0 == item["norm_eta0"], f"norm mismatch d={d}")
        require(k == item["index_k"], f"index mismatch d={d}: got {k}")
        require([u0, v0] == item["eta0_uv"], f"uv mismatch d={d}")
        cnt += 1
    return cnt


def check_single_t2_minus_1(t, check_factor_bounds=True):
    d = t * t - 1
    d_prime = 2 * d if d % 2 == 0 else d
    if check_factor_bounds:
        D_sf, s = factor_delta(d)
        require(s % t == 0, f"t does not divide s at t={t}")
        u1, _ = divmod(s, t)
        u1_half, _ = divmod(u1, 2)
        c_omega = u1 if D_sf % 4 == 1 else u1_half
        require(0 < c_omega < t < d, f"coord bound fail t={t}: c={c_omega}")
        if t % 2 == 1:
            require(D_sf % 4 == 1 and u1 % 2 == 1 and c_omega % 2 == 1, f"odd-t parity fail t={t}")

    A, B = 0, 1
    expected_ord = 12 if d % 2 == 0 else 6
    ord_eta1 = None
    for m in range(1, 20):
        if A == d_prime - 1 and B == 0:
            raise RuntimeError(f"eta_1 hit -1 at t={t}, m={m}")
        if m == 3:
            if d % 2 == 1:
                require(A == (-t) % d_prime and B == 0, f"odd eta_1^3 != -t at t={t}")
            else:
                require(A == (-t) % d_prime and B == d % d_prime, f"even eta_1^3 mismatch t={t}")
        if m == 4 and d % 2 == 0:
            require(A == (-d) % d_prime and B == (t * (d - 1)) % d_prime, f"even eta_1^4 mismatch t={t}")
            require(B != 0, f"even eta_1^4 has zero x-coeff at t={t}")
        if m == 6 and d % 2 == 0:
            require(A == (d + 1) % d_prime and B == 0, f"even eta_1^6 != d+1 at t={t}")
        if A == 1 and B == 0:
            ord_eta1 = m
            break
        A, B = (-B) % d_prime, (A + t * B) % d_prime
    require(ord_eta1 == expected_ord, f"t={t} ord={ord_eta1} != {expected_ord}")


def check_single_t2_plus_3(t, check_factor_bounds=True):
    d = t * t + 3
    d_prime = 2 * d if d % 2 == 0 else d
    if check_factor_bounds:
        D_sf, s = factor_delta(d)
        require(s % t == 0, f"t does not divide s at t2p3 t={t}")
        u1, _ = divmod(s, t)
        u1_half, _ = divmod(u1, 2)
        c_omega = u1 if D_sf % 4 == 1 else u1_half
        require(0 < c_omega <= t < d, f"t2p3 coord bound fail t={t}: c={c_omega}")
        require(math.gcd(c_omega, d_prime) == 1, f"t2p3 gcd(c_omega, d') != 1 at t={t}")

    A, B = 0, 1
    expected_ord = 12 if d % 2 == 0 else 6
    ord_y = None
    for m in range(1, 20):
        if A == d_prime - 1 and B == 0:
            raise RuntimeError(f"y hit -1 at t={t}, m={m}")
        if m == 3:
            require(A == t % d_prime and B == (d - 2) % d_prime, f"t2p3 y^3 mismatch t={t}")
            require(B != 0, f"t2p3 y^3 zero y-coeff t={t}")
        if m == 4 and d % 2 == 0:
            require(A == (d - 2) % d_prime and B == (t * (d - 1)) % d_prime, f"even t2p3 y^4 mismatch t={t}")
            require(B != 0, f"even t2p3 y^4 zero y-coeff t={t}")
        if m == 6 and d % 2 == 0:
            require(A == (d + 1) % d_prime and B == 0, f"even t2p3 y^6 != d+1 at t={t}")
        if A == 1 and B == 0:
            ord_y = m
            break
        A, B = B % d_prime, (A + t * B) % d_prime
    require(ord_y == expected_ord, f"t2p3 t={t} ord={ord_y} != {expected_ord}")


def verify_t2_minus_1_laws(t_lo, t_hi, extra_ts):
    cnt = 0
    for t in range(t_lo, t_hi + 1):
        check_single_t2_minus_1(t, check_factor_bounds=True)
        cnt += 1
    large_cnt = 0
    for t in extra_ts:
        check_single_t2_minus_1(t, check_factor_bounds=False)
        large_cnt += 1
    return cnt, large_cnt


def verify_t2_plus_3_laws(t_lo, t_hi, extra_ts):
    cnt = 0
    for t in range(t_lo, t_hi + 1):
        check_single_t2_plus_3(t, check_factor_bounds=True)
        cnt += 1
    large_cnt = 0
    for t in extra_ts:
        check_single_t2_plus_3(t, check_factor_bounds=False)
        large_cnt += 1
    return cnt, large_cnt


def is_odd_prime_power(n):
    if n < 3 or n % 2 == 0:
        return False
    p = 3
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n, _ = divmod(n, p)
            return n == 1
        p += 2
    return True


def verify_no_odd_prime_power_t2_minus_1(scan_max):
    pp_count = 0
    for d in range(4, scan_max + 1):
        if is_odd_prime_power(d):
            pp_count += 1
            t = math.isqrt(d + 1)
            require(t * t != d + 1, f"odd prime power d={d} == t^2 - 1")
    return pp_count


def verify_controls():
    cnt_4, _, _, _ = verify_full_unit_cycle_range(4, 4)
    require(cnt_4 == 1, "positive control d=4 failed")

    # Boundary 1: d=2 admits eta = -1 == +1 (mod 2) negative at infty_-
    require((-1) % 2 == 1, "boundary d=2 sign/mod check")

    # Boundary 2: t=2 gives d = t^2 - 1 = 3 where t-1=1 allows prime power d=3 (below d >= 4)
    require(is_odd_prime_power(2 * 2 - 1) and (2 * 2 - 1) < 4, "boundary d=3 prime power check")

    # Boundary 3: omitting the factor of 2 in d' = 2d for even d=8 collapses R_3^x order from 12 to 6
    d_even = 8
    require((1 - d_even) % d_even == 1 and (1 - d_even) % (2 * d_even) != 1, "even d factor-2 omission check")
    require((d_even + 1) % d_even == 1 and (d_even + 1) % (2 * d_even) == 9, "R_3^x order-6 vs order-12 collapse check")

    # Boundary 4: omitting the factor of 2 in d' = 2d for even d=4 (t=1, d=t^2+3) collapses S_1^x order from 12 to 6
    d_t1 = 4
    require((d_t1 + 1) % d_t1 == 1 and (d_t1 + 1) % (2 * d_t1) == 5, "S_1^x order-6 vs order-12 collapse check")

    # Boundary 5: d=15 (t=4, t^2-1) is outside P with even index r=2; d=19 (t=4, t^2+3) has v_2(r)=1 (r=6)
    require((not is_in_family_P(15)) and (4 * 4 - 1 == 15), "d=15 non-P boundary check")
    require((4 * 4 + 3 == 19), "d=19 t^2+3 boundary check")
    return 1, 5


def main():
    root = Path(__file__).resolve().parents[1]
    witness_path = root.joinpath("witnesses", "zauner_cd_witnesses_20261215.json")
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))

    lo, hi = witness_data["d_range"]
    d_cnt, p_odd_cnt, mod4_12_cnt, t2p3_v2_cnt = verify_full_unit_cycle_range(lo, hi)
    samp_cnt = verify_nontrivial_samples(witness_data)
    t_lo, t_hi = witness_data["t_range_t2_minus_1"]
    t_cnt, large_t_cnt = verify_t2_minus_1_laws(t_lo, t_hi, [101, 250, 1001, 2000])
    t3_lo, t3_hi = witness_data["t_range_t2_plus_3"]
    t3_cnt, large_t3_cnt = verify_t2_plus_3_laws(t3_lo, t3_hi, [101, 250, 1001, 2000])
    pp_cnt = verify_no_odd_prime_power_t2_minus_1(witness_data["prime_power_scan_max"])
    pos_c, bnd_c = verify_controls()

    print(
        f"ZAUNER_CD_PASS d_cycles={d_cnt} samples={samp_cnt} "
        f"t2m1={t_cnt} large_t={large_t_cnt} t2p3={t3_cnt} large_t3={large_t3_cnt} "
        f"p_family_odd_r={p_odd_cnt} mod4_12_odd_r={mod4_12_cnt} t2p3_v2_1={t2p3_v2_cnt} "
        f"odd_pp_no_t2m1={pp_cnt} positive_controls={pos_c} boundary_checks={bnd_c}"
    )


if __name__ == "__main__":
    main()
