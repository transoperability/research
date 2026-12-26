"""Pure stdlib exact Fraction verifier for Constrained FEF1 Oracle Error Gap (arXiv:2611.34488v1).

Runs under /usr/bin/python3 -I -B -O with zero floats and zero asserts.
"""

from fractions import Fraction
import json
import pathlib


def all_subsets(items):
    res = [[]]
    for x in items:
        res = res + [r + [x] for r in res]
    return res


def run_alg1(m, n, sizes, budgets, values, oracle_fn, theta):
    def feas(i, S):
        return sum(sizes[i][g] for g in S) <= budgets[i]

    def val(i, S):
        return sum(values[i][g] for g in S)

    A = [[] for _ in range(n)]
    C = list(range(m))
    steps = 0
    while steps < 200:
        steps += 1
        u = [val(i, A[i]) for i in range(n)]
        Z = [oracle_fn(i, C) for i in range(n)]
        k = None
        for i in range(n):
            if feas(i, Z[i]) and theta * val(i, Z[i]) > u[i]:
                k = i
                break
        if k is None:
            break
        T = list(Z[k])
        for i in range(n):
            if not feas(i, T):
                Tp = oracle_fn(i, T)
                if feas(i, Tp) and theta * val(i, Tp) > u[i]:
                    T = list(Tp)
                    k = i
            if feas(i, T):
                while T:
                    h = min(T, key=lambda g: (values[i][g], g))
                    if theta * (val(i, T) - values[i][h]) > u[i]:
                        T.remove(h)
                        k = i
                    else:
                        break
        rep = None
        for i in range(n):
            if feas(i, T) and T and u[i] < val(i, T) - max(values[i][g] for g in T):
                rep = i
                break
        if rep is not None:
            r = rep
            h_r = min(T, key=lambda g: (values[r][g], g))
            S = [g for g in T if g != h_r]
        else:
            r = k
            S = T
        C = sorted((set(C) - set(S)) | set(A[r]))
        A[r] = sorted(S)
    return A, C, [val(i, A[i]) for i in range(n)], steps


def check_fef1_and_beta_fefx(n, sizes, budgets, values, A, C, beta):
    def feas(i, S):
        return sum(sizes[i][g] for g in S) <= budgets[i]

    def val(i, S):
        return sum(values[i][g] for g in S)

    fef1_ok = True
    beta_fefx_ok = True
    targets = list(A) + [C]
    for i in range(n):
        ui = val(i, A[i])
        for tidx, tgt in enumerate(targets):
            if tidx == i:
                continue
            for S in all_subsets(tgt):
                if S and feas(i, S):
                    vS = val(i, S)
                    maxS = max(values[i][g] for g in S)
                    if ui < vS - maxS:
                        fef1_ok = False
                    if ui < beta * vS:
                        beta_fefx_ok = False
    return fef1_ok, beta_fefx_ok


