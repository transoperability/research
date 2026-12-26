"""Pure stdlib exact verifier for Strong Contingency Logic over K4/S4/K5/K45/S5 (arXiv:2611.29182v1).

Runs under /usr/bin/python3 -I -B -O with zero floats and zero asserts.
"""

import json
import os


def ev(f, R, V, n, cache):
    if f in cache:
        return cache[f]
    k = f[0]
    mask = (1 << n) - 1
    if k == "p":
        res = V[f[1]]
    elif k == "not":
        res = mask ^ ev(f[1], R, V, n, cache)
    elif k == "and":
        res = ev(f[1], R, V, n, cache) & ev(f[2], R, V, n, cache)
    elif k == "or":
        res = ev(f[1], R, V, n, cache) | ev(f[2], R, V, n, cache)
    elif k == "imp":
        res = (mask ^ ev(f[1], R, V, n, cache)) | ev(f[2], R, V, n, cache)
    elif k == "iff":
        res = (mask ^ (ev(f[1], R, V, n, cache) ^ ev(f[2], R, V, n, cache)))
    elif k == "tc":
        a = ev(f[1], R, V, n, cache)
        res = 0
        for w in range(n):
            nb = R[w] & (mask ^ (1 << w))
            if (nb & a) == nb or (nb & a) == 0:
                res |= (1 << w)
    else:
        raise ValueError("unknown operator")
    cache[f] = res
    return res


def BD(psi, phi):
    return ("and", ("tc", phi), ("tc", ("imp", psi, phi)))


def is_trans(R, n):
    for a in range(n):
        row = R[a]
        for b in range(n):
            if (row >> b) & 1:
                if (row & R[b]) != R[b]:
                    return False
    return True


def is_refl(R, n):
    for a in range(n):
        if not ((R[a] >> a) & 1):
            return False
    return True


def is_sym(R, n):
    for a in range(n):
        for b in range(n):
            if ((R[a] >> b) & 1) != ((R[b] >> a) & 1):
                return False
    return True


def is_eucl(R, n):
    for a in range(n):
        row = R[a]
        for b in range(n):
            if (row >> b) & 1:
                if (row & R[b]) != row:
                    return False
    return True


def is_ser(R, n):
    for a in range(n):
        if R[a] == 0:
            return False
    return True


def irref(R, n):
    mask = (1 << n) - 1
    return tuple(R[i] & (mask ^ (1 << i)) for i in range(n))


def is_weak_trans_irref(R, n):
    for a in range(n):
        if (R[a] >> a) & 1:
            return False
    for a in range(n):
        for b in range(n):
            if (R[a] >> b) & 1:
                for c in range(n):
                    if c != a and ((R[b] >> c) & 1) and not ((R[a] >> c) & 1):
                        return False
    return True


