"""Self-contained stdlib verifier for minimum LCS of ternary permutation blocks.

Read and print only. Runs under `python3 -I`.
Verifies conditional closure (120/120 and 465/465), explicit upper-bound
witnesses (465/465), 17 single-seed deletions, boundary-induction base identity,
four exceptional pairs, and the two transition rules through b=400.
"""
from hashlib import sha256
from itertools import product

# 17 finite seeds:
# - 4 elementary/small: (1,1),(1,2),(1,3),(2,2)
# - 3 replayed via bit-parallel enumeration: (4,5),(5,9),(6,9)
# - 10 conditional inputs pending independent verification
SEEDS = {
    (1, 1): 1, (1, 2): 2, (1, 3): 3, (2, 2): 3,
    (4, 5): 7, (5, 9): 11, (6, 9): 12,
    (5, 5): 8, (8, 8): 13, (9, 9): 15, (12, 12): 20, (15, 15): 25,
    (7, 8): 12, (7, 9): 13, (8, 9): 14, (11, 12): 19, (14, 15): 24,
}
EXCEPTIONS = {(3, 3): 4, (4, 6): 7, (5, 6): 8, (6, 6): 9}
EXPECTED_SHA256 = "13dc3c2014c75887a5f7af692447baf93207ed47680fc6c3293169735ac639aa"


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def target(a, b):
    a, b = sorted((a, b))
    if b >= 3 * (a - 1):
        return min(3 * a, b)
    return EXCEPTIONS.get((a, b), min(3 * a, a + (2 * b) // 3))


def lcs_len(u, v):
    prev = [0] * (len(v) + 1)
    for x in u:
        cur = [0]
        for j, y in enumerate(v):
            cur.append(prev[j] + 1 if x == y else max(cur[-1], prev[j + 1]))
        prev = cur
    return prev[-1]


def witness(a, b):
    if (a, b) == (3, 3):
        return "012012201", "210021102"
    if (a, b) in EXCEPTIONS:
        return "012" + "201" * (a - 2) + "120", "210021102102210021"
    if b >= 3 * (a - 1):
        u = "".join(str((i - k) % 3) for k in range(a) for i in range(3))
        v = "".join(
            str((2 + t - k - j) % 3)
            for k in range(a - 1)
            for t in range(3)
            for j in range(3)
        )
        return u, v + u[-3:][::-1] * (b - 3 * (a - 1))
    return "012" * a, ("210021102" * b)[: 3 * b]


def closure_grid(n, seeds):
    g = [[0] * (n + 1) for _ in range(n + 1)]
    for a, b in product(range(1, n + 1), repeat=2):
        val = max(seeds.get(tuple(sorted((a, b))), 0), g[a - 1][b], g[a][b - 1])
        for i in range(1, a):
            for j in range(1, b):
                cand = g[i][j] + g[a - i][b - j]
                if cand > val:
                    val = cand
        g[a][b] = val
    return g


def is_block_word(word, blocks):
    if len(word) != 3 * blocks:
        return False
    return all(sorted(word[i : i + 3]) == ["0", "1", "2"] for i in range(0, len(word), 3))


def main():
    # Base identity used in the boundary-saturation induction
    require(lcs_len("012201", "210021102") == 3, "boundary base identity failed")

    # Exceptional witnesses check
    for (a, b), val in sorted(EXCEPTIONS.items()):
        u, v = witness(a, b)
        require(is_block_word(u, a) and is_block_word(v, b), (a, b, "invalid block"))
        got = lcs_len(u, v)
        require(got == val, (a, b, got, val))

    # Closure tables and 465 upper witnesses
    g = closure_grid(30, SEEDS)
    lines = []
    for b in range(1, 31):
        for a in range(1, b + 1):
            u, v = witness(a, b)
            require(is_block_word(u, a) and is_block_word(v, b), (a, b, "invalid block"))
            w_lcs = lcs_len(u, v)
            t_val = target(a, b)
            require(g[a][b] == w_lcs == t_val, (a, b, g[a][b], w_lcs, t_val))
            lines.append(f"{a},{b},{g[a][b]}")

    digest = sha256(("\n".join(lines) + "\n").encode("utf-8")).hexdigest()
    require(digest == EXPECTED_SHA256, f"sha256 mismatch: {digest}")

    # Single-seed deletion sensitivity on the 120-point grid
    for pair in sorted(SEEDS):
        a, b = pair
        reduced = dict(SEEDS)
        del reduced[pair]
        require(closure_grid(15, reduced)[a][b] < SEEDS[pair], f"redundant seed {pair}")

    # Two-step transition regression through b=400
    for b in range(16, 401):
        for a in range(2, b + 1):
            p, q, inc = (a - 1, b - 3, 3) if b - a >= 2 else (a - 9, b - 9, 15)
            require(1 <= p <= q < b, (a, b, p, q))
            require((p, q) not in EXCEPTIONS, (a, b, p, q, "hit exception"))
            require(target(p, q) + inc == target(a, b), (a, b, p, q, inc))

    print("boundary base identity LCS(012201, 210021102) = 3: PASS")
    print("exceptional witnesses (3,3)=4, (4,6)=7, (5,6)=8, (6,6)=9: PASS")
    print("conditional closure: 120/120 and 465/465; explicit upper witnesses: 465/465")
    print(f"single-seed deletions detected: {len(SEEDS)}/{len(SEEDS)}")
    print(f"table sha256 (a,b,L; b then a; LF): {digest}")
    print("two-step transitions through b=400: PASS")
    print("VERIFIER_PASS")


if __name__ == "__main__":
    main()