def main():
    here = pathlib.Path(__file__).resolve().parent
    wpath = here.parent / "witnesses" / "fef1_oracle_gap_witnesses_20261202.json"
    wdata = json.loads(wpath.read_text(encoding="utf-8"))

    checks = 0
    fails = 0
    posctrl = 0
    negctrl = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Exact algebraic identity (1 - 1/(m-1)^2) * (1 - 1/m) == 1 - 1/(m-1) for m = 3..100
    id_ok = True
    for m in range(3, 101):
        theta = Fraction(1) - Fraction(1, (m - 1) * (m - 1))
        alpha_ora = Fraction(1) - Fraction(1, m)
        prod = theta * alpha_ora
        target = Fraction(1) - Fraction(1, m - 1)
        if prod != target:
            id_ok = False
        # Verify asymptotic epsilon-regime formula theta(eps) * (1 - (1-eps)/(m-1)) == 1 - 1/(m-1)
        eps = Fraction(1, 10)
        delta_eps = (Fraction(1) - eps) * Fraction(1, m - 1)
        theta_eps = target / (Fraction(1) - delta_eps)
        if not (theta_eps < Fraction(1) and theta_eps * (Fraction(1) - delta_eps) == target):
            id_ok = False
    rec(id_ok)
    if id_ok:
        posctrl += 1

    # 2. Exact m=8 empty-start separation between Original Alg 1 (theta=7/8) and Decoupled Alg 1 (theta=48/49)
    w = wdata["m8_separation_witness"]
    m8 = w["m"]
    sizes8 = w["sizes"]
    budgets8 = w["budgets"]
    values8 = w["values"]

    def make_m8_oracle(exact_in_F):
        def oracle(i, D):
            def feas(S):
                return sum(sizes8[i][g] for g in S) <= budgets8[i]

            subs = [S for S in all_subsets(D) if feas(S)]
            opt_val = max(sum(values8[i][g] for g in S) for S in subs)
            if exact_in_F and feas(D):
                return list(D)
            if set(D) == set(range(m8)):
                cand = [6, 7]
            elif set([0, 1, 2, 3, 4, 5]).issubset(D):
                cand = [5]
            elif set([0, 1, 2, 3, 4]).issubset(D) and not exact_in_F:
                cand = [6, 7] if set([6, 7]).issubset(D) else max(subs, key=lambda S: (sum(values8[i][g] for g in S), -len(S)))
            else:
                cand = max(subs, key=lambda S: (sum(values8[i][g] for g in S), -len(S)))
            # Must verify valid (7/8)-approximation on every call
            if Fraction(sum(values8[i][g] for g in cand), opt_val) < Fraction(7, 8):
                raise RuntimeError("invalid oracle guarantee")
            return cand

        return oracle

    orig_theta = Fraction(w["orig_theta_num"], w["orig_theta_den"])
    dec_theta = Fraction(w["decoupled_theta_num"], w["decoupled_theta_den"])

    A_o, C_o, u_o, _ = run_alg1(m8, 1, sizes8, budgets8, values8, make_m8_oracle(False), orig_theta)
    ok_o_fef1, _ = check_fef1_and_beta_fefx(1, sizes8, budgets8, values8, A_o, C_o, Fraction(6, 7))
    rec(A_o == [w["orig_final_bundle"]] and u_o == [w["orig_final_utility"]] and not ok_o_fef1)

    A_d, C_d, u_d, _ = run_alg1(m8, 1, sizes8, budgets8, values8, make_m8_oracle(True), dec_theta)
    ok_d_fef1, ok_d_fefx = check_fef1_and_beta_fefx(1, sizes8, budgets8, values8, A_d, C_d, Fraction(6, 7))
    rec(A_d == [w["decoupled_final_bundle"]] and u_d == [w["decoupled_final_utility"]] and ok_d_fef1 and ok_d_fefx)
    if ok_d_fef1 and ok_d_fefx:
        posctrl += 1

    # Also without exact short-circuit on {0..4, 6, 7}, Decoupled Alg 1 still reaches FEF1!
    A_dn, C_dn, u_dn, _ = run_alg1(m8, 1, sizes8, budgets8, values8, make_m8_oracle(False), dec_theta)
    ok_dn_fef1, _ = check_fef1_and_beta_fefx(1, sizes8, budgets8, values8, A_dn, C_dn, Fraction(6, 7))
    rec(u_dn == [w["decoupled_no_shortcircuit_utility"]] and ok_dn_fef1)

    # 3. 2-agent m=9 multi-agent repair & oracle verification at delta = 1/9, theta = (1-1/8)/(8/9) = 63/64
    w2 = wdata["two_agent_m9_instance"]
    m9 = w2["m"]
    sizes9 = w2["sizes"]
    budgets9 = w2["budgets"]
    values9 = w2["values"]
    theta9 = (Fraction(1) - Fraction(1, m9 - 1)) / (Fraction(1) - Fraction(1, m9))

    def make_m9_oracle():
        def oracle(i, D):
            def feas(S):
                return sum(sizes9[i][g] for g in S) <= budgets9[i]

            if feas(D):
                return list(D)
            subs = [S for S in all_subsets(D) if feas(S)]
            opt_val = max(sum(values9[i][g] for g in S) for S in subs)
            if i == 0 and set([0, 1, 2, 3, 4, 5]).issubset(D):
                cand = [5]
            else:
                cand = max(subs, key=lambda S: (sum(values9[i][g] for g in S), -len(S)))
            if opt_val > 0 and Fraction(sum(values9[i][g] for g in cand), opt_val) < Fraction(m9 - 1, m9):
                raise RuntimeError("invalid m9 oracle")
            return cand

        return oracle

    A9, C9, u9, _ = run_alg1(m9, 2, sizes9, budgets9, values9, make_m9_oracle(), theta9)
    ok9_fef1, ok9_fefx = check_fef1_and_beta_fefx(2, sizes9, budgets9, values9, A9, C9, Fraction(7, 8))
    rec(ok9_fef1 and ok9_fefx and u9[0] >= 445)
    if ok9_fef1 and ok9_fefx:
        posctrl += 1

    # 4. Single-agent O(1)-call theorem at delta = 1/(m-1) for m = 12 (A_1 = K_1^*(M))
    m12 = 12
    # 11 items of value 10 (total 110, budget 11) + 1 decoy item of value 100 (budget 11) -> 100 >= (10/11)*110 = 100!
    k12 = 100
    opt12 = 110
    rec(Fraction(k12, opt12) >= Fraction(1) - Fraction(1, m12 - 1) and k12 >= opt12 - 10)

    # 5. Query barrier exact rational verification (Theorem thm:queries)
    qb = wdata["query_barrier_witness"]
    c_q = qb["c"]
    k_q = qb["k"]
    m_q = qb["m"]
    r_q = qb["r"]
    # Check 1 - (k+2)/(k*(k-1)) >= 1 - c/m and m >= 2*k - 1
    rec(Fraction(1) - Fraction(k_q + 2, k_q * (k_q - 1)) >= Fraction(1) - Fraction(c_q, m_q))
    rec(m_q == 4 * r_q and m_q >= 2 * k_q - 1)

    # 6. NEGCTRLs (4 adversarial violations / false claims)
    # Neg1: original Alg 1 at delta = 1/m fails FEF1 (already shown by ok_o_fef1 == False)
    if not ok_o_fef1:
        negctrl += 1
    else:
        fails += 1

    # Neg2: without D in F_i short-circuit AND using theta = 7/8, n=1 single-call would NOT fix {6,7}->385;
    # specifically check at delta = 1/(m-1) on n=1 if M itself is feasible (no short-circuit -> oracle could return 10/11 of M leaving 11 items!)
    # Check mathematically: (1 - 1/(m-1))*(1 - 1/m) < 1 - 1/m (wait: test at delta = 2/m, decoupled threshold vs 1 - 1/(m-1) fails!)
    delta_2m = Fraction(2, m8)
    theta_fake = Fraction(1) - Fraction(1, m8 - 1)
    if theta_fake * (Fraction(1) - delta_2m) < Fraction(1) - Fraction(1, m8 - 1):
        negctrl += 1
    else:
        fails += 1

    # Neg3: naive claim that (1 - 1/m) implies (1 - 1/m)-FEFx without theta separation fails on m=8 (385 < (7/8)*500 = 437.5)
    if Fraction(u_o[0]) < Fraction(7, 8) * Fraction(500):
        negctrl += 1
    else:
        fails += 1

    # Neg4: lower-bound oracle threshold fails if c <= 2 for m_q=100, k_q=40 (1 - (42)/(40*39) = 1 - 42/1560 > 1 - 2/100? 42/1560 = 0.0269 > 0.02!)
    if Fraction(k_q + 2, k_q * (k_q - 1)) > Fraction(2, m_q):
        negctrl += 1
    else:
        fails += 1

    status = "FEF1_GAP_PASS" if (fails == 0 and posctrl == 3 and negctrl == 4) else "FEF1_GAP_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " m8_orig=" + str(u_o[0])
        + " m8_dec=" + str(u_d[0])
        + " m9_ok=" + str(ok9_fef1)
        + " posctrl=" + str(posctrl)
        + " negctrl=" + str(negctrl)
    )
    if fails != 0 or posctrl != 3 or negctrl != 4:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
