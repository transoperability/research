def det_int(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    total = 0
    for c in range(n):
        sub = [[M[r][j] for j in range(n) if j != c] for r in range(1, n)]
        term = M[0][c] * det_int(sub)
        if c % 2 == 1:
            total = total - term
        else:
            total = total + term
    return total


def build_M(sig, c, r, d):
    m = len(sig)
    M = [[0 for _ in range(m + 1)] for _ in range(m + 1)]
    for i in range(m):
        nxt = (i + 1) % m
        M[i][nxt] = sig[i]
        M[i][m] = c[i]
        M[m][i] = r[i]
    M[m][m] = d
    return M


def build_M_alpha(sig, c, r, d):
    m = len(sig)
    Ma = [[0 for _ in range(m + 1)] for _ in range(m + 1)]
    for i in range(m):
        nxt = (i + 1) % m
        nxt2 = (i + 2) % m
        Ma[nxt][i] = sig[i]
        Ma[nxt][m] = -sig[i] * c[i]
        Ma[m][nxt] = r[nxt2] * sig[nxt]
    Ma[m][m] = d
    return Ma


def submatrix(M, idx):
    return [[M[a][b] for b in idx] for a in idx]


def check_pivoted_identity(m, sig):
    # Verify det M^alpha[S^c U {m}] == -det M[S U {m}] for all proper nonempty S
    c = [2, -3, 5, -7, 11, -13][:m]
    r = [-1, 3, -2, 4, -5, 6][:m]
    M = build_M(sig, c, r, 17)
    Ma = build_M_alpha(sig, c, r, 17)
    b_det = det_int(submatrix(M, list(range(m))))
    if b_det != -1:
        raise ValueError("Expected det(B) == -1")
    count = 0
    upper = (1 << m) - 1
    for mask in range(1, upper):
        S = [i for i in range(m) if (mask >> i) & 1]
        Sc = [i for i in range(m) if not ((mask >> i) & 1)]
        d1 = det_int(submatrix(M, S + [m]))
        d2 = det_int(submatrix(Ma, Sc + [m]))
        if d2 != -d1:
            raise ValueError("Tucker complementary minor identity failed")
        count = count + 1
    return count


def decode_c(cmask, m):
    c = []
    tmp = cmask
    for _ in range(m):
        q, rem = divmod(tmp, 3)
        c.append(rem - 1)
        tmp = q
    return c


def check_m4_exhaustive():
    classes = [
        ("k4_all_pos", [1, 1, 1, 1], 14, 8, 4),
        ("k0_all_neg", [-1, -1, -1, -1], 14, 8, 4),
        ("k2_adj", [1, 1, -1, -1], 15, 11, 4),
        ("k2_opp", [1, -1, 1, -1], 15, 14, 4),
    ]
    for cname, sig, exp2, exp3, exp4 in classes:
        counts = {1: 0, 2: 0, 3: 0}
        for max_s in [1, 2, 3]:
            for mask in range(1, 16):
                r = [-1 if ((mask >> i) & 1) else 0 for i in range(4)]
                found = False
                for cmask in range(1, 81):
                    c = decode_c(cmask, 4)
                    if c == [0, 0, 0, 0]:
                        continue
                    M0 = build_M(sig, c, r, 0)
                    M1 = build_M(sig, c, r, 7)
                    Ma0 = build_M_alpha(sig, c, r, 0)
                    Ma1 = build_M_alpha(sig, c, r, 7)
                    ok = True
                    for s_mask in range(1, 16):
                        S = [i for i in range(4) if (s_mask >> i) & 1]
                        if len(S) > max_s:
                            continue
                        idx = S + [4]
                        dM0 = det_int(submatrix(M0, idx))
                        dM1 = det_int(submatrix(M1, idx))
                        if dM0 == dM1 and dM0 < 0:
                            ok = False
                            break
                        dMa0 = det_int(submatrix(Ma0, idx))
                        dMa1 = det_int(submatrix(Ma1, idx))
                        if dMa0 == dMa1 and dMa0 < 0:
                            ok = False
                            break
                    if ok:
                        found = True
                        break
                if found:
                    counts[max_s] = counts[max_s] + 1
        if counts[1] != exp2 or counts[2] != exp3 or counts[3] != exp4:
            raise ValueError("Count mismatch for " + cname)
    return 4


def check_higher_m_arc_minors():
    # For m in {4, 5, 6}, check complementary arc minors for all 1 <= s <= m-1
    total = 0
    test_sigs = {
        4: [[1, 1, 1, 1], [-1, -1, -1, -1], [1, 1, -1, -1], [1, -1, 1, -1]],
        5: [[-1, 1, 1, 1, 1], [-1, -1, -1, 1, 1], [-1, -1, -1, -1, -1]],
        6: [[1, 1, 1, 1, 1, 1], [-1, -1, 1, 1, 1, 1], [1, -1, 1, -1, 1, 1]],
    }
    for m, sigs in test_sigs.items():
        for sig in sigs:
            check_pivoted_identity(m, sig)
            r = [-1] + [0 for _ in range(m - 1)]
            for s in range(1, m):
                c = [0 for _ in range(m)]
                c[s - 1] = 1
                M = build_M(sig, c, r, 0)
                Ma = build_M_alpha(sig, c, r, 0)
                d1 = det_int(submatrix(M, list(range(0, s)) + [m]))
                d2 = det_int(submatrix(Ma, list(range(s, m)) + [m]))
                if d1 * d2 != -1:
                    raise ValueError("Arc minor sign opposition failed")
                total = total + 1
    return total


def check_negative_scope_control():
    # m=4, k4_all_pos, N_k={0,1}, c=(1,0,0,0): all order <= 3 mixed minors >= 0,
    # yet order-4 minor Ma[{1,2,3,4}] == -1 < 0.
    sig = [1, 1, 1, 1]
    r = [-1, -1, 0, 0]
    c = [1, 0, 0, 0]
    M = build_M(sig, c, r, 0)
    Ma = build_M_alpha(sig, c, r, 0)
    for s_mask in range(1, 15):
        S = [i for i in range(4) if (s_mask >> i) & 1]
        if len(S) <= 2:
            if det_int(submatrix(M, S + [4])) < 0:
                raise ValueError("Unexpected negative order<=3 minor in M")
            if det_int(submatrix(Ma, S + [4])) < 0:
                raise ValueError("Unexpected negative order<=3 minor in Ma")
    if det_int(submatrix(Ma, [1, 2, 3, 4])) != -1:
        raise ValueError("Expected order-4 minor Ma[{1,2,3,4}] == -1")
    return 1


def main():
    classes_checked = check_m4_exhaustive()
    arc_checks = check_higher_m_arc_minors()
    neg_ctrl = check_negative_scope_control()
    print(
        "SIGNED_CYCLE_HIGHER_MINORS_PASS",
        "m4_classes=" + str(classes_checked),
        "arc_minor_checks=" + str(arc_checks),
        "neg_ctrl=" + str(neg_ctrl),
    )


if __name__ == "__main__":
    main()
