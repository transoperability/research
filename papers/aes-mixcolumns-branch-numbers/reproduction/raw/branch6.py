# Exact binary branch numbers of AES MixColumns circ(2,3,1,1) over GF(2)[x]/0x11b
# (and the small-scale variants), computed from scratch. D(B) = min over x != 0 of wt(x) + wt(Bx).
# Because wt(Bx) >= 1 for invertible B, D(B) <= 5 would need wt(x) <= 4, so enumerating wt(x) <= 4 decides "D >= 6".
import itertools, sys

def gfmul(a, b, m, poly):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> m: a ^= poly
    return r

def mixcol(m, poly, row=(2, 3, 1, 1)):
    n = 4*m
    # column j of the 4x4 block matrix: out_i = sum_j C[i][j] * in_j ; C circulant with first row (2,3,1,1)
    C = [[row[(j-i) % 4] for j in range(4)] for i in range(4)]
    cols = []
    for j in range(4):
        for bit in range(m):
            v = 0
            for i in range(4):
                v |= gfmul(C[i][j], 1 << bit, m, poly) << (m*i)
            cols.append(v)          # image of the unit vector e_{j*m+bit} as an n-bit integer
    return n, cols

def apply(cols, x):
    r = 0; i = 0
    while x:
        if x & 1: r ^= cols[i]
        x >>= 1; i += 1
    return r

def transpose(n, cols):
    rows = [0]*n   # rows[i] = bitmask of columns j where entry (i,j)=1
    for j, c in enumerate(cols):
        for i in range(n):
            if (c >> i) & 1: rows[i] |= 1 << j
    return rows     # columns of A^T are the rows of A

def branch_upto5(n, cols, limit=5):
    """smallest value of wt(x)+wt(Bx) over x != 0 with wt(x) <= limit-1; returns None if no such x has value <= limit."""
    best = None
    for w in range(1, limit):
        for S in itertools.combinations(range(n), w):
            x = 0
            for i in S: x |= 1 << i
            v = w + bin(apply(cols, x)).count('1')
            if best is None or v < best: best = v
    return best

if __name__ == '__main__':
    for m, poly, name in [(8, 0x11b, 'AES (GF(2^8), 0x11b)'), (4, 0x13, 'small-scale AES (GF(2^4), 0x13)'), (3, 0xb, 'GF(2^3), 0xb'), (2, 0x7, 'GF(2^2), 0x7')]:
        n, cols = mixcol(m, poly)
        t = transpose(n, cols)
        # invertibility check by Gaussian elimination
        basis = {}
        ok = True
        for c in cols:
            v = c
            while v:
                h = v.bit_length()-1
                if h in basis: v ^= basis[h]
                else: basis[h] = v; break
            else: ok = False
        w = (1 << 0)  # witness x = e_0
        wit = 1 + bin(apply(cols, 1)).count('1')
        bA = branch_upto5(n, cols); bT = branch_upto5(n, t)
        print("%-34s n=%2d invertible=%s witness wt(e0)+wt(A e0)=%d | min over wt(x)<=4: D(A)-side=%s D(A^T)-side=%s => %s"
              % (name, n, ok, wit, bA, bT, "D(A)=D(A^T)=6 needs both >=6 and witness 6: " + ("YES" if (bA is None or bA >= 6) and (bT is None or bT >= 6) and wit == 6 else "NO")))
