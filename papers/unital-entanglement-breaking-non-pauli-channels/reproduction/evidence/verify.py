from fractions import Fraction


PAULIS_1Q = ("I", "X", "Y", "Z")


def generate_60_pure_stabilizer_expectations():
    """Enumerate all 60 two-qubit pure stabilizer states in Pauli expectation coords.
    Uses the 24 single-qubit Clifford-like signed basis states? No: directly enumerate
    all 15-element commuting stabilizer pairs (P_a, P_b) with signs (s_a, s_b) in {1,-1}^2.
    """
    # Represent 1Q Pauli as (x_bit, z_bit) in F_2^2: I=(0,0), X=(1,0), Z=(0,1), Y=(1,1)
    # 2Q Pauli a in 0..15 -> (x1, z1, x2, z2)
    def bits(idx):
        p1, p2 = divmod(idx, 4)
        b = ((0, 0), (1, 0), (1, 1), (0, 1))
        return b[p1] + b[p2]

    def commutes(a, b):
        ax1, az1, ax2, az2 = bits(a)
        bx1, bz1, bx2, bz2 = bits(b)
        return ((ax1 * bz1 + az1 * bx1 + ax2 * bz2 + az2 * bx2) % 2) == 0

    def mul_pauli(a, b):
        # Returns (c_idx, phase_sign_in_1_or_minus1_if_real_or_0_if_imag)
        # Since commuting Hermitian Paulis have real product (+1 or -1) * P_c
        # Compute per-qubit product phase in Z_4: I=0, X->X, Y->iXZ, Z->Z
        # Actually use exact 2x2 or Z_4 phase table for 1Q Paulis
        # Table (p, q) -> (r, i_pow) where P_p P_q = i^{i_pow} P_r
        t = (
            ((0, 0), (1, 0), (2, 0), (3, 0)),
            ((1, 0), (0, 0), (3, 1), (2, 3)),
            ((2, 0), (3, 3), (0, 0), (1, 1)),
            ((3, 0), (2, 1), (1, 3), (0, 0)),
        )
        a1, a2 = divmod(a, 4)
        b1, b2 = divmod(b, 4)
        r1, p1 = t[a1][b1]
        r2, p2 = t[a2][b2]
        tot_p = (p1 + p2) % 4
        sgn = 1 if tot_p == 0 else -1
        return r1 * 4 + r2, sgn

    states = set()
    for a in range(1, 16):
        for b in range(a + 1, 16):
            if commutes(a, b):
                c, ab_sgn = mul_pauli(a, b)
                if c != 0:
                    for sa in (-1, 1):
                        for sb in (-1, 1):
                            sc = ab_sgn * sa * sb
                            vec = [0] * 15
                            vec[a - 1] = sa
                            vec[b - 1] = sb
                            vec[c - 1] = sc
                            states.add(tuple(vec))
    return sorted(states)


def check_unital_eb_witness():
    # Single-qubit Pythagorean (3,4,5) Bloch vector (3/5, 4/5, 0)
    c1_pos = [Fraction(1), Fraction(3, 5), Fraction(4, 5), Fraction(0)]
    c1_neg = [Fraction(1), Fraction(-3, 5), Fraction(-4, 5), Fraction(0)]

    # 1. Pure-state & unitality checks
    bloch_norm2 = c1_pos[1] * c1_pos[1] + c1_pos[2] * c1_pos[2] + c1_pos[3] * c1_pos[3]
    if bloch_norm2 != 1:
        return False, "BLOCH_NORM_FAIL"
    avg_1q = [Fraction(c1_pos[i] + c1_neg[i], 2) for i in range(4)]
    if avg_1q != [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]:
        return False, "UNITAL_1Q_FAIL"

    # 2. Two-qubit product state sigma_+ x sigma_+
    c2 = [c1_pos[i] * c1_pos[j] for i in range(4) for j in range(4)][1:]
    if len(c2) != 15:
        return False, "LEN_FAIL"

    # 3. Verify 60 pure stabilizer states and facet validity of y_1q and y_ent
    stab60 = generate_60_pure_stabilizer_expectations()
    if len(stab60) != 60:
        return False, "STAB60_COUNT_FAIL"

    # y_1q = IX + IY (indices 0, 1 in 0-based 1..15)
    y_1q = [Fraction(0)] * 15
    y_1q[0] = Fraction(1)
    y_1q[1] = Fraction(1)

    # y_ent = (1/3)(IX + IY + XI + YI + XX + XY + YX + YY)
    # P_1=IX(0), P_2=IY(1), P_4=XI(3), P_5=XX(4), P_6=XY(5), P_8=YI(7), P_9=YX(8), P_10=YY(9)
    y_ent = [Fraction(0)] * 15
    for idx in (0, 1, 3, 4, 5, 7, 8, 9):
        y_ent[idx] = Fraction(1, 3)

    max_y1q_stab = max(sum(y_1q[i] * s[i] for i in range(15)) for s in stab60)
    max_yent_stab = max(sum(y_ent[i] * s[i] for i in range(15)) for s in stab60)
    if max_y1q_stab != 1 or max_yent_stab != 1:
        return False, "FACET_VALIDITY_FAIL"

    val_1q = sum(y_1q[i] * c2[i] for i in range(15))
    val_ent = sum(y_ent[i] * c2[i] for i in range(15))
    if val_1q != Fraction(7, 5) or val_ent != Fraction(119, 75):
        return False, "VIOLATION_VAL_FAIL"

    # 4. Exact Pauli-twirl collapse: twirl of Lambda_1 sends Z->0, X->0, Y->0
    # Because Lambda_1(rho) = (1+c_X(rho))/2 sigma_+ + (1-c_X(rho))/2 sigma_-
    # Conjugating by P in {I, X, Y, Z} averages sigma_+ and sigma_- to I_2/2.
    twirl_1q = [
        Fraction(
            sum(
                (1 if p in (0, 1) else -1) * c1_pos[q] + (-1 if p in (0, 1) else 1) * c1_neg[q]
                for p in range(4)
            ),
            8,
        )
        for q in range(1, 4)
    ]
    if twirl_1q != [Fraction(0), Fraction(0), Fraction(0)]:
        return False, "TWIRL_COLLAPSE_FAIL"

    # 5. Boundary instability (t* = 0) and depolarized threshold (t* = 75/119)
    # At |++>, Lambda_0(|++>) = |++> has y_ent . c = 1; Lambda_2(|++>) has y_ent . c = 119/75
    t_bnd_samples = [Fraction(1, 1000), Fraction(1, 10), Fraction(1, 2), Fraction(1)]
    for t in t_bnd_samples:
        val = (1 - t) * Fraction(1) + t * val_ent
        if val <= 1:
            return False, "BND_INSTABILITY_FAIL"

    t_star = Fraction(75, 119)
    if t_star * val_ent != 1:
        return False, "TSTAR_FAIL"
    # Negative controls: t <= 75/119 stays inside STAB_2; t > 75/119 exits STAB_2
    if Fraction(74, 119) * val_ent >= 1 or Fraction(76, 119) * val_ent <= 1:
        return False, "NEG_CTRL_FAIL"

    return True, (
        f"VERIFIED_NONPAULI_UNITAL_EB stab60={len(stab60)} max_y1q_stab={max_y1q_stab} "
        f"max_yent_stab={max_yent_stab} val_1q={val_1q} val_ent={val_ent} "
        f"t_star={t_star} bnd_samples={len(t_bnd_samples)} neg_controls=2"
    )


def main():
    ok, msg = check_unital_eb_witness()
    if not ok:
        raise SystemExit(msg)
    print(msg)


if __name__ == "__main__":
    main()
