#!/usr/bin/env python3
import json

W = json.load(open("witnesses/vita_5_5_witnesses.json"))
assert len(W) == 20 and [x["n"] for x in W] == list(range(6, 26))

for item in W:
    n, drv, A = item["n"], item["driver_node"], item["matrix"]
    assert all(sum(r) == 5 for r in A)
    assert all(sum(A[r][c] for r in range(n)) == 5 for c in range(n))
    rows = [sum((1 << c) for c in range(n) if A[r][c]) for r in range(n)]
    v = 1 << drv
    basis = {}
    for _ in range(n):
        x = v
        while x:
            b = x.bit_length() - 1
            if b in basis: x ^= basis[b]
            else: basis[b] = x; break
        v = sum((1 << r) for r in range(n) if bin(rows[r] & v).count("1") & 1)
    assert len(basis) == n, f"Failed Krylov full rank at n={n}"

print("VITA_WITNESSES_PASS: 20 explicit 1-node controllable 5-5-XOR-BNs (n=6..25) verified")
