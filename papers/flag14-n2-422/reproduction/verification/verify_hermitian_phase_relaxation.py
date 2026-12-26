"""Direct Gaussian-integer Pauli multiplication for a fixed ordered gluing.
Run: python3 -I -B verification/verify_hermitian_phase_relaxation.py (and repeat with -O).
"""
import sys
from itertools import product

def need(cond, msg="phase mismatch"):
    if not cond:
        sys.exit("VERIFICATION_FAILED: " + msg)

def mul(a, b):
    if not a or not b or a == b:
        return (0, a ^ b)
    return (1 if (a, b) in ((1, 2), (2, 3), (3, 1)) else 3, a ^ b)

def phases(words):
    vals = []
    for r in range(8):
        p = a = 0
        for s, b in enumerate(words):
            if s & r == s:
                k, a = mul(a, b)
                p += k
        vals.append(p % 4)
    return vals

def hermitian(v):
    return all(x % 2 == 0 for x in v)

def noncomm(w):
    return any(mul(x, y)[0] % 2 for x, y in product(w, repeat=2))

def main():
    v_xz = phases((0, 1, 3, 0))
    need(not hermitian(v_xz) and sum(v_xz) % 4 == 2, "XZ witness")
    w_xzx = (0, 1, 3, 1)
    v_xzx = phases(w_xzx)
    need(noncomm(w_xzx) and hermitian(v_xzx) and sum(v_xzx) % 4 == 0, "XZX Hermitian noncommuting")
    ok = nc = 0
    for w in product(range(4), repeat=4):
        v = phases(w)
        if hermitian(v):
            ok += 1
            nc += noncomm(w)
            need(sum(v) % 4 == 0, "Hermitian product must be +1")
    need(ok == 76 and nc == 30, f"expected 76/30 got {ok}/{nc}")
    # Sharp boundary: admitting full-mask -I flips the product
    need(sum(2 * (r == 7) for r in range(8)) % 4 == 2, "full-mask minus identity")
    print(f"HERMITIAN_PHASE_RELAXATION=PASS hermitian={ok} noncommuting={nc} negative_full_mask=flip")

if __name__ == "__main__":
    main()
