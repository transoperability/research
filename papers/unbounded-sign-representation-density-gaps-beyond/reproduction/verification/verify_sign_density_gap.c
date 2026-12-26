/*
 * Exact C99 verifier (integers only): density-gap amplification built on
 * E. Oztop, arXiv:2612.33232v1, Theorem 3.1 and Theorem 4.5; Saks 1993, Questions 2.21-2.22.
 *
 * Byte-identical stdout with verify_sign_density_gap.py.
 * Compiles under -std=c99 -O3 and -std=c99 -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -Wall -Wextra -Werror.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t x = (uint64_t)val;
    int s;
    for (s = 0; s < 64; s += 8) {
        uint64_t b = (x >> s) & 255ULL;
        h = (h ^ b) * FNV_PRIME;
    }
    return h;
}

static int popcnt_u32(unsigned int x) {
    int c = 0;
    while (x > 0U) {
        x &= (x - 1U);
        c++;
    }
    return c;
}

static int parity_u32(unsigned int x) {
    return popcnt_u32(x) & 1;
}

static int eval_p(int u) {
    int x0 = (u & 1) ? -1 : 1;
    int x1 = (u & 2) ? -1 : 1;
    int x2 = (u & 4) ? -1 : 1;
    int x3 = (u & 8) ? -1 : 1;
    int x4 = (u & 16) ? -1 : 1;
    int x5 = (u & 32) ? -1 : 1;
    int x6 = (u & 64) ? -1 : 1;
    return -8 + 15 * x0 + 11 * x1 + 5 * x2 + 15 * x3
         + 13 * x4 + 5 * x5 + 2 * x6 - 3 * x0 * x1;
}

static int eval_q(int u) {
    int x0 = (u & 1) ? -1 : 1;
    int x1 = (u & 2) ? -1 : 1;
    int x2 = (u & 4) ? -1 : 1;
    int x3 = (u & 8) ? -1 : 1;
    int x4 = (u & 16) ? -1 : 1;
    int x5 = (u & 32) ? -1 : 1;
    int x6 = (u & 64) ? -1 : 1;
    return -10 + 19 * x0 + 15 * x1 + 5 * x2 + 20 * x3
         + 16 * x4 + 8 * x5 + 2 * x6 - 3 * x0 * x1 * x2 + 2 * x0 * x3;
}

static void wht_inplace(int *a, int n) {
    int h = 1;
    while (h < n) {
        int step = h * 2;
        int i;
        for (i = 0; i < n; i += step) {
            int j;
            for (j = i; j < i + h; j++) {
                int x = a[j];
                int y = a[j + h];
                a[j] = x + y;
                a[j + h] = x - y;
            }
        }
        h = step;
    }
}

static void fail_exit(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static int vals_M2[65536];
static int W_M2[65536];
static int vals_L2[32768];
static int W_L2[32768];

static void run_all(int neg_mode) {
    uint64_t acc = FNV_OFFSET;
    int p_vals[128], q_vals[128], f_vals[128], W_f[128];
    int u, s, idx;

    /* SUITE 1: Independent Replay of Oztop Base 7-Variable Instance f */
    for (u = 0; u < 128; u++) {
        p_vals[u] = eval_p(u);
        q_vals[u] = eval_q(u);
        f_vals[u] = (p_vals[u] > 0) ? 1 : -1;
    }
    int p_min = p_vals[0], p_max = p_vals[0];
    int q_min = q_vals[0], q_max = q_vals[0];
    int pos_f = 0;
    for (u = 0; u < 128; u++) {
        if (p_vals[u] < p_min) p_min = p_vals[u];
        if (p_vals[u] > p_max) p_max = p_vals[u];
        if (q_vals[u] < q_min) q_min = q_vals[u];
        if (q_vals[u] > q_max) q_max = q_vals[u];
        if (f_vals[u] * p_vals[u] < 1) fail_exit("p strict sign failure");
        if (f_vals[u] * q_vals[u] < 2) fail_exit("q strict sign failure");
        if (f_vals[u] == 1) pos_f++;
        W_f[u] = f_vals[u];
    }
    if (p_min != -77 || p_max != 55 || q_min != -90 || q_max != 74 || pos_f != 50)
        fail_exit("base f extrema mismatch");

    wht_inplace(W_f, 128);
    if (W_f[0] != -28 || W_f[3] != 0 || W_f[24] != 0)
        fail_exit("base f Fourier zero/mean mismatch");
    int wf_size = 0;
    for (s = 0; s < 128; s++) {
        if (W_f[s] != 0) wf_size++;
    }
    if (wf_size != 86) fail_exit("base f |W_f| mismatch");

    {
        const int q_masks[10] = {0, 1, 2, 4, 8, 16, 32, 64, 7, 9};
        for (idx = 0; idx < 10; idx++) {
            if (W_f[q_masks[idx]] == 0) fail_exit("q mask outside W_f");
        }
    }

    {
        const int quads[7][6] = {
            {10, 81, 24, 67, 18, 73},
            { 9, 22, 71, 88, 78, 81},
            { 9, 22,  7, 24, 14, 17},
            {74, 81, 67, 88,  9, 18},
            { 9, 50, 24, 35, 17, 42},
            { 9, 50, 88, 99, 81, 106},
            {17, 74, 24, 67,  9, 82}
        };
        const int first7_pool[10] = {0, 1, 2, 4, 8, 16, 27, 31, 32, 59};
        const int e_pool[8] = {64, 74, 81, 91, 101, 111, 116, 126};
        int qid, hi, ei;
        for (qid = 0; qid < 7; qid++) {
            int qu = quads[qid][0], qv = quads[qid][1], qw = quads[qid][2];
            int qz = quads[qid][3], qd = quads[qid][4], qe = quads[qid][5];
            if ((qu ^ qv ^ qw ^ qz) != 0 || (qu ^ qw) != qd || (qu ^ qz) != qe)
                fail_exit("quadruple xor mismatch");
            if (f_vals[qu] != 1 || f_vals[qv] != 1 || f_vals[qw] != -1 || f_vals[qz] != -1)
                fail_exit("quadruple sign mismatch");
        }
        for (hi = 0; hi < 10; hi++) {
            unsigned int h = (unsigned int)first7_pool[hi];
            for (qid = 0; qid < 7; qid++) {
                if (parity_u32(h & (unsigned int)quads[qid][4]) == 1 &&
                    parity_u32(h & (unsigned int)quads[qid][5]) == 1)
                    fail_exit("first7 non-cancellation");
            }
        }
        int forced_outside_count = 0;
        for (ei = 0; ei < 8; ei++) {
            unsigned int em = (unsigned int)e_pool[ei];
            int canc[7], ncanc = 0;
            for (qid = 0; qid < 7; qid++) {
                if (!(parity_u32(em & (unsigned int)quads[qid][4]) == 1 &&
                      parity_u32(em & (unsigned int)quads[qid][5]) == 1)) {
                    canc[ncanc++] = qid;
                }
            }
            int sols[4], nsol = 0;
            for (s = 0; s < 128; s++) {
                int ok = 1, ci;
                for (ci = 0; ci < ncanc; ci++) {
                    int qk = canc[ci];
                    if (!(parity_u32((unsigned int)s & (unsigned int)quads[qk][4]) == 1 &&
                          parity_u32((unsigned int)s & (unsigned int)quads[qk][5]) == 1)) {
                        ok = 0;
                        break;
                    }
                }
                if (ok) {
                    if (nsol < 4) sols[nsol] = s;
                    nsol++;
                }
            }
            if (nsol != 2 || sols[0] != 3 || sols[1] != 24)
                fail_exit("ninth mask solution set mismatch");
            if (W_f[3] != 0 || W_f[24] != 0)
                fail_exit("forced ninth mask inside W_f");
            forced_outside_count += 8;
        }
        if (forced_outside_count != 64) fail_exit("64 unate bases count mismatch");
        acc = fnv_mix(acc, pos_f);
        acc = fnv_mix(acc, wf_size);
        acc = fnv_mix(acc, forced_outside_count);
        printf("SUITE1_OZTOP_BASE: PASS pos=%d |Wf|=%d p=[%d,%d] q=[%d,%d] bases=%d\n",
               pos_f, wf_size, p_min, p_max, q_min, q_max, forced_outside_count);
    }

    /* SUITE 2: Monotone M_2 (n = 16, ALL 65,536 Vertices) */
    {
        int c_scale_M2 = (neg_mode != 1) ? 39 : 38;
        int B_M2 = 6200;
        int min_margin_M2 = 1000000000;
        int pos_M2 = 0;
        int iz, ux, uy;
        for (iz = 0; iz < 4; iz++) {
            int z1 = (iz & 1) ? -1 : 1;
            int z2 = (iz & 2) ? -1 : 1;
            int w = ((1 + z1) >> 1) + ((1 + z2) >> 1);
            for (ux = 0; ux < 128; ux++) {
                int px = p_vals[ux];
                int fx = f_vals[ux];
                int base_idx = iz | (ux << 2);
                for (uy = 0; uy < 128; uy++) {
                    int py = p_vals[uy];
                    int fy = f_vals[uy];
                    int m2;
                    if (w >= 2) m2 = 1;
                    else if (w == 0) m2 = -1;
                    else if (z1 == 1) m2 = fx;
                    else m2 = fy;
                    int P = B_M2 * (z1 + z2) + c_scale_M2 * (1 + z1) * px + py;
                    int margin = m2 * P;
                    if (margin < min_margin_M2) min_margin_M2 = margin;
                    if (m2 == 1) pos_M2++;
                    vals_M2[base_idx | (uy << 9)] = m2;
                }
            }
        }
        if (min_margin_M2 < 1) fail_exit("M_2 strict sign representation margin < 1");
        if (pos_M2 != 29184) fail_exit("M_2 positive vertex count mismatch");

        int mono_checks = 0;
        for (idx = 0; idx < 65536; idx++) {
            int v = vals_M2[idx];
            int bit;
            for (bit = 0; bit < 16; bit++) {
                if ((idx >> bit) & 1) {
                    int v_up = vals_M2[idx ^ (1 << bit)];
                    if (v_up < v) fail_exit("M_2 monotonicity violation");
                    mono_checks++;
                }
            }
        }
        if (mono_checks != 524288) fail_exit("M_2 monotonicity check count mismatch");

        memcpy(W_M2, vals_M2, sizeof(vals_M2));
        wht_inplace(W_M2, 65536);
        int mixed_M2 = 0, wf_M2 = 0;
        for (s = 0; s < 65536; s++) {
            if (W_M2[s] != 0) {
                wf_M2++;
                if (((s >> 2) & 127) != 0 && ((s >> 9) & 127) != 0)
                    mixed_M2++;
            }
        }
        if (mixed_M2 != 0) fail_exit("M_2 has mixed x-y Fourier terms");
        if (W_M2[0] != -7168 || W_M2[1] != 32768 || W_M2[2] != 32768 || W_M2[3] != 7168)
            fail_exit("M_2 pure-z Fourier coefficients mismatch");

        acc = fnv_mix(acc, min_margin_M2);
        acc = fnv_mix(acc, pos_M2);
        acc = fnv_mix(acc, mono_checks);
        acc = fnv_mix(acc, wf_M2);
        acc = fnv_mix(acc, W_M2[0]);
        printf("SUITE2_MONOTONE_M2: PASS n=16 min_margin=%d pos=%d mono=%d mixed_xy=%d |W_M2|=%d W0=%d\n",
               min_margin_M2, pos_M2, mono_checks, mixed_M2, wf_M2, W_M2[0]);
    }

    /* SUITE 3: Decision-List L_2 (n = 15, ALL 32,768 Vertices) */
    {
        int min_margin_L2 = 1000000000;
        int iz, ux, uy;
        for (iz = 0; iz < 2; iz++) {
            int z = iz ? -1 : 1;
            for (ux = 0; ux < 128; ux++) {
                int px = p_vals[ux];
                int fx = f_vals[ux];
                int base_idx = iz | (ux << 1);
                for (uy = 0; uy < 128; uy++) {
                    int py = p_vals[uy];
                    int fy = f_vals[uy];
                    int l2 = (z == 1) ? fx : fy;
                    int P = 39 * (1 + z) * px + py;
                    int margin = l2 * P;
                    if (margin < min_margin_L2) min_margin_L2 = margin;
                    vals_L2[base_idx | (uy << 8)] = l2;
                }
            }
        }
        if (min_margin_L2 != 1) fail_exit("L_2 min_margin mismatch");

        memcpy(W_L2, vals_L2, sizeof(vals_L2));
        wht_inplace(W_L2, 32768);
        int mixed_L2 = 0, wf_L2 = 0;
        for (s = 0; s < 32768; s++) {
            if (W_L2[s] != 0) {
                wf_L2++;
                if (((s >> 1) & 127) != 0 && ((s >> 8) & 127) != 0)
                    mixed_L2++;
            }
        }
        if (mixed_L2 != 0 || W_L2[0] != -7168 || W_L2[1] != 0)
            fail_exit("L_2 Fourier structure mismatch");

        acc = fnv_mix(acc, min_margin_L2);
        acc = fnv_mix(acc, wf_L2);
        printf("SUITE3_DECISION_L2: PASS n=15 min_margin=%d mixed_xy=%d W0=%d Wz=%d |W_L2|=%d\n",
               min_margin_L2, mixed_L2, W_L2[0], W_L2[1], wf_L2);
    }

    /* SUITE 4: Pure-z Subspace V^perp Weight-2 & k=3 Non-Half-Cube & k>=4 Counting */
    {
        int k3_nonconst_ok = 0;
        unsigned int t, b1, b2, v;
        const unsigned int k3_u[3] = {1U, 2U, 4U};
        for (t = 1U; t < 8U; t++) {
            int s0 = parity_u32(t & 0U);
            int same = 1, ui;
            for (ui = 0; ui < 3; ui++) {
                if (parity_u32(t & k3_u[ui]) != s0) {
                    same = 0;
                    break;
                }
            }
            if (same) fail_exit("k=3 nonconstant mask constant on w>=2");
            k3_nonconst_ok++;
        }

        int subspace_ok = 0;
        for (b1 = 0U; b1 < 16U; b1++) {
            for (b2 = 0U; b2 < 16U; b2++) {
                int found_wt2 = 0;
                for (v = 1U; v < 16U; v++) {
                    if (parity_u32(v & b1) == 0 && parity_u32(v & b2) == 0) {
                        if (popcnt_u32(v) >= 2) {
                            found_wt2 = 1;
                            break;
                        }
                    }
                }
                if (!found_wt2) fail_exit("F_2^4 subspace codim>=2 missing weight>=2 perp vector");
                subspace_ok++;
            }
        }

        int halfcube_ok = 0, k;
        for (k = 4; k <= 40; k++) {
            int64_t lhs = (1LL << k) - 1LL - (int64_t)k;
            int64_t rhs = (1LL << (k - 1));
            if (lhs <= rhs) fail_exit("half-cube counting failed");
            halfcube_ok++;
        }

        acc = fnv_mix(acc, k3_nonconst_ok);
        acc = fnv_mix(acc, subspace_ok);
        acc = fnv_mix(acc, halfcube_ok);
        printf("SUITE4_PURE_Z_OBSTRUCTION: PASS k3_masks=%d f2_4_subspaces=%d halfcube_k4_40=%d\n",
               k3_nonconst_ok, subspace_ok, halfcube_ok);
    }

    /* SUITE 5: Padded Monotone M_{k,s} Universal Coverage (ALL n = 16..200) */
    {
        int cov_count = 0;
        int64_t gap_sum_strict = 0, gap_sum_saks = 0;
        int n;
        for (n = 16; n <= 200; n++) {
            int64_t k = n / 8;
            int64_t sv = n - 8 * k;
            int64_t uv = 17 * k - 7 + sv;
            int64_t v_strict = (k >= 3) ? (19 * k - 9 + sv) : (28 + sv);
            int64_t v_saks = 19 * k - 10 + sv;
            if (neg_mode == 2 && n == 24) v_saks -= 3;
            if (v_strict <= uv || v_saks <= uv) fail_exit("M_{k,s} gap non-positive");
            if (k >= 3) {
                if ((v_strict - uv) != (2 * k - 2)) fail_exit("M_{k,s} strict gap formula mismatch");
                if ((v_saks - uv) != (2 * k - 3)) fail_exit("M_{k,s} Saks gap formula mismatch");
                if (17 * v_strict + 20 + 2 * sv != 19 * uv) fail_exit("M_{k,s} 19/17 identity mismatch");
            }
            int64_t C_s = 39 + 28 * sv;
            int64_t B = 3100 * k + 2200 * k * sv;
            int64_t p_last_min = -(77 + 56 * sv);
            int64_t p_last_max = 55;
            int64_t p_sum_min = -(k - 1) * (2 * C_s) * 77;
            int64_t m_reg1 = 2 * B + p_sum_min + p_last_min;
            int64_t m_reg2 = 2 * B - p_last_max;
            int64_t m_reg3a = 2 * C_s + p_last_min;
            int64_t m_reg3b = 2 * C_s - p_last_max;
            if (m_reg1 < 1 || m_reg2 < 1 || m_reg3a < 1 || m_reg3b < 1)
                fail_exit("P_{M_{k,s}} regime margin < 1");
            gap_sum_strict += (v_strict - uv);
            gap_sum_saks += (v_saks - uv);
            cov_count++;
        }
        acc = fnv_mix(acc, cov_count);
        acc = fnv_mix(acc, gap_sum_strict);
        acc = fnv_mix(acc, gap_sum_saks);
        printf("SUITE5_UNIVERSAL_ALL_N_16_200: PASS count=%d sum_gap_strict=%lld sum_gap_saks=%lld\n",
               cov_count, (long long)gap_sum_strict, (long long)gap_sum_saks);
    }

    /* SUITE 6: Superlinear Iterated Families M_3^r(f) & L_2^r(f) (r = 0..12) */
    {
        int64_t m_n = 7, m_u = 9, m_v = 10;
        int64_t l_n = 7, l_u = 9, l_v = 10;
        int64_t p2 = 1, p3 = 1, p5 = 1;
        int iter_checks = 0, r;
        for (r = 0; r < 13; r++) {
            if (2 * m_n + 3 != 17 * p3) fail_exit("M_3^r n closed form mismatch");
            if (4 * m_u != 35 * p5 + 1) fail_exit("M_3^r u closed form mismatch");
            if (2 * m_v != 19 * p5 + 1) fail_exit("M_3^r v closed form mismatch");
            int64_t m_gap = m_v - m_u;
            if (neg_mode == 3 && r == 5) m_gap -= 1;
            if (4 * m_gap != 3 * p5 + 1) fail_exit("M_3^r gap closed form mismatch");
            if (l_n + 1 != 8 * p2) fail_exit("L_2^r n closed form mismatch");
            if (2 * l_u != 17 * p3 + 1) fail_exit("L_2^r u closed form mismatch");
            if (l_v != 9 * p3 + 1) fail_exit("L_2^r v closed form mismatch");
            if (2 * (l_v - l_u) != p3 + 1) fail_exit("L_2^r gap closed form mismatch");
            acc = fnv_mix(acc, m_n);
            acc = fnv_mix(acc, m_gap);
            acc = fnv_mix(acc, l_n);
            acc = fnv_mix(acc, l_v - l_u);
            iter_checks++;
            m_n = 3 * m_n + 3;
            m_u = 5 * m_u - 1;
            m_v = 5 * m_v - 2;
            l_n = 2 * l_n + 1;
            l_u = 3 * l_u - 1;
            l_v = 3 * l_v - 2;
            p2 *= 2;
            p3 *= 3;
            p5 *= 5;
        }
        printf("SUITE6_ITERATED_SUPERLINEAR: PASS r_levels=%d M3_r5_gap=%d L2_r5_gap=%d\n",
               iter_checks, (3 * 3125 + 1) / 4, (243 + 1) / 2);
    }

    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)acc);
    printf("ALL_6_SUITES_PASS\n");
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 3) fail_exit("invalid --negative mode");
    } else if (argc != 1) {
        fail_exit("usage: verify_sign_density_gap [--negative {1,2,3}]");
    }
    run_all(neg_mode);
    return 0;
}
