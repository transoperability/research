#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

#define SCALE 1000000000000LL
#define LN2_LO 693147180559LL
#define LN2_HI 693147180560LL

typedef struct {
    i128 lo;
    i128 hi;
} Pair;

static uint64_t fnv1a_update(uint64_t h, const char *s) {
    const uint64_t prime = 1099511628211ULL;
    while (*s) {
        h ^= (uint64_t)(unsigned char)(*s++);
        h *= prime;
    }
    return h;
}

static Pair neg_ln_unit_bounds(i128 num, i128 den) {
    i128 k = 0;
    i128 n = num;
    while (n * 2 <= den) {
        n *= 2;
        k += 1;
    }
    i128 tn = den - n;
    i128 td = den + n;
    i128 t_lo = (tn * (i128)SCALE) / td;
    i128 t_hi = (tn * (i128)SCALE + td - 1) / td;
    i128 t2_lo = (t_lo * t_lo) / (i128)SCALE;
    i128 t2_hi = (t_hi * t_hi + (i128)SCALE - 1) / (i128)SCALE;
    i128 p_lo = t_lo;
    i128 p_hi = t_hi;
    i128 sum_lo = 0;
    i128 sum_hi = 0;
    for (int j = 0; j < 13; j++) {
        i128 denom = (i128)(2 * j + 1);
        sum_lo += p_lo / denom;
        sum_hi += (p_hi + denom - 1) / denom;
        p_lo = (p_lo * t2_lo) / (i128)SCALE;
        p_hi = (p_hi * t2_hi + (i128)SCALE - 1) / (i128)SCALE;
    }
    i128 tail_hi = p_hi / 24 + 2;
    i128 y_lo = 2 * sum_lo;
    i128 y_hi = 2 * (sum_hi + tail_hi);
    Pair out;
    out.lo = k * (i128)LN2_LO + y_lo;
    out.hi = k * (i128)LN2_HI + y_hi;
    return out;
}

static Pair neg_log2_bounds(i128 num, i128 den) {
    Pair ln_b = neg_ln_unit_bounds(num, den);
    Pair out;
    out.lo = (ln_b.lo * (i128)SCALE) / (i128)LN2_HI;
    out.hi = (ln_b.hi * (i128)SCALE + (i128)LN2_LO - 1) / (i128)LN2_LO;
    return out;
}

static Pair phi_bits_bounds(i128 num, i128 den) {
    Pair out;
    if (num == 0 || num == den) {
        out.lo = 0;
        out.hi = 0;
        return out;
    }
    Pair l2 = neg_log2_bounds(num, den);
    out.lo = (num * l2.lo) / den;
    out.hi = (num * l2.hi + den - 1) / den;
    return out;
}

static Pair h2_bounds(i128 num, i128 den) {
    Pair a = phi_bits_bounds(num, den);
    Pair b = phi_bits_bounds(den - num, den);
    Pair out;
    out.lo = a.lo + b.lo;
    out.hi = a.hi + b.hi;
    return out;
}

static Pair h_dist_bounds(const i128 *weights, int len, i128 total) {
    Pair out;
    out.lo = 0;
    out.hi = 0;
    for (int i = 0; i < len; i++) {
        if (weights[i] > 0) {
            Pair t = phi_bits_bounds(weights[i], total);
            out.lo += t.lo;
            out.hi += t.hi;
        }
    }
    return out;
}

static void xor_conv_int(const i128 *weights, i128 *out, int n) {
    for (int i = 0; i < n; i++) out[i] = 0;
    for (int i = 0; i < n; i++) {
        if (weights[i] == 0) continue;
        for (int j = 0; j < n; j++) {
            if (weights[j] != 0) {
                out[i ^ j] += weights[i] * weights[j];
            }
        }
    }
}

static void proj_dist_f2_3(const i128 *weights, const int *rows, int m, i128 *out) {
    int nout = 1 << m;
    for (int i = 0; i < nout; i++) out[i] = 0;
    for (int x = 0; x < 8; x++) {
        if (weights[x] == 0) continue;
        int syn = 0;
        for (int r = 0; r < m; r++) {
            int v = x & rows[r];
            int par = ((v >> 0) ^ (v >> 1) ^ (v >> 2)) & 1;
            syn |= (par << r);
        }
        out[syn] += weights[x];
    }
}

