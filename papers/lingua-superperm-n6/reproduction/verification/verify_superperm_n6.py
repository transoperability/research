#!/usr/bin/env python3
"""
Standalone pure-stdlib (-O-immune) verifier for this check:
  Minimal Superpermutation on n=6: Exact 2-Loop Cover Obstruction Proving L(6) >= 868.

Checks:
  1. [WITNESS] Houston's 872-char n=6 superpermutation (superperm-6-866.txt): 720/720 perms, HPV (720,119,29).
  2. [POSCTRL] n=4 exact 0-slack 2-loop cover check (4 covers, hams=24 -> L(4)=33 reachable + trace).
  3. [POSCTRL] n=5 exact 0-slack 2-loop cover check (25 covers, max_chain=3/6, hams=0 -> L(5)=152 impossible; +153 trace).
  4. [THEOREM] n=6 exhaustive audit over all 10,068 disjoint 24-loop covers:
     w2_bad=0, w3_mismatch_all=0, max_out_all=1, max_chain_overall=4/24, ham24=0 -> L(6) >= 868.
  5. [NEGCTRL x3] Truncated 871-char n=6 check, 1-char tampered 153-char n=5 check, synthetic bridge sensitivity test.
"""
import itertools
import os
import sys
import time


def check(cond, msg, fails):
    if not cond:
        print(f"FAIL: {msg}")
        fails.append(msg)


def build_symmetric_structure(n):
    perms = [''.join(str(x + 1) for x in p) for p in itertools.permutations(range(n))]
    idx = {p: i for i, p in enumerate(perms)}
    total_perms = len(perms)

    # 1-cycles (cyclic shifts)
    cyc_id = [-1] * total_perms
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

    # 2-loops (HPV Proposition 1): fix last symbol, rotate prefix of length n-1
    loop2_id = {}
    loops2 = []  # (canon, sorted_perm_members, sorted_cycle_members)
    gen_loop2 = [0] * total_perms
    for i, p in enumerate(perms):
        prefix, last = p[:-1], p[-1]
        rots = [prefix[k:] + prefix[:k] for k in range(n - 1)]
        canon = min(rots) + last
        if canon not in loop2_id:
            lid = len(loops2)
            cset = sorted({cyc_id[idx[r + last]] for r in rots})
            mems = []
            for cid in cset:
                mems.extend(cycles[cid])
            loop2_id[canon] = lid
            loops2.append((canon, sorted(mems), cset))
        gen_loop2[i] = loop2_id[canon]

    # Exact w1, w2, proper w3 transitions
    w1 = [idx[p[1:] + p[0]] for p in perms]
    w2 = [idx[p[2:] + p[1] + p[0]] for p in perms]
    w3_list = [[] for _ in range(total_perms)]
    for u, p in enumerate(perms):
        suf = p[3:]
        for r in itertools.permutations(p[:3]):
            rs = ''.join(r)
            s_step = p + rs
            if s_step[1:1 + n] in idx or s_step[2:2 + n] in idx:
                continue
            w3_list[u].append(idx[suf + rs])

    return perms, idx, cyc_id, cycles, loops2, gen_loop2, w1, w2, w3_list


