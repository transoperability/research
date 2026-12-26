#!/usr/bin/env python3
"""
Exact vertex-level off-head rescue verification for the 32-vertex spider (29,1,1)
and delayed head-ignition theorem check for all (n-3,1,1) spiders.
Pure stdlib, integer-only, zero floats/asserts/divisions/eval_exec.
"""

from __future__ import annotations

import math


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def isqrt_ceil(x: int) -> int:
    r = math.isqrt(x)
    return r if r * r == x else r + 1


def radius_for_round(R: int, t: int, W: int) -> int:
    q, _ = divmod(R - t, W)
    return q


def verify_32_vertex_rescue() -> None:
    """
    Spider T of order 32 with head 0, two short arms (vertices 30, 31),
    and one long arm of 29 vertices (1..29), with common delay W = 2, target R = 8.
    """
    n, W, R = 32, 2, 8
    radii = [radius_for_round(R, t, W) for t in range(1, R + 1)]
    require(radii == [3, 3, 2, 2, 1, 1, 0, 0], f"unexpected radii: {radii}")

    # Confirm head-first failure: head ball at t=1 covers 0, 30, 31, 1, 2, 3 (leaving 4..29 = 26 vertices)
    head_rem = 29 - radii[0]
    rest_cap = sum(2 * r + 1 for r in radii[1:])
    require(head_rem == 26 and rest_cap == 25 and head_rem > rest_cap, "head-first obstruction mismatch")

    # Build adjacency list of the 32-vertex spider (0..31)
    adj: dict[int, list[int]] = {v: [] for v in range(n)}
    adj[0].extend([1, 30, 31])
    adj[30].append(0)
    adj[31].append(0)
    adj[1].append(0)
    for v in range(1, 29):
        adj[v].append(v + 1)
        adj[v + 1].append(v)

    # Explicit 8-round schedule: ignite head (vertex 0) at round 6 (radius 1)
    # Round 1 (r=3): center 26 -> covers 23..29
    # Round 2 (r=3): center 19 -> covers 16..22
    # Round 3 (r=2): center 13 -> covers 11..15
    # Round 4 (r=2): center 8  -> covers 6..10
    # Round 5 (r=1): center 4  -> covers 3..5
    # Round 6 (r=1): center 0  -> covers 0, 1, 30, 31
    # Round 7 (r=0): center 2  -> covers 2
    # Round 8 (r=0): center 2  -> (already burned, or any vertex)
    schedule = [26, 19, 13, 8, 4, 0, 2, 2]
    require(len(schedule) == R, "schedule length mismatch")

    # Exact BFS ball-union verification + round-by-round activation simulation
    burned_at_round: dict[int, int] = {}
    for t_idx, src in enumerate(schedule):
        t = t_idx + 1
        # Simulate fire spreading from src starting at round t (delay W=2 per edge)
        dist = {src: 0}
        queue = [src]
        head_q = 0
        while head_q < len(queue):
            u = queue[head_q]
            head_q += 1
            for nxt in adj[u]:
                if nxt not in dist:
                    dist[nxt] = dist[u] + 1
                    queue.append(nxt)
        for v, d in dist.items():
            act_round = t + W * d
            if act_round <= R:
                if v not in burned_at_round or act_round < burned_at_round[v]:
                    burned_at_round[v] = act_round

    require(len(burned_at_round) == n, f"only {len(burned_at_round)}/{n} vertices burned by round {R}")


def verify_delayed_head_family() -> tuple[int, int]:
    """
    Verify for all 4 <= n <= 200 and 1 <= W <= 12:
    if n <= W then R >= n (direct ignition suffices);
    if n > W then R >= W + 1, so a radius-1 round exists and delayed head ignition
    leaves n - 4 vertices covered by remaining capacity >= n - 3.
    """
    direct_count = 0
    delayed_count = 0
    for W in range(1, 13):
        for n in range(4, 201):
            R = isqrt_ceil(n * W)
            if n <= W:
                require(R >= n, f"expected R >= n when n <= W at n={n}, W={W}, R={R}")
                direct_count += 1
                continue
            require(R >= W + 1, f"expected R >= W + 1 when n > W at n={n}, W={W}, R={R}")
            radii = [radius_for_round(R, t, W) for t in range(1, R + 1)]
            require(1 in radii, f"missing radius-1 round for n={n}, W={W}, R={R}")
            idx1 = radii.index(1)
            rem_cap = sum(2 * r + 1 for i, r in enumerate(radii) if i != idx1)
            rem_vertices = n - 4
            require(rem_cap >= rem_vertices, f"capacity deficit at n={n}, W={W}: {rem_cap} < {rem_vertices}")
            delayed_count += 1
    require(direct_count + delayed_count == 12 * 197, "pair count mismatch")
    return direct_count, delayed_count


def main() -> None:
    verify_32_vertex_rescue()
    dc, dl = verify_delayed_head_family()
    print(f"SPIDER_RESCUE_VERIFIED: n32_offhead_burned=32/32 direct_pairs={dc} delayed_pairs={dl} total={dc+dl} PASS")


if __name__ == "__main__":
    main()
