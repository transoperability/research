#!/usr/bin/env python3
"""Standalone ground-space verifier for Q_6 local 1-identifying (LID) and
locating-dominating (LD) codes. Zero external dependencies.
"""
from collections import deque
from itertools import combinations
from pathlib import Path
import sys


def load_code(path: Path) -> list[int]:
    words = []
    for raw in path.read_text().splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if len(s) == 6 and set(s) <= {"0", "1"}:
            words.append(int(s, 2))
        else:
            words.append(int(s))
    if len(words) != len(set(words)) or any(not 0 <= word < 64 for word in words):
        raise ValueError(f"Invalid word or duplicate in {path.name}")
    return sorted(words)


def connected_components(n: int, code: list[int]) -> list[int]:
    cset = set(code)
    seen = set()
    sizes = []
    for start in code:
        if start in seen:
            continue
        q = deque([start])
        seen.add(start)
        sz = 0
        while q:
            u = q.popleft()
            sz += 1
            for i in range(n):
                v = u ^ (1 << i)
                if v in cset and v not in seen:
                    seen.add(v)
                    q.append(v)
        sizes.append(sz)
    return sorted(sizes, reverse=True)


def verify_lid(n: int, code: list[int]) -> tuple[bool, dict]:
    N = 1 << n
    cset = set(code)
    N1 = [set(v ^ d for d in [0] + [1 << i for i in range(n)]) for v in range(N)]
    I = [frozenset(N1[v] & cset) for v in range(N)]
    uncovered = sum(1 for v in range(N) if len(I[v]) == 0)
    edge_failures = 0
    edge_count = 0
    for u in range(N):
        for i in range(n):
            v = u ^ (1 << i)
            if u < v:
                edge_count += 1
                if I[u] == I[v]:
                    edge_failures += 1
    comps = connected_components(n, code)
    ok = (uncovered == 0) and (edge_failures == 0)
    return ok, {
        "size": len(code),
        "uncovered": uncovered,
        "edges_checked": edge_count,
        "edge_failures": edge_failures,
        "components": comps,
    }


def verify_ld(n: int, code: list[int]) -> tuple[bool, dict]:
    N = 1 << n
    cset = set(code)
    N1 = [set(v ^ d for d in [0] + [1 << i for i in range(n)]) for v in range(N)]
    I = [frozenset(N1[v] & cset) for v in range(N)]
    uncovered = sum(1 for v in range(N) if len(I[v]) == 0)
    non_c = [v for v in range(N) if v not in cset]
    seen = {}
    collisions = 0
    for v in non_c:
        if I[v] in seen:
            collisions += 1
        else:
            seen[I[v]] = v
    comps = connected_components(n, code)
    ok = (uncovered == 0) and (collisions == 0)
    return ok, {
        "size": len(code),
        "uncovered": uncovered,
        "non_codewords": len(non_c),
        "pair_collisions": collisions,
        "components": comps,
    }


def verify_extension() -> bool:
    cover = {0, 3, 14, 17, 28, 31, 37, 41, 45, 50, 54, 58}
    balls = [{word for word in range(64) if (word ^ v).bit_count() <= 1} for v in range(64)]
    edges = {(u, v) for u, v in combinations(range(64), 2) if (u ^ v).bit_count() == 1}

    def unseparated(code):
        records = [ball & code for ball in balls]
        if not all(records):
            raise ValueError("The extension example has an uncovered vertex")
        return {(u, v) for u, v in edges if records[u] == records[v]}

    original, after_one, after_thirty, after_both = [
        unseparated(cover | extra) for extra in (set(), {1}, {30}, {1, 30})
    ]
    sizes = tuple(map(len, (original, after_one, after_thirty, after_both)))
    print(f"Extending the 12-word cover: unseparated edge counts {sizes}")
    return sizes == (18, 9, 9, 0) and original == after_one ^ after_thirty



def verify_structural_profiles(lid14_paths, ld16_paths) -> bool:
    cover = [0, 3, 14, 17, 28, 31, 37, 41, 45, 50, 54, 58]
    cover_edges = sum(1 for u in cover for v in cover if u < v and (u ^ v).bit_count() == 1)
    if cover_edges != 4:
        return False
    for p in lid14_paths:
        code = load_code(p)
        edges = sum(1 for u in code for v in code if u < v and (u ^ v).bit_count() == 1)
        even = sum(1 for u in code if u.bit_count() % 2 == 0)
        if edges < 10 or even != 7:
            return False
    for p in ld16_paths:
        code = load_code(p)
        cset = set(code)
        edges = sum(1 for u in code for v in code if u < v and (u ^ v).bit_count() == 1)
        even = sum(1 for u in code if u.bit_count() % 2 == 0)
        n1 = 0
        for v in range(64):
            if v not in cset and sum(1 for c in code if (v ^ c).bit_count() <= 1) == 1:
                n1 += 1
        if edges != 0 or even != 8 or n1 < 10:
            return False
    print(f"Structural profiles: D_12 internal_edges={cover_edges}, all LID14 m>=10, all LD16 e=o=8 m=0 n1>=10")
    return True

def main() -> int:
    root = Path(__file__).resolve().parent
    codes_dir = root.joinpath("codes")
    lid14 = sorted(codes_dir.glob("lid14_*.txt"))
    ld16 = sorted(codes_dir.glob("ld16_*.txt"))
    ld18 = sorted(codes_dir.glob("ld18_*.txt"))
    if (len(lid14), len(ld16), len(ld18)) != (5, 5, 1):
        raise ValueError("Expected five LID14, five LD16 and one LD18 witness files")
    if any(len(load_code(path)) != size
           for size, paths in ((14, lid14), (16, ld16), (18, ld18)) for path in paths):
        raise ValueError("A code has the wrong number of words")
    all_ok = True

    print("=== Q_6 Local 1-Identifying (LID) Witnesses (size 14) ===")
    for p in lid14:
        code = load_code(p)
        ok, info = verify_lid(6, code)
        all_ok &= ok
        print(f"  {p.name:24s} ok={ok} size={info['size']} uncovered={info['uncovered']} "
              f"edges={info['edges_checked']} failures={info['edge_failures']} comps={info['components']}")

    print("\n=== Q_6 Locating-Dominating (LD) Witnesses (sizes 16 and 18) ===")
    for p in ld16 + ld18:
        code = load_code(p)
        ok, info = verify_ld(6, code)
        all_ok &= ok
        print(f"  {p.name:24s} ok={ok} size={info['size']} uncovered={info['uncovered']} "
              f"non_c={info['non_codewords']} collisions={info['pair_collisions']} comps={info['components']}")

    hll = [int(word, 2) for word in (
        "100000 010000 110000 001100 001110 001101 000011 100011 "
        "010011 111110 111010 110110 111101 011101 101101"
    ).split()]
    ok, info = verify_lid(6, hll)
    expected = len(hll) == len(set(hll)) == 15 and info["components"] == [6, 3, 3, 3]
    print(f"Herva–Laihonen–Lehtilä Proposition 2.9: ok={ok}, components={info['components']}")
    return 0 if all_ok and ok and expected and verify_extension() and verify_structural_profiles(lid14, ld16) else 1


if __name__ == "__main__":
    sys.exit(main())
