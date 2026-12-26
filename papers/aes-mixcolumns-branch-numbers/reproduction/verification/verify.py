"""Replay for the MixColumns branch numbers and finite margins (stdlib only, run from the bundle root:
   /usr/bin/python3 -I -B -O verification/verify.py).
Part A  exact binary branch numbers D(A), D(A^T) of circ(2,3,1,1) over GF(2^m), m = 2,3,4,8.
Part B  calibration of raw/classwise.py (our own implementation of the finite exclusion test of
        Wang-Zhao-Liu-Sun, arXiv:2612.03031, Section VII + Appendix A) against the paper's Table II endpoints.
Part C  the finite calculation with s = D-1 = 5: first retained XOR length for n = 12, 16, 20, 32.
Part D  negative controls.  Output is long-line text; the last line is ALL PASS or FAILED."""
import itertools, math, os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("classwise", os.path.join(HERE, "..", "raw", "classwise.py"))
cw = importlib.util.module_from_spec(spec); spec.loader.exec_module(cw)
POLY = {2: 0b111, 3: 0b1011, 4: 0b10011, 8: 0b100011011}
def gmul(a, b, m):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> m & 1: a ^= POLY[m]
    return r
def columns(m):
    """columns[j] = image of unit vector e_j as an n-bit integer, A = circ(2,3,1,1) over GF(2^m), n = 4m."""
    C = [[[2, 3, 1, 1][(j - i) % 4] for j in range(4)] for i in range(4)]
    cols = []
    for j in range(4):
        for b in range(m):
            v = 0
            for i in range(4): v |= gmul(C[i][j], 1 << b, m) << (m * i)
            cols.append(v)
    return cols
def transpose(cols):
    n = len(cols); return [sum(((cols[j] >> i) & 1) << j for j in range(n)) for i in range(n)]
def apply(cols, x):
    r = 0; i = 0
    while x:
        if x & 1: r ^= cols[i]
        x >>= 1; i += 1
    return r
def branch(cols):
    """D(B) = min over x != 0 of wt(x)+wt(Bx); exact (B invertible so wt(Bx) >= 1: weight w+1 >= best cannot improve)."""
    n = len(cols); best = 99
    for w in range(1, n + 1):
        if w + 1 >= best: break
        for S in itertools.combinations(range(n), w):
            x = 0
            for i in S: x |= 1 << i
            v = w + bin(apply(cols, x)).count('1')
            if v < best: best = v
    return best
def first_retained(s, n):
    """first XOR length c for which the finite exclusion margin Delta_{s,n}(c) is <= 0 (start below the simple bound)."""
    T = s * (s + 1) - (s + 1) ** 2 // 4
    start = min(max(math.ceil(9 * s * n / (4 * (s + 1))), math.ceil((2 - 1 / (T - s - 1)) * n)), math.ceil(9 * s * n / (4 * (s + 1))) + 1)
    c = start
    while cw.delta(s, n, c) > 0: c += 1
    return c
def rank(cols):
    basis = {}
    for c in cols:
        v = c
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    return len(basis)
ok = True
def report(line, good):
    global ok
    ok = ok and good; print(line + (" PASS" if good else " FAIL"))
# Part A
D = {}
for m in (2, 3, 4, 8):
    A = columns(m); At = transpose(A); D[m] = (branch(A), branch(At))
    want = (4, 4) if m == 2 else (6, 6)
    report("A m=%d n=%d D(A)=%d D(A^T)=%d rank=%d" % (m, 4 * m, D[m][0], D[m][1], rank(A)), D[m] == want and rank(A) == 4 * m)
# Part B (paper Table II: s, k, c_max excluded, Delta(c_max), first retained length)
tab = [(5, 4, 40, 16, 41), (5, 8, 81, 4, 82), (6, 4, 50, 4, 51), (6, 8, 100, 4, 101), (7, 4, 59, 20, 60), (7, 8, 118, 36, 119), (8, 4, 68, 40, 69), (8, 8, 137, 36, 138)]
cal = True
for s, k, cmax, want, first in tab:
    n = s * k; g = cw.delta(s, n, cmax); nx = cw.delta(s, n, cmax + 1)
    cal = cal and g == want and nx <= 0
    print("B s=%d k=%d n=%d c=%d Delta=%d paper=%d Delta(c+1)=%d" % (s, k, n, cmax, g, want, nx))
report("B calibration against the 8 endpoints of Table II", cal)
# Part C
exp = {12: 25, 16: 33, 20: 41, 32: 65}
for n in (12, 16, 20, 32):
    got = first_retained(5, n)
    report("C s=5 n=%d first_retained_length=%d" % (n, got), got == exp[n])
dv = [cw.delta(5, 32, c) for c in range(61, 67)]
report("C s=5 n=32 Delta(61..66)=%s" % dv, dv == [100, 72, 48, 24, 0, -24])
report("C AES MixColumns (n=32, D=6 both sides): scanned margins positive below 65", D[8] == (6, 6) and all(x > 0 for x in dv[:4]) and dv[4] <= 0)
# Part D negative controls (callable)
def negctrl_hypothesis():   # GF(4) has D=4: the s=5 test must NOT be applied; the finite threshold exceeds the 14-gate circuit
    return D[2][0] < 6 and first_retained(5, 8) > 14
def negctrl_wrong_s():      # shifting s changes the answer: s=4 and s=6 do not reproduce 65 for n=32
    return first_retained(6, 32) != 65 and cw.delta(4, 32, 64) != 24
def negctrl_tamper():       # a tampered Table II entry (Delta 16 -> 17) must make the calibration comparison fail
    return cw.delta(5, 20, 40) != 17
report("D1 hypothesis D>=6 is needed (GF(4): D=4, a bound of %d for n=8 would exceed the known 14-gate circuit)" % first_retained(5, 8), negctrl_hypothesis())
report("D2 wrong s does not give 65", negctrl_wrong_s())
report("D3 tampered calibration value is caught", negctrl_tamper())
print("ALL PASS" if ok else "FAILED"); sys.exit(0 if ok else 1)
