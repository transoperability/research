"""Run all portable HHW boundary-case verification checks with no CLI arguments."""
import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import verify_inclusion_exclusion
from hhw8 import check_448_parent, check_72_parent, check_dependencies, portable_replay_v01
from premises import verify_hhw_6_18


def verify_hash(path, digest):
    h = hashlib.sha256()
    with path.open("rb") as source:
        while chunk := source.read(1 << 20):
            h.update(chunk)
    if h.hexdigest() != digest:
        raise ValueError(f"Hash mismatch: {path}")


def verify_manifest():
    lines = (ROOT / "SHA256SUMS").read_text().splitlines()
    for line in lines:
        if not line.strip():
            continue
        digest, relative = line.split("  ", 1)
        verify_hash(ROOT / relative, digest)
    print(f"PASS: bundle manifest ({len(lines)} files)", flush=True)


def _count_candidates(n, d, pools):
    total = 0
    m = len(pools)
    for mask in range(1 << m):
        union = 0
        bits = 0
        for j in range(m):
            if mask >> j & 1:
                union |= pools[j]
                bits += 1
        rem = n - union.bit_count()
        if rem >= d:
            term = math.comb(rem, d)
            total += -term if (bits & 1) else term
    return total


def _simplify_and_canon(n, d, pools):
    cleaned = []
    for h in pools:
        if h == 0:
            return None
        cleaned.append(h)
    cleaned.sort(key=lambda x: (x.bit_count(), x))
    minimal = []
    for h in cleaned:
        if not any((g & h) == g for g in minimal):
            minimal.append(h)
    active = list(range(n))
    unit = True
    while unit:
        unit = False
        forced = 0
        for h in minimal:
            if h.bit_count() == 1:
                forced |= h
        if forced:
            unit = True
            d -= forced.bit_count()
            if d < 0:
                return None
            new_active = [i for i in active if not (forced >> i & 1)]
            remap = {old: idx for idx, old in enumerate(new_active)}
            next_minimal = []
            for h in minimal:
                if h & forced:
                    continue
                nh = 0
                for old in active:
                    if (h >> old & 1) and old in remap:
                        nh |= 1 << remap[old]
                if nh == 0:
                    return None
                next_minimal.append(nh)
            active = new_active
            minimal = sorted(next_minimal, key=lambda x: (x.bit_count(), x))
            minimal_dedup = []
            for h in minimal:
                if not any((g & h) == g for g in minimal_dedup):
                    minimal_dedup.append(h)
            minimal = minimal_dedup
    cur_n = len(active)
    sigs = [sum(1 << j for j, h in enumerate(minimal) if h >> i & 1) for i in range(cur_n)]
    order = sorted(range(cur_n), key=lambda i: (sigs[i], i))
    inv = [0] * cur_n
    for new_i, old_i in enumerate(order):
        inv[old_i] = new_i
    canon_pools = sorted(
        sum(1 << inv[i] for i in range(cur_n) if h >> i & 1)
        for h in minimal
    )
    return cur_n, d, canon_pools


def verify_small_bases_py():
    jobs = [
        ("n14d3", 14, 3, [], 9),
        ("n15d4", 15, 4, [], 11),
        ("n17d4", 17, 4, [], 12),
    ]
    for name, exp_n, exp_d, exp_h, exp_k in jobs:
        doc = json.loads((ROOT / "premises" / f"out3_{name}_auto.json").read_text())
        if doc.get("format") != "adaptive-or-auto-cert-v1":
            raise ValueError(f"Unexpected format in {name}")
        nodes = doc["nodes"]
        root = doc["root"]
        if not (0 <= root < len(nodes)):
            raise ValueError(f"Invalid root in {name}")
        rn = nodes[root]
        if (rn["n"], rn["d"], rn["H"], rn["k"]) != (exp_n, exp_d, exp_h, exp_k):
            raise ValueError(f"Root mismatch in {name}")
        reach = set()
        stack = [root]
        total_edges = 0
        while stack:
            idx = stack.pop()
            if idx in reach:
                continue
            reach.add(idx)
            nd = nodes[idx]
            if nd["kind"] != "auto":
                raise ValueError(f"Unsupported kind in {name}: {nd['kind']}")
            n, d, pools, k = nd["n"], nd["d"], nd["H"], nd["k"]
            if _count_candidates(n, d, pools) < 2 or k <= 1:
                raise ValueError(f"Invalid auto state at node {idx} in {name}")
            total_edges += len(nd["edges"])
            for q, side, child in nd["edges"]:
                if not (0 < q < (1 << n)) or side not in (0, 1) or not (0 <= child < idx):
                    raise ValueError(f"Invalid edge at node {idx} in {name}")
                if side == 1:
                    raw_pools = [*pools, q]
                    raw_n, raw_d = n, d
                else:
                    raw_n = n - q.bit_count()
                    raw_d = d
                    kept = [i for i in range(n) if not (q >> i & 1)]
                    remap = {old: ni for ni, old in enumerate(kept)}
                    raw_pools = []
                    for h in pools:
                        nh = 0
                        for old in kept:
                            if h >> old & 1:
                                nh |= 1 << remap[old]
                        raw_pools.append(nh)
                simp = _simplify_and_canon(raw_n, raw_d, raw_pools)
                if simp is None:
                    raise ValueError(f"Invalid child state at node {idx} in {name}")
                cn, cd, ch_pools = simp
                ch = nodes[child]
                if (ch["n"], ch["d"], ch["k"], ch["H"]) != (cn, cd, k - 1, ch_pools):
                    raise ValueError(f"Child mismatch at node {idx} -> {child} in {name}")
                stack.append(child)
        print(f"PASS {name} nodes={len(reach)} edges={total_edges}; external numerical leaves=0", flush=True)
    print("PASS: three external numerical lower bounds", flush=True)


def main():
    verify_manifest()
    verify_inclusion_exclusion.main()
    portable_replay_v01.main()
    check_72_parent.main()
    check_448_parent.main()
    check_dependencies.main()
    verify_small_bases_py()
    verify_hhw_6_18.main()
    print("PASS: all portable verification checks completed", flush=True)


if __name__ == "__main__":
    main()
