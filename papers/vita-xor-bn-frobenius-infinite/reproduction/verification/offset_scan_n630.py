"""Krylov rank over F_2, from node 0, of the circulant with row offsets {0,1,r,s,r+s}, n=2r (2026-12-01)."""
def krank(n, offs):
    M = (1 << n) - 1
    rot = lambda v, s: ((v >> s) | (v << (n - s))) & M if s else v
    v, vecs = 1, []
    for _ in range(n):
        vecs.append(v); w = 0
        for s in offs: w ^= rot(v, s % n)
        v = w
    basis, rank = {}, 0
    for x in vecs:
        while x:
            h = x.bit_length() - 1
            if h in basis: x ^= basis[h]
            else: basis[h] = x; rank += 1; break
    return rank
assert [krank(n, [0, 1, n // 2, s, n // 2 + s]) for n, s in ((18, 4), (42, 4), (54, 4), (30, 6))] == [18, 42, 54, 30]
for r in range(9, 316, 6):
    n = 2 * r; good = [s for s in (4, 6, 8) if krank(n, [0, 1, r, s, r + s]) == n]
    if not good: print("no s in {4,6,8} at n =", n, [krank(n, [0, 1, r, s, r + s]) for s in (4, 6, 8)])
print("OFFSET_SCAN_DONE")