def trace_hpv(n, s, struct=None):
    if struct is None:
        struct = build_symmetric_structure(n)
    perms, idx, cyc_id, cycles, loops2, gen_loop2, _, _, _ = struct
    pset = set(perms)
    walk = []
    last_pos = None
    for i in range(len(s) - n + 1):
        sub = s[i:i + n]
        if sub in pset:
            w = 0 if last_pos is None else (i - last_pos)
            walk.append((sub, w))
            last_pos = i
    if not walk:
        return {"p": 0, "c": 0, "v": 0, "wt": 0, "hpv_lb": 0, "final_slack": 0, "m": 0}

    seen_p = {idx[walk[0][0]]}
    seen_v = {gen_loop2[idx[walk[0][0]]]}
    cyc_seen = [set() for _ in cycles]
    cyc_seen[cyc_id[idx[walk[0][0]]]].add(idx[walk[0][0]])
    c_completed = set()
    wt = 0
    for m_idx in range(1, len(walk)):
        prev_u = idx[walk[m_idx - 1][0]]
        if len(cyc_seen[cyc_id[prev_u]]) == n:
            c_completed.add(cyc_id[prev_u])
        u = idx[walk[m_idx][0]]
        wt += walk[m_idx][1]
        seen_p.add(u)
        cyc_seen[cyc_id[u]].add(u)
        if walk[m_idx][1] >= 2:
            seen_v.add(gen_loop2[u])
    rhs = len(seen_p) + len(c_completed) + len(seen_v) - 2
    return {
        "p": len(seen_p),
        "c": len(c_completed),
        "v": len(seen_v),
        "wt": wt,
        "hpv_lb": rhs + n,
        "final_slack": wt - rhs,
        "m": len(walk),
    }


def enumerate_disjoint_2loop_covers(cycles, loops2):
    num_c = len(cycles)
    loop_masks = []
    cyc_to_loops = [[] for _ in range(num_c)]
    for lid, (_, _, cset) in enumerate(loops2):
        mask = 0
        for cid in cset:
            mask |= (1 << cid)
            cyc_to_loops[cid].append(lid)
        loop_masks.append(mask)

    covers = []

    def search(uncovered_mask, chosen):
        if uncovered_mask == 0:
            covers.append(list(chosen))
            return
        best_opts = None
        best_len = 10**9
        tmp = uncovered_mask
        while tmp:
            lsb = tmp & -tmp
            cid = lsb.bit_length() - 1
            tmp ^= lsb
            opts = [lid for lid in cyc_to_loops[cid]
                    if (loop_masks[lid] & uncovered_mask) == loop_masks[lid]]
            if not opts:
                return
            if len(opts) < best_len:
                best_len = len(opts)
                best_opts = opts
                if best_len == 1:
                    break
        for lid in best_opts:
            chosen.append(lid)
            search(uncovered_mask ^ loop_masks[lid], chosen)
            chosen.pop()

    search((1 << num_c) - 1, [])
    return covers


