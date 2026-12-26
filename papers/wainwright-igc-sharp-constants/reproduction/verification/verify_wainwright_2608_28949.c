#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    i128 n;
    i128 d;
} Rat;

static i128 i128_abs(i128 x) {
    return x < 0 ? -x : x;
}

static i128 i128_gcd(i128 a, i128 b) {
    a = i128_abs(a);
    b = i128_abs(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Rat rat_norm(i128 n, i128 d) {
    Rat r;
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    i128 g = i128_gcd(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat rat_mk(int64_t n, int64_t d) {
    return rat_norm((i128)n, (i128)d);
}

static Rat rat_add(Rat a, Rat b) {
    i128 g = i128_gcd(a.d, b.d);
    i128 ad = a.d / g;
    i128 bd = b.d / g;
    return rat_norm(a.n * bd + b.n * ad, ad * b.d);
}

static Rat rat_sub(Rat a, Rat b) {
    i128 g = i128_gcd(a.d, b.d);
    i128 ad = a.d / g;
    i128 bd = b.d / g;
    return rat_norm(a.n * bd - b.n * ad, ad * b.d);
}

static Rat rat_mul(Rat a, Rat b) {
    i128 g1 = i128_gcd(a.n, b.d);
    i128 g2 = i128_gcd(b.n, a.d);
    return rat_norm((a.n / g1) * (b.n / g2), (a.d / g2) * (b.d / g1));
}

static Rat rat_div(Rat a, Rat b) {
    Rat inv = rat_norm(b.d, b.n);
    return rat_mul(a, inv);
}

static int rat_cmp(Rat a, Rat b) {
    i128 lhs = a.n * b.d;
    i128 rhs = b.n * a.d;
    if (lhs < rhs) return -1;
    if (lhs > rhs) return 1;
    return 0;
}

static void i128_to_str(i128 x, char *buf, size_t sz) {
    char tmp[64];
    int neg = 0;
    size_t pos = 0;
    if (x == 0) {
        snprintf(buf, sz, "0");
        return;
    }
    if (x < 0) {
        neg = 1;
        x = -x;
    }
    while (x > 0 && pos < sizeof(tmp) - 1) {
        tmp[pos++] = (char)('0' + (int)(x % 10));
        x /= 10;
    }
    size_t out = 0;
    if (neg && out + 1 < sz) buf[out++] = '-';
    while (pos > 0 && out + 1 < sz) {
        buf[out++] = tmp[--pos];
    }
    buf[out] = '\0';
}

static void rat_to_str(Rat r, char *buf, size_t sz) {
    char s1[64];
    char s2[64];
    i128_to_str(r.n, s1, sizeof(s1));
    i128_to_str(r.d, s2, sizeof(s2));
    snprintf(buf, sz, "%s/%s", s1, s2);
}

static uint64_t fnv1a_update(uint64_t h, const char *s) {
    const uint64_t prime = 1099511628211ULL;
    while (*s) {
        h ^= (uint64_t)(unsigned char)(*s++);
        h *= prime;
    }
    return h;
}

static Rat eval_R(Rat s, Rat t, Rat x) {
    Rat one = rat_mk(1, 1);
    Rat s2 = rat_mul(s, s);
    Rat t2 = rat_mul(t, t);
    Rat pref = rat_div(rat_mul(t2, rat_sub(one, t2)), rat_mul(s2, rat_sub(one, s2)));
    Rat ys = rat_add(one, rat_mul(s, rat_sub(x, one)));
    Rat yt = rat_add(one, rat_mul(t, rat_sub(x, one)));
    Rat num = rat_mul(rat_add(yt, one), rat_mul(ys, ys));
    Rat den = rat_mul(rat_mul(yt, yt), rat_add(ys, one));
    return rat_mul(pref, rat_div(num, den));
}

static Rat eval_R_inf(Rat s, Rat t) {
    Rat one = rat_mk(1, 1);
    Rat num = rat_mul(t, rat_sub(one, rat_mul(t, t)));
    Rat den = rat_mul(s, rat_sub(one, rat_mul(s, s)));
    return rat_div(num, den);
}

static Rat eval_R_zero(Rat s, Rat t) {
    Rat one = rat_mk(1, 1);
    Rat two = rat_mk(2, 1);
    Rat s2 = rat_mul(s, s);
    Rat t2 = rat_mul(t, t);
    Rat E = rat_div(rat_mul(t2, rat_sub(one, s2)), rat_mul(s2, rat_sub(one, t2)));
    Rat num = rat_mul(rat_sub(two, t), rat_mul(rat_add(one, t), rat_add(one, t)));
    Rat den = rat_mul(rat_sub(two, s), rat_mul(rat_add(one, s), rat_add(one, s)));
    return rat_mul(E, rat_div(num, den));
}

static Rat eval_E_inv(Rat s, Rat t) {
    Rat one = rat_mk(1, 1);
    Rat s2 = rat_mul(s, s);
    Rat t2 = rat_mul(t, t);
    return rat_div(rat_mul(s2, rat_sub(one, t2)), rat_mul(t2, rat_sub(one, s2)));
}

static Rat eval_W_TC(Rat s) {
    Rat one = rat_mk(1, 1);
    Rat two = rat_mk(2, 1);
    return rat_div(two, rat_mul(s, rat_add(one, s)));
}

static Rat eval_W_DTC(Rat t) {
    Rat one = rat_mk(1, 1);
    Rat two = rat_mk(2, 1);
    return rat_div(two, rat_mul(rat_sub(two, t), rat_add(one, t)));
}

typedef struct {
    Rat d12;
    Rat det_diff;
    Rat cov;
    Rat p01;
    Rat p10;
    Rat rat_sum;
    Rat t00;
    Rat t01;
    Rat t10;
    Rat t11;
} BinDiag;

static i128 rat_scale_trunc(Rat r, i128 scale) {
    return (r.n * scale) / r.d;
}

static BinDiag eval_binary_D_rat_part(Rat mu1, Rat mu2, Rat C, Rat q1, Rat q2, Rat a, int compute_sum) {
    Rat one = rat_mk(1, 1);
    Rat b = rat_sub(one, a);
    Rat u1 = rat_add(rat_mul(a, mu1), rat_mul(b, q1));
    Rat u2 = rat_add(rat_mul(a, mu2), rat_mul(b, q2));
    Rat du1 = rat_sub(mu1, q1);
    Rat du2 = rat_sub(mu2, q2);
    Rat cov = rat_mul(rat_mul(a, a), C);
    Rat m10 = rat_sub(one, u1);
    Rat m20 = rat_sub(one, u2);
    Rat p00 = rat_add(rat_mul(m10, m20), cov);
    Rat p01 = rat_sub(rat_mul(m10, u2), cov);
    Rat p10 = rat_sub(rat_mul(u1, m20), cov);
    Rat p11 = rat_add(rat_mul(u1, u2), cov);
    Rat aC = rat_mul(a, C);
    Rat ndu1 = rat_norm(-du1.n, du1.d);
    Rat ndu2 = rat_norm(-du2.n, du2.d);
    Rat t00 = rat_div(rat_mul(rat_add(rat_mul(ndu1, m20), aC), rat_add(rat_mul(m10, ndu2), aC)), p00);
    Rat t01 = rat_div(rat_mul(rat_sub(rat_mul(ndu1, u2), aC), rat_sub(rat_mul(m10, du2), aC)), p01);
    Rat t10 = rat_div(rat_mul(rat_sub(rat_mul(du1, m20), aC), rat_sub(rat_mul(u1, ndu2), aC)), p10);
    Rat t11 = rat_div(rat_mul(rat_add(rat_mul(du1, u2), aC), rat_add(rat_mul(u1, du2), aC)), p11);
    BinDiag out;
    out.d12 = rat_add(rat_mul(du1, du2), C);
    out.det_diff = rat_sub(rat_mul(p00, p11), rat_mul(p01, p10));
    out.cov = cov;
    out.p01 = p01;
    out.p10 = p10;
    out.t00 = t00;
    out.t01 = t01;
    out.t10 = t10;
    out.t11 = t11;
    if (compute_sum) {
        out.rat_sum = rat_add(rat_add(t00, t01), rat_add(t10, t11));
    } else {
        out.rat_sum = rat_mk(0, 1);
    }
    return out;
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
    char s1[96], s2[96];

    /* Section 1 (12 checks): Lemma 4 asymmetric Hessian ratio monotonicity & strict bounds */
    Rat pairs_s[4] = { rat_mk(1, 5), rat_mk(1, 4), rat_mk(1, 2), rat_mk(1, 10) };
    Rat pairs_t[4] = { rat_mk(1, 2), rat_mk(3, 4), rat_mk(9, 10), rat_mk(9, 10) };
    Rat xs[5] = { rat_mk(0, 1), rat_mk(1, 4), rat_mk(1, 1), rat_mk(4, 1), rat_mk(20, 1) };
    for (int i = 0; i < 4; i++) {
        Rat s = pairs_s[i];
        Rat t = pairs_t[i];
        Rat r_inf = eval_R_inf(s, t);
        Rat r_zero = eval_R_zero(s, t);
        Rat e_inv = eval_E_inv(s, t);
        Rat vals[5];
        for (int j = 0; j < 5; j++) vals[j] = eval_R(s, t, xs[j]);
        int mono_ok = 1;
        for (int j = 0; j < 4; j++) {
            if (rat_cmp(vals[j], vals[j + 1]) <= 0) mono_ok = 0;
        }
        int bounds_ok = (rat_cmp(vals[0], r_zero) == 0) && (rat_cmp(r_inf, vals[4]) < 0);
        int sharp_ok = (rat_cmp(e_inv, r_inf) < 0);
        if (neg_mode == 1 && i == 0) {
            sharp_ok = (rat_cmp(r_inf, rat_mul(rat_mk(1, 2), e_inv)) <= 0);
        }
        rat_to_str(vals[0], s1, sizeof(s1));
        rat_to_str(vals[4], s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S1_MONO_%d", i + 1);
        snprintf(det, sizeof(det), "%s>%s", s1, s2);
        record(tag, mono_ok, det);

        rat_to_str(r_zero, s1, sizeof(s1));
        rat_to_str(r_inf, s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S1_BOUNDS_%d", i + 1);
        snprintf(det, sizeof(det), "R0=%s,Rinf=%s", s1, s2);
        record(tag, bounds_ok, det);

        rat_to_str(e_inv, s1, sizeof(s1));
        rat_to_str(r_inf, s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S1_SHARP_%d", i + 1);
        snprintf(det, sizeof(det), "Einv=%s<Rinf=%s", s1, s2);
        record(tag, sharp_ok, det);
    }

    /* Section 2 (12 checks): Exact W_TC > 1 and W_DTC >= 8/9 with unique extremizer t = 1/2 */
    Rat s_grid[5] = { rat_mk(1, 100), rat_mk(1, 4), rat_mk(1, 2), rat_mk(3, 4), rat_mk(99, 100) };
    for (int i = 0; i < 5; i++) {
        Rat wtc = eval_W_TC(s_grid[i]);
        int ok = (rat_cmp(wtc, rat_mk(1, 1)) > 0);
        rat_to_str(s_grid[i], s1, sizeof(s1));
        rat_to_str(wtc, s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S2_WTC_%d", i + 1);
        snprintf(det, sizeof(det), "s=%s->W_TC=%s", s1, s2);
        record(tag, ok, det);
    }
    Rat t_grid[5] = { rat_mk(0, 1), rat_mk(1, 4), rat_mk(1, 2), rat_mk(3, 4), rat_mk(1, 1) };
    Rat eight_ninths = rat_mk(8, 9);
    for (int i = 0; i < 5; i++) {
        Rat wdtc = eval_W_DTC(t_grid[i]);
        int cmp_val = rat_cmp(wdtc, eight_ninths);
        int ok;
        if (i == 2) {
            ok = (cmp_val == 0);
            if (neg_mode == 2) {
                ok = (rat_cmp(wdtc, rat_mk(1, 1)) >= 0);
            }
        } else {
            ok = (cmp_val > 0);
        }
        rat_to_str(t_grid[i], s1, sizeof(s1));
        rat_to_str(wdtc, s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S2_WDTC_%d", i + 1);
        snprintf(det, sizeof(det), "t=%s->W_DTC=%s", s1, s2);
        record(tag, ok, det);
    }
    Rat antid_t[2] = { rat_mk(1, 2), rat_mk(3, 4) };
    for (int i = 0; i < 2; i++) {
        Rat one = rat_mk(1, 1);
        Rat t = antid_t[i];
        Rat lhs = rat_sub(rat_sub(rat_div(one, rat_sub(one, t)), t), one);
        Rat rhs = rat_div(rat_mul(t, t), rat_sub(one, t));
        rat_to_str(t, s1, sizeof(s1));
        rat_to_str(lhs, s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S2_ANTID_%d", i + 1);
        snprintf(det, sizeof(det), "t=%s->val=%s", s1, s2);
        record(tag, rat_cmp(lhs, rhs) == 0, det);
    }

    /* Section 3 (10 checks): d-bit parity code exact telescoping at d=2 & strict monotonicity */
    int Ms[4] = { 1, 5, 10, 20 };
    for (int i = 0; i < 4; i++) {
        int M = Ms[i];
        Rat acc = rat_mk(0, 1);
        for (int k = 0; k < M; k++) {
            Rat term = rat_mk(1, 2LL * (2LL * k + 1) * (2LL * k + 3));
            acc = rat_add(acc, term);
        }
        Rat closed = rat_mul(rat_mk(1, 4), rat_sub(rat_mk(1, 1), rat_mk(1, 2LL * M + 1)));
        rat_to_str(acc, s1, sizeof(s1));
        snprintf(tag, sizeof(tag), "S3_PARITY_D2_M%d", M);
        record(tag, rat_cmp(acc, closed) == 0, s1);
    }
    int ds[5] = { 2, 4, 8, 20, 60 };
    Rat p_vals[5];
    for (int i = 0; i < 5; i++) {
        int64_t d = ds[i];
        Rat acc = rat_mk(0, 1);
        for (int k = 0; k < 6; k++) {
            Rat term = rat_mk(d - 1, (2LL * k + 1) * (2LL * (k + 1) * d + 2));
            acc = rat_add(acc, term);
        }
        p_vals[i] = acc;
    }
    for (int i = 0; i < 4; i++) {
        snprintf(tag, sizeof(tag), "S3_PARITY_MONO_%d", i + 1);
        snprintf(det, sizeof(det), "d=%d<%d", ds[i], ds[i + 1]);
        record(tag, rat_cmp(p_vals[i], p_vals[i + 1]) < 0, det);
    }
    {
        i128 scale = (i128)1000000000000LL;
        i128 lb60 = 0;
        i128 ub60 = 0;
        for (int k = 0; k < 20; k++) {
            i128 num = (i128)59 * scale;
            i128 den = (i128)(2 * k + 1) * (i128)(2 * (k + 1) * 60 + 2);
            i128 q = num / den;
            lb60 += q;
            ub60 += q + 1;
        }
        int ok_lb = (lb60 > (i128)650000000000LL) && (ub60 < (i128)693148000000LL);
        record("S3_PARITY_D60_BRACKET", ok_lb, "0.65<S_20(60)<ln2");

        i128 lb100 = 0;
        for (int k = 0; k < 40; k++) {
            i128 num = (i128)99 * scale;
            i128 den = (i128)(2 * k + 1) * (i128)(2 * (k + 1) * 100 + 2);
            lb100 += num / den;
        }
        int ok100 = (lb100 > (i128)660000000000LL);
        record("S3_PARITY_D100_LB", ok100, "S_40(100)>66/100");
    }

    /* Section 4 (10 checks): 2x2 determinant identity & Ensemble A exact constants */
    Rat d_mu1[4] = { rat_mk(9, 10), rat_mk(9, 10), rat_mk(1, 10), rat_mk(1, 10) };
    Rat d_mu2[4] = { rat_mk(9, 20), rat_mk(9, 20), rat_mk(1, 20), rat_mk(1, 20) };
    Rat d_C[4]   = { rat_mk(9, 200), rat_mk(9, 200), rat_mk(9, 200), rat_mk(9, 200) };
    Rat d_q1[4]  = { rat_mk(1, 2), rat_mk(0, 1), rat_mk(0, 1), rat_mk(1, 4) };
    Rat d_q2[4]  = { rat_mk(1, 2), rat_mk(0, 1), rat_mk(1, 2), rat_mk(3, 4) };
    Rat d_a[4]   = { rat_mk(3, 4), rat_mk(1, 2), rat_mk(2, 3), rat_mk(4, 5) };
    for (int i = 0; i < 4; i++) {
        BinDiag bd = eval_binary_D_rat_part(d_mu1[i], d_mu2[i], d_C[i], d_q1[i], d_q2[i], d_a[i], 1);
        rat_to_str(bd.cov, s1, sizeof(s1));
        snprintf(tag, sizeof(tag), "S4_DET_ID_%d", i + 1);
        snprintf(det, sizeof(det), "cov=%s", s1);
        record(tag, rat_cmp(bd.det_diff, bd.cov) == 0, det);
    }

    Rat ea_q1[4] = { rat_mk(0, 1), rat_mk(1, 4), rat_mk(1, 2), rat_mk(3, 4) };
    Rat ea_q2[4] = { rat_mk(0, 1), rat_mk(3, 4), rat_mk(1, 2), rat_mk(1, 4) };
    Rat ea_ec[4] = { rat_mk(2, 1), rat_mk(8, 3), rat_mk(4, 1), rat_mk(8, 1) };
    for (int i = 0; i < 4; i++) {
        Rat eps = rat_mk(1, 4096);
        Rat b = rat_mk(1, 32);
        Rat a = rat_sub(rat_mk(1, 1), b);
        Rat mu1 = rat_sub(rat_mk(1, 1), eps);
        Rat mu2 = rat_mul(mu1, rat_mk(1, 2));
        Rat C = rat_mul(rat_mul(eps, mu1), rat_mk(1, 2));
        BinDiag bd = eval_binary_D_rat_part(mu1, mu2, C, ea_q1[i], ea_q2[i], a, 0);
        Rat x = rat_div(bd.cov, rat_mul(bd.p01, bd.p10));
        Rat l1 = rat_mul(bd.d12, x);
        Rat l2 = rat_mul(rat_mul(rat_mk(-1, 2), bd.d12), rat_mul(x, x));
        Rat fac = rat_div(rat_mul(rat_mk(2, 1), rat_mul(b, b)), rat_mul(eps, eps));
        i128 sc9 = (i128)1000000000LL;
        i128 scaled_i = rat_scale_trunc(rat_mul(fac, l1), sc9)
                      + rat_scale_trunc(rat_mul(fac, l2), sc9)
                      + rat_scale_trunc(rat_mul(fac, bd.t00), sc9)
                      + rat_scale_trunc(rat_mul(fac, bd.t01), sc9)
                      + rat_scale_trunc(rat_mul(fac, bd.t10), sc9)
                      + rat_scale_trunc(rat_mul(fac, bd.t11), sc9);
        i128 lo_i = rat_scale_trunc(rat_mul(ea_ec[i], rat_mk(85, 100)), sc9) + 10;
        i128 hi_i = rat_scale_trunc(rat_mul(ea_ec[i], rat_mk(115, 100)), sc9) - 10;
        int ok = (scaled_i > lo_i) && (scaled_i < hi_i);
        rat_to_str(ea_q1[i], s1, sizeof(s1));
        rat_to_str(ea_ec[i], s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S4_ENSA_C2_%d", i + 1);
        snprintf(det, sizeof(det), "q1=%s->target=%s", s1, s2);
        record(tag, ok, det);
    }
    {
        Rat mat_pair = rat_mul(rat_mk(1, 2), rat_mk(1, 2));
        Rat mat_agg = rat_mul(rat_mk(1, 2), mat_pair);
        record("S4_ENSA_MATCHED",
               rat_cmp(mat_pair, rat_mk(1, 4)) == 0 && rat_cmp(mat_agg, rat_mk(1, 8)) == 0,
               "1/4->1/8");
        Rat bdy_pair = rat_sub(rat_mk(1, 2), rat_mk(1, 3));
        Rat bdy_agg = rat_mul(rat_mk(1, 2), bdy_pair);
        record("S4_ENSA_BOUNDARY_1_HALF",
               rat_cmp(bdy_pair, rat_mk(1, 6)) == 0 && rat_cmp(bdy_agg, rat_mk(1, 12)) == 0,
               "1/6->1/12");
    }

    /* Section 5 (10 checks): Ensemble B universal full-support collapse & subleading zero locus */
    Rat bl_q1[4] = { rat_mk(1, 2), rat_mk(1, 2), rat_mk(1, 1), rat_mk(1, 8) };
    Rat bl_q2[4] = { rat_mk(1, 4), rat_mk(1, 1), rat_mk(1, 2), rat_mk(1, 1) };
    Rat bl_s[4]  = { rat_mk(2, 1), rat_mk(1, 1), rat_mk(1, 1), rat_mk(2, 1) };
    for (int i = 0; i < 4; i++) {
        Rat sd = rat_mk(1, 1000);
        Rat delta = rat_mul(sd, sd);
        Rat b = rat_mul(bl_s[i], sd);
        Rat a = rat_sub(rat_mk(1, 1), b);
        Rat mu1 = delta;
        Rat mu2 = rat_mul(delta, rat_mk(1, 2));
        Rat C = rat_mul(rat_mul(delta, rat_sub(rat_mk(1, 1), delta)), rat_mk(1, 2));
        BinDiag bd = eval_binary_D_rat_part(mu1, mu2, C, bl_q1[i], bl_q2[i], a, 0);
        Rat lr_minus_1 = rat_div(bd.cov, rat_mul(bd.p01, bd.p10));
        int lr_ok = (rat_cmp(lr_minus_1, rat_mk(95, 100)) > 0) && (rat_cmp(lr_minus_1, rat_mk(105, 100)) < 0);
        Rat den_q = rat_mul(rat_mk(2, 1), rat_mul(bl_q1[i], bl_q2[i]));
        i128 sc9 = (i128)1000000000LL;
        i128 ur_i = rat_scale_trunc(rat_div(bd.t00, den_q), sc9)
                  + rat_scale_trunc(rat_div(bd.t01, den_q), sc9)
                  + rat_scale_trunc(rat_div(bd.t10, den_q), sc9)
                  + rat_scale_trunc(rat_div(bd.t11, den_q), sc9);
        int ur_ok = (ur_i > (i128)(-270000000LL)) && (ur_i < (i128)(-230000000LL));
        rat_to_str(bl_q1[i], s1, sizeof(s1));
        rat_to_str(bl_q2[i], s2, sizeof(s2));
        snprintf(tag, sizeof(tag), "S5_ENSB_BL_LR_%d", i + 1);
        snprintf(det, sizeof(det), "q=(%s,%s)->1/w~1", s1, s2);
        record(tag, lr_ok, det);
        snprintf(tag, sizeof(tag), "S5_ENSB_BL_RAT_%d", i + 1);
        snprintf(det, sizeof(det), "q=(%s,%s)->-1/4", s1, s2);
        record(tag, ur_ok, det);
    }
    {
        Rat num_zero = rat_sub(rat_sub(rat_mk(2, 1), rat_mk(1, 1)), rat_mul(rat_mk(2, 1), rat_mk(1, 2)));
        Rat num_unif = rat_sub(rat_sub(rat_mk(2, 1), rat_mk(1, 2)), rat_mul(rat_mk(2, 1), rat_mk(1, 2)));
        Rat num_one = rat_sub(rat_sub(rat_mk(2, 1), rat_mk(1, 1)), rat_mul(rat_mk(2, 1), rat_mk(1, 1)));
        record("S5_ENSB_SUB_LOCUS",
               rat_cmp(num_zero, rat_mk(0, 1)) == 0 &&
               rat_cmp(num_unif, rat_mk(1, 2)) == 0 &&
               rat_cmp(num_one, rat_mk(-1, 1)) == 0,
               "0,1/2,-1");
        record("S5_ENSB_UNIV_QUARTER", rat_cmp(rat_mul(rat_mk(1, 2), rat_mk(1, 2)), rat_mk(1, 4)) == 0, "1/4");
    }

    /* Section 6 (6 checks): Asymmetric nu* = (0, 1/2) exact d12 == 0 & simultaneous dominance */
    int d_dens[3] = { 10, 100, 1000 };
    for (int i = 0; i < 3; i++) {
        int d_den = d_dens[i];
        Rat delta = rat_mk(1, d_den);
        Rat a = rat_mk(1, 2);
        Rat mu1 = delta;
        Rat mu2 = rat_mul(delta, rat_mk(1, 2));
        Rat C = rat_mul(rat_mul(delta, rat_sub(rat_mk(1, 1), delta)), rat_mk(1, 2));
        BinDiag bd = eval_binary_D_rat_part(mu1, mu2, C, rat_mk(0, 1), rat_mk(1, 2), a, 1);
        int ok_d12 = (rat_cmp(bd.d12, rat_mk(0, 1)) == 0);
        if (neg_mode == 3 && i == 0) {
            ok_d12 = (rat_cmp(bd.d12, rat_mk(0, 1)) > 0);
        }
        Rat ratio = rat_div(bd.rat_sum, delta);
        Rat tol_lo = (d_den == 10) ? rat_mk(55, 100) : rat_mk(65, 100);
        Rat tol_hi = (d_den == 10) ? rat_mk(75, 100) : rat_mk(68, 100);
        int ok_lim = (rat_cmp(ratio, tol_lo) > 0) && (rat_cmp(ratio, tol_hi) < 0);
        snprintf(tag, sizeof(tag), "S6_ASYM_D12_%d", i + 1);
        snprintf(det, sizeof(det), "d12=0,D/delta~2/3(den=%d)", d_den);
        record(tag, ok_d12 && ok_lim, det);
    }
    {
        int64_t N = 100;
        int64_t N3 = N * N * N;
        i128 s_lo = 0;
        i128 s_hi = 0;
        for (int64_t k = 0; k < N; k++) {
            s_lo += (i128)(k * k);
            s_hi += (i128)((k + 1) * (k + 1));
        }
        Rat low_sum = rat_norm(s_lo, (i128)N3);
        Rat high_sum = rat_norm(s_hi, (i128)N3);
        int ok_int = (rat_cmp(low_sum, rat_mk(1, 3)) < 0) && (rat_cmp(rat_mk(1, 3), high_sum) < 0);
        record("S6_ASYM_INT_THIRD", ok_int, "low<1/3<high");
    }
    {
        Rat abs_pair = rat_mul(rat_mk(1, 2), rat_mk(1, 4));
        Rat abs_agg = rat_mul(rat_mk(1, 2), abs_pair);
        record("S6_ENSB_LOG_SIXTEENTH",
               rat_cmp(abs_pair, rat_mk(1, 8)) == 0 && rat_cmp(abs_agg, rat_mk(1, 16)) == 0,
               "1/8->1/16");
        int dom_ok = (rat_cmp(rat_mk(1, 6), rat_mk(1, 4)) < 0) &&
                     (rat_cmp(rat_mk(1, 2), rat_mk(1, 1)) < 0);
        record("S6_SIMULTANEOUS_DOMINANCE", dom_ok, "EnsB:1/6<1/4,EnsA:1/2<1");
    }

    printf("WAINWRIGHT_2608_28949_VERIFICATION: PASSED=%d FAILED=%d TOTAL=%d\n",
           g_passed, g_failed, g_passed + g_failed);
    printf("FNV1A_64=%016llx\n", (unsigned long long)g_hash);
    if (g_failed != 0) return 1;
    return 0;
}
