import sys
from itertools import combinations, permutations


def ceil_div(num, den):
    q, r = divmod(num, den)
    if r != 0:
        return q + 1
    return q


def floor_div(num, den):
    q, _ = divmod(num, den)
    return q


def popcount(x):
    return bin(x).count("1")


def griesmer_min_n(k, d):
    total = 0
    den = 1
    for _ in range(k):
        total += ceil_div(d, den)
        den *= 2
    return total


def has_circular_adjacent_pair(mask, n):
    if (mask & 1) and ((mask >> (n - 1)) & 1):
        return True
    return (mask & (mask >> 1)) != 0


def is_valid_circular_mixed(rows, n, t):
    k = len(rows)
    for m in range(1, 1 << k):
        cw = 0
        for i in range(k):
            if (m >> i) & 1:
                cw ^= rows[i]
        w = popcount(cw)
        if w <= t + 1:
            return False
        if w == t + 2 and has_circular_adjacent_pair(cw, n):
            return False
    return True


def check_t1_r3_k3_impossible():
    # Exhaustive check: no [6, 3, 3] code avoids circular adjacent pairs in weight-3 codewords.
    for cols in combinations(range(1, 8), 6):
        for perm in permutations(cols):
            ok = True
            for i in range(6):
                for j in range(i + 1, 6):
                    for l in range(j + 1, 6):
                        if (perm[i] ^ perm[j] ^ perm[l]) == 0:
                            mask = (1 << i) | (1 << j) | (1 << l)
                            if has_circular_adjacent_pair(mask, 6):
                                ok = False
                                break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                raise RuntimeError("unexpected [6,3,3] witness")
    return 1


def check_t2_r4_k3_impossible(caps8):
    # Verify all 120 seven-element caps in F_2^4 \ {0} lie in at least one 8-cap (hyperplane complement).
    caps7_count = 0
    for sub7 in combinations(range(1, 16), 7):
        sub7_set = set(sub7)
        ok_cap = True
        for a, b in combinations(sub7, 2):
            if (a ^ b) in sub7_set - {a, b}:
                ok_cap = False
                break
        if ok_cap:
            caps7_count += 1
            if not any(sub7_set.issubset(c8) for c8 in caps8):
                raise RuntimeError("found 7-cap not contained in any hyperplane complement")
    if caps7_count != 120:
        raise RuntimeError(f"expected 120 7-caps in F_2^4 \\ {{0}}, got {caps7_count}")

    # By GL(4,2) transitivity on hyperplane complements and their elements, it suffices
    # to check orderings of 7 of the 8 odd-weight vectors with the first column fixed to 1.
    odd_vecs = [v for v in range(1, 16) if popcount(v) in (1, 3)]
    for perm in permutations(odd_vecs, 7):
        if perm[0] != 1:
            continue
        ok = True
        for a, b, c, d in combinations(range(7), 4):
            if (perm[a] ^ perm[b] ^ perm[c] ^ perm[d]) == 0:
                mask = (1 << a) | (1 << b) | (1 << c) | (1 << d)
                if has_circular_adjacent_pair(mask, 7):
                    ok = False
                    break
        if ok:
            raise RuntimeError("unexpected [7,3,4] witness")
    return caps7_count


def check_t1_r3_k4_impossible():
    # Every [7, 4, 3] code uses all 7 nonzero vectors of F_2^3 as parity-check columns,
    # so h_0 ^ h_1 equals some remaining column h_j (j >= 2), giving weight-3 codeword {0, 1, j}.
    for cols in combinations(range(1, 8), 7):
        col_set = set(cols)
        for h0, h1 in permutations(cols, 2):
            if (h0 ^ h1) not in col_set - {h0, h1}:
                raise RuntimeError("unexpected [7,4,3] avoiding {0,1}")
    return 1


def find_caps8_and_check_k4():
    # Prove max cap size in F_2^4 \ {0} (no 3 summing to 0) is 8, so k >= 5 (n >= 9) is impossible.
    for sub9 in combinations(range(1, 16), 9):
        sub9_set = set(sub9)
        found_dep = False
        for a, b in combinations(sub9, 2):
            if (a ^ b) in sub9_set - {a, b}:
                found_dep = True
                break
        if not found_dep:
            raise RuntimeError("unexpected 9-cap in F_2^4 \\ {0}")

    # Find all 8-caps in F_2^4 \ {0} and verify every triple (h0, h1, h2) has h0 ^ h1 ^ h2 in cap \ {h0, h1, h2}.
    caps8 = []
    for sub8 in combinations(range(1, 16), 8):
        sub8_set = set(sub8)
        ok_cap = True
        for a, b in combinations(sub8, 2):
            if (a ^ b) in sub8_set - {a, b}:
                ok_cap = False
                break
        if ok_cap:
            caps8.append(sub8_set)
    if len(caps8) != 15:
        raise RuntimeError("expected exactly 15 8-caps in F_2^4 \\ {0}")
    for cap in caps8:
        for h0, h1, h2 in combinations(cap, 3):
            if (h0 ^ h1 ^ h2) not in cap - {h0, h1, h2}:
                raise RuntimeError("unexpected [8,4,4] avoiding {0,1}")
    return caps8


