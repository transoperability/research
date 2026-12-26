from fractions import Fraction


def compute():
    # Primary source: NAVER Cloud HyperCLOVA X Team (Kang Min Yoo et al.)
    # arXiv:2506.22403v2 (2025-07-01): HyperCLOVA X THINK Technical Report
    # Dual-mode inference: detailed rationale (acc a_d, tokens L_d) vs concise mode (acc a_c, tokens L_c)
    a_c = Fraction(3, 4)      # 75% accuracy in concise mode
    l_c = Fraction(100, 1)    # 100 tokens
    a_d = Fraction(17, 20)    # 85% accuracy in detailed rationale mode
    l_d = Fraction(500, 1)    # 500 tokens (5x token budget)

    tpca_c = l_c / a_c        # 400/3 tokens per correct answer
    tpca_d = l_d / a_d        # 10000/17 tokens per correct answer
    tpca_ratio = tpca_d / tpca_c  # 75/17 (~4.41x more tokens per correct answer)

    # Break-even max token ratio L_d / L_c <= a_d / a_c for TPCA parity:
    max_len_ratio = a_d / a_c     # 17/15 (+13.33% max length overhead)

    # Error-penalty break-even: W * (a_d - a_c) > c_T * (L_d - L_c)
    # => W / c_T > (L_d - L_c) / (a_d - a_c) = 400 / (1/10) = 4000
    w_min_ratio = (l_d - l_c) / (a_d - a_c)  # 4000

    # Negative controls (3/3)
    # 1. Zero accuracy gain (a_d == a_c) with longer tokens (l_d > l_c) -> strictly worse TPCA
    nc1_ok = (l_d / a_c) > tpca_c
    # 2. Exactly at token length ratio 17/15 -> TPCA_d == TPCA_c
    nc2_ok = ((l_c * max_len_ratio) / a_d) == tpca_c
    # 3. Low-stakes task (W / c_T = 1000 < 4000) -> concise mode strictly beats detailed mode
    nc3_ok = Fraction(1000, 1) * (a_d - a_c) < (l_d - l_c)

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        tpca_c == Fraction(400, 3)
        and tpca_d == Fraction(10000, 17)
        and tpca_ratio == Fraction(75, 17)
        and max_len_ratio == Fraction(17, 15)
        and w_min_ratio == Fraction(4000, 1)
        and neg_ok == 3
    ):
        raise SystemExit("STUDY_FAIL_093")

    return (
        f"STUDY_93_PASS giant_naver_hyperclova_think tpca_c={tpca_c} "
        f"tpca_d={tpca_d} tpca_ratio={tpca_ratio} "
        f"max_len_ratio={max_len_ratio} w_min={w_min_ratio} negative_control={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
