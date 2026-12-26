"""
Exact pure-Python verifier for the complementary upper bound
L(k, s) <= k(s - 1), binary cardinality bound N(k, s) <= 2^{k(s - 1) + 1} - 1,
exact two-factor length L(2, s) = 2(s - 1), and asymptotic length ratio
ell(s) / (s^2 - 1) < 3/4 for finite intersections of partially ordered NFAs.

Contract:
  - Python 3.9+ standard library only
  - 0 float, 0 assert (safe under python3 -I -B and python3 -I -B -O)
  - Exact integer and Fraction arithmetic
"""

from fractions import Fraction
import importlib.util
import math
from pathlib import Path
import sys


def _load_sibling_verifier():
    sibling = Path(__file__).resolve().parent / "verify_ponfa_quadratic.py"
    spec = importlib.util.spec_from_file_location("verify_ponfa_quadratic", sibling)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_vpq = _load_sibling_verifier()
analyze_product_intersection = _vpq.analyze_product_intersection
check_ponfa_and_infinite = _vpq.check_ponfa_and_infinite
expected_card = _vpq.expected_card
expected_len = _vpq.expected_len
make_L0 = _vpq.make_L0
make_L_pre = _vpq.make_L_pre
make_L_suf = _vpq.make_L_suf


def make_exact_count_nfa(s, letter):
    """
    s-state binary PONFA (start=0, accept=s-1) accepting all words over {a, b}
    with exactly s-1 occurrences of `letter`.
    All states carry self-loops on the complementary letter; `letter` steps q -> q+1.
    """
    other = "b" if letter == "a" else "a"
    trans = {}
    for q in range(s):
        step = [q + 1] if q < s - 1 else []
        trans[q] = {letter: step, other: [q]}
    return (s, 0, s - 1, trans)


def find_accepting_run(nfa, word):
    """
    Find an accepting run q_0 -> q_1 -> ... -> q_n of `nfa` on `word` via exact DP.
    Returns list of states of length len(word) + 1, or None if not accepted.
    """
    s, start, acc, trans = nfa
    n = len(word)
    layers = [{start: None}]
    for ch in word:
        prev = layers[-1]
        nxt = {}
        for u in prev:
            for v in trans[u][ch]:
                if v not in nxt:
                    nxt[v] = u
        layers.append(nxt)
    if acc not in layers[n]:
        return None
    run = [0] * (n + 1)
    cur = acc
    for idx in range(n, 0, -1):
        run[idx] = cur
        cur = layers[idx][cur]
    run[0] = cur
    return run


def longest_word_of_family(s):
    """Explicit longest word in I(s): a^{r_1} b a^{r_2} b ... b a^{r_s}."""
    half = s // 2
    blocks = []
    for j in range(1, s + 1):
        rj = (s - j - 1) if j <= half else (j - 2)
        blocks.append("a" * rj)
    return "b".join(blocks)


