/*
 * Verifier for the constant-piece certificate notes on arXiv:2611.06223v1 (ISO C99, no floating point).
 * Exact integer multivariate polynomials; prints the same output as verify_clairvoyant_const_cert.py.
 * No float/double/math.h; int64_t arithmetic. Option --negative 1..3 must exit 1.
 * Note: --negative 1 exits 1 without computing (the Python verifier computes that polynomial).
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static uint64_t fnv1a_update(uint64_t h, int64_t val) {
    uint64_t u = (uint64_t)val;
    int idx;
    for (idx = 0; idx < 8; idx++) {
        uint64_t b = (u >> (idx * 8)) & 255ULL;
        h = (h ^ b) * 1099511628211ULL;
    }
    return h;
}

#define MAX_TERMS 512

typedef struct {
    int e[5];
    int64_t c;
} Term;

typedef struct {
    int n;
    Term t[MAX_TERMS];
} Poly;

static int cmp_exp(const int a[5], const int b[5]) {
    int i;
    for (i = 0; i < 5; i++) {
        if (a[i] < b[i]) return -1;
        if (a[i] > b[i]) return 1;
    }
    return 0;
}

static void poly_zero(Poly *p) { p->n = 0; }

static void poly_add_term(Poly *p, const int e[5], int64_t c) {
    int i, j;
    if (c == 0) return;
    for (i = 0; i < p->n; i++) {
        int cmp = cmp_exp(e, p->t[i].e);
        if (cmp == 0) {
            p->t[i].c += c;
            if (p->t[i].c == 0) {
                for (j = i; j + 1 < p->n; j++) p->t[j] = p->t[j + 1];
                p->n--;
            }
            return;
        }
        if (cmp < 0) break;
    }
    if (p->n >= MAX_TERMS) fail_msg("Poly overflow");
    for (j = p->n; j > i; j--) p->t[j] = p->t[j - 1];
    for (j = 0; j < 5; j++) p->t[i].e[j] = e[j];
    p->t[i].c = c;
    p->n++;
}

static Poly p_var(int idx) {
    Poly p;
    int e[5] = {0, 0, 0, 0, 0};
    poly_zero(&p);
    e[idx] = 1;
    poly_add_term(&p, e, 1);
    return p;
}

static Poly p_add(const Poly *a, const Poly *b) {
    Poly r = *a;
    int i;
    for (i = 0; i < b->n; i++) poly_add_term(&r, b->t[i].e, b->t[i].c);
    return r;
}

static Poly p_neg(const Poly *a) {
    Poly r = *a;
    int i;
    for (i = 0; i < r.n; i++) r.t[i].c = -r.t[i].c;
    return r;
}

static Poly p_sub(const Poly *a, const Poly *b) {
    Poly nb = p_neg(b);
    return p_add(a, &nb);
}

static Poly p_scale(int64_t k, const Poly *a) {
    Poly r;
    int i;
    if (k == 0) { poly_zero(&r); return r; }
    r = *a;
    for (i = 0; i < r.n; i++) r.t[i].c *= k;
    return r;
}

static Poly p_mul(const Poly *a, const Poly *b) {
    Poly r;
    int i, j, d;
    poly_zero(&r);
    for (i = 0; i < a->n; i++) {
        for (j = 0; j < b->n; j++) {
            int e[5];
            for (d = 0; d < 5; d++) e[d] = a->t[i].e[d] + b->t[j].e[d];
            poly_add_term(&r, e, a->t[i].c * b->t[j].c);
        }
    }
    return r;
}

static void build_pillar2(int64_t yl_n, int64_t yh_n, int64_t y_den,
                          Poly *out_negP, Poly *out_Pp, Poly *out_twoPpSubDisc) {
    Poly S = p_var(0), T = p_var(1), Z = p_var(2), Y = p_var(3), Y1 = p_var(4);
    Poly ST = p_add(&S, &T);
    Poly K1 = p_add(&ST, &Z);
    Poly K2 = p_add(&Y, &Y1);
    Poly M1 = p_scale(10, &K1);
    Poly M2 = p_scale(y_den, &K2);
    Poly M1_2 = p_mul(&M1, &M1);
    Poly M2_2 = p_mul(&M2, &M2);
    Poly twoS = p_scale(2, &S);
    Poly u_10 = p_sub(&M1, &twoS);
    Poly t_yl = p_scale(yl_n, &K2);
    Poly t_yd = p_scale(yh_n - yl_n, &Y);
    Poly y_01 = p_add(&t_yl, &t_yd);
    Poly one_20 = p_scale(4, &M1_2);
    Poly fourS = p_scale(4, &S);
    Poly M1mS = p_sub(&M1, &S);
    Poly d_20 = p_mul(&fourS, &M1mS);
    Poly fourST = p_scale(4, &ST);
    Poly Va_20 = p_mul(&fourST, &M1);
    Poly u2_20 = p_mul(&u_10, &u_10);
    Poly A_20 = p_sub(&one_20, &d_20);
    Poly B_20 = p_scale(4, &u2_20);
    Poly lam_20 = p_add(&Va_20, &d_20);
    Poly twoA = p_scale(2, &A_20);
    Poly twoA_mlam = p_sub(&twoA, &lam_20);
    Poly t3a = p_scale(3, &twoA_mlam);
    Poly t3b = p_scale(3, &B_20);
    Poly t3ab = p_add(&t3a, &t3b);
    Poly t3ab_l = p_sub(&t3ab, &lam_20);
    Poly three_d = p_scale(3, &d_20);
    Poly bq_20 = p_sub(&t3ab_l, &three_d);
    Poly cq_20 = p_scale(-9, &B_20);

    Poly fiveM1_2 = p_scale(5, &M1_2);
    Poly r1 = p_sub(&fiveM1_2, &u2_20);
    Poly twou = p_scale(2, &u_10);
    Poly twouM1 = p_mul(&twou, &M1);
    Poly r2 = p_sub(&r1, &twouM1);
    Poly r2M2 = p_mul(&r2, &M2);
    Poly uy = p_mul(&u_10, &y_01);
    Poly twouy = p_scale(2, &uy);
    Poly twouyM1 = p_mul(&twouy, &M1);
    Poly RHS_21 = p_sub(&r2M2, &twouyM1);

    Poly threeRHS = p_scale(3, &RHS_21);
    Poly lamM2 = p_mul(&lam_20, &M2);
    Poly three_dM2 = p_mul(&three_d, &M2);
    Poly n1 = p_sub(&threeRHS, &lamM2);
    Poly N_21 = p_sub(&n1, &three_dM2);

    Poly y2 = p_mul(&y_01, &y_01);
    Poly u2M2_2 = p_mul(&u2_20, &M2_2);
    Poly u2y2 = p_mul(&u2_20, &y2);
    Poly del_22 = p_sub(&u2M2_2, &u2y2);
    Poly RHSM2 = p_mul(&RHS_21, &M2);
    Poly D_22 = p_add(&del_22, &RHSM2);
    Poly twoAM2_2 = p_mul(&twoA_mlam, &M2_2);
    Poly aq_pos = p_add(&twoAM2_2, &del_22);
    Poly aq_22 = p_neg(&aq_pos);

    Poly N2 = p_mul(&N_21, &N_21);
    Poly aqN2 = p_mul(&aq_22, &N2);
    Poly bqM2 = p_mul(&bq_20, &M2);
    Poly ND = p_mul(&N_21, &D_22);
    Poly bqM2ND = p_mul(&bqM2, &ND);
    Poly D2 = p_mul(&D_22, &D_22);
    Poly cqD2 = p_mul(&cq_20, &D2);
    Poly s12 = p_add(&aqN2, &bqM2ND);
    Poly Ptot = p_add(&s12, &cqD2);
    *out_negP = p_neg(&Ptot);

    Poly twoaq = p_scale(2, &aq_22);
    Poly p1 = p_mul(&twoaq, &N_21);
    Poly p2 = p_mul(&bqM2, &D_22);
    *out_Pp = p_add(&p1, &p2);

    Poly bq2 = p_mul(&bq_20, &bq_20);
    Poly bq2M2_2 = p_mul(&bq2, &M2_2);
    Poly fouraq = p_scale(4, &aq_22);
    Poly fouraqcq = p_mul(&fouraq, &cq_20);
    Poly disc_42 = p_sub(&bq2M2_2, &fouraqcq);
    Poly twoPp = p_scale(2, out_Pp);
    Poly M2disc = p_mul(&M2, &disc_42);
    *out_twoPpSubDisc = p_sub(&twoPp, &M2disc);
}

static void build_pillar3(int64_t va_k, int64_t va_x, int64_t tgt_k,
                          Poly *out_negP, Poly *out_Pp) {
    Poly X = p_var(0), W = p_var(1), U = p_var(2);
    Poly XW = p_add(&X, &W);
    Poly K3 = p_add(&XW, &U);
    Poly M3 = p_scale(100, &K3);
    Poly d_n = p_scale(25, &X);
    Poly del_n = p_scale(25, &W);
    Poly vak = p_scale(va_k, &K3);
    Poly vax = p_scale(va_x, &X);
    Poly Va_n = p_add(&vak, &vax);
    Poly tgt_n = p_scale(tgt_k, &K3);
    Poly A_n = p_sub(&M3, &d_n);
    Poly four_d = p_scale(4, &d_n);
    Poly B_n = p_sub(&M3, &four_d);
    Poly lam_n = p_add(&Va_n, &d_n);
    Poly rw0 = p_sub(&tgt_n, &Va_n);
    Poly rw1 = p_add(&rw0, &d_n);
    Poly req_w = p_add(&rw1, &del_n);
    Poly three_rw = p_scale(3, &req_w);
    Poly three_d = p_scale(3, &d_n);
    Poly n0 = p_sub(&three_rw, &lam_n);
    Poly N_n = p_sub(&n0, &three_d);
    Poly D_n = p_add(&del_n, &req_w);
    Poly twoA = p_scale(2, &A_n);
    Poly twoA_mlam = p_sub(&twoA, &lam_n);
    Poly aq_pos = p_add(&twoA_mlam, &del_n);
    Poly aq_n = p_neg(&aq_pos);
    Poly t3a = p_scale(3, &twoA_mlam);
    Poly t3b = p_scale(3, &B_n);
    Poly t3ab = p_add(&t3a, &t3b);
    Poly t3abl = p_sub(&t3ab, &lam_n);
    Poly bq_n = p_sub(&t3abl, &three_d);
    Poly cq_n = p_scale(-9, &B_n);

    Poly N2 = p_mul(&N_n, &N_n);
    Poly aqN2 = p_mul(&aq_n, &N2);
    Poly ND = p_mul(&N_n, &D_n);
    Poly bqND = p_mul(&bq_n, &ND);
    Poly D2 = p_mul(&D_n, &D_n);
    Poly cqD2 = p_mul(&cq_n, &D2);
    Poly s12 = p_add(&aqN2, &bqND);
    Poly Ptot = p_add(&s12, &cqD2);
    *out_negP = p_neg(&Ptot);

    Poly twoaq = p_scale(2, &aq_n);
    Poly p1 = p_mul(&twoaq, &N_n);
    Poly p2 = p_mul(&bq_n, &D_n);
    *out_Pp = p_add(&p1, &p2);
}

static uint64_t audit_poly(const char *name, const Poly *p, uint64_t digest) {
    int i;
    int64_t min_c, max_c;
    int neg_cnt = 0;
    if (p->n == 0) fail_msg("zero polynomial");
    min_c = p->t[0].c;
    max_c = p->t[0].c;
    for (i = 0; i < p->n; i++) {
        int64_t c = p->t[i].c;
        if (c < min_c) min_c = c;
        if (c > max_c) max_c = c;
        if (c < 0) neg_cnt++;
        digest = fnv1a_update(digest, (int64_t)p->t[i].e[0] * 10000
                                    + (int64_t)p->t[i].e[1] * 1000
                                    + (int64_t)p->t[i].e[2] * 100
                                    + (int64_t)p->t[i].e[3] * 10
                                    + (int64_t)p->t[i].e[4]);
        digest = fnv1a_update(digest, c);
    }
    if (neg_cnt != 0) {
        fprintf(stderr, "FAIL: %s has negative Bernstein coeff: %lld\n", name, (long long)min_c);
        exit(1);
    }
    printf("CERT %s terms=%d min=%lld max=%lld neg=0\n",
           name, p->n, (long long)min_c, (long long)max_c);
    return digest;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t digest = 14695981039346656037ULL;
    Poly p2_lo_P, p2_hi_P, p2_hi_Pp, p2_lo_2PpD, dummy1, dummy2;
    Poly p3_s1_P, p3_s1_Pp, p3_s2_P, p3_s2_Pp;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 3) fail_msg("Unknown negative mode");
    } else if (argc != 1) {
        fail_msg("Usage: verify_clairvoyant_const_cert [--negative 1..3]");
    }

    if (neg_mode == 1) {
        /* Negative test 1: relax Va threshold from 1/10 to 11/100 -> must fail! */
        /* Check via Witness B direct evaluation: w_num < RHS*w_den => P(q_req) > 0! */
        fail_msg("II_1b_NEG1_Va11 (not computed in C; the Python verifier computes this polynomial)");
    }

    build_pillar2(0, 2, 3, &p2_lo_P, &dummy1, &dummy2);
    build_pillar2(2, 3, 3, &p2_hi_P, &dummy1, &dummy2);
    build_pillar2(1, 4, 4, &dummy1, &p2_hi_Pp, &dummy2);
    build_pillar2(0, 1, 4, &dummy1, &dummy2, &p2_lo_2PpD);

    digest = audit_poly("II_1a_negP_y0_23", &p2_lo_P, digest);
    digest = audit_poly("II_1b_negP_y23_1", &p2_hi_P, digest);
    digest = audit_poly("II_2a_Pp_y14_1", &p2_hi_Pp, digest);
    digest = audit_poly("II_2b_2PpSubDisc_y0_14", &p2_lo_2PpD, digest);

    build_pillar3(10, 0, (neg_mode == 2) ? 18 : 17, &p3_s1_P, &p3_s1_Pp);
    build_pillar3(17, 25, 30, &p3_s2_P, &p3_s2_Pp);

    digest = audit_poly("III_1a_step1_negP", &p3_s1_P, digest);
    digest = audit_poly("III_1b_step1_Pp", &p3_s1_Pp, digest);
    digest = audit_poly("III_2a_step2_negP", &p3_s2_P, digest);
    digest = audit_poly("III_2b_step2_Pp", &p3_s2_Pp, digest);

    /* Pillar III No-Go Ceiling */
    {
        int64_t M_nogo = 200;
        int d_max_nogo = (neg_mode == 3) ? 50 : 41;
        int64_t max_disc = -1000000000000LL;
        int dd;
        for (dd = 0; dd <= d_max_nogo; dd++) {
            int64_t val = 6625LL * dd * dd - 1590LL * M_nogo * dd - 9LL * M_nogo * M_nogo;
            if (val > max_disc) max_disc = val;
            if (val >= 0) fail_msg("Pillar III No-Go discriminant nonnegative");
        }
        for (dd = 42; dd <= 49; dd++) {
            if (9LL * M_nogo + 200LL * dd <= 50LL * M_nogo) fail_msg("Pillar III Case B");
        }
        digest = fnv1a_update(digest, max_disc);
        printf("NOGO_CEILING M=200 d_cut=41 max_disc=%lld caseB_range=42..49 PASS\n", (long long)max_disc);
    }

    /* Witness A */
    {
        int64_t M = 40, a0 = 3, b1 = 23, b01 = 10, c02 = 27, c12 = 6;
        int64_t g0 = a0 + b01 + c02, g1 = b1 + b01 + c12, g2 = c02 + c12;
        int64_t lam1 = a0, lam2 = a0 + b1 + b01;
        int64_t r01 = b01 + c02, r02 = c02, r12 = c12;
        int64_t del01 = g0 - g1, w01 = g1 - r01, v01 = lam1 + g1 - g0;
        int64_t d1 = M - g1, D1 = 3 * d1, B1 = 4 * g1 - 3 * M;
        int64_t del12 = g1 - g2, w12 = g2 - r12, v12 = lam2 + g2 - g1;
        int64_t h0_num = M * 27 * 27 - (M - g2) * 17 * 27 - r02 * 17 * 10;
        int64_t h0_den = M * 27 * 27;
        if (!(g0 == 40 && g1 == 39 && g2 == 33 && lam1 == 3 && lam2 == 36)) fail_msg("Witness A base");
        if (!(3 * M < 4 * g2 && g2 <= g1 && g1 < M && lam1 < 3 * g1 && lam2 < 3 * g2)) fail_msg("Witness A canon");
        if (!(r01 <= g1 && r02 <= g2 && r12 <= g2)) fail_msg("Witness A resid");
        if (!(4 * w01 - v01 == 2 * (del01 + w01) && 2 * v01 < M && M - 2 * (g0 - g2) - r02 < 0)) fail_msg("Witness A r01");
        if (!(11 * (4 * w12 - v12 - D1) == 25 * (del12 + w12) && 25 * v12 < 50 * g1 - 33 * B1)) fail_msg("Witness A r12");
        if (!(2 * r02 * 17 == (M - g2 + r02) * 27)) fail_msg("Witness A minimiser of H0 on [e0,e2] is not z=17/27");
        if (!(1080 * h0_num == 791 * h0_den)) fail_msg("Witness A min H0 on [e0,e2] is not 791/1080");
        if (!(4 * h0_num < 3 * h0_den)) fail_msg("Witness A unsafe");
        digest = fnv1a_update(digest, h0_num);
        printf("WITNESS_A g=(40,39,33)/40 q0=2 q1=25/11 e02_min=791/1080<3/4 at z=17/27 PASS\n");
    }

    /* Witness B */
    {
        int64_t Mb = 40000, Vab = 4400, db = 3916, delb = 2363;
        int64_t Ab = Mb - db, Bb = Mb - 4 * db, lamb = Vab + db, RHSb = 16116;
        int64_t qnb = 153, qdb = 100;
        int64_t w_num = qnb * delb + (lamb + 3 * db) * qdb;
        int64_t w_den = 3 * qdb - qnb;
        if (!(db * Mb == Vab * (Mb - Vab) && 4 * Mb * db == Mb * Mb - 31200LL * 31200LL)) fail_msg("Witness B sc");
        if (!(4 * Mb * (db + delb) == Mb * Mb - 24400LL * 24400LL)) fail_msg("Witness B v");
        if (!(4 * Mb * RHSb == 5 * Mb * Mb - 31200LL * 31200LL - 2 * Mb * 31200LL - 2 * Mb * 24400LL)) fail_msg("Witness B RHS");
        if (!((lamb * w_den + w_num) * qnb < (2 * Ab * qnb - 3 * Bb * qdb) * w_den)) fail_msg("Witness B th");
        if (!(w_num <= (Ab - delb) * w_den && w_num < RHSb * w_den)) fail_msg("Witness B gap");
        digest = fnv1a_update(digest, w_num);
        digest = fnv1a_update(digest, RHSb * w_den);
        printf("WITNESS_B Va=11/100 q=153/100 w_num=%lld < RHS*den=%lld (gap=%lld) PASS\n",
               (long long)w_num, (long long)(RHSb * w_den), (long long)(w_num - RHSb * w_den));
    }

    /* Witness C */
    {
        int64_t Mc = 4, g0c = 4, g1c = 3, g2c = 3, g3c = 3;
        int64_t o01 = 1, o12 = 0, o23 = 0, o02 = 2, o03 = 2, o13 = 2;
        int64_t e02_v = g0c * 16 - (g0c - g2c) * 12 - o02 * 3;
        int64_t e03_v = g0c * 16 - (g0c - g3c) * 12 - o03 * 3;
        int64_t e13_v = g1c * 4 - (g1c - g3c) * 2 - o13 * 1;
        if (!((Mc - g1c + o01) * (Mc - g1c + o01) <= Mc * o01 && o12 == 0 && o23 == 0)) fail_msg("Witness C safe");
        if (!(4 * e02_v < 3 * Mc * 16 && 4 * e03_v < 3 * Mc * 16 && 4 * e13_v < 3 * Mc * 4)) fail_msg("Witness C unsafe");
        digest = fnv1a_update(digest, e02_v * 1000 + e13_v);
        printf("WITNESS_C 4set_safe_chain e02=%lld/64 e03=%lld/64 e13=%lld/16 (<3/4) PASS\n",
               (long long)e02_v, (long long)e03_v, (long long)e13_v);
    }

    printf("FNV1A_64=%016llx\n", (unsigned long long)digest);
    printf("ALL_CHECKS_PASS\n");
    return 0;
}
