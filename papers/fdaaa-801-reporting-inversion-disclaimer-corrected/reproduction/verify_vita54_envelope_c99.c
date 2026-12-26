/* VITA-54 ADDENDUM: Float-Free ISO C99 Verifier for Quartet Envelope, Pairwise Bounds & Phase P3 Positivity */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    char nct_id[20];
    int phase;   /* 2, 3, 4, 0=other */
    int is_comp;
    int sponsor; /* 1=OTHER, 2=INDUSTRY, 0=other */
    int has_res;
    int has_us;
    int is_covid;
    int is_onc;
    int is_child;
    int is_bio_iv;
    int is_rand;
    int enroll_bin;
    int enroll_raw;
} TrialRow;

typedef struct {
    int key[7];
    int n[4];
    int a[4];
    int zero_idx[4][2048];
    int one_idx[4][2048];
    int zc[4];
    int oc[4];
} QStratum;

typedef struct {
    int key[7];
    int m, a, n, b;
} BStratum;

static int arm_l(int n, int a, int r) {
    int v = a - n + r;
    return v > 0 ? v : 0;
}
static int arm_u(int a, int r) {
    return a < r ? a : r;
}

static int run_quartet(
    const TrialRow *rr, int nrr, const char *label,
    int ncov, int phase_filter, int min_enroll,
    int exp_act, int exp_K, int exp_L, int exp_U, int check_all_pos_ds
) {
    static QStratum st[512];
    int nst = 0;
    memset(st, 0, sizeof(st));

    for (int i = 0; i < nrr; i++) {
        const TrialRow *r = &rr[i];
        if (phase_filter && r->phase != phase_filter) continue;
        if (r->enroll_raw < min_enroll) continue;
        int key[7] = {
            r->phase,
            ncov >= 2 ? r->is_onc : 0,
            ncov >= 3 ? r->is_covid : 0,
            ncov >= 4 ? r->is_rand : 0,
            ncov >= 5 ? r->is_child : 0,
            ncov >= 6 ? r->is_bio_iv : 0,
            ncov >= 7 ? r->enroll_bin : 0
        };
        int f = -1;
        for (int s = 0; s < nst; s++) {
            if (memcmp(st[s].key, key, sizeof(key)) == 0) { f = s; break; }
        }
        if (f < 0) {
            f = nst++;
            memcpy(st[f].key, key, sizeof(key));
        }
        int g = (r->sponsor == 1 ? 0 : 2) + (r->has_us ? 0 : 1);
        QStratum *q = &st[f];
        q->n[g]++;
        if (r->has_res) {
            q->a[g]++;
            q->one_idx[g][q->oc[g]++] = i;
        } else {
            q->zero_idx[g][q->zc[g]++] = i;
        }
    }

    int act = 0, K = 0, L = 0, U = 0;
    int w_low = 0, w_hi = 0, all_pos_ds = 1;
    static const int C[4] = {1, -1, -1, 1};
    for (int s = 0; s < nst; s++) {
        QStratum *q = &st[s];
        int k = q->n[0];
        for (int g = 1; g < 4; g++) if (q->n[g] < k) k = q->n[g];
        if (k == 0) continue;
        act++;
        K += k;
        for (int g = 0; g < 4; g++) {
            int n = q->n[g], a = q->a[g];
            int lv = arm_l(n, a, k);
            int uv = arm_u(a, k);
            if (C[g] > 0) {
                L += lv; U += uv;
                /* Minimum witness selects zeros first in +1 arms, max selects ones first */
                int lo_ones = k > q->zc[g] ? k - q->zc[g] : 0;
                int hi_ones = k < q->oc[g] ? k : q->oc[g];
                w_low += lo_ones;
                w_hi += hi_ones;
            } else {
                L -= uv; U -= lv;
                int lo_ones = k < q->oc[g] ? k : q->oc[g];
                int hi_ones = k > q->zc[g] ? k - q->zc[g] : 0;
                w_low -= lo_ones;
                w_hi -= hi_ones;
            }
        }
        int64_t p_pos = (int64_t)q->a[0] * q->n[1] * q->n[2] * q->n[3]
                      + (int64_t)q->a[3] * q->n[0] * q->n[1] * q->n[2];
        int64_t p_neg = (int64_t)q->a[1] * q->n[0] * q->n[2] * q->n[3]
                      + (int64_t)q->a[2] * q->n[0] * q->n[1] * q->n[3];
        if (p_pos <= p_neg) all_pos_ds = 0;
    }

    int fails = 0;
    if (act != exp_act || K != exp_K || L != exp_L || U != exp_U) fails++;
    if (w_low != L || w_hi != U) fails++;
    if (check_all_pos_ds && !all_pos_ds) fails++;
    printf("C_QRT mode=%-10s act=%2d K=%4d L=%4d U=%3d wit=(%4d,%3d) all_pos_ds=%d fails=%d\n",
           label, act, K, L, U, w_low, w_hi, all_pos_ds, fails);
    return fails;
}