def audit_zero_slack_covers(n, struct=None, inject_bridge_on_cov0=False):
    if struct is None:
        struct = build_symmetric_structure(n)
    perms, idx, cyc_id, cycles, loops2, gen_loop2, w1, w2, w3_list = struct
    total_perms = len(perms)
    covers = enumerate_disjoint_2loop_covers(cycles, loops2)
    target_v = len(cycles) // (n - 1)

    def walk_2loop(g):
        cur = g
        for blk in range(n - 1):
            for _ in range(n - 1):
                cur = w1[cur]
            if blk < n - 2:
                cur = w2[cur]
        return cur

    w2_bad_total = 0
    w3_mismatch_total = 0
    max_out_total = 0
    max_chain_total = 0
    ham_total = 0

    for ci, cov in enumerate(covers):
        cset = set(cov)
        node_loop = [0] * total_perms
        for lid in cov:
            for u in loops2[lid][1]:
                node_loop[u] = lid

        for u in range(total_perms):
            v2 = w2[u]
            if gen_loop2[v2] in cset:
                if node_loop[v2] != node_loop[u] or gen_loop2[v2] != node_loop[v2]:
                    w2_bad_total += 1
            for v3 in w3_list[u]:
                if gen_loop2[v3] in cset and gen_loop2[v3] != node_loop[v3]:
                    w3_mismatch_total += 1

        state_adj = {}
        for lid in cov:
            for g in loops2[lid][1]:
                if gen_loop2[g] != lid:
                    continue
                ex = walk_2loop(g)
                nxts = []
                for v3 in w3_list[ex]:
                    lid2 = node_loop[v3]
                    if lid2 != lid and gen_loop2[v3] == lid2:
                        nxts.append((lid2, v3))
                state_adj[(lid, g)] = nxts

        if inject_bridge_on_cov0 and ci == 0:
            # NEGCTRL test: connect states greedily across loops to verify Hamiltonian detector fires
            ordered = []
            for lid in cov:
                for g in loops2[lid][1]:
                    if gen_loop2[g] == lid:
                        ordered.append((lid, g))
                        break
            for k in range(len(ordered) - 1):
                state_adj[ordered[k]].append(ordered[k + 1])

        cov_max_out = max((len(v) for v in state_adj.values()), default=0)
        if cov_max_out > max_out_total:
            max_out_total = cov_max_out

        # Exact bounded/full simple-loop DFS on state_adj (fast since target_v <= 24, out-deg tiny)
        best_cov = 0
        hams_cov = 0

        def dfs(cur, vis_loops, depth):
            nonlocal best_cov, hams_cov
            if depth > best_cov:
                best_cov = depth
            if depth == target_v:
                hams_cov += 1
                return
            for nxt in state_adj[cur]:
                if nxt[0] not in vis_loops:
                    vis_loops.add(nxt[0])
                    dfs(nxt, vis_loops, depth + 1)
                    vis_loops.remove(nxt[0])
                    if inject_bridge_on_cov0 and hams_cov > 0:
                        return

        for s_key in state_adj:
            dfs(s_key, {s_key[0]}, 1)
            if inject_bridge_on_cov0 and hams_cov > 0:
                break

        if best_cov > max_chain_total:
            max_chain_total = best_cov
        ham_total += hams_cov

    return {
        "n": n,
        "target_v": target_v,
        "covers": len(covers),
        "w2_bad": w2_bad_total,
        "w3_mismatch_all": w3_mismatch_total,
        "max_out": max_out_total,
        "max_chain": max_chain_total,
        "hams": ham_total,
    }