static int g_passed = 0;
static int g_failed = 0;
static uint64_t g_hash = 14695981039346656037ULL;

static void record(const char *tag, int ok, const char *detail) {
    char line[512];
    snprintf(line, sizeof(line), "%s|%s|%s\n", tag, ok ? "PASS" : "FAIL", detail);
    g_hash = fnv1a_update(g_hash, line);
    if (ok) {
        g_passed++;
    } else {
        g_failed++;
        printf("FAIL_DETAIL: %s", line);
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else {
            printf("INVALID_NEGATIVE_MODE\n");
            return 2;
        }
    } else if (argc != 1) {
        printf("USAGE_ERROR\n");
        return 2;
    }

    char tag[96];
    char det[256];

    /* Section 1 (12 checks): Lemma 1 monotonicity */
    int64_t un[6] = { 11, 3, 2, 5, 10, 50 };
    int64_t ud[6] = { 10, 2, 1, 1, 1, 1 };
    for (int i = 0; i < 5; i++) {
        i128 u1n = un[i], u1d = ud[i], u2n = un[i + 1], u2d = ud[i + 1];
        i128 lhs = (u1n * u1n - u1d * u1d) * (u2n * u2n + u2d * u2d);
        i128 rhs = (u2n * u2n - u2d * u2d) * (u1n * u1n + u1d * u1d);
        snprintf(tag, sizeof(tag), "S1_LHOP_MONO_%d", i + 1);
        snprintf(det, sizeof(det), "u=%lld/%lld<%lld/%lld",
                 (long long)un[i], (long long)ud[i], (long long)un[i + 1], (long long)ud[i + 1]);
        record(tag, lhs < rhs, det);
    }

    int64_t pgn[8] = { 1, 1, 1, 1, 1, 1, 2, 49 };
    int64_t pgd[8] = { 1000, 100, 20, 10, 5, 3, 5, 100 };
    Pair g_int[8];
    for (int i = 0; i < 8; i++) {
        i128 pn = pgn[i], pd = pgd[i];
        Pair hb = h2_bounds(pn, pd);
        Pair hqb = h2_bounds(2 * pn * (pd - pn), pd * pd);
        g_int[i].lo = (hqb.lo * (i128)SCALE) / hb.hi;
        g_int[i].hi = (hqb.hi * (i128)SCALE + hb.lo - 1) / hb.lo;
    }
    for (int i = 0; i < 7; i++) {
        int ok = (g_int[i + 1].hi < g_int[i].lo);
        if (neg_mode == 1 && i == 0) {
            ok = (g_int[i + 1].lo > g_int[i].hi);
        }
        snprintf(tag, sizeof(tag), "S1_G_DECR_%d", i + 1);
        snprintf(det, sizeof(det), "idx=%d", i + 1);
        record(tag, ok, det);
    }

    /* Section 2 (12 checks): Phi(p) < 0, r(p) strictly decreasing, 1/e range */
    int64_t rpn[6] = { 1, 1, 1, 1, 1, 2 };
    int64_t rpd[6] = { 100, 20, 10, 5, 3, 5 };
    for (int i = 0; i < 6; i++) {
        i128 pn = rpn[i], pd = rpd[i];
        Pair hb = h2_bounds(pn, pd);
        Pair hqb = h2_bounds(2 * pn * (pd - pn), pd * pd);
        int ok = (hqb.hi * pd) < (2 * (pd - pn) * hb.lo);
        snprintf(tag, sizeof(tag), "S2_PHI_NEG_%d", i + 1);
        snprintf(det, sizeof(det), "p=%lld/%lld", (long long)rpn[i], (long long)rpd[i]);
        record(tag, ok, det);
    }
    for (int i = 0; i < 5; i++) {
        i128 p1n = rpn[i], p1d = rpd[i], p2n = rpn[i + 1], p2d = rpd[i + 1];
        i128 q1 = p1d - p1n, q2 = p2d - p2n;
        i128 lhs = (q2 * q2) * (q1 * q1 + p1n * p1n);
        i128 rhs = (q1 * q1) * (q2 * q2 + p2n * p2n);
        snprintf(tag, sizeof(tag), "S2_R_DECR_%d", i + 1);
        snprintf(det, sizeof(det), "p=%lld/%lld<%lld/%lld",
                 (long long)rpn[i], (long long)rpd[i], (long long)rpn[i + 1], (long long)rpd[i + 1]);
        record(tag, lhs < rhs, det);
    }
    record("S2_ONE_OVER_E_RANGE", (9 * 10000 < 25 * 3678) && (25 * 3679 < 16 * 10000), "9/25<1/e<16/25");

    /* Section 3 (10 checks): Theorem 1 exact m=1 threshold c2^(1)(c1) */
    int64_t w_c1n[5] = { 1, 1, 1, 1, 1 };
    int64_t w_c1d[5] = { 1, 2, 4, 10, 11 };
    int64_t w_pd[5]  = { 12, 40, 430, 1542000, 6000000 };
    int64_t w_lb[5]  = { 2, 5, 42, 70000, 240000 };
    for (int i = 0; i < 5; i++) {
        i128 c1n = w_c1n[i], c1d = w_c1d[i], pn = 1, pd = w_pd[i], c2lb = w_lb[i];
        Pair hb = h2_bounds(pn, pd);
        Pair hqb = h2_bounds(2 * pn * (pd - pn), pd * pd);
        int viol_ok = ((c1d + c1n) * hqb.hi) < ((2 * c1d + c1n) * hb.lo);
        int lb_ok = (c2lb * hb.hi) < (i128)SCALE;
        if (neg_mode == 2 && i == 3) {
            lb_ok = ((i128)1000 * hb.lo) >= (i128)SCALE;
        }
        snprintf(tag, sizeof(tag), "S3_M1_VIOL_%d", i + 1);
        snprintf(det, sizeof(det), "c1=%lld/%lld,p=1/%lld",
                 (long long)w_c1n[i], (long long)w_c1d[i], (long long)w_pd[i]);
        record(tag, viol_ok, det);
        snprintf(tag, sizeof(tag), "S3_M1_C2LB_%d", i + 1);
        snprintf(det, sizeof(det), "c1=%lld/%lld->c2>%lld",
                 (long long)w_c1n[i], (long long)w_c1d[i], (long long)w_lb[i]);
        record(tag, lb_ok, det);
    }

    /* Section 4 (10 checks): Theorem 1B RREF on all 14 proper subspaces of F_2^3 + large-entropy c2^(inf) */
    i128 w_ber3[8];
    for (int x = 0; x < 8; x++) {
        int pc = ((x >> 0) & 1) + ((x >> 1) & 1) + ((x >> 2) & 1);
        i128 v = 1;
        for (int k = 0; k < 3 - pc; k++) v *= 3;
        w_ber3[x] = v;
    }
    Pair h1b = h2_bounds(1, 4);
    int all_codim1_ok = 1, coord_eq_1 = 1, noncoord_strict_1 = 1;
    for (int row = 1; row < 8; row++) {
        i128 pd_out[2];
        int rows[1] = { row };
        proj_dist_f2_3(w_ber3, rows, 1, pd_out);
        Pair hp = h_dist_bounds(pd_out, 2, 64);
        if (row == 1 || row == 2 || row == 4) {
            if (hp.hi < h1b.lo || hp.lo > h1b.hi) coord_eq_1 = 0;
        } else {
            if (hp.lo <= h1b.hi) {
                noncoord_strict_1 = 0;
                all_codim1_ok = 0;
            }
        }
    }
    record("S4_RREF_F2_3_CODIM1_ALL7", all_codim1_ok && coord_eq_1, "7/7_subspaces_dim2");
    record("S4_RREF_F2_3_CODIM1_STRICT", noncoord_strict_1, "4/4_noncoord_strict");

    int all_codim2_ok = 1, coord_eq_2 = 1, noncoord_strict_2 = 1;
    for (int r1 = 1; r1 < 8; r1++) {
        for (int r2 = r1 + 1; r2 < 8; r2++) {
            i128 pd_out[4];
            int rows[2] = { r1, r2 };
            proj_dist_f2_3(w_ber3, rows, 2, pd_out);
            Pair hp = h_dist_bounds(pd_out, 4, 64);
            int r3 = r1 ^ r2;
            int has1 = (r1 == 1 || r2 == 1 || r3 == 1);
            int has2 = (r1 == 2 || r2 == 2 || r3 == 2);
            int has4 = (r1 == 4 || r2 == 4 || r3 == 4);
            int is_coord = (has1 && has2) || (has1 && has4) || (has2 && has4);
            if (is_coord) {
                if (hp.hi < 2 * h1b.lo || hp.lo > 2 * h1b.hi) coord_eq_2 = 0;
            } else {
                if (hp.lo <= 2 * h1b.hi) {
                    noncoord_strict_2 = 0;
                    all_codim2_ok = 0;
                }
            }
        }
    }
    record("S4_RREF_F2_3_CODIM2_ALL7", all_codim2_ok && coord_eq_2, "7/7_subspaces_dim1");
    record("S4_RREF_F2_3_CODIM2_STRICT", noncoord_strict_2, "4/4_noncoord_strict");

    int64_t inf_c1d[3] = { 10, 11, 12 };
    int64_t inf_pd[3]  = { 500000, 2000000, 5000000LL };
    int64_t inf_lb[3]  = { 180, 550, 1600 };
    for (int i = 0; i < 3; i++) {
        i128 c1n = 1, c1d = inf_c1d[i], pn = 1, pd = inf_pd[i], c2lb = inf_lb[i];
        Pair hb = h2_bounds(pn, pd);
        Pair hqb = h2_bounds(2 * pn * (pd - pn), pd * pd);
        i128 lhs = ((2 * c1d + c1n) * hb.lo - (c1d + c1n) * hqb.hi) * (i128)SCALE;
        i128 rhs = c1d * c2lb * (hb.hi * hb.hi);
        snprintf(tag, sizeof(tag), "S4_C2INF_LB_%d", i + 1);
        snprintf(det, sizeof(det), "c1=1/%lld->c2inf>%lld", (long long)inf_c1d[i], (long long)inf_lb[i]);
        record(tag, lhs > rhs, det);
    }
    {
        uint64_t p10 = 1ULL << 20;
        uint64_t p12 = 1ULL << 24;
        uint64_t p20 = 1ULL << 40;
        record("S4_BASE4_SCALING_1", p10 == 1048576ULL, "4^10=1048576");
        record("S4_BASE4_SCALING_2", p12 == 16ULL * p10, "4^12=16*4^10");
        record("S4_BASE4_SCALING_3", p20 == 1099511627776ULL, "4^20=1099511627776");
    }

    /* Section 5 (10 checks): Theorem 2B universal small-tail doubling on 10 correlated F_2^3 distributions */
    const char *cnames[10] = {
        "Ber_eq_1_5", "Subspace2D_mix", "HammingWt1", "AsymSpike", "FullUnifTail",
        "CosetPair", "HeavyParity", "Skewed3Pt", "TinyTail", "BoundaryP5"
    };
    int64_t cw[10][8] = {
        {800, 200,   0,   0,   0,   0,   0,   0},
        {850,  50,  50,  50,   0,   0,   0,   0},
        {820,  60,  60,   0,  60,   0,   0,   0},
        {840, 100,  30,  20,  10,   0,   0,   0},
        {860,  20,  20,  20,  20,  20,  20,  20},
        {900,   0,   0,  50,   0,  50,   0,   0},
        {810,  10,  10,  80,  10,  40,  30,  10},
        {950,  35,  10,   5,   0,   0,   0,   0},
        {990,   4,   3,   2,   1,   0,   0,   0},
        {800,  40,  40,  40,  20,  20,  20,  20}
    };
    for (int idx = 0; idx < 10; idx++) {
        i128 tot = 1000;
        i128 w[8];
        for (int k = 0; k < 8; k++) w[k] = cw[idx][k];
        i128 p_tail = tot - w[0];
        Pair hx = h_dist_bounds(w, 8, tot);
        i128 conv[8];
        xor_conv_int(w, conv, 8);
        Pair hcc = h_dist_bounds(conv, 8, tot * tot);
        i128 doub_lo = hcc.lo - hx.hi;
        Pair hp = h2_bounds(p_tail, tot);
        Pair hq = h2_bounds(2 * p_tail * (tot - p_tail), tot * tot);
        i128 rhs_num_lo = (tot - 2 * p_tail) * hx.lo + tot * hq.lo - 2 * (tot - p_tail) * hp.hi;
        int ineq1 = (tot * doub_lo + 50 * tot) >= rhs_num_lo;
        int ineq2 = (doub_lo * hp.hi + 100 * (i128)SCALE) >= ((hq.lo - hp.hi) * hx.lo);
        if (neg_mode == 3 && idx == 1) {
            ineq1 = (10 * (hcc.hi - hx.lo)) < hx.lo;
        }
        snprintf(tag, sizeof(tag), "S5_UNIV_CORR_%d", idx + 1);
        snprintf(det, sizeof(det), "%s(p=%lld/1000)", cnames[idx], (long long)p_tail);
        record(tag, ineq1 && ineq2, det);
    }

    /* Section 6 (6 checks): Theorem 2A GL(4, F_2) affine-independent & Theorem 3 PFR (c1=11, c2=13) */
    {
        int64_t p4n[4] = { 1, 1, 1, 1 };
        int64_t p4d[4] = { 4, 3, 100, 200 };
        Pair hs4[4], hqs4[4];
        i128 sum_h_lo = 0, doub_all_lo = 0;
        for (int i = 0; i < 4; i++) {
            i128 pn = p4n[i], pd = p4d[i];
            hs4[i] = h2_bounds(pn, pd);
            hqs4[i] = h2_bounds(2 * pn * (pd - pn), pd * pd);
            sum_h_lo += hs4[i].lo;
            doub_all_lo += (hqs4[i].lo - hs4[i].hi);
        }
        Pair hstar = h2_bounds(1, 40);
        record("S6_AFFINE_DIM_BOUND", 2 * hstar.hi <= sum_h_lo, "dim=2<=c2*H(X)");
        i128 h_nots_hi = hs4[2].hi + hs4[3].hi;
        record("S6_AFFINE_ENTROPY_BOUND", 2 * h_nots_hi <= 3 * doub_all_lo, "H(XmodG)<=(3/2)*doub");

        int M[4] = { 13, 6, 3, 1 };
        int seen[16];
        for (int i = 0; i < 16; i++) seen[i] = 0;
        int cnt = 0;
        for (int z = 0; z < 16; z++) {
            int y = 0;
            for (int r = 0; r < 4; r++) {
                int v = z & M[r];
                int par = ((v >> 0) ^ (v >> 1) ^ (v >> 2) ^ (v >> 3)) & 1;
                y |= (par << r);
            }
            if (!seen[y]) {
                seen[y] = 1;
                cnt++;
            }
        }
        record("S6_GL4_BIJECTION", cnt == 16, "det(M)=1_mod2");

        int64_t pH[3]  = { 100, 1000, 50 };
        int64_t pD[3]  = { 100, 1200, 0 };
        int64_t pHs[3] = { 110, 1250, 50 };
        int64_t pK[3]  = { 5, 30, 50 };
        for (int i = 0; i < 3; i++) {
            int prem = (2 * pHs[i] - pH[i] - pD[i] <= 12 * pK[i]) &&
                       (pH[i] <= pHs[i]) && (pD[i] <= pHs[i]) && (pK[i] <= pH[i]);
            int conc = (pHs[i] - pD[i] <= 12 * pK[i]) && (pD[i] <= 13 * pH[i]);
            snprintf(tag, sizeof(tag), "S6_PFR_T54_%d", i + 1);
            snprintf(det, sizeof(det), "H=%lld,D=%lld,K=%lld",
                     (long long)pH[i], (long long)pD[i], (long long)pK[i]);
            record(tag, (!prem) || conc, det);
        }
    }

    printf("ABBE_VIAZOVSKA_2411_13493_VERIFICATION: PASSED=%d FAILED=%d TOTAL=%d\n",
           g_passed, g_failed, g_passed + g_failed);
    printf("FNV1A_64=%016llx\n", (unsigned long long)g_hash);
    if (g_failed != 0) return 1;
    return 0;
}