def main():
    neg_mode = None
    args = sys.argv[1:]
    if len(args) == 0:
        pass
    elif len(args) == 2 and args[0] == "--negative" and args[1] in ("1", "2"):
        neg_mode = int(args[1])
    else:
        print("usage: verify.py [--negative 1|2]", file=sys.stderr)
        sys.exit(2)

    # 1. Theorem 2: repetition code [t+2, 1, t+2] fails, [t+3, 1, t+3] passes for t=1..8
    rep_checks = 0
    for t in range(1, 9):
        n_fail = t + 2
        row_fail = (1 << n_fail) - 1
        fail_is_valid = is_valid_circular_mixed([row_fail], n_fail, t)
        if neg_mode == 1 and t == 1:
            # False claim: the [3,1,3] repetition code is valid at t=1. It must be rejected.
            if not fail_is_valid:
                print(f"NEGATIVE_CAUGHT mode=1: repetition [{n_fail},1,{n_fail}] falsely claimed valid at t={t}", file=sys.stderr)
                sys.exit(1)
            raise RuntimeError("negative control 1 was not caught")
        if fail_is_valid:
            raise RuntimeError("repetition [t+2,1,t+2] should fail")
        n_pass = t + 3
        row_pass = (1 << n_pass) - 1
        if not is_valid_circular_mixed([row_pass], n_pass, t):
            raise RuntimeError("repetition [t+3,1,t+3] should pass")
        rep_checks += 1

    # 2. Theorem 3: Griesmer + independence-number plateau checks for t=1..10 (sample k=2..6)
    plateau_checks = 0
    for t in range(1, 11):
        r_end = t + 1 + ceil_div(t, 2)
        for r in range(t + 2, r_end + 1):
            for k in range(2, 7):
                n = r + k
                g_d2 = griesmer_min_n(k, t + 2)
                g_d3 = griesmer_min_n(k, t + 3)
                if r < r_end:
                    if g_d2 <= n:
                        raise RuntimeError("unexpected Griesmer feasibility below r_end")
                else:
                    if k == 2:
                        if g_d3 <= n:
                            raise RuntimeError("unexpected k=2 d=t+3 feasibility at r_end")
                        alpha_cn = floor_div(n, 2)
                        if alpha_cn >= t + 2:
                            raise RuntimeError("unexpected alpha(C_n) >= t+2")
                    elif t >= 3:
                        if g_d2 <= n:
                            raise RuntimeError("unexpected k>=3 feasibility at r_end for t>=3")
            plateau_checks += 1

    t1_ex = check_t1_r3_k3_impossible()
    t1_k4 = check_t1_r3_k4_impossible()
    caps8 = find_caps8_and_check_k4()
    t2_caps7 = check_t2_r4_k3_impossible(caps8)
    t2_k4_caps = len(caps8)

    # 3. Theorem 4: equal-block [3m, 2, 2m] Plotkin witness for m = ceil((t+3)/2), t=1..8
    plotkin_checks = 0
    for t in range(1, 9):
        m = ceil_div(t + 3, 2)
        n = 3 * m
        block = (1 << m) - 1
        row1 = (block << (2 * m)) | (block << m)
        row2 = (block << m) | block
        if not is_valid_circular_mixed([row1, row2], n, t):
            raise RuntimeError("Plotkin [3m, 2, 2m] witness failed")
        plotkin_checks += 1

    # 4. Theorem 5: unequal-block [n, 2, t+3] witness for t=1..10
    unequal_checks = 0
    for t in range(1, 11):
        d = t + 3
        a = ceil_div(d, 2)
        b = floor_div(d, 2)
        c = ceil_div(d, 2)
        n = a + b + c
        # (1,0)^T repeated a times, (1,1)^T repeated b times, (0,1)^T repeated c times
        row1 = (((1 << a) - 1) << (b + c)) | (((1 << b) - 1) << c)
        row2 = ((1 << (b + c)) - 1)
        valid = is_valid_circular_mixed([row1, row2], n, t)
        if neg_mode == 2 and t == 2:
            # Perturb row1 by dropping one coordinate from block 1 -> weight d-1 = t+2 containing adjacent pair
            bad_row1 = row1 & ~(1 << (b + c))
            valid = is_valid_circular_mixed([bad_row1, row2], n, t)
            if not valid:
                print(f"NEGATIVE_CAUGHT mode=2: perturbed unequal-block code rejected at t={t}", file=sys.stderr)
                sys.exit(1)
        if not valid:
            raise RuntimeError(f"unequal-block [{n}, 2, {d}] witness failed at t={t}")
        unequal_checks += 1

    print(
        f"CIRCULAR_GENERAL_T_PASS rep={rep_checks} plateau={plateau_checks} "
        f"t1_ex={t1_ex} t1_k4={t1_k4} t2_caps7={t2_caps7} t2_k4_caps={t2_k4_caps} "
        f"plotkin={plotkin_checks} unequal={unequal_checks}"
    )


if __name__ == "__main__":
    main()
