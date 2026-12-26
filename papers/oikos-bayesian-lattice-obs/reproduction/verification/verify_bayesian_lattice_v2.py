#!/usr/bin/env python3
"""Independent exact-Fraction + Z3 QF_LRA verifier for OIKOS_BAYESIAN_LATTICE_OBS."""
import json
import pathlib
from fractions import Fraction
import z3


def verify_counterexample():
    root = pathlib.Path(__file__).resolve().parents[1]
    d = json.loads((root / "witnesses/bayesian_lattice_witness.json").read_text())["counterexample_3x3_integer"]
    a0 = {int(k): [Fraction(x) for x in v] for k, v in d["a0"].items()}
    b0 = {int(k): [Fraction(x) for x in v] for k, v in d["b0"].items()}
    a1 = {int(k): [Fraction(x) for x in v] for k, v in d["a1"].items()}
    b1 = {int(k): [Fraction(x) for x in v] for k, v in d["b1"].items()}
    a2 = [Fraction(x) for x in d["a2"]]
    b2 = [Fraction(x) for x in d["b2"]]
    K = [(0, 0), (1, 1)]

    def stable(mu, p):
        if mu[2] != 2:
            return False, "observability fail: f2 matches non-singleton worker"
        u = {st: [a0[st[0]][mu[0]] + p[0], a1[st[1]][mu[1]] + p[1], a2[mu[2]] + p[2]] for st in K}
        inv = {mu[i]: i for i in range(3)}
        v = {}
        for st in K:
            row = []
            for j in range(3):
                wi = inv[j]
                if wi == 0:
                    row.append(b0[st[0]][j] - p[0])
                elif wi == 1:
                    row.append(b1[st[1]][j] - p[1])
                else:
                    row.append(b2[j] - p[2])
            v[st] = row
        for st in K:
            if any(x < 0 for x in u[st]) or any(x < 0 for x in v[st]):
                return False, "IR fail"
        for st in K:
            as_ = [a0[st[0]], a1[st[1]], a2]
            bs_ = [b0[st[0]], b1[st[1]], b2]
            for wi in range(3):
                for j in (0, 1):
                    if j != mu[wi] and as_[wi][j] + bs_[wi][j] > u[st][wi] + v[st][j]:
                        return False, "informed block"
        v2_val = v[(0, 0)][2]
        assert v[(1, 1)][2] == v2_val
        # Check EVERY acceptance interval (T_k, T_{k+1}] for uninformed firm f2
        for wi, aw, bw in ((0, a0, b0), (1, a1, b1)):
            Ts = sorted({u[st][wi] - aw[st[wi]][2] for st in K})
            for k_idx, Tval in enumerate(Ts):
                upper = Ts[k_idx + 1] if k_idx + 1 < len(Ts) else Tval + 1
                q = Tval + (upper - Tval) / 1000
                D = [st for st in K if aw[st[wi]][2] + q > u[st][wi]]
                Eb = sum(bw[st[wi]][2] for st in D) / len(D)
                if Eb - Tval > v2_val:
                    # Wait for strict interval witness just above Tval
                    gap = Eb - Tval - v2_val
                    q_wit = Tval + min((upper - Tval) / 2, gap / 2)
                    assert Eb - q_wit > v2_val
                    return False, f"uninformed block ({wi}, 2)"
        return True, (u, v)

    ok1, res1 = stable(tuple(d["mu1"]), [Fraction(x) for x in d["p1"]])
    ok2, res2 = stable(tuple(d["mu2"]), [Fraction(x) for x in d["p2"]])
    assert ok1 and ok2
    u1, v1 = res1
    u2, v2 = res2

    uj = [max(u1[(0, 0)][i], u2[(0, 0)][i]) for i in range(3)]
    assert uj == [Fraction(x) for x in d["u_join_t00"]]
    # Check ALL 6 complete matchings for worker-join u_join at t=(0,0):
    # 4 violate f2 observability; remaining 2 fail stability (block or IR).
    all_perms = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    for mu3 in all_perms:
        p3 = [uj[0] - a0[0][mu3[0]], uj[1] - a1[0][mu3[1]], uj[2] - a2[mu3[2]]]
        ok3, _ = stable(mu3, p3)
        assert not ok3

    # Firm-join v_join = (1,3,4): check sum == 8 (equal to total surplus 8 at (0,0);
    # NOT >7!) and refute via the exact 6-permutation observability/IR/blocking exclusion.
    vj = [max(v1[(0, 0)][j], v2[(0, 0)][j]) for j in range(3)]
    assert vj == [Fraction(x) for x in d["v_join_t00"]]
    assert sum(vj) == 8  # Numerical surplus check only (market surplus at (0,0) is 8 in both mu1, mu2)
    b_t00 = [b0[0], b1[0], b2]
    for mu4 in all_perms:
        p4 = [b_t00[i][mu4[i]] - vj[mu4[i]] for i in range(3)]
        ok4, _ = stable(mu4, p4)
        assert not ok4

    # Also verify Product-Stratum UNSAT for 3x3 independent types T={0,1}^2 in Z3!
    s = z3.SolverFor("QF_LRA")
    a0z = [[z3.Real(f"a0_{j}_{b}") for b in (0, 1)] for j in range(3)]
    b0z = [[z3.Real(f"b0_{j}_{b}") for b in (0, 1)] for j in range(3)]
    a1z = [[z3.Real(f"a1_{j}_{b}") for b in (0, 1)] for j in range(3)]
    b1z = [[z3.Real(f"b1_{j}_{b}") for b in (0, 1)] for j in range(3)]
    a2z = [z3.Real(f"a2_{j}") for j in range(3)]
    b2z = [z3.Real(f"b2_{j}") for j in range(3)]
    sts = [(0, 0), (0, 1), (1, 0), (1, 1)]

    def bstab_ind(mu, p):
        u0 = [a0z[mu[0]][t0] + p[0] for (t0, t1) in sts]
        u1 = [a1z[mu[1]][t1] + p[1] for (t0, t1) in sts]
        u2 = [a2z[mu[2]] + p[2] for _ in sts]
        inv = {mu[i]: i for i in range(3)}
        v = [
            [b0z[j][t0] - p[0] for (t0, t1) in sts]
            if inv[j] == 0
            else ([b1z[j][t1] - p[1] for (t0, t1) in sts] if inv[j] == 1 else [b2z[j] - p[2] for _ in sts])
            for j in range(3)
        ]
        c = []
        for si in range(4):
            c.extend([u0[si] >= 0, u1[si] >= 0, u2[si] >= 0, v[0][si] >= 0, v[1][si] >= 0, v[2][si] >= 0])
        for wi, aw, uw, bw in ((0, a0z, u0, b0z), (1, a1z, u1, b1z)):
            for j in (0, 1):
                if j == mu[wi]:
                    continue
                for si, (t0, t1) in enumerate(sts):
                    c.append(aw[j][t0 if wi == 0 else t1] + bw[j][t0 if wi == 0 else t1] <= uw[si] + v[j][si])
        for j in (0, 1):
            if j == mu[2]:
                continue
            for si in range(4):
                c.append(a2z[j] + b2z[j] <= u2[si] + v[j][si])
        T0, T1 = u0[0] - a0z[2][0], u0[2] - a0z[2][1]
        c.append(z3.Or(T0 >= T1, b0z[2][0] - T0 <= v[2][0]))
        c.append(z3.Or(T1 >= T0, b0z[2][1] - T1 <= v[2][0]))
        Eb0 = (b0z[2][0] + b0z[2][1]) / 2
        c.append(z3.Or(z3.And(T0 >= T1, Eb0 - T0 <= v[2][0]), z3.And(T1 >= T0, Eb0 - T1 <= v[2][0])))
        U0, U1 = u1[0] - a1z[2][0], u1[1] - a1z[2][1]
        c.append(z3.Or(U0 >= U1, b1z[2][0] - U0 <= v[2][0]))
        c.append(z3.Or(U1 >= U0, b1z[2][1] - U1 <= v[2][0]))
        Eb1 = (b1z[2][0] + b1z[2][1]) / 2
        c.append(z3.Or(z3.And(U0 >= U1, Eb1 - U0 <= v[2][0]), z3.And(U1 >= U0, Eb1 - U1 <= v[2][0])))
        return u0, u1, u2, z3.And(c)

    p1 = [z3.Real(f"p1_{i}") for i in range(3)]
    u1_0, u1_1, u1_2, ok1z = bstab_ind((0, 1, 2), p1)
    s.add(ok1z)
    p2 = [z3.Real(f"p2_{i}") for i in range(3)]
    u2_0, u2_1, u2_2, ok2z = bstab_ind((1, 0, 2), p2)
    s.add(ok2z)
    ujz = [
        z3.If(u1_0[0] >= u2_0[0], u1_0[0], u2_0[0]),
        z3.If(u1_1[0] >= u2_1[0], u1_1[0], u2_1[0]),
        z3.If(u1_2[0] >= u2_2[0], u1_2[0], u2_2[0]),
    ]
    for mu3 in ((0, 1, 2), (1, 0, 2)):
        p3 = [ujz[0] - a0z[mu3[0]][0], ujz[1] - a1z[mu3[1]][0], ujz[2] - a2z[mu3[2]]]
        _, _, _, ok3z = bstab_ind(mu3, p3)
        s.add(z3.Not(ok3z))
    assert s.check() == z3.unsat
    print("OIKOS_BAYESIAN_LATTICE_OBS_PASS counterexample_verified=True prod_stratum_3x3_unsat=True")


if __name__ == "__main__":
    verify_counterexample()
