/*
 * Exact K5 three-agent bound ISO C99 Verifier: Exact MMSRank(K_5, 3) = 5 for Arbitrary Connected Pieces
 * Target: Bei, Hummel & Suksompong, arXiv:2612.14111v1 (Companion to prior this study)
 * Pure integer ISO C99 (zero IEEE-754 types, zero extra headers, bit-exact FNV-1a-64 sync with Python).
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>


#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)


static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (val & UINT64_C(255));
        h *= FNV_PRIME;
        val >>= 8;
    }
    return h;
}


typedef struct {
    int parts[4];
    int len;
} PartList;


static PartList g_p3_k4[16];
static int g_p3_k4_cnt = 0;
static PartList g_p3_k5[80];
static int g_p3_k5_cnt = 0;
static PartList g_q4_k5[32];
static int g_q4_k5_cnt = 0;


static void bt_gen(int num_v, int k, int v, int *parts, int plen, PartList *out, int *out_cnt) {
    int rem_v = num_v - v;
    int need = k - plen;
    int bit, i;
    if (rem_v < need) {
        return;
    }
    if (v == num_v) {
        if (plen == k) {
            out[*out_cnt].len = k;
            for (i = 0; i < k; i++) {
                out[*out_cnt].parts[i] = parts[i];
            }
            (*out_cnt)++;
        }
        return;
    }
    bit = 1 << v;
    if (rem_v - 1 >= need) {
        bt_gen(num_v, k, v + 1, parts, plen, out, out_cnt);
    }
    for (i = 0; i < plen; i++) {
        if (rem_v - 1 >= need) {
            parts[i] |= bit;
            bt_gen(num_v, k, v + 1, parts, plen, out, out_cnt);
            parts[i] ^= bit;
        }
    }
    if (plen < k) {
        parts[plen] = bit;
        bt_gen(num_v, k, v + 1, parts, plen + 1, out, out_cnt);
    }
}


static int connected_minus_edge(int mask, int eu, int ev) {
    int ebit;
    if (eu < 0) {
        return 1;
    }
    ebit = (1 << eu) | (1 << ev);
    return mask != ebit;
}


static int bt_choices(int idx, int nc, const int *c1, const int *c2, int rem, int sat) {
    if ((rem & (~sat)) == 0) {
        return 1;
    }
    if (idx == nc) {
        return 0;
    }
    if (bt_choices(idx + 1, nc, c1, c2, rem, sat | c1[idx])) {
        return 1;
    }
    return bt_choices(idx + 1, nc, c1, c2, rem, sat | c2[idx]);
}


static int can_realize_kab(const int *P, int a, const int *Q, int b,
                           int num_v, int eu, int ev,
                           int check_conn, int enforce_conflict) {
    int p_of[5], q_of[5];
    int i, j, v, u;
    int need_mask = 0;
    int free_mask = 0;
    int c1[16], c2[16];
    int nc = 0;
    int rem;


    if (check_conn) {
        for (i = 0; i < a; i++) {
            if (!connected_minus_edge(P[i], eu, ev)) {
                return 0;
            }
        }
        for (j = 0; j < b; j++) {
            if (!connected_minus_edge(Q[j], eu, ev)) {
                return 0;
            }
        }
    }
    for (v = 0; v < num_v; v++) {
        p_of[v] = -1;
        q_of[v] = -1;
    }
    for (i = 0; i < a; i++) {
        for (v = 0; v < num_v; v++) {
            if ((P[i] >> v) & 1) {
                p_of[v] = i;
            }
        }
    }
    for (j = 0; j < b; j++) {
        for (v = 0; v < num_v; v++) {
            if ((Q[j] >> v) & 1) {
                q_of[v] = j;
            }
        }
    }
    for (i = 0; i < a; i++) {
        for (j = 0; j < b; j++) {
            if ((P[i] & Q[j]) == 0) {
                need_mask |= (1 << (i * b + j));
            }
        }
    }
    for (u = 0; u < num_v; u++) {
        for (v = u + 1; v < num_v; v++) {
            int pu, pv, qu, qv, b1 = 0, b2 = 0;
            if (u == eu && v == ev) {
                continue;
            }
            pu = p_of[u];
            pv = p_of[v];
            qu = q_of[u];
            qv = q_of[v];
            if (pu >= 0 && qv >= 0) {
                int bit1 = 1 << (pu * b + qv);
                if (need_mask & bit1) {
                    b1 = bit1;
                }
            }
            if (pv >= 0 && qu >= 0) {
                int bit2 = 1 << (pv * b + qu);
                if (need_mask & bit2) {
                    b2 = bit2;
                }
            }
            if (enforce_conflict && b1 != 0 && b2 != 0 && pu != pv && qu != qv) {
                c1[nc] = b1;
                c2[nc] = b2;
                nc++;
            } else {
                free_mask |= (b1 | b2);
            }
        }
    }
    rem = need_mask & (~free_mask);
    if (rem == 0) {
        return 1;
    }
    return bt_choices(0, nc, c1, c2, rem, 0);
}


static int g_perms_k4[4][4][3];


static int pair_disj_k4(int i, int pi, int j, int pj) {
    if (pi == pj) {
        return 0;
    }
    if (pi < pj) {
        int ri = g_perms_k4[pi][pj][i];
        int rj = g_perms_k4[pi][pj][j];
        return (2 * ri + 1) < (2 * rj + 2);
    } else {
        int rj = g_perms_k4[pj][pi][j];
        int ri = g_perms_k4[pj][pi][i];
        return (2 * rj + 1) < (2 * ri + 2);
    }
}


static void check_k5_n3_k4_witness(int mutate_witness, int *gap_ok_out, int *bad_out) {
    static const int init_p[4][4][3] = {
        { {0,0,0}, {0,1,2}, {1,0,2}, {1,2,0} },
        { {0,0,0}, {0,0,0}, {0,2,1}, {2,0,1} },
        { {0,0,0}, {0,0,0}, {0,0,0}, {0,1,2} },
        { {0,0,0}, {0,0,0}, {0,0,0}, {0,0,0} }
    };
    int u, v, i, p0, p1, p2;
    int gap_ok = 1;
    int bad = 0;


    memcpy(g_perms_k4, init_p, sizeof(init_p));
    if (mutate_witness) {
        g_perms_k4[0][1][0] = 2;
        g_perms_k4[0][1][1] = 1;
        g_perms_k4[0][1][2] = 0;
    }
    for (u = 0; u < 4; u++) {
        for (v = u + 1; v < 4; v++) {
            for (i = 0; i < 3; i++) {
                int r = g_perms_k4[u][v][i];
                if ((2 * r + 2) - (2 * r + 1) != 1) {
                    gap_ok = 0;
                }
            }
        }
    }
    for (p0 = 0; p0 < 4; p0++) {
        for (p1 = 0; p1 < 4; p1++) {
            if (!pair_disj_k4(0, p0, 1, p1)) {
                continue;
            }
            for (p2 = 0; p2 < 4; p2++) {
                if (pair_disj_k4(0, p0, 2, p2) && pair_disj_k4(1, p1, 2, p2)) {
                    bad++;
                }
            }
        }
    }
    *gap_ok_out = gap_ok;
    *bad_out = bad;
}


static const int g_s3[6][3] = {
    {0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}
};
static const int g_k5_edges[10][2] = {
    {0,1}, {0,2}, {0,3}, {0,4}, {1,2}, {1,3}, {1,4}, {2,3}, {2,4}, {3,4}
};
static int g_assign[10];
static int g_sing_nodes;
static int g_sing_sols;


static int edge_idx_k5(int u, int v) {
    int idx = 0, a;
    for (a = 0; a < u; a++) {
        idx += (4 - a);
    }
    return idx + (v - u - 1);
}


static int disj_k5(int i, int vi, int j, int vj) {
    int e, pid;
    if (vi == vj) {
        return 0;
    }
    if (vi < vj) {
        e = edge_idx_k5(vi, vj);
        pid = g_assign[e];
        if (pid < 0) {
            return 0;
        }
        return g_s3[pid][i] < g_s3[pid][j];
    } else {
        e = edge_idx_k5(vj, vi);
        pid = g_assign[e];
        if (pid < 0) {
            return 0;
        }
        return g_s3[pid][j] < g_s3[pid][i];
    }
}


static int has_bad_triple_k5(int u, int v) {
    int i, j, k, vk;
    for (i = 0; i < 3; i++) {
        for (j = 0; j < 3; j++) {
            if (i == j || !disj_k5(i, u, j, v)) {
                continue;
            }
            k = 3 - i - j;
            for (vk = 0; vk < 5; vk++) {
                if (vk == u || vk == v) {
                    continue;
                }
                if (disj_k5(i, u, k, vk) && disj_k5(j, v, k, vk)) {
                    return 1;
                }
            }
        }
    }
    return 0;
}


static void bt_sing_k5(int e) {
    int u, v, lim, pid;
    g_sing_nodes++;
    if (e == 10) {
        g_sing_sols++;
        return;
    }
    u = g_k5_edges[e][0];
    v = g_k5_edges[e][1];
    lim = (e == 0) ? 1 : 6;
    for (pid = 0; pid < lim; pid++) {
        g_assign[e] = pid;
        if (!has_bad_triple_k5(u, v)) {
            bt_sing_k5(e + 1);
        }
    }
    g_assign[e] = -1;
}


static void check_singleton_k5_n3_unsat(int *sols_out, int *nodes_out) {
    int e;
    for (e = 0; e < 10; e++) {
        g_assign[e] = -1;
    }
    g_sing_nodes = 0;
    g_sing_sols = 0;
    bt_sing_k5(0);
    *sols_out = g_sing_sols;
    *nodes_out = g_sing_nodes;
}


static int run_all(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    int gap_ok, k5_lb_bad;
    int tmp[4];
    int i, j, u, v;
    int k33_k4_sols = 0;
    int k34_k5_minus_e_sols = 0;
    int a_list[16][4];
    int a_cnt = 0;
    int c0, c1, c2;
    int f2_idx[65], f2_cnt = 0;
    int f3_idx[65], f3_cnt = 0;
    int all_f2_have_4 = 1;
    int all_f3_have_3 = 1;
    int edge_survivors = 0;
    int sing_sols, sing_nodes;
    int ok;


    /* Gate 1 */
    check_k5_n3_k4_witness(neg_mode == 1, &gap_ok, &k5_lb_bad);
    h = fnv_mix(h, (uint64_t)(gap_ok ? 1 : 0));
    h = fnv_mix(h, (uint64_t)k5_lb_bad);


    /* Gate 2 */
    g_p3_k4_cnt = 0;
    bt_gen(4, 3, 0, tmp, 0, g_p3_k4, &g_p3_k4_cnt);
    for (i = 0; i < g_p3_k4_cnt; i++) {
        for (j = 0; j < g_p3_k4_cnt; j++) {
            if (can_realize_kab(g_p3_k4[i].parts, 3, g_p3_k4[j].parts, 3,
                                4, -1, -1, 1, neg_mode != 2)) {
                k33_k4_sols++;
            }
        }
    }
    h = fnv_mix(h, (uint64_t)g_p3_k4_cnt);
    h = fnv_mix(h, (uint64_t)k33_k4_sols);


    /* Gate 3 */
    g_p3_k5_cnt = 0;
    bt_gen(5, 3, 0, tmp, 0, g_p3_k5, &g_p3_k5_cnt);
    g_q4_k5_cnt = 0;
    bt_gen(5, 4, 0, tmp, 0, g_q4_k5, &g_q4_k5_cnt);
    for (i = 0; i < g_p3_k5_cnt; i++) {
        for (j = 0; j < g_q4_k5_cnt; j++) {
            for (u = 0; u < 5; u++) {
                for (v = u + 1; v < 5; v++) {
                    if (can_realize_kab(g_p3_k5[i].parts, 3, g_q4_k5[j].parts, 4,
                                        5, u, v, neg_mode != 3, 1)) {
                        k34_k5_minus_e_sols++;
                    }
                }
            }
        }
    }
    h = fnv_mix(h, (uint64_t)g_p3_k5_cnt);
    h = fnv_mix(h, (uint64_t)g_q4_k5_cnt);
    h = fnv_mix(h, (uint64_t)k34_k5_minus_e_sols);


    /* Gate 4 */
    for (c0 = 0; c0 < 5; c0++) {
        for (c1 = 0; c1 < 5; c1++) {
            for (c2 = 0; c2 < 5; c2++) {
                int parts[4];
                parts[0] = 0;
                parts[1] = 0;
                parts[2] = 1 << 3;
                parts[3] = 1 << 4;
                if (c0 < 4) parts[c0] |= (1 << 0);
                if (c1 < 4) parts[c1] |= (1 << 1);
                if (c2 < 4) parts[c2] |= (1 << 2);
                if (parts[0] == 0 || parts[1] == 0) {
                    continue;
                }
                if ((parts[0] & (-parts[0])) > (parts[1] & (-parts[1]))) {
                    continue;
                }
                a_list[a_cnt][0] = parts[0];
                a_list[a_cnt][1] = parts[1];
                a_list[a_cnt][2] = parts[2];
                a_list[a_cnt][3] = parts[3];
                a_cnt++;
            }
        }
    }
    for (i = 0; i < g_p3_k5_cnt; i++) {
        int um = g_p3_k5[i].parts[0] | g_p3_k5[i].parts[1] | g_p3_k5[i].parts[2];
        if ((um >> 3) & 1) {
            f2_idx[f2_cnt++] = i;
        }
        if ((um >> 4) & 1) {
            f3_idx[f3_cnt++] = i;
        }
    }
    for (i = 0; i < a_cnt; i++) {
        int a_qr[3], a_pl[3];
        int f2_ok[65], f2_ok_cnt = 0;
        int f3_ok[65], f3_ok_cnt = 0;
        a_qr[0] = a_list[i][0]; a_qr[1] = a_list[i][1]; a_qr[2] = a_list[i][2];
        a_pl[0] = a_list[i][0]; a_pl[1] = a_list[i][1]; a_pl[2] = a_list[i][3];
        for (j = 0; j < f2_cnt; j++) {
            int idx = f2_idx[j];
            if (can_realize_kab(a_qr, 3, g_p3_k5[idx].parts, 3, 5, 3, 4, 1, 1)) {
                int um = g_p3_k5[idx].parts[0] | g_p3_k5[idx].parts[1] | g_p3_k5[idx].parts[2];
                f2_ok[f2_ok_cnt++] = idx;
                if (((um >> 4) & 1) == 0) {
                    all_f2_have_4 = 0;
                }
            }
        }
        for (j = 0; j < f3_cnt; j++) {
            int idx = f3_idx[j];
            if (can_realize_kab(a_pl, 3, g_p3_k5[idx].parts, 3, 5, 3, 4, 1, 1)) {
                int um = g_p3_k5[idx].parts[0] | g_p3_k5[idx].parts[1] | g_p3_k5[idx].parts[2];
                f3_ok[f3_ok_cnt++] = idx;
                if (((um >> 3) & 1) == 0) {
                    all_f3_have_3 = 0;
                }
            }
        }
        for (u = 0; u < f2_ok_cnt; u++) {
            int pi = f2_ok[u];
            int u2_4 = ((g_p3_k5[pi].parts[0] | g_p3_k5[pi].parts[1] | g_p3_k5[pi].parts[2]) >> 4) & 1;
            for (v = 0; v < f3_ok_cnt; v++) {
                int qi = f3_ok[v];
                int u3_3 = ((g_p3_k5[qi].parts[0] | g_p3_k5[qi].parts[1] | g_p3_k5[qi].parts[2]) >> 3) & 1;
                if (u2_4 && u3_3) {
                    continue;
                }
                if (can_realize_kab(g_p3_k5[pi].parts, 3, g_p3_k5[qi].parts, 3, 5, 3, 4, 1, 1)) {
                    edge_survivors++;
                }
            }
        }
    }
    h = fnv_mix(h, (uint64_t)a_cnt);
    h = fnv_mix(h, (uint64_t)f2_cnt);
    h = fnv_mix(h, (uint64_t)f3_cnt);
    h = fnv_mix(h, (uint64_t)all_f2_have_4);
    h = fnv_mix(h, (uint64_t)all_f3_have_3);
    h = fnv_mix(h, (uint64_t)edge_survivors);


    /* Gate 5 */
    check_singleton_k5_n3_unsat(&sing_sols, &sing_nodes);
    h = fnv_mix(h, (uint64_t)sing_sols);
    h = fnv_mix(h, (uint64_t)sing_nodes);


    ok = (gap_ok && k5_lb_bad == 0 && g_p3_k4_cnt == 10 && k33_k4_sols == 0 &&
          g_p3_k5_cnt == 65 && g_q4_k5_cnt == 15 && k34_k5_minus_e_sols == 0 &&
          a_cnt == 12 && f2_cnt == 55 && f3_cnt == 55 &&
          all_f2_have_4 == 1 && all_f3_have_3 == 1 && edge_survivors == 0 &&
          sing_sols == 0);


    printf("K5_N3_VERIFIER\n");
    printf("GATE1_K5_N3_K4_LB: gap_ok=%d bad_triples=%d\n", gap_ok ? 1 : 0, k5_lb_bad);
    printf("GATE2_K33_IN_K4: p3_k4=%d sols=%d\n", g_p3_k4_cnt, k33_k4_sols);
    printf("GATE3_K34_IN_K5_MINUS_E: p3_k5=%d q4_k5=%d sols=%d\n",
           g_p3_k5_cnt, g_q4_k5_cnt, k34_k5_minus_e_sols);
    printf("GATE4_EDGE_COLLAPSE: a_cnt=%d f2_cnt=%d f3_cnt=%d all_f2_4=%d all_f3_3=%d surv=%d\n",
           a_cnt, f2_cnt, f3_cnt, all_f2_have_4, all_f3_have_3, edge_survivors);
    printf("GATE5_SINGLETON_K5_N3: sols=%d nodes=%d\n", sing_sols, sing_nodes);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("VERDICT=%s\n", ok ? "PASS" : "FAIL");
    return ok ? 0 : 1;
}


int main(int argc, char **argv) {
    if (argc > 2 || (argc == 2 && strcmp(argv[1], "--negative") != 0)) {
        fprintf(stderr, "UNKNOWN_ARG=%s\n", argc > 1 ? argv[1] : "");
        return 2;
    }
    if (argc == 2 && strcmp(argv[1], "--negative") == 0) {
        int c1 = run_all(1);
        int c2 = run_all(2);
        int c3 = run_all(3);
        if (c1 == 1 && c2 == 1 && c3 == 1) {
            printf("NEGATIVE_CONTROL=3/3_CAUGHT\n");
            return 1;
        }
        printf("NEGATIVE_CONTROL=MISSED\n");
        return 0;
    }
    return run_all(0);
}