"""Pure-integer verifier for strictly positive favorite-pinned EFX0 obstructions (m >= 10)."""

BASE_M = (
    (2, 2, 2, 2, 0, 2, 1, 0, 0, 1),
    (1, 1, 1, 1, 0, 0, 1, 0, 0, 1),
    (2, 2, 2, 2, 0, 0, 2, 1, 0, 2),
    (2, 2, 2, 2, 0, 2, 1, 0, 0, 1),
)


def build_positive_matrix(m, strict=False):
    scale = m - 4
    mat = []
    for i in range(4):
        row = []
        for g in range(m):
            base_val = BASE_M[i][g] if g < 10 else 0
            val = scale * base_val + 1
            if strict:
                val = 2 * val + (1 if i == g else 0)
            if val <= 0:
                raise RuntimeError("non_positive_entry")
            row.append(val)
        mat.append(tuple(row))
    return tuple(mat)


def is_efx0(mat, bundles):
    for i in range(4):
        lhs = sum(mat[i][g] for g in bundles[i])
        for j in range(4):
            if i == j or not bundles[j]:
                continue
            vals = [mat[i][g] for g in bundles[j]]
            rhs = sum(vals) - min(vals)
            if lhs < rhs:
                return False
    return True


def is_pos_efx(mat, bundles):
    for i in range(4):
        lhs = sum(mat[i][g] for g in bundles[i])
        for j in range(4):
            if i == j or not bundles[j]:
                continue
            pos_vals = [mat[i][g] for g in bundles[j] if mat[i][g] > 0]
            if not pos_vals:
                continue
            rhs = sum(mat[i][g] for g in bundles[j]) - min(pos_vals)
            if lhs < rhs:
                return False
    return True


def enumerate_pinned(mat, m):
    total = 0
    k_counts = [0, 0, 0, 0]
    shapes = {}
    extra = m - 4
    limit = 4 ** extra
    for mask in range(limit):
        bundles = [[i] for i in range(4)]
        tmp = mask
        for g in range(4, m):
            tmp, rem = divmod(tmp, 4)
            bundles[rem].append(g)
        efx0_ok = is_efx0(mat, bundles)
        pos_ok = is_pos_efx(mat, bundles)
        if efx0_ok != pos_ok:
            raise RuntimeError("efx0_pos_mismatch")
        if efx0_ok:
            total += 1
            sh = tuple(sorted(len(b) for b in bundles))
            shapes[sh] = shapes.get(sh, 0) + 1
            k_idx = max(range(4), key=lambda idx: len(bundles[idx]))
            k_counts[k_idx] += 1
    return total, tuple(k_counts), shapes


def family_18_split(m):
    z_goods = [4, 7, 8] + list(range(10, m))
    s_goods = (5, 6, 9)
    survivors = []
    pi1_5_failures = []
    perms = (
        (0, 1, 2), (0, 2, 1), (1, 0, 2),
        (1, 2, 0), (2, 0, 1), (2, 1, 0),
    )
    for k in range(4):
        others = [j for j in range(4) if j != k]
        for p in perms:
            pi_map = {others[idx]: s_goods[p[idx]] for idx in range(3)}
            if k != 2 and pi_map[2] == 5:
                continue
            bundles = [[] for _ in range(4)]
            bundles[k] = [k] + z_goods
            for j in others:
                bundles[j] = [j, pi_map[j]]
            if k != 1 and pi_map[1] == 5:
                pi1_5_failures.append(bundles)
            else:
                survivors.append(bundles)
    return survivors, pi1_5_failures


def check_family_at_m(m):
    survivors, failures = family_18_split(m)
    if len(survivors) != 12 or len(failures) != 6:
        raise RuntimeError("family_split_size_failed")
    for strict in (False, True):
        mat = build_positive_matrix(m, strict=strict)
        for b in survivors:
            if not is_efx0(mat, b) or not is_pos_efx(mat, b):
                raise RuntimeError("survivor_failed")
        for b in failures:
            if is_efx0(mat, b):
                raise RuntimeError("pi1_5_should_fail")
    return len(survivors)


def check_negative_controls():
    count = 0
    m_plus_1 = tuple(tuple(x + 1 for x in row) for row in BASE_M)
    _, _, shapes_m1 = enumerate_pinned(m_plus_1, 10)
    if shapes_m1.get((2, 2, 3, 3), 0) != 64:
        raise RuntimeError("negative_control_m_plus_1_failed")
    count += 1

    mat10 = build_positive_matrix(10, strict=False)
    b_bal = ([0, 4, 5], [1, 6, 7], [2, 9], [3, 8])
    if is_efx0(mat10, b_bal) or is_pos_efx(mat10, b_bal):
        raise RuntimeError("negative_control_b_bal_failed")
    count += 1

    _, failures10 = family_18_split(10)
    if any(is_efx0(mat10, b) for b in failures10):
        raise RuntimeError("negative_control_pi1_5_failed")
    count += 1

    return count


def main():
    m10_tot, m10_k, m10_sh = enumerate_pinned(build_positive_matrix(10, False), 10)
    m10s_tot, m10s_k, m10s_sh = enumerate_pinned(build_positive_matrix(10, True), 10)
    if m10_tot != 12 or m10s_tot != 12 or m10_k != (2, 4, 4, 2) or m10s_k != (2, 4, 4, 2):
        raise RuntimeError("m10_check_failed")
    if list(m10_sh.keys()) != [(2, 2, 2, 4)] or list(m10s_sh.keys()) != [(2, 2, 2, 4)]:
        raise RuntimeError("m10_shape_failed")

    m11_tot, _, m11_sh = enumerate_pinned(build_positive_matrix(11, False), 11)
    m11s_tot, _, m11s_sh = enumerate_pinned(build_positive_matrix(11, True), 11)
    if m11_tot != 12 or m11s_tot != 12:
        raise RuntimeError("m11_check_failed")
    if list(m11_sh.keys()) != [(2, 2, 2, 5)] or list(m11s_sh.keys()) != [(2, 2, 2, 5)]:
        raise RuntimeError("m11_shape_failed")

    for m_val in (12, 15, 20):
        check_family_at_m(m_val)

    neg_cnt = check_negative_controls()
    print(
        f"STRICTLY_POSITIVE_OBSTRUCTION_PASS m10={m10_tot} m10_strict={m10s_tot} "
        f"k_counts=2,4,4,2 m11={m11_tot} m11_strict={m11s_tot} "
        f"family_m12_15_20=12,12,12 negative_controls={neg_cnt}"
    )


if __name__ == "__main__":
    main()
