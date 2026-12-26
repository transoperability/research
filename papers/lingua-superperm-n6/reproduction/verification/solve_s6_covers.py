#!/opt/homebrew/bin/python3
"""
Exact 0-slack + v=(n-2)! obstruction solver for S_6 (N=720, 120 1-cycles, 144 2-loops):
1. Finds ALL exact disjoint covers of S_6's 120 1-cycles by 24 2-loops (each 5 1-cycles).
2. For every exact cover L:
   - Verifies w2_inter (whether any w=2 edge bridges two different loops in L),
   - Checks all proper w=3 bridges from exit(g) (or any cycle-end in L) to any generator g'
     in another loop L' in L (with gen_loop2[g'] in L),
   - Tests whether L admits a 24-loop Hamiltonian path (necessary for L(6)=867)!
"""
import itertools
import time
from collections import deque

def solve_s6():
    t0 = time.time()
    n = 6
    perms = [''.join(str(x+1) for x in p) for p in itertools.permutations(range(n))]
    idx = {p: i for i, p in enumerate(perms)}
    N = len(perms)  # 720

    # 120 1-cycles
    cyc_id = [-1] * N
    cycles = []
    for i, p in enumerate(perms):
        if cyc_id[i] == -1:
            cid = len(cycles)
            cur = p
            mems = []
            for _ in range(n):
                u = idx[cur]
                cyc_id[u] = cid
                mems.append(u)
                cur = cur[1:] + cur[0]
            cycles.append(mems)
    C = len(cycles)  # 120

    # 144 2-loops (each covers 5 1-cycles)
    loop2_id = {}
    loops2 = []       # list of (canon, perm_members_30, cyc_members_5)
    gen_loop2 = [0] * N
    for i, p in enumerate(perms):
        prefix, last = p[:-1], p[-1]
        rots = [prefix[k:] + prefix[:k] for k in range(n - 1)]
        canon = min(rots) + last
        if canon not in loop2_id:
            lid = len(loops2)
            cset = sorted({cyc_id[idx[r + last]] for r in rots})
            assert len(cset) == n - 1
            mems = []
            for cid in cset:
                mems.extend(cycles[cid])
            loop2_id[canon] = lid
            loops2.append((canon, sorted(mems), cset))
        gen_loop2[i] = loop2_id[canon]
    L = len(loops2)  # 144
    print(f"Built S_6: N={N}, 1-cycles={C}, 2-loops={L} ({time.time()-t0:.2f}s)")

    # Algorithm X on 120 1-cycles covered by 144 2-loops
    loop_masks = []
    cyc_to_loops = [[] for _ in range(C)]
    for lid, (_, _, cset) in enumerate(loops2):
        m = 0
        for cid in cset:
            m |= (1 << cid)
            cyc_to_loops[cid].append(lid)
        loop_masks.append(m)

    # Precompute bitmask conflicts & exact cover DFS with MRV
    covers = []
    def search(uncovered_mask, chosen):
        if uncovered_mask == 0:
            covers.append(list(chosen))
            return
        # MRV: pick uncovered cycle with fewest available loops
        best_c = -1
        best_opts = None
        best_len = 999
        tmp = uncovered_mask
        while tmp:
            lsb = tmp & -tmp
            c = lsb.bit_length() - 1
            tmp ^= lsb
            opts = [lid for lid in cyc_to_loops[c] if (loop_masks[lid] & uncovered_mask) == loop_masks[lid]]
            if not opts:
                return
            if len(opts) < best_len:
                best_len = len(opts)
                best_c = c
                best_opts = opts
                if best_len == 1:
                    break
        for lid in best_opts:
            chosen.append(lid)
            search(uncovered_mask ^ loop_masks[lid], chosen)
            chosen.pop()

    search((1 << C) - 1, [])
    print(f"EXACT DISJOINT 24-LOOP COVERS OF S_6: {len(covers)} (time={time.time()-t0:.2f}s)")

    # Precompute w1, w2, proper w3
    w1 = [idx[p[1:] + p[0]] for p in perms]
    w2 = [idx[p[2:] + p[1] + p[0]] for p in perms]
    w3_list = [[] for _ in range(N)]
    for u, p in enumerate(perms):
        suf = p[3:]
        for r in itertools.permutations(p[:3]):
            s_step = p + ''.join(r)
            if s_step[1:1+n] in idx or s_step[2:2+n] in idx:
                continue
            w3_list[u].append(idx[suf + ''.join(r)])

    def walk_2loop(g):
        cur = g
        for blk in range(n - 1):
            for _ in range(n - 1):
                cur = w1[cur]
            if blk < n - 2:
                cur = w2[cur]
        return cur

    # Test every cover!
    any_w2_inter = 0
    any_ham = 0
    for ci, cov in enumerate(covers):
        cset = set(cov)
        node_loop = [0] * N
        for lid in cov:
            for u in loops2[lid][1]:
                node_loop[u] = lid
        w2_inter = sum(1 for u in range(N) if gen_loop2[w2[u]] in cset and node_loop[w2[u]] != node_loop[u])
        if w2_inter > 0:
            any_w2_inter += 1

        # Build directed graph on 24 loops (and exact (lid, g) state graph!)
        loop_adj = {lid: set() for lid in cov}
        state_adj = {}
        for lid in cov:
            for g in loops2[lid][1]:
                if gen_loop2[g] != lid:
                    continue
                ex = walk_2loop(g)
                nxts = []
                for v3 in w3_list[ex]:
                    lid2 = node_loop[v3]
                    if lid2 != lid and gen_loop2[v3] in cset:
                        loop_adj[lid].add(lid2)
                        if gen_loop2[v3] == lid2:
                            nxts.append((lid2, v3))
                state_adj[(lid, g)] = nxts

        # Check SCCs / reachability on state_adj (or max path length via DFS with short timeout)
        # First check strongly connected components / weak components of loop_adj!
        seen_l = set()
        comp_sizes = []
        for l0 in cov:
            if l0 not in seen_l:
                q = deque([l0]); seen_l.add(l0); sz = 0
                while q:
                    cur = q.popleft(); sz += 1
                    for nb in loop_adj[cur]:
                        if nb not in seen_l: seen_l.add(nb); q.append(nb)
                comp_sizes.append(sz)
        # Also check cycle lengths of state_adj!
        in_deg_zero = sum(1 for k, v in state_adj.items() if not v)
        # Check out-degrees in state_adj:
        max_out = max((len(v) for v in state_adj.values()), default=0)
        # Wait: if max_out == 1 everywhere, trace all paths/cycles in state_adj in O(120)!
        if max_out <= 1:
            # Find longest simple-loop-set chain in state_adj!
            best_len = 0
            for s_key in state_adj:
                vis_l = {s_key[0]}
                cur = s_key
                while state_adj[cur]:
                    nxt = state_adj[cur][0]
                    if nxt[0] in vis_l:
                        break
                    vis_l.add(nxt[0])
                    cur = nxt
                if len(vis_l) > best_len:
                    best_len = len(vis_l)
            if best_len == 24:
                any_ham += 1
            if ci < 10 or best_len == 24 or w2_inter > 0:
                print(f"  cov#{ci:3d}: w2_inter={w2_inter}, max_out={max_out}, max_chain={best_len}/24, loop_comps={comp_sizes}")
        else:
            if ci < 10 or w2_inter > 0:
                print(f"  cov#{ci:3d}: w2_inter={w2_inter}, max_out={max_out}, loop_comps={comp_sizes}")
    print(f"SUMMARY S_6: total_covers={len(covers)}, w2_inter>0={any_w2_inter}, ham_path_24={any_ham}")

if __name__ == "__main__":
    solve_s6()
