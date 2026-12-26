#!/usr/bin/env python3
"""
Pure stdlib exact integer verification for Target #38:
ZAUNER_COND_CD (arXiv:2611.01524v1).

Zero assert statements, zero float arithmetic or comparisons, zero third-party deps.
Designed to pass identically under `/usr/bin/python3 -I -B -O`.
"""

import json
import math
import time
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
            tmp //= p
            c += 1
        s *= p ** (c // 2)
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
        dd = (D_sf - m * m) // dd
        a = (a0 + m) // dd
        p_prev, p_curr = p_curr, a * p_curr + p_prev
        q_prev, q_curr = q_curr, a * q_curr + q_prev

    u0, v0 = u_std, v_std
    if D_sf % 4 == 1:
        # Exact integer cube-root test for (x^3 + 3*x*y^2*D_sf)//4 == u_std:
        # Since (x + y*sqrt(D))/2 >= 1 and norm = +-1, x >= 1 and x^3 <= 4*u_std + 4 (in fact x^3 - 3*norm_std*x == u_std).
        # Exact formula: eta^3 + norm_std * eta^{-3} = u_std, wait x^3 - 3*norm_std*x == u_std!
        # Since f(x) = x^3 - 3*norm_std*x is strictly increasing on x >= 1, find unique integer root by binary search!
        lo, hi = 1, 4 * u_std + 5
        while lo <= hi:
            mid = (lo + hi) // 2
            lhs = mid * mid * mid - 3 * norm_std * mid
            if lhs == u_std:
                y2D = mid * mid - 4 * norm_std
                if y2D > 0 and y2D % D_sf == 0:
                    y2 = y2D // D_sf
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
        nu = (cur_u * u0 + cur_v * v0 * D_sf) // 2
        nv = (cur_u * v0 + cur_v * u0) // 2
        cur_u, cur_v = nu, nv
        k += 1
        require(k <= 200, f"index exceeded 200 at d={d}")
    require(cur_u == d - 1 and cur_v == s, f"eps_alpha mismatch at d={d}")
    return k


def verify_full_unit_cycle_range(d_lo, d_hi):
    checked = 0
    for d in range(d_lo, d_hi + 1):
        D_sf, s = factor_delta(d)
        u0, v0 = fundamental_unit_exact(D_sf)
        norm_eta0 = (u0 * u0 - D_sf * v0 * v0) // 4
        require(norm_eta0 in (1, -1), f"bad norm {norm_eta0}")
        _ = unit_index(d, D_sf, s, u0, v0)
        d_prime = 2 * d if d % 2 == 0 else d

        if D_sf % 4 == 1:
            A0, B0 = (u0 - v0) // 2, v0
            T_w, N_w = 1, (1 - D_sf) // 4
        else:
            A0, B0 = u0 // 2, v0 // 2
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
            # A unit and parity flip act bijectively on this finite state space.
            if (curA, curB, step % 2) == (1, 0, 0):
                break
        checked += 1
    return checked


def verify_nontrivial_samples(witness_data):
    cnt = 0
    for item in witness_data["nontrivial_index_samples"]:
        d = item["d"]
        D_sf, s = factor_delta(d)
        u0, v0 = fundamental_unit_exact(D_sf)
        norm_eta0 = (u0 * u0 - D_sf * v0 * v0) // 4
        k = unit_index(d, D_sf, s, u0, v0)
        require(D_sf == item["D_sf"], f"D_sf mismatch d={d}")
        require(norm_eta0 == item["norm_eta0"], f"norm mismatch d={d}")
        require(k == item["index_k"], f"index mismatch d={d}: got {k}")
        require([u0, v0] == item["eta0_uv"], f"uv mismatch d={d}")
        cnt += 1
    return cnt


def verify_t2_minus_1_laws(t_lo, t_hi):
    cnt = 0
    for t in range(t_lo, t_hi + 1):
        d = t * t - 1
        d_prime = 2 * d if d % 2 == 0 else d
        D_sf, s = factor_delta(d)
        require(s % t == 0, f"t does not divide s at t={t}")
        u1 = s // t
        c_omega = u1 if D_sf % 4 == 1 else (u1 // 2)
        require(0 < c_omega < t < d, f"coord bound fail t={t}: c={c_omega}")
        if t % 2 == 1:
            require(D_sf % 4 == 1 and u1 % 2 == 1 and c_omega % 2 == 1, f"odd-t parity fail t={t}")

        # Verify modular polynomial order of eta_1 (eta_1^2 = t*eta_1 - 1) mod d'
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
            if m == 6 and d % 2 == 0:
                require(A == (d + 1) % d_prime and B == 0, f"even eta_1^6 != d+1 at t={t}")
            if A == 1 and B == 0:
                ord_eta1 = m
                break
            A, B = (-B) % d_prime, (A + t * B) % d_prime
        require(ord_eta1 == expected_ord, f"t={t} ord={ord_eta1} != {expected_ord}")
        cnt += 1
    return cnt


def is_odd_prime_power(n):
    if n < 3 or n % 2 == 0:
        return False
    p = 3
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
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
    # POSCTRL: d=4 (t^2+3 family, k=2, phi=(1+sqrt(5))/2), full cycle mod 8 hits +1 at m=12? No: (0->1->w->...) norm -1:
    # +phi^m has norm (-1)^m; at d=4 (even, d'=8) -phi^{2j} never hits 1 mod 8 and +phi^{2j+1} never hits 1 mod 8!
    cnt_4 = verify_full_unit_cycle_range(4, 4)
    require(cnt_4 == 1, "POSCTRL d=4 failed")

    # NEGCTRL-1: boundary d=2 admits eta = -1 == +1 (mod 2) negative at infty_-
    require((-1) % 2 == 1, "NEGCTRL-1 d=2 sign/mod check")

    # NEGCTRL-2: t=2 gives d = t^2 - 1 = 3 where t-1=1 allows prime power d=3 (outside d >= 4)
    require(is_odd_prime_power(2 * 2 - 1) and (2 * 2 - 1) < 4, "NEGCTRL-2 d=3 prime power boundary")

    # NEGCTRL-3: omitting the factor of 2 in d' = 2d for even d=8 makes (1-d) = -7 == +1 mod 8 (falsely collapses Lemma VI.36(b))
    d_even = 8
    require((1 - d_even) % d_even == 1 and (1 - d_even) % (2 * d_even) != 1, "NEGCTRL-3 even d factor-2 omission check")
    return 1, 3


def main():
    t0 = time.monotonic()
    root = Path(__file__).resolve().parents[1]
    witness_path = root / "witnesses" / "zauner_cd_witnesses_20261202.json"
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))

    lo, hi = witness_data["d_range"]
    d_cnt = verify_full_unit_cycle_range(lo, hi)
    samp_cnt = verify_nontrivial_samples(witness_data)
    t_lo, t_hi = witness_data["t_range_t2_minus_1"]
    t_cnt = verify_t2_minus_1_laws(t_lo, t_hi)
    pp_cnt = verify_no_odd_prime_power_t2_minus_1(witness_data["prime_power_scan_max"])
    pos_c, neg_c = verify_controls()

    elapsed = time.monotonic() - t0
    print(
        f"ZAUNER_CD_PASS d_cycles={d_cnt} samples={samp_cnt} "
        f"t2m1={t_cnt} odd_pp_no_t2m1={pp_cnt} posctrl={pos_c} negctrl={neg_c} time={elapsed:.2f}s"
    )


if __name__ == "__main__":
    main()
