#!/usr/bin/env python3
"""Deterministic in-memory CNF encoder and byte-exact certificate replay for Gossip_T(d=2) on 8-vertex branching trees."""

import itertools
import json
import os
import hashlib


def is_caterpillar(T):
    core = T.copy()
    leaves = [v for v in core.nodes() if core.degree(v) <= 1]
    core.remove_nodes_from(leaves)
    if core.number_of_nodes() <= 1:
        return True
    return all(d <= 2 for _, d in core.degree())


def encode_compact(n, edges, L):
    """Exact CNF for Gossip_T(d=2) at length L with provably sound closure/commutation symmetry breaking."""
    m = len(edges)
    nxt = 1

    def nv():
        nonlocal nxt
        v = nxt
        nxt += 1
        return v

    call = [[nv() for _ in range(m)] for _ in range(L + 1)]
    act = [[nv() for _ in range(n)] for _ in range(L + 1)]
    K1 = [[[0] * n for _ in range(n)] for _ in range(L + 1)]
    K2 = [[[[0] * n for _ in range(n)] for _ in range(n)] for _ in range(L + 1)]

    for t in range(L + 1):
        for u in range(n):
            for s in range(n):
                K1[t][u][s] = 0 if u == s else nv()
        for u in range(n):
            for a in range(n):
                for s in range(n):
                    if a == s:
                        K2[t][u][a][s] = 0
                    elif a == u:
                        K2[t][u][a][s] = K1[t][u][s]
                    else:
                        K2[t][u][a][s] = nv()

    clauses = []
    # t = 0
    for u in range(n):
        for s in range(n):
            if K1[0][u][s]:
                clauses.append([-K1[0][u][s]])
            for a in range(n):
                if a != u and a != s:
                    clauses.append([-K2[0][u][a][s]])
    # t = L goal
    for u in range(n):
        for s in range(n):
            if K1[L][u][s]:
                clauses.append([K1[L][u][s]])
            for a in range(n):
                if a != u and a != s:
                    clauses.append([K2[L][u][a][s]])

    inc = [[] for _ in range(n)]
    for ei, (u, v) in enumerate(edges):
        inc[u].append((ei, v))
        inc[v].append((ei, u))

    # Provably sound canonicalization for any finite sequence:
    # 1) Idempotence: step_e(step_e(S)) == step_e(S) => consecutive same edge never needed in minimal sequence.
    for t in range(2, L + 1):
        for ei in range(m):
            clauses.append([-call[t][ei], -call[t - 1][ei]])
    # 2) Commutativity of vertex-disjoint edges: bubble-sort adjacent (i > j, V(e_i) n V(e_j) = empty).
    disj_pairs = [(i, j) for i in range(m) for j in range(i) if set(edges[i]).isdisjoint(edges[j])]
    for t in range(2, L + 1):
        for i, j in disj_pairs:
            clauses.append([-call[t - 1][i], -call[t][j]])

    for t in range(1, L + 1):
        clauses.append([call[t][ei] for ei in range(m)])
        for i in range(m):
            for j in range(i + 1, m):
                clauses.append([-call[t][i], -call[t][j]])
        for u in range(n):
            inc_e = [ei for ei, _ in inc[u]]
            clauses.append([-act[t][u]] + [call[t][ei] for ei in inc_e])
            for ei in inc_e:
                clauses.append([-call[t][ei], act[t][u]])
            for s in range(n):
                if K1[t][u][s]:
                    clauses.append([-K1[t - 1][u][s], K1[t][u][s]])
                    clauses.append([act[t][u], -K1[t][u][s], K1[t - 1][u][s]])
                for a in range(n):
                    if a != u and a != s:
                        clauses.append([-K2[t - 1][u][a][s], K2[t][u][a][s]])
                        clauses.append([act[t][u], -K2[t][u][a][s], K2[t - 1][u][a][s]])
            for ei, v in inc[u]:
                ce = call[t][ei]
                for s in range(n):
                    if K1[t][u][s]:
                        if K1[t - 1][v][s]:
                            clauses.append([-ce, -K1[t][u][s], K1[t - 1][u][s], K1[t - 1][v][s]])
                            clauses.append([-ce, -K1[t - 1][v][s], K1[t][u][s]])
                        else:
                            clauses.append([-ce, K1[t][u][s]])
                    for a in range(n):
                        if a == u or a == s:
                            continue
                        if a == v:
                            if s == u:
                                clauses.append([-ce, K2[t][u][a][s]])
                            else:
                                clauses.append([-ce, -K2[t][u][a][s], K2[t - 1][u][a][s], K1[t - 1][u][s], K1[t - 1][v][s]])
                                clauses.append([-ce, -K1[t - 1][u][s], K2[t][u][a][s]])
                                clauses.append([-ce, -K1[t - 1][v][s], K2[t][u][a][s]])
                        else:
                            clauses.append([-ce, -K2[t][u][a][s], K2[t - 1][u][a][s], K2[t - 1][v][a][s]])
                            clauses.append([-ce, -K2[t - 1][v][a][s], K2[t][u][a][s]])
    return nxt - 1, clauses, call



def format_cnf_bytes(nvars, clauses):
    parts = [f"p cnf {nvars} {len(clauses)}\n"]
    for cl in clauses:
        parts.append(" ".join(map(str, cl)) + " 0\n")
    return "".join(parts).encode("ascii")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    wit_path = os.path.join(root, "witnesses", "tree8_all23.json")
    with open(wit_path, "r") as f:
        data = json.load(f)
    checked = 0
    for rec in data["trees"]:
        if rec.get("is_caterpillar"):
            continue
        tid = rec["id"]
        edges = [tuple(e) for e in rec["edges"]]
        nv, cl, _ = encode_compact(8, edges, 19)
        cnf_bytes = format_cnf_bytes(nv, cl)
        got_sha = hashlib.sha256(cnf_bytes).hexdigest()
        rel_path = f"certificates/{tid}_d2_L19.cnf"
        manifest_path = os.path.join(root, "certificates", "COMPANION_MANIFEST.txt")
        expected_sha = None
        if os.path.isfile(manifest_path):
            with open(manifest_path, "r", encoding="utf-8") as mf:
                for line in mf:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    parts = line.split()
                    if len(parts) == 3 and parts[2] == rel_path:
                        expected_sha = parts[0]
        if expected_sha is None:
            raise SystemExit(f"Missing manifest digest for {rel_path}")
        if got_sha != expected_sha:
            raise SystemExit(f"CNF manifest mismatch on {tid}: {got_sha} != {expected_sha}")
        cert_path = os.path.join(root, "certificates", f"{tid}_d2_L19.cnf")
        mode = "manifest"
        if os.path.isfile(cert_path):
            with open(cert_path, "rb") as cf:
                disk_bytes = cf.read()
            disk_sha = hashlib.sha256(disk_bytes).hexdigest()
            if got_sha != disk_sha or cnf_bytes != disk_bytes:
                raise SystemExit(f"CNF disk mismatch on {tid}: {got_sha} != {disk_sha}")
            mode = "manifest+disk"
        print(f"CNF_EXACT {tid} L=19 vars={nv} clauses={len(cl)} sha256={got_sha[:16]} mode={mode}")
        checked += 1
    if checked != 3:
        raise SystemExit(f"Expected 3 branching trees, checked {checked}")
    print(f"ENCODE_REPLAY_PASS branching_cnfs={checked}/3")


if __name__ == "__main__":
    main()