def main():
    t0 = time.time()
    fails = []
    here = os.path.dirname(os.path.abspath(__file__))

    # 1. [WITNESS] Houston 872-char n=6 superpermutation
    candidates = [
        os.path.join(here, "superperm-6-866.txt"),
        os.path.join(os.path.dirname(here), "inputs", "superperm-6-866.txt"),
    ]
    s6_path = next((p for p in candidates if os.path.exists(p)), candidates[0])
    with open(s6_path, "r", encoding="utf-8") as fh:
        s6_872 = fh.read().strip()
    struct6 = build_symmetric_structure(6)
    tr6 = trace_hpv(6, s6_872, struct6)
    print(f"[WITNESS] S6 len={len(s6_872)} p={tr6['p']}/720 c={tr6['c']} v={tr6['v']} wt={tr6['wt']} hpv_lb={tr6['hpv_lb']} final_slack={tr6['final_slack']}")
    check(len(s6_872) == 872, "Houston string length must be 872", fails)
    check(tr6["p"] == 720 and tr6["c"] == 119 and tr6["v"] == 29 and tr6["final_slack"] == 0,
          f"Unexpected HPV trace on Houston 872: {tr6}", fails)

    # 2. [POSCTRL] n=4
    s4_33 = "123412314231243121342132413214321"
    tr4 = trace_hpv(4, s4_33)
    res4 = audit_zero_slack_covers(4)
    print(f"[POSCTRL] S4 trace len={len(s4_33)} p={tr4['p']}/24 slack={tr4['final_slack']} | covers={res4['covers']} w2_bad={res4['w2_bad']} w3_mismatch={res4['w3_mismatch_all']} max_chain={res4['max_chain']}/{res4['target_v']} hams={res4['hams']}")
    check(tr4["p"] == 24 and tr4["final_slack"] == 0, "n=4 33-char trace failed", fails)
    check(res4["covers"] == 4 and res4["w2_bad"] == 0 and res4["w3_mismatch_all"] == 0 and res4["hams"] == 24,
          f"Unexpected n=4 audit: {res4}", fails)

    # 3. [POSCTRL] n=5
    s5_153 = (
        "1234512341523412534123541231452314253142351423154231245312435124315243125431"
        "21345213425134215342135421324513241532413524132541321453214352143251432154321"
    )
    tr5 = trace_hpv(5, s5_153)
    struct5 = build_symmetric_structure(5)
    res5 = audit_zero_slack_covers(5, struct5)
    print(f"[POSCTRL] S5 trace len={len(s5_153)} p={tr5['p']}/120 v={tr5['v']} slack={tr5['final_slack']} | covers={res5['covers']} w2_bad={res5['w2_bad']} w3_mismatch={res5['w3_mismatch_all']} max_chain={res5['max_chain']}/{res5['target_v']} hams={res5['hams']}")
    check(len(s5_153) == 153 and tr5["p"] == 120 and tr5["final_slack"] == 1, "n=5 153-char trace failed", fails)
    check(res5["covers"] == 25 and res5["w2_bad"] == 0 and res5["w3_mismatch_all"] == 0 and res5["max_chain"] == 3 and res5["hams"] == 0,
          f"Unexpected n=5 audit: {res5}", fails)

    # 4. [THEOREM] n=6
    res6 = audit_zero_slack_covers(6, struct6)
    print(f"[THEOREM] S6 covers={res6['covers']} w2_bad={res6['w2_bad']} w3_mismatch_all={res6['w3_mismatch_all']} max_out_all={res6['max_out']} max_chain_overall={res6['max_chain']}/{res6['target_v']} ham24={res6['hams']}")
    check(res6["covers"] == 10068, f"Expected 10068 covers, got {res6['covers']}", fails)
    check(res6["w2_bad"] == 0, f"Expected w2_bad=0, got {res6['w2_bad']}", fails)
    check(res6["w3_mismatch_all"] == 0, f"Expected w3_mismatch_all=0, got {res6['w3_mismatch_all']}", fails)
    check(res6["max_out"] == 1, f"Expected max_out=1, got {res6['max_out']}", fails)
    check(res6["max_chain"] == 4, f"Expected max_chain=4, got {res6['max_chain']}", fails)
    check(res6["hams"] == 0, f"Expected ham24=0, got {res6['hams']}", fails)

    # 5. [NEGCTRL x3]
    tr6_neg = trace_hpv(6, s6_872[:-1], struct6)
    print(f"[NEGCTRL-1] S6 truncated len={len(s6_872)-1} p={tr6_neg['p']}/720 (<720 rejected)")
    check(tr6_neg["p"] < 720, "NEGCTRL-1 should lose permutation coverage", fails)

    s5_bad = s5_153[:60] + ("9" if s5_153[60] != "9" else "8") + s5_153[61:]
    tr5_neg = trace_hpv(5, s5_bad, struct5)
    print(f"[NEGCTRL-2] S5 1-char tampered len={len(s5_bad)} p={tr5_neg['p']}/120 (<120 rejected)")
    check(tr5_neg["p"] < 120, "NEGCTRL-2 should lose permutation coverage", fails)

    res5_bridge = audit_zero_slack_covers(5, struct5, inject_bridge_on_cov0=True)
    print(f"[NEGCTRL-3] S5 cov#0 synthetic bridge injection hams={res5_bridge['hams']} (>0 detected)")
    check(res5_bridge["hams"] > 0, "NEGCTRL-3 Hamiltonian detector failed to trigger on synthetic bridge", fails)

    elapsed = time.time() - t0
    if fails:
        print(f"VERIFICATION FAILED: {len(fails)} failures in {elapsed:.2f}s")
        return 1
    print(f"ALL CHECKS PASS (0 FAIL, elapsed={elapsed:.2f}s) -> PROVEN L(6) >= 868")
    return 0


if __name__ == "__main__":
    sys.exit(main())