def main():
    fails = 0

    # 1. Exact strict-increase accounting on the longest word of I(s) for s = 3..7
    witness_ok = 0
    for s in range(3, 8):
        half = s // 2
        nfas = [make_L0(s)]
        for j in range(1, half + 1):
            nfas.append(make_L_pre(s, j))
        for j in range(half + 1, s + 1):
            nfas.append(make_L_suf(s, j))

        w = longest_word_of_family(s)
        ell = expected_len(s)
        upper = (s + 1) * (s - 1)
        if len(w) != ell or ell > upper:
            fails += 1
            continue

        runs = [find_accepting_run(a, w) for a in nfas]
        if any(r is None for r in runs):
            fails += 1
            continue

        # Each run has at most s-1 strict increases, and no position is a simultaneous self-loop
        total_increases = 0
        ok_run = True
        for r in runs:
            inc = sum(1 for t in range(len(w)) if r[t] < r[t + 1])
            if inc > s - 1:
                ok_run = False
            total_increases += inc
        if total_increases > upper:
            ok_run = False
        for t in range(len(w)):
            if all(r[t] == r[t + 1] for r in runs):
                ok_run = False
                break

        if ok_run:
            witness_ok += 1
        else:
            fails += 1

    # 2. Exact two-factor sharpness: L(2, s) = 2(s - 1) for s = 1..7
    two_factor_ok = 0
    for s in range(1, 8):
        a1 = make_exact_count_nfa(s, "a")
        a2 = make_exact_count_nfa(s, "b")
        if not (check_ponfa_and_infinite(a1) and check_ponfa_and_infinite(a2)):
            fails += 1
            continue
        is_fin, card, mlen, _ = analyze_product_intersection([a1, a2])
        if is_fin and card == math.comb(2 * s - 2, s - 1) and mlen == 2 * (s - 1):
            two_factor_ok += 1
        else:
            fails += 1

    # 3. Exact ratio check: ell(s) / (s^2 - 1) < 3/4 for all s in 3..500, approaching 3/4 from below
    ratio_strict_below = 0
    three_quarters = Fraction(3, 4)
    prev_ratio = Fraction(0, 1)
    monotone_ok = True
    for s in range(3, 501):
        ell = expected_len(s)
        upper = s * s - 1
        r = Fraction(ell, upper)
        # Exact identity: 3(s^2 - 1) - 4*ell(s) = 2s + 1 (even s) or 2s + 2 (odd s)
        diff_num = 3 * upper - 4 * ell
        expected_diff = 2 * s + 1 if (s % 2 == 0) else 2 * s + 2
        if r < three_quarters and diff_num == expected_diff:
            ratio_strict_below += 1
        else:
            fails += 1
        if r <= prev_ratio:
            monotone_ok = False
        prev_ratio = r
    if not monotone_ok:
        fails += 1
    gap_500 = three_quarters - Fraction(expected_len(500), 500 * 500 - 1)
    if gap_500 != Fraction(1001, 4 * 249999):
        fails += 1

    # 4. Exact binary cardinality upper bound checks:
    #    - P(s) <= 2^{s^2} - 1 for s = 3..30
    #    - comb(2s, s) - 1 <= 2^{2s-1} - 1 for s = 1..30 (equality at s=1, strict for s>=2)
    card_bounds_ok = 0
    for s in range(3, 31):
        if expected_card(s) <= (1 << (s * s)) - 1:
            card_bounds_ok += 1
        else:
            fails += 1
    bc_bounds_ok = 0
    for s in range(1, 31):
        bc = math.comb(2 * s, s) - 1
        ub = (1 << (2 * s - 1)) - 1
        if (s == 1 and bc == ub) or (s >= 2 and bc < ub):
            bc_bounds_ok += 1
        else:
            fails += 1

    # 5. Edge cases:
    #    (a) Empty intersection of two infinite 2-state PONFAs (a+ and b+)
    edge_ok = 0
    nfa_a_plus = (2, 0, 1, {0: {"a": [1], "b": []}, 1: {"a": [1], "b": []}})
    nfa_b_plus = (2, 0, 1, {0: {"a": [], "b": [1]}, 1: {"a": [], "b": [1]}})
    if check_ponfa_and_infinite(nfa_a_plus) and check_ponfa_and_infinite(nfa_b_plus):
        is_fin, card, mlen, tsize = analyze_product_intersection([nfa_a_plus, nfa_b_plus])
        if is_fin and card == 0 and mlen == -1 and tsize == 0:
            edge_ok += 1
        else:
            fails += 1
    else:
        fails += 1

    #    (b) Simultaneous self-loop pumping witness (k=2, s=2, word 'aba' of length 3 > 2(2-1)=2)
    nfa_aba = (2, 0, 1, {0: {"a": [0], "b": [1]}, 1: {"a": [1], "b": []}})
    r1 = find_accepting_run(nfa_aba, "aba")
    r2 = find_accepting_run(nfa_aba, "aba")
    has_sim_loop = (
        r1 is not None
        and r2 is not None
        and any(r1[t] == r1[t + 1] and r2[t] == r2[t + 1] for t in range(3))
    )
    is_fin_loop, _, _, _ = analyze_product_intersection([nfa_aba, nfa_aba])
    if has_sim_loop and (not is_fin_loop):
        edge_ok += 1
    else:
        fails += 1

    if fails != 0:
        print(f"PONFA_UPPER_FAIL fails={fails}")
        sys.exit(1)

    print(
        "PONFA_UPPER_PASS "
        f"witness_s3to7={witness_ok}/5 "
        f"two_factor_L2_s1to7={two_factor_ok}/7 "
        f"ratio_strict_below_3_4_s3to500={ratio_strict_below}/498 "
        f"card_ub_s3to30={card_bounds_ok}/28 "
        f"bc_ub_s1to30={bc_bounds_ok}/30 "
        f"edge_cases={edge_ok}/2"
    )


if __name__ == "__main__":
    main()
