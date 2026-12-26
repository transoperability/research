#!/usr/bin/env python3
"""
Standalone independent verifier for FRAME_STEWART_P5.
Pure Python 3.9+ stdlib, zero third-party deps, no assert checks (-I -B -O immune).

Verifies:
  1. PRESEAL.sha256 integrity.
  2. Exact Frame-Stewart DP F(n, p) for p=5 (n=1..14) and p=6 (n=1..14),
     plus POSCTRL unquotiented full-graph BFS on p=5 (n=1..7) and p=6 (n=1..6).
  3. Replay & legality check of all 28 concrete unquotiented witness move lists
     in witnesses/hanoi_quotient_certs.json (including lengths 63 and 45 at 14 disks).
  4. The stored depth sums and the matching largest-disk lower bound on the exact range.
  5. Generation and replay of the 49-move transfer at (p, n) = (6, 15).
  6. Three NEGCTRL adversarial rejection tests.
"""
import hashlib
import json
import os
from collections import deque

BUNDLE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fail(msg):
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def check_preseal():
    p_md = os.path.join(BUNDLE_DIR, "inputs", "PRESEAL.md")
    p_sha = os.path.join(BUNDLE_DIR, "inputs", "PRESEAL.sha256")
    with open(p_md, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(p_sha, "r", encoding="utf-8") as f:
        exp = f.read().strip().split()[0]
    if got != exp:
        fail(f"PRESEAL mismatch: {got} != {exp}")
    return got


def compute_fs(n_max, p_max):
    F = {}
    for n in range(n_max + 1):
        F[(n, 3)] = (1 << n) - 1
    for p in range(4, p_max + 1):
        F[(0, p)] = 0
        if n_max >= 1:
            F[(1, p)] = 1
        for n in range(2, n_max + 1):
            F[(n, p)] = min(2 * F[(k, p)] + F[(n - k, p - 1)] for k in range(1, n))
    return F


def unquotiented_bfs(p, n):
    start = (0,) * n
    goal = (p - 1,) * n
    if start == goal:
        return 0
    df = {start: 0}
    db = {goal: 0}
    qf = deque([start])
    qb = deque([goal])
    while qf and qb:
        if len(qf) <= len(qb):
            for _ in range(len(qf)):
                s = qf.popleft()
                d = df[s]
                top = [99] * p
                for disk, pg in enumerate(s):
                    if top[pg] == 99:
                        top[pg] = disk
                for p1 in range(p):
                    disk = top[p1]
                    if disk == 99:
                        continue
                    for p2 in range(p):
                        if p2 == p1 or top[p2] <= disk:
                            continue
                        ns = s[:disk] + (p2,) + s[disk + 1:]
                        if ns not in df:
                            df[ns] = d + 1
                            if ns in db:
                                return d + 1 + db[ns]
                            qf.append(ns)
        else:
            for _ in range(len(qb)):
                s = qb.popleft()
                d = db[s]
                top = [99] * p
                for disk, pg in enumerate(s):
                    if top[pg] == 99:
                        top[pg] = disk
                for p1 in range(p):
                    disk = top[p1]
                    if disk == 99:
                        continue
                    for p2 in range(p):
                        if p2 == p1 or top[p2] <= disk:
                            continue
                        ns = s[:disk] + (p2,) + s[disk + 1:]
                        if ns not in db:
                            db[ns] = d + 1
                            if ns in df:
                                return d + 1 + df[ns]
                            qb.append(ns)
    fail(f"BFS disconnected for p={p}, n={n}")


def replay_moves(p, n, moves):
    state = [0] * n
    for idx, mv in enumerate(moves):
        if len(mv) != 3:
            return False, f"bad move tuple at {idx}"
        disk, src, dst = mv
        if not (0 <= disk < n and 0 <= src < p and 0 <= dst < p and src != dst):
            return False, f"out-of-range move at {idx}: {mv}"
        if state[disk] != src:
            return False, f"disk {disk} not on src {src} at step {idx}"
        for smaller in range(disk):
            if state[smaller] == src or state[smaller] == dst:
                return False, f"smaller disk {smaller} blocks move at step {idx}"
        state[disk] = dst
    if state != [p - 1] * n:
        return False, f"final state != goal: {state}"
    return True, "OK"


def frame_moves(disks, pegs, source, target, counts):
    size, peg_count = len(disks), len(pegs)
    if size == 0:
        return
    if size == 1:
        yield disks[0], source, target
        return
    spare = next(peg for peg in pegs if peg not in (source, target))
    if peg_count == 3:
        split = size - 1
    else:
        split = min(range(1, size), key=lambda k: 2 * counts[k, peg_count] + counts[size - k, peg_count - 1])
    remaining_pegs = tuple(peg for peg in pegs if peg != spare)
    yield from frame_moves(disks[:split], pegs, source, spare, counts)
    yield from frame_moves(disks[split:], remaining_pegs, source, target, counts)
    yield from frame_moves(disks[:split], pegs, spare, target, counts)


def verify_largest_disk_range(counts):
    for peg_count, last in ((5, 10), (6, 15)):
        for size in range(1, last + 1):
            smaller = size - 1
            lower = 1 + 2 * (2 * smaller - min(smaller, peg_count - 2))
            if counts[size, peg_count] != lower:
                fail(f"largest-disk bound mismatch at p={peg_count}, n={size}")
    moves = list(frame_moves(tuple(range(15)), tuple(range(6)), 0, 5, counts))
    ok, detail = replay_moves(6, 15, moves)
    if not ok or len(moves) != 49:
        fail(f"49-move transfer verification failed: {detail}")
    print("EXACT_LARGEST_DISK p5=1..10 p6=1..15 D_6_15=49")


def main():
    preseal_sha = check_preseal()
    F = compute_fs(15, 6)

    w_path = os.path.join(BUNDLE_DIR, "witnesses", "hanoi_quotient_certs.json")
    with open(w_path, "r", encoding="utf-8") as f:
        certs = json.load(f)

    if len(certs) != 28:
        fail(f"expected 28 certs (p=5 n=1..14, p=6 n=1..14), got {len(certs)}")

    # 1. POSCTRL unquotiented full-graph BFS check
    posctrl_pairs = [(5, n) for n in range(1, 8)] + [(6, n) for n in range(1, 7)]
    cert_map = {(c["p"], c["n"]): c for c in certs}
    if set(cert_map) != {(p, n) for p in (5, 6) for n in range(1, 15)}:
        fail("missing or duplicated transfer case")
    for p, n in posctrl_pairs:
        d_full = unquotiented_bfs(p, n)
        c = cert_map.get((p, n))
        if c is None or c["D"] != d_full or d_full != F[(n, p)]:
            fail(f"POSCTRL mismatch at p={p}, n={n}: full={d_full}, cert={c}")

    # 2. Replay the 28 legal transfers and validate their stored depth sums.
    max_p5 = 0
    max_p6 = 0
    for c in certs:
        p, n, D = c["p"], c["n"], c["D"]
        if D != F[(n, p)]:
            fail(f"D != F at p={p}, n={n}: D={D}, F={F[(n, p)]}")
        if c["d_f"] + c["d_b"] != D:
            fail(f"ball depth sum mismatch at p={p}, n={n}")
        if "moves" not in c or len(c["moves"]) != D:
            fail(f"witness moves missing or wrong length at p={p}, n={n}")
        ok, msg = replay_moves(p, n, c["moves"])
        if not ok:
            fail(f"witness replay failed at p={p}, n={n}: {msg}")
        if p == 5 and n > max_p5:
            max_p5 = n
        if p == 6 and n > max_p6:
            max_p6 = n

    if max_p5 != 14 or max_p6 != 14:
        fail(f"unexpected max n: p5={max_p5}, p6={max_p6}")

    # 3. NEGCTRL adversarial tests
    w_5_14 = cert_map[(5, 14)]["moves"]
    # NEGCTRL-1: truncated witness (62 moves) must fail
    ok1, _ = replay_moves(5, 14, w_5_14[:-1])
    if ok1:
        fail("NEGCTRL-1 failed: truncated witness accepted")

    # NEGCTRL-2: illegal larger-on-smaller move must fail
    ok2, _ = replay_moves(5, 14, [[1, 0, 1]])
    if ok2:
        fail("NEGCTRL-2 failed: illegal larger-on-smaller move accepted")

    # NEGCTRL-3: Qi (2025) balanced k=floor(n/2) check on p=4, n=9 (strictly suboptimal: 49 > 41)
    bal_4_9 = 2 * F[(4, 4)] + F[(5, 3)]
    if not (bal_4_9 == 49 and F[(9, 4)] == 41 and F[(9, 4)] < bal_4_9):
        fail("NEGCTRL-3 failed: p=4 n=9 balanced split sanity")

    verify_largest_disk_range(F)

    print(
        f"VERIFIED_OK preseal={preseal_sha[:12]} certs=28/28 "
        f"p5_table_max_n=15 "
        f"p5_max_n={max_p5} D_5_14={cert_map[(5,14)]['D']} "
        f"p6_max_n={max_p6} D_6_14={cert_map[(6,14)]['D']} "
        f"posctrl={len(posctrl_pairs)}/{len(posctrl_pairs)} negctrl=3/3"
    )


if __name__ == "__main__":
    main()
