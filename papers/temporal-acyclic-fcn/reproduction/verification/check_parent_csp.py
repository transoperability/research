"""Targeted unit test for the parent-colour constraint in the G[U] Tree-CSP DP.

Constructs a 6-vertex instance (4 fixed roots, 2 unfixed vertices x=4, y=5
linked by an edge) where the exact Tree-CSP returns 0 (matching brute-force
enumeration of all r_cnt^|U| colourings), whereas dropping the parent-colour
consistency check falsely accepts (col(x), col(y)) = (0, 1) and returns 1.
"""
import sys


def tree_csp_dp(n, m, eu, ev, r_cnt, r_roots, r_pars, enforce_parent_color=True):
    fixed = [-1] * n
    for a in range(r_cnt):
        for v in range(n):
            if (r_roots[a] >> v) & 1:
                if fixed[v] != -1 and fixed[v] != a:
                    return 0
                fixed[v] = a
    u_adj = [[] for _ in range(n)]
    for i in range(m):
        u, v = eu[i], ev[i]
        if fixed[u] == -1 and fixed[v] == -1:
            u_adj[u].append(v)
            u_adj[v].append(u)
    vis = [0] * n
    for start in range(n):
        if fixed[start] != -1 or vis[start] == 1:
            continue
        order_c = [start]
        vis[start] = 1
        children = [[] for _ in range(n)]
        qi = 0
        while qi < len(order_c):
            x = order_c[qi]
            qi += 1
            for y in u_adj[x]:
                if vis[y] == 0:
                    vis[y] = 1
                    children[x].append(y)
                    order_c.append(y)
        ok_dp = [[0] * r_cnt for _ in range(n)]
        for x in reversed(order_c):
            for a in range(r_cnt):
                px = r_pars[a][x]
                if px == -1:
                    continue
                if fixed[px] != -1 and fixed[px] != a:
                    continue
                good = 1
                for y in children[x]:
                    fb = 0
                    for b in range(r_cnt):
                        if ok_dp[y][b] == 0:
                            continue
                        py = r_pars[b][y]
                        if enforce_parent_color:
                            if px == y and b != a:
                                continue
                            if py == x and a != b:
                                continue
                        fb = 1
                        break
                    if fb == 0:
                        good = 0
                        break
                ok_dp[x][a] = good
        if not any(ok_dp[start][a] == 1 for a in range(r_cnt)):
            return 0
    return 1


def brute_coloring(n, r_cnt, r_roots, r_pars, unfixed):
    def ok(assign):
        for v in unfixed:
            a = assign[v]
            p = r_pars[a][v]
            if p == -1:
                return False
            if assign[p] != a:
                return False
        return True

    base = [-1] * n
    for a in range(r_cnt):
        for v in range(n):
            if (r_roots[a] >> v) & 1:
                base[v] = a
    for code in range(r_cnt ** len(unfixed)):
        assign = list(base)
        tmp = code
        for v in unfixed:
            assign[v] = tmp % r_cnt
            tmp //= r_cnt
        if ok(assign):
            return 1
    return 0


def main():
    neg = "--negative" in sys.argv[1:]
    if any(arg not in ("--negative",) for arg in sys.argv[1:]):
        sys.stderr.write("Usage: check_parent_csp.py [--negative]\n")
        return 2
    # n=6: vertices 0,1 in root set 0; vertices 2,3 in root set 1; x=4, y=5 unfixed
    n = 6
    eu = [0, 2, 4, 1, 3]
    ev = [4, 5, 5, 4, 5]
    m = len(eu)
    r_cnt = 2
    r_roots = [(1 << 0) | (1 << 1), (1 << 2) | (1 << 3)]
    r_pars = [
        [-1, -1, -1, -1, 5, -1],  # comp 0: x=4 requires parent y=5; y=5 disallowed
        [-1, -1, -1, -1, -1, 4],  # comp 1: y=5 requires parent x=4; x=4 disallowed
    ]
    bf = brute_coloring(n, r_cnt, r_roots, r_pars, [4, 5])
    dp_on = tree_csp_dp(n, m, eu, ev, r_cnt, r_roots, r_pars, enforce_parent_color=True)
    dp_off = tree_csp_dp(n, m, eu, ev, r_cnt, r_roots, r_pars, enforce_parent_color=False)
    assert bf == 0 and dp_on == 0 and dp_off == 1, (bf, dp_on, dp_off)
    if neg:
        print(f"FAIL: parent-color disabled falsely returned {dp_off} (expected {bf})")
        return 1
    print(f"PARENT_CSP_PASS brute={bf} dp_with_constraint={dp_on} dp_without_constraint={dp_off}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
