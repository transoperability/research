"""Exact checks for version 1.0.1 (standard library only).

1. The counts of the remark on generators: u=(1,0), v=(0,1), w=(2,3).
2. The count tr(H(p,q,r)) = 2(pq+qr+rp) for w = u+v, and tr(H) >= that number for every other w tested.
3. Part (a) of the main theorem, squared: (tr(A+H)-tr(A)-M)^2 >= 4 M tr(A), M = 2(pq+qr+rp), for many w and A.
4. The equality lemma: on all subsets of small grids, equality in (b) with w = u+v occurs exactly for hexagons H(a,b,c)
   proportional to (p,q,r).
"""
import sys
from itertools import product


def check(cond, msg):
    if not cond:
        sys.stdout.write("FAIL: " + msg + "\n")
        sys.exit(1)


def block(p, q, r, w):
    return {(a + c * w[0], b + c * w[1]) for a, b, c in product(range(p + 1), range(q + 1), range(r + 1))}


def add(A, B):
    return {(a[0] + b[0], a[1] + b[1]) for a in A for b in B}


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def counts(A):
    P = sorted(A)

    def half(Q):
        L = []
        for x in Q:
            while len(L) > 1 and cross(L[-2], L[-1], x) <= 0:
                L.pop()
            L.append(x)
        return L[:-1]
    V = half(P) + half(P[::-1])
    if len(V) < 3:
        return None
    b = sum(any(cross(V[i - 1], V[i], x) == 0 for i in range(len(V))) for x in P)
    return len(P), b, 2 * len(P) - b - 2


B = block(1, 1, 1, (2, 3))
check(counts(B) == (8, 6, 8), "B")
check(counts(add(B, B)) == (27, 12, 40), "B+B")

ws = [(x, y) for x in range(-4, 5) for y in range(-4, 5) if x and y]
pqr = [t for t in product(range(4), repeat=3) if sum(1 for x in t if x) >= 2]
eq = more = 0
for w in ws:
    for p, q, r in pqr:
        T = counts(block(p, q, r, w))[2]
        M = 2 * (p * q + q * r + r * p)
        if p * q * r == 0 or abs(w[0]) == abs(w[1]) == 1:
            check(T == M, "count")
            eq += 1
        else:
            check(T >= M, "lower count")
            more += T > M

seed = 7
sets = []
while len(sets) < 40:
    A = set()
    for _ in range(3 + len(sets) % 9):
        seed = (seed * 1103515245 + 12345) % 2147483648
        A.add(((seed >> 8) % 7, (seed >> 16) % 7))
    if counts(A):
        sets.append(A)
sets += [block(1, 1, 1, (2, 3)), block(2, 1, 1, (1, 1)), block(1, 2, 0, (1, 1))]
tested = 0
for w in ws:
    for p, q, r in [(1, 1, 1), (2, 1, 1), (1, 0, 2), (1, 2, 3)]:
        H = block(p, q, r, w)
        M = 2 * (p * q + q * r + r * p)
        for A in sets:
            t = counts(A)[2]
            g = counts(add(A, H))[2] - t - M
            check(g >= 0 and g * g >= 4 * M * t, "part (a)")
            tested += 1


def normal(A):
    x0 = min(x for x, y in A)
    y0 = min(y for x, y in A)
    return frozenset((x - x0, y - y0) for x, y in A)


found = 0
H = block(1, 1, 1, (1, 1))
grid = [(x, y) for x in range(4) for y in range(4)]
for m in range(1, 1 << 16):
    A = {grid[i] for i in range(16) if m >> i & 1}
    c = counts(A)
    if c is None:
        continue
    k = [len({y for x, y in A}) - 1, len({x for x, y in A}) - 1, len({x - y for x, y in A}) - 1]
    # equality needs (k_u+k_v+k_w)^2 = 6 tr(A); only those sets are compared in full
    if sum(k) ** 2 != 6 * c[2]:
        continue
    g = counts(add(A, H))[2] - c[2] - 6
    if g * g == 24 * c[2]:
        check(normal(A) == normal(H), "equality case")
        found += 1
check(found > 0, "no equality case seen")

print("remark: (8,6,8) and (27,12,40)")
print("tr(H) = 2(pq+qr+rp) in %d cases; strictly larger in %d other cases" % (eq, more))
print("part (a): %d pairs" % tested)
print("equality on the 4x4 grid: %d sets, all translates of H(1,1,1)" % found)
print("PASS")