static int run_pairwise(
    const TrialRow *rr, int nrr, const char *label,
    int filter_mode, int exp_K, int exp_L, int exp_U
) {
    /* filter_mode: 0=OTHER(US vs noUS), 1=IND(US vs noUS), 2=noUS(IND vs OTHER), 3=US(OTHER vs IND) */
    static BStratum st[512];
    int nst = 0;
    memset(st, 0, sizeof(st));
    for (int i = 0; i < nrr; i++) {
        const TrialRow *r = &rr[i];
        int keep = 0, is_pos = 0;
        if (filter_mode == 0) { keep = (r->sponsor == 1); is_pos = (r->has_us == 1); }
        else if (filter_mode == 1) { keep = (r->sponsor == 2); is_pos = (r->has_us == 1); }
        else if (filter_mode == 2) { keep = (r->has_us == 0); is_pos = (r->sponsor == 2); }
        else { keep = (r->has_us == 1); is_pos = (r->sponsor == 1); }
        if (!keep) continue;
        int key[7] = {r->phase, r->is_onc, r->is_covid, r->is_rand, r->is_child, r->is_bio_iv, r->enroll_bin};
        int f = -1;
        for (int s = 0; s < nst; s++) if (memcmp(st[s].key, key, sizeof(key)) == 0) { f = s; break; }
        if (f < 0) { f = nst++; memcpy(st[f].key, key, sizeof(key)); }
        if (is_pos) { st[f].m++; st[f].a += r->has_res; }
        else { st[f].n++; st[f].b += r->has_res; }
    }
    int K = 0, L = 0, U = 0;
    for (int s = 0; s < nst; s++) {
        int m = st[s].m, a = st[s].a, n = st[s].n, b = st[s].b;
        int k = m < n ? m : n;
        if (k == 0) continue;
        K += k;
        L += arm_l(m, a, k) - arm_u(b, k);
        U += arm_u(a, k) - arm_l(n, b, k);
    }
    int fails = (K != exp_K || L != exp_L || U != exp_U);
    printf("C_PAIR mode=%-18s K=%4d L=%4d U=%4d fails=%d\n", label, K, L, U, fails);
    return fails;
}

int main(int argc, char **argv) {
    const char *tsv = (argc > 1) ? argv[1] : "vita54_ct_census_19734.tsv";
    FILE *fp = fopen(tsv, "r");
    if (!fp) { fprintf(stderr, "OPEN FAIL %s\n", tsv); return 1; }
    static TrialRow rr[12000];
    char line[1024];
    if (!fgets(line, sizeof(line), fp)) return 1;
    int total = 0, nrr = 0;
    while (fgets(line, sizeof(line), fp)) {
        if (line[0] == '\n' || line[0] == '\r') continue;
        total++;
        char *p = line, *t[20];
        int nt = 0;
        while (nt < 18) {
            t[nt++] = p;
            char *tab = strchr(p, '\t');
            if (!tab) break;
            *tab = '\0';
            p = tab + 1;
        }
        if (nt < 12) return 1;
        int ph = (strcmp(t[1], "P2") == 0) ? 2 : (strcmp(t[1], "P3") == 0 ? 3 : (strcmp(t[1], "P4") == 0 ? 4 : 0));
        int comp = (strcmp(t[2], "COMPLETED") == 0);
        int sp = (strcmp(t[3], "OTHER") == 0) ? 1 : (strcmp(t[3], "INDUSTRY") == 0 ? 2 : 0);
        if (!comp || ph == 0 || sp == 0) continue;
        TrialRow *r = &rr[nrr++];
        strncpy(r->nct_id, t[0], 19); r->nct_id[19] = '\0';
        r->phase = ph; r->is_comp = comp; r->sponsor = sp;
        r->has_res = atoi(t[4]); r->has_us = atoi(t[5]);
        r->is_covid = atoi(t[6]); r->is_onc = atoi(t[7]);
        r->is_child = atoi(t[8]); r->is_bio_iv = atoi(t[9]);
        r->is_rand = atoi(t[10]);
        int en = atoi(t[11]);
        r->enroll_raw = en;
        r->enroll_bin = (en >= 20) + (en >= 100) + (en >= 500);
    }
    fclose(fp);

    int fails = 0;
    if (total != 19734 || nrr != 9976) fails++;
    fails += run_quartet(rr, nrr, "m1",         1, 0,  0,  3, 1233, -205, 846, 0);
    fails += run_quartet(rr, nrr, "m3",         3, 0,  0,  8, 1188, -216, 826, 0);
    fails += run_quartet(rr, nrr, "m6",         6, 0,  0, 40, 1052, -203, 713, 0);
    fails += run_quartet(rr, nrr, "m7",         7, 0,  0, 84,  874, -158, 641, 0);
    fails += run_quartet(rr, nrr, "m7_P2",      7, 2,  0, 39,  595,   -3, 383, 0);
    fails += run_quartet(rr, nrr, "m7_P3",      7, 3,  0, 27,  190,  -59, 197, 1);
    fails += run_quartet(rr, nrr, "m7_P4",      7, 4,  0, 18,   89,  -96,  61, 0);
    fails += run_quartet(rr, nrr, "m7_en>=20",  7, 0, 20, 67,  781, -160, 567, 0);

    fails += run_pairwise(rr, nrr, "OTHER_US_vs_noUS", 0, 1876, 1396, 1660);
    fails += run_pairwise(rr, nrr, "IND_US_vs_noUS",   1, 1454,  597,  907);
    fails += run_pairwise(rr, nrr, "IND_vs_OTH_noUS",  2, 1453,  151,  518);
    fails += run_pairwise(rr, nrr, "OTH_vs_IND_US",    3, 1071,  -73,  177);

    printf("C_V54_ENV_STATUS=%s total=%d rr=%d fails=%d\n", fails == 0 ? "PASS" : "FAIL", total, nrr, fails);
    return fails == 0 ? 0 : 1;
}