def check_valid_on_frames(f, frames, n):
    all_mask = (1 << n) - 1
    lim = 1 << n
    for R in frames:
        for vp in range(lim):
            for vq in range(lim):
                for vr in range(lim):
                    if ev(f, R, (vp, vq, vr), n, {}) != all_mask:
                        return False
    return True


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "strong_contingency_witnesses_20261202.json")
    with open(wpath, "r", encoding="utf-8") as wf:
        wdata = json.load(wf)
    exp_counts = wdata["irreflexive_reduction_counts_n1_to_4"]

    p = ("p", 0)
    q = ("p", 1)
    r = ("p", 2)

    A4_2 = ("imp", ("not", ("tc", r)), ("imp", ("and", p, BD(r, p)), BD(r, BD(q, p))))
    A5_nt = ("imp", ("not", ("tc", r)), ("imp", ("and", ("not", p), BD(r, p)), BD(r, ("not", ("tc", p)))))
    A5_triv = (
        "imp",
        ("not", ("tc", r)),
        (
            "imp",
            ("and", p, ("and", ("not", BD(r, p)), ("not", BD(r, ("not", ("tc", p)))))),
            BD(r, ("iff", ("tc", p), ("not", p))),
        ),
    )
    A5_eucl = (
        "imp",
        ("not", ("tc", r)),
        ("imp", ("not", BD(r, p)), BD(r, ("imp", ("and", p, ("not", ("tc", q))), ("not", BD(q, p))))),
    )

    checks = 0
    fails = 0
    positive_controls = 0
    negative_controls = 0

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Exhaustive irreflexive reduction collapses on n=1..4
    k4_n4_ir = []
    s5_n4_frames = []
    for n in (1, 2, 3, 4):
        all_mask = (1 << n) - 1
        k4_ir = set()
        kd4_ir = set()
        s4_ir = set()
        k5_ir = set()
        kd5_ir = set()
        k45_ir = set()
        kd45_ir = set()
        kb5_ir = set()
        s5_ir = set()
        k4_count = 0
        for bits in range(1 << (n * n)):
            R = tuple((bits >> (i * n)) & all_mask for i in range(n))
            tr = is_trans(R, n)
            rf = is_refl(R, n)
            sr = is_ser(R, n)
            eu = is_eucl(R, n)
            sy = is_sym(R, n)
            ir = irref(R, n)
            if tr:
                k4_count += 1
                k4_ir.add(ir)
                if sr:
                    kd4_ir.add(ir)
                if rf:
                    s4_ir.add(ir)
            if eu:
                k5_ir.add(ir)
                if sr:
                    kd5_ir.add(ir)
                if tr:
                    k45_ir.add(ir)
                    if sr:
                        kd45_ir.add(ir)
                if sy:
                    kb5_ir.add(ir)
                if rf:
                    s5_ir.add(ir)
                    if n == 4:
                        s5_n4_frames.append(R)
        idx = n - 1
        rec(k4_ir == kd4_ir == s4_ir and len(k4_ir) == exp_counts["K4"][idx])
        rec(all(is_weak_trans_irref(ir, n) for ir in k4_ir))
        rec(k5_ir == kd5_ir and len(k5_ir) == exp_counts["K5"][idx])
        rec(k45_ir == kd45_ir and len(k45_ir) == exp_counts["K45"][idx])
        rec(kb5_ir == s5_ir and len(s5_ir) == exp_counts["S5"][idx])
        if n == 4:
            rec(k4_count == 3994)
            k4_n4_ir = sorted(k4_ir)

    # 2. Soundness over all 355 distinct K4^{-T} (= 3,994 K4 = 29+ S4) frames at n=4
    ok_a4 = check_valid_on_frames(A4_2, k4_n4_ir, 4)
    rec(ok_a4)
    if ok_a4:
        positive_controls += 1

    # 3. Soundness over all 15 S5(n=4) frames + 5-clique S5(n=5)
    ok_s5_4 = (
        check_valid_on_frames(A4_2, s5_n4_frames, 4)
        and check_valid_on_frames(A5_nt, s5_n4_frames, 4)
        and check_valid_on_frames(A5_triv, s5_n4_frames, 4)
        and check_valid_on_frames(A5_eucl, s5_n4_frames, 4)
    )
    rec(ok_s5_4)
    if ok_s5_4:
        positive_controls += 1

    R_5clique = (31, 31, 31, 31, 31)
    ok_s5_5 = (
        check_valid_on_frames(A4_2, (R_5clique,), 5)
        and check_valid_on_frames(A5_nt, (R_5clique,), 5)
        and check_valid_on_frames(A5_triv, (R_5clique,), 5)
        and check_valid_on_frames(A5_eucl, (R_5clique,), 5)
    )
    rec(ok_s5_5)
    if ok_s5_5:
        positive_controls += 1

    # 4. positive control: almost-definability identity unconditionally holds on all K4^{-T}(4)
    almost_def = ("imp", ("not", ("tc", r)), ("imp", BD(r, p), ("and", ("tc", p), ("tc", ("imp", q, p)))))
    ok_ad = check_valid_on_frames(almost_def, k4_n4_ir, 4)
    rec(ok_ad)
    if ok_ad:
        positive_controls += 1

    # 5. Strict separation witnesses
    sep = wdata["separating_witnesses"]

    w1 = sep["K4_not_K45_A5_eucl"]
    rec(is_trans(w1["R_bitmasks"], 5) and not is_eucl(w1["R_bitmasks"], 5))
    rec(ev(A5_eucl, w1["R_bitmasks"], w1["V_bitmasks"], 5, {}) == w1["expected_eval_mask"])
    rec(ev(A4_2, w1["R_bitmasks"], w1["V_bitmasks"], 5, {}) == 31)

    w2 = sep["K5_not_K45_A4_2"]
    rec(is_eucl(w2["R_bitmasks"], 4) and not is_trans(w2["R_bitmasks"], 4))
    rec(ev(A4_2, w2["R_bitmasks"], w2["V_bitmasks"], 4, {}) == w2["expected_eval_mask"])

    w3 = sep["B_not_S5_A4_2"]
    rec(is_sym(w3["R_bitmasks"], 4) and not is_trans(w3["R_bitmasks"], 4))
    rec(ev(A4_2, w3["R_bitmasks"], w3["V_bitmasks"], 4, {}) == w3["expected_eval_mask"])

    w4 = sep["KD45_not_S5_A5_nt"]
    rec(is_trans(w4["R_bitmasks"], 3) and is_eucl(w4["R_bitmasks"], 3) and is_ser(w4["R_bitmasks"], 3) and not is_refl(w4["R_bitmasks"], 3))
    rec(ev(A5_nt, w4["R_bitmasks"], w4["V_bitmasks"], 3, {}) == w4["expected_eval_mask"])

    w5 = sep["KD45_not_S5_A5_triv"]
    rec(is_trans(w5["R_bitmasks"], 3) and is_eucl(w5["R_bitmasks"], 3) and is_ser(w5["R_bitmasks"], 3))
    rec(ev(A5_triv, w5["R_bitmasks"], w5["V_bitmasks"], 3, {}) == w5["expected_eval_mask"])

    # 6. negative controls (4 mutated axioms / false collapses MUST fail)
    # Neg1: Dropping phi conjunct in A4_2 (BD(r,p) -> BD(r, BD(q,p))) fails on S5(n=4)
    neg1 = ("imp", ("not", ("tc", r)), ("imp", BD(r, p), BD(r, BD(q, p))))
    if not check_valid_on_frames(neg1, s5_n4_frames, 4):
        negative_controls += 1
    else:
        fails += 1

    # Neg2: Strengthening A5_nt with positive p (p & BD(r,p) -> BD(r, ~tc(p))) fails on S5(n=4)
    neg2 = ("imp", ("not", ("tc", r)), ("imp", ("and", p, BD(r, p)), BD(r, ("not", ("tc", p)))))
    if not check_valid_on_frames(neg2, s5_n4_frames, 4):
        negative_controls += 1
    else:
        fails += 1

    # Neg3: Fan naive Delta4 translation (tc(p) -> tc(tc(p) | q)) fails on K4(n=3): 0->{1,2}, 1->{}, 2->{0,1}
    neg3 = ("imp", ("tc", p), ("tc", ("or", ("tc", p), q)))
    if ev(neg3, (6, 0, 3), (1, 0, 0), 3, {}) != 7:
        negative_controls += 1
    else:
        fails += 1

    # Neg4: Dropping ~BD(r, ~tc(p)) from A5_triv fails on S5(n=4)
    neg4 = ("imp", ("not", ("tc", r)), ("imp", ("and", p, ("not", BD(r, p))), BD(r, ("iff", ("tc", p), ("not", p)))))
    if not check_valid_on_frames(neg4, s5_n4_frames, 4):
        negative_controls += 1
    else:
        fails += 1

    status = "STRONGCONT_PASS" if (fails == 0 and positive_controls == 4 and negative_controls == 4) else "STRONGCONT_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " k4_ir_n4=355 s5_ir_n4=15"
        + " seps=5 positive_controls=" + str(positive_controls)
        + " negative_controls=" + str(negative_controls)
    )
    if fails != 0 or positive_controls != 4 or negative_controls != 4:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
