#!/usr/bin/env python3
"""Check exact examples of the analytic activation-memory model."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def act_memory(length: int, c1: Fraction, c2: Fraction):
    lin = c1 * Fraction(length)
    quad = c2 * Fraction(length ** 2)
    return lin, quad, lin + quad


def main() -> None:
    c1 = Fraction(1024)
    c2 = Fraction(1, 4)
    l_star = c1 / c2
    require(l_star == 4096, f"Crossover L* mismatch: {l_star}")

    lin_u, q_u, tot_u = act_memory(512, c1, c2)
    lin_m1, q_m1, tot_m1 = act_memory(512 + 576, c1, c2)
    lin_m2, q_m2, tot_m2 = act_memory(512 + 2304, c1, c2)

    attn_share_u = q_u / tot_u
    attn_share_m2 = q_m2 / tot_m2
    attn_jump = q_m2 / q_m1

    require(attn_share_u == Fraction(1, 9), f"Unimodal attn share mismatch: {attn_share_u}")
    require(attn_jump == Fraction(1936, 289), f"Attention jump mismatch: {attn_jump}")
    require(attn_share_m2 == Fraction(11, 27), f"M2 attn share mismatch: {attn_share_m2}")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: At exact crossover L = 4096, linear == quadratic (attention share == 1/2)
    l_c, q_c, tot_c = act_memory(4096, c1, c2)
    if l_c == q_c and (q_c / tot_c) == Fraction(1, 2):
        neg += 1
    # NEGATIVE_CONTROL 2: Unimodal linear-only predictor (c2=0) underestimates 2x-res multimodal memory by q_m2
    if tot_m2 - lin_m2 == q_m2 and q_m2 > Fraction(2) * tot_u:
        neg += 1
    # NEGATIVE_CONTROL 3: Doubling image resolution (P: 576 -> 2304) multiplies patch-only attention by exact 16x
    if Fraction(2304 ** 2, 576 ** 2) == 16:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_059_GPUOOM_PASS l_star={l_star} share_u={attn_share_u} share_m2={attn_share_m2} "
        f"attn_jump={attn_jump} patch_jump=16 negative_control={neg}"
    )


if __name__ == "__main__":
    main()
