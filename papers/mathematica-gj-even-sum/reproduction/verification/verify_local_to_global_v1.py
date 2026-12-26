"""Exact local-to-global lifting and obstruction check for the M=2 two-peg branch.

Self-contained integer-only verifier:
1. Reconstructs all 9 provisional M=2 starting configurations (3 in E=0, 6 in E=1)
   and their complete 41-leaf branching trees.
2. Verifies that 39 of the 41 leaves admit a local collision that avoids all open
   fresh-path leaf colours and unassigned r-rows (full-board colour exhaustion for
   these 39 leaves is not certified by this script).
3. Verifies the remaining 2 leaves (smallest: E0_4_0 at [2, 4, 'fresh', 0]; and
   tree_112 at [0, 4, 'fresh', 1]) under the two-way singleton-forcing split:
   - Subcase A: the fresh-path leaf colour is a singleton on the full board.
   - Subcase B: the fresh-path leaf colour recurs outside, forcing the partner row's
     r-colour to be a singleton and yielding an alternative collision that lifts.
4. Verifies the explicit 8-row obstruction board for E0_4_0 [2, 4, 'fresh', 0] where
   (1, 2, 0) vs (4, 0, 2) collides on rows 0..5 but separates on row 7, while the
   Subcase B witness (0, 2, 1) vs (3, 0, 4) persists on all 8 rows.
"""

from itertools import product
import json
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reply(board, secret):
    out = []
    for row in board:
        hits = 0
        for a, b in zip(row, secret):
            if a == b:
                hits += 1
        out.append(hits)
    return tuple(out)


def add_two_edges(edges, leaf_side):
    p_max = max(p for p, _ in edges)
    q_max = max(q for _, q in edges)
    fresh = (p_max + 1, q_max + 1)
    if leaf_side == 0:
        second = (fresh[0] + 1, fresh[1])
    else:
        second = (fresh[0], fresh[1] + 1)
    return (*edges, fresh, second)


def find_first_collision(edges, r_blocks, forbid_p=(), forbid_q=(), open_r=()):
    p_max = max(p for p, _ in edges) + 1
    q_max = max(q for _, q in edges) + 1
    row_to_r = {}
    for rc, blk in enumerate(r_blocks):
        for r in blk:
            row_to_r[r] = rc
    board = tuple((a, b, row_to_r[idx]) for idx, (a, b) in enumerate(edges))
    buckets = {}
    for s in product(range(p_max + 1), range(q_max + 1), range(len(r_blocks))):
        sig = reply(board, s)
        buckets.setdefault(sig, []).append(s)

    for sig, grp in buckets.items():
        if len(grp) < 2:
            continue
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                s1, s2 = grp[i], grp[j]
                if s1[0] != s2[0] and (s1[0] in forbid_p or s2[0] in forbid_p):
                    continue
                if s1[1] != s2[1] and (s1[1] in forbid_q or s2[1] in forbid_q):
                    continue
                if s1[2] != s2[2] and (s1[2] in open_r or s2[2] in open_r):
                    continue
                return s1, s2, sig
    return None


def verify_root(name, initial_edges, singletons, first_anchor=None):
    leaves = []

    def visit(edges, r_blocks, steps, fresh_leaf_by_row):
        # First check if a collision exists avoiding all open fresh-path leaves
        # and all unassigned r-rows.
        # If a fresh partner+1 row has been paired in r_blocks, its p/q leaf
        # is forced to be a singleton (no longer open).
        assigned = {r for blk in r_blocks for r in blk}
        open_p = {col for r, (s, col) in fresh_leaf_by_row.items() if s == 0 and r not in assigned}
        open_q = {col for r, (s, col) in fresh_leaf_by_row.items() if s == 1 and r not in assigned}
        fresh_r_rows = tuple(r for r in fresh_leaf_by_row if r not in assigned)
        ext_blocks = list(r_blocks)
        open_r_cols = set()
        for r in range(len(edges)):
            if r not in assigned:
                open_r_cols.add(len(ext_blocks))
                ext_blocks.append((r,))

        direct = find_first_collision(
            edges, ext_blocks, forbid_p=open_p, forbid_q=open_q, open_r=open_r_cols
        )
        if direct is not None:
            s1, s2, sig = direct
            leaves.append({
                "steps": steps,
                "lift_mode": "direct_unconditional",
                "collision": [s1, s2],
                "reply": sig,
            })
            return

        # Check if an unrestricted local collision exists (requiring singleton split).
        local = find_first_collision(
            edges, ext_blocks, forbid_p=(), forbid_q=(), open_r=open_r_cols
        )
        if local is not None:
            # Subcase A: primary local collision (valid when fresh leaf is singleton).
            # Subcase B: assume partner row of the fresh step has r-singleton.
            sub_b_blocks = list(r_blocks)
            for r in fresh_r_rows:
                if r not in assigned:
                    sub_b_blocks.append((r,))
                    assigned.add(r)
            sub_open_r = set()
            for r in range(len(edges)):
                if r not in assigned:
                    sub_open_r.add(len(sub_b_blocks))
                    sub_b_blocks.append((r,))
            alt = find_first_collision(
                edges, sub_b_blocks, forbid_p=open_p, forbid_q=open_q, open_r=sub_open_r
            )
            require(alt is not None, f"unresolved leaf in {name} at {steps}")
            leaves.append({
                "steps": steps,
                "lift_mode": "singleton_split_AB",
                "subcase_A_collision": [local[0], local[1]],
                "subcase_B_collision": [alt[0], alt[1]],
                "subcase_B_reply": alt[2],
            })
            return

        free = sorted(set(range(len(edges))) - {r for blk in r_blocks for r in blk})
        require(bool(free), f"resolved local board without collision in {name} at {steps}")
        anchor = first_anchor if (not steps and first_anchor is not None) else free[0]
        require(anchor in free, f"invalid anchor in {name}")
        for partner in free:
            if partner == anchor:
                continue
            visit(
                edges,
                (*r_blocks, (anchor, partner)),
                (*steps, (anchor, partner)),
                fresh_leaf_by_row,
            )
        for side in (0, 1):
            partner = len(edges)
            new_edges = add_two_edges(edges, side)
            row5 = new_edges[partner + 1]
            new_fresh = dict(fresh_leaf_by_row)
            new_fresh[partner + 1] = (side, row5[side])
            visit(
                new_edges,
                (*r_blocks, (anchor, partner)),
                (*steps, (anchor, partner, "fresh", side)),
                new_fresh,
            )

    init_blocks = tuple((row,) for row in singletons)
    visit(initial_edges, init_blocks, (), {})
    return leaves


