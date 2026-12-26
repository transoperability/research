import itertools
import json
from pathlib import Path

def F_rec(n, s, k):
    return sum(min(k, j) * (n - 2 * j) for j in range(1, s + 1))

def D3_path(n):
    m = n // 2
    if n % 2 == 0:
        return 3 * m * m - 5 * m
    return 3 * m * m - 2 * m - 1

def bot3(n, s1, s2):
    if s2 >= 1:
        b = (n - 2 * s2) if s1 < 2 else min(n - 2 * s2, 2 * n - 4 * s1 + 2)
        return (n - 2 * s1) + b
    if s1 >= 2:
        return (n - 2 * s1) + (2 * n - 4 * s1 + 2)
    return 2 * n - 4

def gen_partitions(total, max_part):
    if total == 0:
        yield ()
        return
    for p in range(min(total, max_part), 0, -1):
        for rest in gen_partitions(total - p, p):
            yield (p,) + rest

def check_superadditivity():
    cnt = 0
    fails = 0
    for n in range(4, 18):
        for s1 in range(1, n // 2):
            for s2 in range(1, n // 2 - s1):
                for k1 in range(s1 + 1):
                    for k2 in range(s2 + 1):
                        cnt += 1
                        if F_rec(n, s1 + s2, k1 + k2) < F_rec(n, s1, k1) + F_rec(n, s2, k2):
                            fails += 1
    return cnt, fails

def check_rooted_branches():
    cnt = 0
    fails = 0
    for n in range(4, 13):
        for s in range(1, min(7, n // 2) + 1):
            if s == 1:
                trees = [()]
            else:
                trees = list(itertools.product(*[range(i) for i in range(1, s)]))
            for parents in trees:
                sub = [1] * s
                for i in range(s - 1, 0, -1):
                    sub[parents[i - 1]] += sub[i]
                t = [0] * s
                t[0] = n - 2 * sub[0]
                for i in range(1, s):
                    t[i] = t[parents[i - 1]] + (n - 2 * sub[i])
                t.sort(reverse=True)
                for k in range(1, s + 1):
                    cnt += 1
                    if sum(t[:k]) > F_rec(n, s, k):
                        fails += 1
    return cnt, fails

def check_all_trees_n6_n7():
    cnt = 0
    fails = 0
    for n in (6, 7):
        target = D3_path(n)
        for seq in itertools.product(range(n), repeat=n - 2):
            deg = [1] * n
            for x in seq:
                deg[x] += 1
            adj = [[] for _ in range(n)]
            for x in seq:
                for i in range(n):
                    if deg[i] == 1:
                        adj[i].append(x)
                        adj[x].append(i)
                        deg[i] -= 1
                        deg[x] -= 1
                        break
            u, v = [i for i in range(n) if deg[i] == 1]
            adj[u].append(v)
            adj[v].append(u)
            tr = []
            for s in range(n):
                dist = [-1] * n
                dist[s] = 0
                q = [s]
                for curr in q:
                    for nxt in adj[curr]:
                        if dist[nxt] == -1:
                            dist[nxt] = dist[curr] + 1
                            q.append(nxt)
                tr.append(sum(dist))
            tr.sort()
            d3 = sum(tr[-3:]) - sum(tr[:3])
            cnt += 1
            if d3 > target:
                fails += 1
    return cnt, fails

def check_partitions_6_25():
    cnt = 0
    fails = 0
    for n in range(6, 26):
        target = D3_path(n)
        for parts in gen_partitions(n - 1, n // 2):
            s1 = parts[0]
            s2 = parts[1] if len(parts) > 1 else 0
            s3 = parts[2] if len(parts) > 2 else 0
            b = bot3(n, s1, s2)
            cands = []
            if s1 >= 3:
                cands.append(F_rec(n, s1, 3))
            if s1 >= 2 and s2 >= 1:
                cands.append(F_rec(n, s1, 2) + F_rec(n, s2, 1))
            if s1 >= 1 and s2 >= 1 and s3 >= 1:
                cands.append(F_rec(n, s1, 1) + F_rec(n, s2, 1) + F_rec(n, s3, 1))
            for top3 in cands:
                cnt += 1
                if top3 - b > target:
                    fails += 1
    return cnt, fails

def main():
    sup_cnt, sup_fail = check_superadditivity()
    br_cnt, br_fail = check_rooted_branches()
    tr_cnt, tr_fail = check_all_trees_n6_n7()
    pt_cnt, pt_fail = check_partitions_6_25()

    # Negative control: S_6 vs P_6
    # S_6 has D3 = 12 - 8 = 4 < 12 = D3(P_6)
    s6_d3 = 3 * 4 - (0 + 4 + 4)
    neg_ok = (s6_d3 < D3_path(6))
    # Positive control: P_10 and P_11 exact match
    pos_ok = (D3_path(10) == 50) and (D3_path(11) == 64)

    total_fails = sup_fail + br_fail + tr_fail + pt_fail + (0 if neg_ok and pos_ok else 1)
    out = {
        "superadditivity_checks": sup_cnt,
        "branch_majorization_checks": br_cnt,
        "prufer_tree_checks_n6_n7": tr_cnt,
        "partition_checks_n6_25": pt_cnt,
        "D3_P10": D3_path(10),
        "D3_P11": D3_path(11),
        "D3_S6": s6_d3,
        "total_fails": total_fails,
    }
    witness_path = Path(__file__).resolve().parents[1] / "witnesses" / "hta_dk3_witnesses.json"
    with witness_path.open(encoding="utf-8") as witness_file:
        expected = json.load(witness_file)
    if out != expected:
        print(f"FAIL: computed values differ from {witness_path.name}")
        total_fails += 1

    status = "PASS" if total_fails == 0 else "FAIL"
    print(f"SUMMARY: sup={sup_cnt} br={br_cnt} trees={tr_cnt} parts={pt_cnt} fails={total_fails} {status}")
    return int(total_fails != 0)


if __name__ == "__main__":
    raise SystemExit(main())
