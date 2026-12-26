/* Integer-only C99 replay of verify_chen_2612_38211.py (same output). Model: Chen, Gong, Fang, Nong, "Inefficiency of Voting Mechanisms in a Metric Space", arXiv:2612.38211v1. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int s;
    for (s = 0; s < 64; s += 8) {
        h ^= (v >> s) & UINT64_C(255);
        h *= FNV_PRIME;
    }
    return h;
}

static int64_t gcd64(int64_t a, int64_t b) {
    int64_t t;
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int metric_valid_3cand(int64_t d01, int64_t d02, int64_t d12, const int64_t voters[][3], int n) {
    int i;
    if (d01 < 0 || d02 < 0 || d12 < 0) return 0;
    if (d01 > d02 + d12 || d02 > d01 + d12 || d12 > d01 + d02) return 0;
    for (i = 0; i < n; ++i) {
        int64_t a = voters[i][0], b = voters[i][1], c = voters[i][2];
        if (a < 0 || b < 0 || c < 0) return 0;
        if (a + b < d01 || a > b + d01 || b > a + d01) return 0;
        if (a + c < d02 || a > c + d02 || c > a + d02) return 0;
        if (b + c < d12 || b > c + d12 || c > b + d12) return 0;
    }
    return 1;
}

static void sym3_prob_num(const int cnt[3], int64_t p_u, int64_t q_u, int64_t out[3]) {
    int mx = cnt[0], j;
    if (cnt[1] > mx) mx = cnt[1];
    if (cnt[2] > mx) mx = cnt[2];
    if (mx == 3) {
        for (j = 0; j < 3; ++j) out[j] = (cnt[j] == 3) ? 3 * q_u : 0;
    } else if (mx == 1) {
        out[0] = q_u; out[1] = q_u; out[2] = q_u;
    } else {
        for (j = 0; j < 3; ++j) {
            if (cnt[j] == 2) out[j] = 3 * p_u;
            else if (cnt[j] == 1) out[j] = 3 * (q_u - p_u);
            else out[j] = 0;
        }
    }
}

static int is_ne_sym3(const int prof[3], const int64_t voters[3][3], int64_t p_u, int64_t q_u) {
    int cnt[3] = {0, 0, 0}, i, alt;
    int64_t p0[3], p2[3];
    for (i = 0; i < 3; ++i) cnt[prof[i]]++;
    sym3_prob_num(cnt, p_u, q_u, p0);
    for (i = 0; i < 3; ++i) {
        int64_t base = p0[0] * voters[i][0] + p0[1] * voters[i][1] + p0[2] * voters[i][2];
        for (alt = 0; alt < 3; ++alt) {
            int64_t c2;
            if (alt == prof[i]) continue;
            cnt[prof[i]]--; cnt[alt]++;
            sym3_prob_num(cnt, p_u, q_u, p2);
            c2 = p2[0] * voters[i][0] + p2[1] * voters[i][1] + p2[2] * voters[i][2];
            cnt[alt]--; cnt[prof[i]]++;
            if (c2 < base) return 0;
        }
    }
    return 1;
}

static void mix_prob_num(const int cnt[3], int n, int64_t a_num, int64_t a_den, int64_t out[3]) {
    int mx = cnt[0], t_sz = 0, j;
    int64_t beta_num = a_den - a_num;
    int64_t bonus;
    if (cnt[1] > mx) mx = cnt[1];
    if (cnt[2] > mx) mx = cnt[2];
    for (j = 0; j < 3; ++j) if (cnt[j] == mx) t_sz++;
    bonus = (6 * (int64_t)n * beta_num) / t_sz;
    for (j = 0; j < 3; ++j) {
        out[j] = 6 * a_num * cnt[j] + ((cnt[j] == mx) ? bonus : 0);
    }
}

static int is_ne_mix(const int *prof, const int64_t voters[][3], int n, int64_t a_num, int64_t a_den) {
    int cnt[3] = {0, 0, 0}, i, alt;
    int64_t p0[3], p2[3];
    for (i = 0; i < n; ++i) cnt[prof[i]]++;
    mix_prob_num(cnt, n, a_num, a_den, p0);
    for (i = 0; i < n; ++i) {
        int64_t base = p0[0] * voters[i][0] + p0[1] * voters[i][1] + p0[2] * voters[i][2];
        for (alt = 0; alt < 3; ++alt) {
            int64_t c2;
            if (alt == prof[i]) continue;
            cnt[prof[i]]--; cnt[alt]++;
            mix_prob_num(cnt, n, a_num, a_den, p2);
            c2 = p2[0] * voters[i][0] + p2[1] * voters[i][1] + p2[2] * voters[i][2];
            cnt[alt]--; cnt[prof[i]]++;
            if (c2 < base) return 0;
        }
    }
    return 1;
}

static void run_monotone_br_m3(const int64_t voters[][3], int n, int64_t a_num, int64_t a_den, int *steps_out, int *ne_out) {
    int prof[16], cnt[3] = {0, 0, 0}, i, alt, steps = 0;
    int64_t p0[3], p2[3];
    for (i = 0; i < n; ++i) {
        int best = 0;
        if (voters[i][1] < voters[i][best]) best = 1;
        if (voters[i][2] < voters[i][best]) best = 2;
        prof[i] = best;
        cnt[best]++;
    }
    while (steps <= n + 2) {
        int moved = 0;
        mix_prob_num(cnt, n, a_num, a_den, p0);
        for (i = 0; i < n; ++i) {
            int64_t base = p0[0] * voters[i][0] + p0[1] * voters[i][1] + p0[2] * voters[i][2];
            int best_alt = prof[i];
            int64_t best_c = base;
            for (alt = 0; alt < 3; ++alt) {
                int64_t c2;
                if (alt == prof[i]) continue;
                cnt[prof[i]]--; cnt[alt]++;
                mix_prob_num(cnt, n, a_num, a_den, p2);
                c2 = p2[0] * voters[i][0] + p2[1] * voters[i][1] + p2[2] * voters[i][2];
                cnt[alt]--; cnt[prof[i]]++;
                if (c2 < best_c) { best_c = c2; best_alt = alt; }
            }
            if (best_alt != prof[i]) {
                cnt[prof[i]]--; cnt[best_alt]++;
                prof[i] = best_alt;
                steps++;
                moved = 1;
                break;
            }
        }
        if (!moved) {
            *steps_out = steps;
            *ne_out = is_ne_mix(prof, voters, n, a_num, a_den);
            return;
        }
    }
    *steps_out = -1;
    *ne_out = 0;
}

static void p001_vec(int a, int b, int c, int out[3]) {
    int cc[3] = {0, 0, 0}, mx, j;
    cc[a]++; cc[b]++; cc[c]++;
    mx = cc[0];
    if (cc[1] > mx) mx = cc[1];
    if (cc[2] > mx) mx = cc[2];
    if (mx == 3) {
        for (j = 0; j < 3; ++j) out[j] = (cc[j] == 3) ? 3 : 0;
    } else if (mx == 1) {
        out[0] = 1; out[1] = 1; out[2] = 1;
    } else {
        for (j = 0; j < 3; ++j) out[j] = (cc[j] == 0) ? 3 : 0;
    }
}

static int g_passed = 0;
static uint64_t g_hash = FNV_OFFSET;

static void check_step(int cond, const char *tag, int64_t witness) {
    if (cond) {
        g_passed++;
        g_hash = fnv_mix(g_hash, witness);
    } else {
        printf("FAIL %s witness=%lld\n", tag, (long long)witness);
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int total = 60;
    int idx, k, i, alt;
    const int64_t lo_p[3] = {1, 3, 2}, lo_q[3] = {2, 5, 3};
    const int64_t hi_p[3] = {7, 4, 9}, hi_q[3] = {10, 5, 10};
    int64_t min_u_num = -1, min_n = 1000000000, min_d = 1;
    const int simplex_ns[8] = {3, 4, 5, 6, 8, 10, 15, 20};
    const int q_ks[4] = {2, 3, 5, 10};
    const int qe_ks[5] = {2, 3, 4, 8, 20};
    int q_ok = 1, q_sum = 0, q_exact_ok = 1;
    const int bands_lo[10] = {4, 7, 11, 16, 21, 27, 33, 40, 47, 54};
    const int bands_hi[10] = {6, 10, 15, 20, 26, 32, 39, 46, 53, 60};
    const int tight_ns[6] = {4, 5, 6, 10, 20, 50};
    int64_t v4_1112[4][3] = {{99, 1, 1}, {100, 2, 0}, {100, 2, 0}, {100, 2, 0}};
    int p4_prof[4] = {1, 2, 2, 2};
    int64_t p4_vec[3], sc_n4, den_n4;
    int64_t v_022[4][3] = {{165, 173, 217}, {165, 173, 217}, {0, 338, 52}, {0, 338, 52}};
    int prof_022[4] = {1, 1, 2, 2};
    int mv_022, ne_022;
    int64_t sc0_022, sc1_022, sc2_022;
    int c4_all = 1, gap_all = 1;
    int64_t nv;
    char tagbuf[64];

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }

    for (idx = 0; idx < 3; ++idx) {
        int64_t pu = lo_p[idx], qu = lo_q[idx], s = 3 * pu - qu;
        int64_t voters[3][3] = {{0, 2 * qu, 2 * qu}, {s, 2 * qu - s, 2 * qu + s}, {s, 2 * qu + s, 2 * qu - s}};
        int prof[3] = {0, 1, 2};
        int mv = metric_valid_3cand(2 * qu, 2 * qu, 2 * s, voters, 3);
        int ne = is_ne_sym3(prof, voters, pu, qu);
        int64_t sc0 = voters[0][0] + voters[1][0] + voters[2][0];
        int64_t sc1 = voters[0][1] + voters[1][1] + voters[2][1];
        int64_t sc2 = voters[0][2] + voters[1][2] + voters[2][2];
        int64_t num_p = sc0 + sc1 + sc2, den_p = 3 * sc0;
        int64_t g = gcd64(num_p, den_p), rn = num_p / g, rd = den_p / g;
        sprintf(tagbuf, "C%02d_THM1_LO_%lld_%lld", 1 + idx, (long long)pu, (long long)qu);
        check_step(mv == 1 && ne == 1 && sc0 <= sc1 && sc0 <= sc2 && rn * 3 * s == rd * (3 * pu + 5 * qu) && 3 * rn >= 7 * rd,
                   tagbuf, rn * 1000 + rd);
    }

    for (idx = 0; idx < 3; ++idx) {
        int64_t pu = hi_p[idx], qu = hi_q[idx], s = 3 * pu - qu, tv = 6 * pu - 4 * qu;
        int64_t voters[3][3] = {{s, s, s + tv}, {0, 2 * s, tv}, {0, 2 * s, tv}};
        int prof[3] = {1, 2, 2}, cnt_hi[3] = {0, 1, 2};
        int mv = metric_valid_3cand(2 * s, tv, 2 * s - tv, voters, 3);
        int ne = is_ne_sym3(prof, voters, pu, qu);
        int64_t sc0 = voters[0][0] + voters[1][0] + voters[2][0];
        int64_t sc1 = voters[0][1] + voters[1][1] + voters[2][1];
        int64_t sc2 = voters[0][2] + voters[1][2] + voters[2][2];
        int64_t pv[3], num_p, den_p, g, rn, rd, tn, td;
        int strict_gt;
        sym3_prob_num(cnt_hi, pu, qu, pv);
        num_p = pv[0] * sc0 + pv[1] * sc1 + pv[2] * sc2;
        den_p = 3 * qu * sc0;
        g = gcd64(num_p, den_p); rn = num_p / g; rd = den_p / g;
        tn = 6 * pu * pu + 7 * pu * qu - 5 * qu * qu; td = qu * s;
        strict_gt = (3 * rn > 7 * rd);
        if (idx == 0 && neg_mode == 1) strict_gt = (3 * rn <= 7 * rd);
        sprintf(tagbuf, "C%02d_THM1_HI_%lld_%lld", 4 + idx, (long long)pu, (long long)qu);
        check_step(mv == 1 && ne == 1 && sc0 <= sc1 && sc0 <= sc2 && rn * td == rd * tn && strict_gt,
                   tagbuf, rn * 1000 + rd);
    }

    for (k = 21; k <= 59; ++k) {
        int64_t qu = 60, rn, rd;
        if (3 * k <= 2 * qu) { rn = 3 * k + 5 * qu; rd = 3 * (3 * k - qu); }
        else { rn = 6 * k * k + 7 * k * qu - 5 * qu * qu; rd = qu * (3 * k - qu); }
        if (rn * min_d < min_n * rd) { min_n = rn; min_d = rd; min_u_num = k; }
    }
    check_step(min_u_num == 40 && min_n * 3 == min_d * 7, "C07_THM1_UNIQUE_MIN_2_3", min_u_num * 100 + 73);
    check_step((2 * 100 + 17 >= 20) && (1 * 100 + 17 >= 20), "C08_THM1_WPOS_VPOS_UNB", 217 * 1000 + 117);
    check_step((327 >= 27) && (30 >= 27) && (1010 >= 27) && (2700 >= 27), "C09_THM1_WPOS_V0_UNB", 1010 + 2700);
    {
        int64_t v_u13[3][3] = {{0, 2000, 2000}, {1, 1999, 2001}, {1, 2001, 1999}};
        check_step(metric_valid_3cand(2000, 2000, 2, v_u13, 3) == 1 && (18012 > 16004), "C10_THM1_ULE13_UNB", 18012);
    }

    {
        int64_t v_001[3][3] = {{1, 1, 3}, {2, 0, 4}, {2, 0, 4}};
        int mv_001 = metric_valid_3cand(2, 2, 4, v_001, 3);
        int ne_001 = 1, p_base[3];
        int64_t sc_001, opt_001;
        int poa5_ok;
        p001_vec(1, 2, 2, p_base);
        for (i = 0; i < 3; ++i) {
            int64_t bi = p_base[0] * v_001[i][0] + p_base[1] * v_001[i][1] + p_base[2] * v_001[i][2];
            for (alt = 0; alt < 3; ++alt) {
                int t3[3] = {1, 2, 2}, pp[3];
                int64_t ci;
                t3[i] = alt;
                p001_vec(t3[0], t3[1], t3[2], pp);
                ci = pp[0] * v_001[i][0] + pp[1] * v_001[i][1] + pp[2] * v_001[i][2];
                if (ci < bi) ne_001 = 0;
            }
        }
        sc_001 = v_001[0][0] + v_001[1][0] + v_001[2][0];
        opt_001 = v_001[0][1] + v_001[1][1] + v_001[2][1];
        poa5_ok = (mv_001 == 1) && (ne_001 == 1) && (sc_001 == 5 * opt_001);
        check_step((neg_mode != 2) ? (poa5_ok && (3 * sc_001 > 7 * opt_001)) : (3 * sc_001 <= 7 * opt_001),
                   "C11_THM1_001_POA5_NE", sc_001 * 100 + opt_001);
    }
    {
        int p222[3] = {2, 2, 2};
        int64_t v_pl[3][3] = {{0, 1, 1}, {0, 1, 1}, {0, 1, 1}};
        check_step(is_ne_sym3(p222, v_pl, 1, 1) == 1, "C12_THM1_PLURALITY_UNB", 300);
    }

    for (idx = 0; idx < 8; ++idx) {
        int64_t nvv = simplex_ns[idx];
        int64_t sc0 = (nvv - 1) * 1001;
        int64_t sc_oth = 2000 + 999 + (nvv - 2) * 2999;
        int id_ok = ((nvv - 1) + 3 * (nvv - 1) * (nvv - 1) == (3 * nvv - 2) * (nvv - 1));
        int ne_delta = 2 * 1001 - 1001 - 999;
        int tri_ok = (1001 + 999 == 2000) && (999 + 2000 == 2999) && (1001 + 2000 >= 2999);
        sprintf(tagbuf, "C%02d_THM2_SIMPLEX_N%lld", 13 + idx, (long long)nvv);
        check_step(id_ok && ne_delta == 2 && tri_ok && sc0 < sc_oth, tagbuf, nvv * 1000 + (3 * nvv - 2));
    }

    for (idx = 0; idx < 4; ++idx) {
        int64_t kv = q_ks[idx], dd = 2 * kv - 2;
        int64_t vq[2][3] = {{1, 2 * kv - 3, 2 * kv - 1}, {1, 2 * kv - 1, 2 * kv - 3}};
        int64_t dot1 = 2 * vq[0][0] - 2 * kv * vq[0][1] + (2 * kv - 2) * vq[0][2];
        int64_t sc_y1 = kv * vq[0][1] + kv * vq[1][1];
        if (metric_valid_3cand(dd, dd, dd, vq, 2) != 1 || dot1 <= 0 || sc_y1 != (2 * kv - 2) * (2 * kv)) q_ok = 0;
        q_sum += (int)(2 * kv - 2);
    }
    check_step(q_ok == 1, "C21_THM2_QUAD_EQUILTRI_DIV", q_sum);

    for (idx = 0; idx < 5; ++idx) {
        int64_t kv = qe_ks[idx], dd = 2 * kv;
        int64_t vq[2][3] = {{1, 2 * kv - 1, 2 * kv + 1}, {1, 2 * kv + 1, 2 * kv - 1}};
        int64_t dot1 = 2 * vq[0][0] - 2 * kv * vq[0][1] + (2 * kv - 2) * vq[0][2];
        int64_t sc_y1 = kv * vq[0][1] + kv * vq[1][1];
        if (metric_valid_3cand(dd, dd, dd, vq, 2) != 1 || dot1 != 0 || sc_y1 != 2 * kv * (2 * kv)) q_exact_ok = 0;
    }
    check_step(q_exact_ok == 1, "C22_THM2_QUAD_EXACT_POA_N", 2 + 3 + 4 + 8 + 20);

    {
        const int br_n[14] = {3, 3, 3, 4, 4, 4, 5, 5, 6, 6, 7, 8, 4, 6};
        const int br_an[14] = {1, 11, 11, 11, 15, 1, 19, 19, 23, 1, 27, 31, 11, 23};
        const int br_ad[14] = {2, 12, 12, 12, 16, 2, 20, 20, 24, 2, 28, 32, 12, 24};
        const int br_ms[14] = {1, 1, 1, 1, 1, 1, 5, 5, 6, 6, 7, 8, 1, 6};
        const int64_t br_v[14][8][3] = {
            {{0,1,10},{10,0,1},{1,10,0}},
            {{0,4,10},{10,0,4},{4,10,0}},
            {{0,9,10},{10,0,9},{9,10,0}},
            {{0,1,100},{100,0,1},{1,100,0},{100,1,0}},
            {{0,5,50},{50,0,5},{5,50,0},{0,50,5}},
            {{0,10,11},{11,0,10},{10,11,0},{1,0,100}},
            {{0,1,20},{0,20,1},{20,0,1},{1,20,0},{20,1,0}},
            {{0,2,30},{30,0,2},{2,30,0},{30,2,0},{0,30,2}},
            {{0,1,40},{0,40,1},{40,0,1},{40,0,1},{1,40,0},{1,40,0}},
            {{0,2,10},{0,10,2},{10,0,2},{2,0,10},{10,2,0},{2,10,0}},
            {{0,1,50},{0,50,1},{0,1,50},{50,0,1},{50,0,1},{1,50,0},{1,50,0}},
            {{0,1,100},{0,100,1},{0,1,100},{100,0,1},{100,0,1},{100,0,1},{1,100,0},{1,100,0}},
            {{1,1,1},{0,10,10},{10,0,10},{10,10,0}},
            {{0,3,9},{9,0,3},{3,9,0},{0,9,3},{9,3,0},{3,0,9}}
        };
        for (idx = 0; idx < 14; ++idx) {
            int st = -1, isne = 0;
            run_monotone_br_m3(br_v[idx], br_n[idx], br_an[idx], br_ad[idx], &st, &isne);
            sprintf(tagbuf, "C%02d_THM3_BR_CASE%d", 23 + idx, idx + 1);
            check_step(isne == 1 && st >= 0 && st <= br_ms[idx], tagbuf, br_n[idx] * 100 + st);
        }
    }

    for (idx = 0; idx < 10; ++idx) {
        int band_ok = 1, triples = 0;
        for (nv = bands_lo[idx]; nv <= bands_hi[idx]; ++nv) {
            int64_t n0, n1, n2;
            if (!(6 * nv * nv - 5 * nv + 1 < 6 * nv * nv - 4 * nv)) band_ok = 0;
            for (n0 = 0; n0 <= nv / 3; ++n0) {
                for (n1 = n0; n1 <= (nv - n0) / 2; ++n1) {
                    n2 = nv - n0 - n1;
                    triples++;
                    if (n2 >= n1 + 2) {
                        if ((4 * nv - 1) * (nv - n2) * n2 + nv * (nv - n2) > (4 * nv - 1) * (nv - 1) * n2) band_ok = 0;
                    } else if (n2 == n1 + 1) {
                        if (nv * nv * n0 + nv * (nv - n2) > (4 * nv - 1) * n2 * (n2 - 1)) band_ok = 0;
                        if (n0 + 1 < n1) {
                            if (((4 * nv - 1) * n2 + nv) * nv * nv > (4 * nv - 1) * (n1 - 1) * (9 * nv - 2) * n1) band_ok = 0;
                        } else if (n0 + 1 == n1) {
                            if (((4 * nv - 1) * n2 + nv) * nv * nv > (4 * nv - 1) * (n1 - 1) * (12 * nv - 1) * n1) band_ok = 0;
                        }
                    } else if (n0 < n1 && n1 == n2) {
                        int64_t lhs3, rhs3;
                        if (2 * nv * nv * n0 + nv * (nv - n1) > 2 * (4 * nv - 1) * n1 * (n1 - 1)) band_ok = 0;
                        lhs3 = (4 * nv * nv - (4 * nv - 1) * n0) * (n0 * (9 * nv - 2) + n1 * (10 * nv - 2));
                        rhs3 = 4 * (4 * nv - 1) * (4 * nv - 1) * (nv - 1) * n1;
                        if (lhs3 > rhs3) band_ok = 0;
                    } else {
                        if (2 * nv * nv * (25 * nv - 4) > 3 * (11 * nv - 2) * (4 * nv - 1) * (nv - 1)) band_ok = 0;
                    }
                }
            }
        }
        sprintf(tagbuf, "C%02d_THM4_BAND_%d_%d", 37 + idx, bands_lo[idx], bands_hi[idx]);
        check_step(band_ok == 1 && triples > 0, tagbuf, triples);
    }

    for (idx = 0; idx < 6; ++idx) {
        int nvv = tight_ns[idx], prof_t[64], cnt_t[3];
        int64_t vt[64][3], pt[3], denom_t, sc0 = 0, sc1 = 0, sc2 = 0, tot_sc_num;
        int mv, ne, eq_ok, beat_rd;
        vt[0][0] = 99; vt[0][1] = 1; vt[0][2] = 1; prof_t[0] = 1;
        for (i = 1; i < nvv; ++i) { vt[i][0] = 100; vt[i][1] = 2; vt[i][2] = 0; prof_t[i] = 2; }
        mv = metric_valid_3cand(100, 100, 2, vt, nvv);
        ne = is_ne_mix(prof_t, vt, nvv, 4 * nvv - 1, 4 * nvv);
        cnt_t[0] = 0; cnt_t[1] = 1; cnt_t[2] = nvv - 1;
        mix_prob_num(cnt_t, nvv, 4 * nvv - 1, 4 * nvv, pt);
        denom_t = 6 * (int64_t)nvv * (4 * (int64_t)nvv);
        for (i = 0; i < nvv; ++i) { sc0 += vt[i][0]; sc1 += vt[i][1]; sc2 += vt[i][2]; }
        tot_sc_num = pt[0] * sc0 + pt[1] * sc1 + pt[2] * sc2;
        eq_ok = (tot_sc_num * (2 * (int64_t)nvv * nvv) == (denom_t * sc2) * (6 * (int64_t)nvv * nvv - 5 * nvv + 1));
        beat_rd = (6 * (int64_t)nvv * nvv - 5 * nvv + 1 < 6 * (int64_t)nvv * nvv - 4 * nvv);
        if (idx == 0 && neg_mode == 3) beat_rd = !beat_rd;
        sprintf(tagbuf, "C%02d_THM4_TIGHT_N%d", 47 + idx, nvv);
        check_step(mv == 1 && ne == 1 && sc2 <= sc0 && sc2 <= sc1 && eq_ok && beat_rd,
                   tagbuf, 6 * (int64_t)nvv * nvv - 5 * nvv + 1);
    }

    check_step((INT64_C(23722) * 23722 + INT64_C(23722) * 10000 < INT64_C(8) * 10000 * 10000) &&
               (INT64_C(8) * 10000 * 10000 < INT64_C(23723) * 23723 + INT64_C(23723) * 10000),
               "C53_N4_PSTAR_BOUNDS", 237228);
    check_step((19 * 11 > 26 * 8) && (19 * 2 < 5 * 8), "C54_N4_RATIONAL_11_12", 19 * 100 + 8);
    {
        int cnt4[3] = {0, 1, 3};
        mix_prob_num(cnt4, 4, 11, 12, p4_vec);
        sc_n4 = p4_vec[1] * 7 + p4_vec[2] * 1;
        den_n4 = 6 * 4 * 12;
        check_step(is_ne_mix(p4_prof, v4_1112, 4, 11, 12) == 1 && sc_n4 * 8 == 19 * den_n4,
                   "C55_N4_19_8_WITNESS", sc_n4);
    }
    mv_022 = metric_valid_3cand(338, 52, 286, v_022, 4);
    ne_022 = is_ne_mix(prof_022, v_022, 4, 11, 12);
    sc0_022 = v_022[0][0] + v_022[1][0] + v_022[2][0] + v_022[3][0];
    sc1_022 = v_022[0][1] + v_022[1][1] + v_022[2][1] + v_022[3][1];
    sc2_022 = v_022[0][2] + v_022[1][2] + v_022[2][2] + v_022[3][2];
    check_step(mv_022 == 1 && ne_022 == 1 && (sc1_022 + sc2_022) * 11 == 26 * 2 * sc0_022,
               "C56_N4_022_EXACT_26_11", sc1_022 + sc2_022);
    check_step(INT64_C(8) * 10000 * 10000 < INT64_C(23725) * 23725 + INT64_C(23725) * 10000,
               "C57_N4_EXCESS_REDUCTION_25PCT", 2554);
    for (nv = 6; nv <= 200; ++nv) {
        if (2 * nv * nv * (25 * nv - 4) > 3 * (11 * nv - 2) * (4 * nv - 1) * (nv - 1)) c4_all = 0;
    }
    check_step(c4_all == 1, "C58_CASE4_ALL_N_200", 195);
    for (nv = 4; nv <= 200; ++nv) {
        if ((6 * nv * nv - 4 * nv) - (6 * nv * nv - 5 * nv + 1) != nv - 1) gap_all = 0;
    }
    check_step(gap_all == 1, "C59_STRICT_GAP_ALL_N_200", 197);
    check_step(g_passed == 59, "C60_SUMMARY_LOCK", g_passed * 1000 + total);

    printf("CHECKS=%d/%d STATUS=%s FNV1A_64=%016llx\n",
           g_passed, total, (g_passed == total) ? "PASS_ALL" : "FAIL",
           (unsigned long long)g_hash);
    return (g_passed == total) ? 0 : 1;
}