def verify_obstruction():
    # Smallest unresolved case in naive local lifting: E0_4_0 at [2, 4, 'fresh', 0].
    # Full 8-row E0_double_and_zero board (m=8, dims=(7, 5, 6), s=18, M=2).
    board = (
        (0, 0, 0),  # 0: p=0, r=0 (2 singletons)
        (1, 0, 1),  # 1: r=1 (1 singleton)
        (1, 1, 2),  # 2: (0 singletons)
        (2, 1, 3),  # 3: p=2 (1 singleton)
        (3, 2, 2),  # 4: p=3 (1 singleton)
        (4, 2, 4),  # 5: r=4 (1 singleton; p=4 recurs at row 7)
        (5, 3, 3),  # 6: p=5 (1 singleton)
        (4, 3, 5),  # 7: r=5 (1 singleton)
    )
    prim_a, prim_b = (1, 2, 0), (4, 0, 2)
    alt_a, alt_b = (0, 2, 1), (3, 0, 4)

    loc_prim_a = reply(board[:6], prim_a)
    loc_prim_b = reply(board[:6], prim_b)
    require(loc_prim_a == loc_prim_b, "primary pair must collide on rows 0..5")

    full_prim_a = reply(board, prim_a)
    full_prim_b = reply(board, prim_b)
    require(full_prim_a != full_prim_b, "primary pair must separate on full 8-row board")
    require(full_prim_a[7] != full_prim_b[7], "separation must occur at row 7")

    full_alt_a = reply(board, alt_a)
    full_alt_b = reply(board, alt_b)
    require(full_alt_a == full_alt_b, "Subcase B pair must persist on full 8-row board")

    return {
        "board_dims": [7, 5, 6],
        "local_rows": 6,
        "full_rows": 8,
        "primary_pair": [prim_a, prim_b],
        "primary_local_reply": loc_prim_a,
        "primary_full_replies": [full_prim_a, full_prim_b],
        "subcase_B_pair": [alt_a, alt_b],
        "subcase_B_full_reply": full_alt_a,
    }


def main():
    if len(sys.argv) != 1:
        print("usage: verify_local_to_global_v1.py (no arguments)", file=sys.stderr)
        sys.exit(2)
    path4 = ((0, 0), (1, 0), (1, 1), (2, 1))
    path5 = (*path4, (2, 2))
    fork4 = ((0, 0), (0, 1), (0, 2), (1, 2))
    fork5 = (*fork4, (1, 3))
    parallel = ((0, 0), (0, 0), (0, 1))

    roots = [
        ("E0_4_0", path4, (0, 1), 2),
        ("E0_4_3", path4, (3, 1), 2),
        ("E0_5_0", path5, (0, 1, 2), 3),
        ("tree_112", fork4, (2, 3), None),
        ("tree_113_D_short", add_two_edges(fork5, 0), (0, 2, 3), None),
        ("tree_113_D_long", add_two_edges(fork5, 0), (2, 3, 4), None),
        ("cycle_D_stub", add_two_edges(parallel, 0), (0, 1, 2), None),
        ("cycle_D_external_p", add_two_edges(parallel, 0), (0, 1, 3), None),
        ("cycle_D_external_q", add_two_edges(add_two_edges(parallel, 1), 0), (0, 1, 3), None),
    ]

    summary = {}
    total_leaves = 0
    total_direct = 0
    total_split = 0
    for name, edges, singletons, anchor in roots:
        leaves = verify_root(name, edges, singletons, anchor)
        direct_cnt = sum(1 for item in leaves if item["lift_mode"] == "direct_unconditional")
        split_cnt = sum(1 for item in leaves if item["lift_mode"] == "singleton_split_AB")
        total_leaves += len(leaves)
        total_direct += direct_cnt
        total_split += split_cnt
        summary[name] = {
            "leaves": len(leaves),
            "direct_unconditional": direct_cnt,
            "singleton_split_AB": split_cnt,
        }

    require(total_leaves == 41, f"expected 41 leaves, got {total_leaves}")
    require(total_direct == 39, f"expected 39 direct leaves, got {total_direct}")
    require(total_split == 2, f"expected 2 split leaves, got {total_split}")

    obstruction = verify_obstruction()
    print(json.dumps({
        "roots_verified": len(roots),
        "total_leaves": total_leaves,
        "direct_unconditional_lifts": total_direct,
        "singleton_split_AB_lifts": total_split,
        "colour_exhaustion_certified": False,
        "scope_note": "Direct leaf count checks local collisions avoiding open fresh-path leaves and unassigned r-rows; certifying full-board colour exhaustion for the 39 direct leaves remains open.",
        "by_root": summary,
        "smallest_obstruction_example": obstruction,
    }, indent=2))


if __name__ == "__main__":
    main()
