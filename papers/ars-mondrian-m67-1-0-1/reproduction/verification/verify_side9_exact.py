#!/usr/bin/env python3
"""
Standalone exact verification of M(9) = 6 (defect <= 5 non-existence for n=9).
- Enumerates all non-congruent rectangle recipes for 9x9 (area 81) with defect <= 5.
- For every surviving recipe, runs exhaustive placement: at each step, place an unused
  rectangle (in either orientation) with its upper-left corner at the first uncovered
  cell in row-major order. Any earlier origin would overlap a covered cell; any later
  origin leaves that cell uncovered forever.
"""

def enumerate_recipes(n, max_def):
    target = n * n
    all_rects = []
    for w in range(1, n + 1):
        for h in range(w, n + 1):
            all_rects.append((w * h, w, h))
    all_rects.sort()
    recipes = []
    seen = set()
    i0 = 0
    while i0 < len(all_rects):
        a_min = all_rects[i0][0]
        if a_min * 2 > target:
            break
        j0 = i0
        while j0 < len(all_rects) and all_rects[j0][0] == a_min:
            j0 += 1
        pool = [r for r in all_rects[i0:] if r[0] <= a_min + max_def]
        min_end = j0 - i0
        suf = [0] * (len(pool) + 1)
        for idx in range(len(pool) - 1, -1, -1):
            suf[idx] = suf[idx + 1] + pool[idx][0]

        cur = []

        def dfs(idx, rem, has_min):
            if rem == 0:
                if has_min and len(cur) >= 2:
                    key = tuple(cur)
                    if key not in seen:
                        seen.add(key)
                        recipes.append(list(cur))
                return
            if idx >= len(pool):
                return
            if not has_min and idx >= min_end:
                return
            if rem > suf[idx] or rem < pool[idx][0]:
                return
            a, w, h = pool[idx]
            if a <= rem:
                cur.append((w, h))
                dfs(idx + 1, rem - a, has_min or (idx < min_end))
                cur.pop()
            dfs(idx + 1, rem, has_min)

        dfs(0, target, False)
        i0 = j0
    return recipes


def solve_first_uncovered(n, recipe):
    """Exhaustive exact placement: upper-left corner at first uncovered cell in row-major order."""
    grid = [False] * (n * n)
    used = [False] * len(recipe)
    k = len(recipe)
    nodes = [0]

    def dfs(placed, start_idx):
        nodes[0] += 1
        if placed == k:
            return True
        idx = start_idx
        while idx < n * n and grid[idx]:
            idx += 1
        if idx == n * n:
            return False
        r0, c0 = divmod(idx, n)
        for i in range(k):
            if used[i]:
                continue
            w, h = recipe[i]
            orients = ((w, h),) if w == h else ((w, h), (h, w))
            for rw, rh in orients:
                if r0 + rh > n or c0 + rw > n:
                    continue
                ok = True
                for dr in range(rh):
                    base = (r0 + dr) * n + c0
                    for dc in range(rw):
                        if grid[base + dc]:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    for dr in range(rh):
                        base = (r0 + dr) * n + c0
                        for dc in range(rw):
                            grid[base + dc] = True
                    used[i] = True
                    if dfs(placed + 1, idx + 1):
                        return True
                    used[i] = False
                    for dr in range(rh):
                        base = (r0 + dr) * n + c0
                        for dc in range(rw):
                            grid[base + dc] = False
        return False

    sat = dfs(0, 0)
    return sat, nodes[0]


def main():
    recipes = enumerate_recipes(9, 5)
    print(f"ENUM n=9 defect<=5 total_recipes={len(recipes)}")
    sat_count = 0
    total_nodes = 0
    for idx, rec in enumerate(recipes, 1):
        areas = [w * h for w, h in rec]
        defect = max(areas) - min(areas)
        sat, nodes = solve_first_uncovered(9, rec)
        total_nodes += nodes
        if sat:
            sat_count += 1
        print(f"  recipe#{idx}: k={len(rec)} def={defect} rects={rec} -> {'SAT' if sat else 'UNSAT'} (nodes={nodes})")
    if sat_count != 0:
        raise SystemExit(f"FAIL: unexpected SAT count {sat_count}")
    print(f"PASS n=9 defect<=5 exact exhaustive first-uncovered check: {len(recipes)}/{len(recipes)} UNSAT (total_nodes={total_nodes}) => M(9) >= 6")


if __name__ == "__main__":
    main()
