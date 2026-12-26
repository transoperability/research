#!/usr/bin/env python3
"""독립 검사: Varshamov–Tenengolts 부호 VT_0(12) = {x ∈ {0,1}^12 : Σ i·x_i ≡ 0 (mod 13)}가 316개이고
한 삭제 정정 부호(서로 다른 두 부호어의 한 삭제 결과 집합이 서로소)임을 직접 확인한다. witnesses/vt0_12.txt에 부호어를 쓴다."""
import pathlib, itertools
def dele(w): return frozenset((w & ((1 << j) - 1)) | ((w >> (j + 1)) << j) for j in range(12))
code = [w for w in range(4096) if sum((i + 1) * ((w >> (11 - i)) & 1) for i in range(12)) % 13 == 0]
seen = {}; ok = True
for w in code:
    for y in dele(w):
        if y in seen: ok = False
        seen[y] = w
p = pathlib.Path(__file__).resolve().parent.parent / "witnesses" / "vt0_12.txt"
p.write_text("\n".join(format(w, "012b") for w in code) + "\n")
print(f"VT0_12 size {len(code)} deletion_correcting {ok}")
