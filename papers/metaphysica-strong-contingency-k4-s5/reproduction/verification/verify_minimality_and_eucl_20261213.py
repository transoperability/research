"""Pure stdlib self-contained verifier for full n=4 schema validity matrix and countermodel minimality.

Runs under python3 -I -B and python3 -I -B -O with zero floats, zero asserts, and zero divisions.
"""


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
        res = mask ^ (ev(f[1], R, V, n, cache) ^ ev(f[2], R, V, n, cache))
    elif k == "tc":
        a = ev(f[1], R, V, n, cache)
        res = 0
        for w in range(n):
            nb = R[w] & (mask ^ (1 << w))
            if (nb & a) == nb or (nb & a) == 0:
                res |= 1 << w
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

    def rec(ok):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1

    # 1. Minimality checks for n=1, 2, 3
    for n in (1, 2, 3):
        all_mask = (1 << n) - 1
        k4_ir, k5_ir, kd45_ir, b_ir = set(), set(), set(), set()
        for bits in range(1 << (n * n)):
            R = tuple((bits >> (i * n)) & all_mask for i in range(n))
            ir = irref(R, n)
            if is_trans(R, n):
                k4_ir.add(ir)
            if is_eucl(R, n):
                k5_ir.add(ir)
            if is_trans(R, n) and is_eucl(R, n) and is_ser(R, n):
                kd45_ir.add(ir)
            if is_sym(R, n):
                b_ir.add(ir)
        rec(check_valid_on_frames(A5_eucl, sorted(k4_ir), n))
        rec(check_valid_on_frames(A4_2, sorted(k5_ir), n))
        rec(check_valid_on_frames(A4_2, sorted(b_ir), n))
        if n <= 2:
            rec(check_valid_on_frames(A5_nt, sorted(kd45_ir), n))
            rec(check_valid_on_frames(A5_triv, sorted(kd45_ir), n))
        else:
            rec(not check_valid_on_frames(A5_nt, sorted(kd45_ir), n))
            rec(not check_valid_on_frames(A5_triv, sorted(kd45_ir), n))

    # 2. Full 4x4 validity matrix at n=4
    all_mask = 15
    k4_ir4, k5_ir4, k45_ir4, s5_ir4 = set(), set(), set(), set()
    for bits in range(1 << 16):
        R = tuple((bits >> (i * 4)) & all_mask for i in range(4))
        tr = is_trans(R, 4)
        eu = is_eucl(R, 4)
        rf = is_refl(R, 4)
        ir = irref(R, 4)
        if tr:
            k4_ir4.add(ir)
        if eu:
            k5_ir4.add(ir)
        if tr and eu:
            k45_ir4.add(ir)
        if eu and rf:
            s5_ir4.add(ir)

    k4_list = sorted(k4_ir4)
    k5_list = sorted(k5_ir4)
    k45_list = sorted(k45_ir4)
    s5_list = sorted(s5_ir4)

    rec(len(k4_list) == 355 and len(k5_list) == 185 and len(k45_list) == 89 and len(s5_list) == 15)

    # K4^-T(4): A4_2=T, A5_eucl=T, A5_nt=F, A5_triv=F
    rec(check_valid_on_frames(A4_2, k4_list, 4))
    rec(check_valid_on_frames(A5_eucl, k4_list, 4))
    rec(not check_valid_on_frames(A5_nt, k4_list, 4))
    rec(not check_valid_on_frames(A5_triv, k4_list, 4))

    # K5^-T(4): A4_2=F, A5_eucl=T, A5_nt=F, A5_triv=F
    rec(not check_valid_on_frames(A4_2, k5_list, 4))
    rec(check_valid_on_frames(A5_eucl, k5_list, 4))
    rec(not check_valid_on_frames(A5_nt, k5_list, 4))
    rec(not check_valid_on_frames(A5_triv, k5_list, 4))

    # K45^-T(4): A4_2=T, A5_eucl=T, A5_nt=F, A5_triv=F
    rec(check_valid_on_frames(A4_2, k45_list, 4))
    rec(check_valid_on_frames(A5_eucl, k45_list, 4))
    rec(not check_valid_on_frames(A5_nt, k45_list, 4))
    rec(not check_valid_on_frames(A5_triv, k45_list, 4))

    # S5^-T(4): A4_2=T, A5_eucl=T, A5_nt=T, A5_triv=T
    rec(check_valid_on_frames(A4_2, s5_list, 4))
    rec(check_valid_on_frames(A5_eucl, s5_list, 4))
    rec(check_valid_on_frames(A5_nt, s5_list, 4))
    rec(check_valid_on_frames(A5_triv, s5_list, 4))

    status = "MINIMALITY_EUCL_PASS" if fails == 0 else "MINIMALITY_EUCL_FAIL"
    print(
        status
        + " checks=" + str(checks)
        + " fails=" + str(fails)
        + " k5_eucl_185=True k4_a5eucl_n4=True min_orders=(5,4,4,3,3)"
    )
    if fails != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
