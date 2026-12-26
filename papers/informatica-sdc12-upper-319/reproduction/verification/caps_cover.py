#!/usr/bin/env python3
"""독립 검산 (VT319 상한 패키지 — 바깥 층). 패키지 코드는 실행하지 않는다.
정규화: 0^12, 1^12 ∈ C (README 손 논증, 손 PASS). 삭제 결과 D(w) = 한 비트를 지운 11비트 문자열 집합.
(1) n2 상한: 무게 2 부호어끼리 삭제 결과가 서로소이고 D(0^12) = {0^11}과도 서로소(무게 1 단어는 0^12와 충돌해 없음).
(2) cap[a] = max n3 s.t. 무게 2 부호어가 정확히 a개 — 무게 2·3 단어 사이 서로소 + D(0^12)와 서로소. scipy milp(HiGHS).
(3) 바깥 덮개: 패키지 audit_count_cover의 경우 목록이 (a,b,c,d) = (n2, n10, n3, n9) 모든 정수 조합을 덮는지 다시 센다
    (경우 목록 자체는 패키지 README·스크립트에서 읽은 그대로 옮겨 적음 — 각 경우를 닫는 증서는 따로 감사)."""
import itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
def dele(w): return frozenset((w & ((1 << j) - 1)) | ((w >> (j + 1)) << j) for j in range(12))
W2 = [w for w in range(4096) if bin(w).count("1") == 2]; W3 = [w for w in range(4096) if bin(w).count("1") == 3]
Z = dele(0)
assert all(not (dele(w) & Z) for w in W2 + W3)
V = W2 + W3; idx = {w: i for i, w in enumerate(V)}
outs = {}
for w in V:
    for y in dele(w): outs.setdefault(y, []).append(idx[w])
rows = [[1 if i in set(v) else 0 for i in range(len(V))] for v in outs.values() if len(v) > 1]
A = np.array(rows); n2v = np.array([1] * len(W2) + [0] * len(W3)); n3v = 1 - n2v
def solve(c, extra):
    cons = [LinearConstraint(A, -np.inf, 1)] + extra
    r = milp(c, constraints=cons, bounds=Bounds(0, 1), integrality=np.ones(len(V)))
    return int(round(-r.fun)) if r.status == 0 else None
max_n2 = solve(-n2v.astype(float), [])
caps = []
for a in range(max_n2 + 1):
    caps.append(solve(-n3v.astype(float), [LinearConstraint(n2v[None, :], a, a)]))
print("max n2 =", max_n2, "caps n3 given n2=a:", caps)
claimed = [23, 23, 22, 21, 20, 19, 18, 16, 13]
print("package caps", claimed, "match:", caps == claimed)
def direct(a, b, c, d):
    return (a <= 6 or b <= 6 or (a, b) == (8, 8)
            or ((a, b) == (7, 8) and (c == 16 or d <= 12 or (c <= 15 and d == 13)))
            or ((a, b) == (7, 7) and (c == 16 or d == 16 or min(c, d) <= 14 or (c, d) == (15, 15))))
tot = 0; holes = []
for a, b in itertools.product(range(max_n2 + 1), repeat=2):
    for c in range(caps[a] + 1):
        for d in range(caps[b] + 1):
            tot += 1
            if not (direct(a, b, c, d) or direct(b, a, d, c)): holes.append((a, b, c, d))
print("outer tuples", tot, "uncovered", len(holes), holes[:5])
