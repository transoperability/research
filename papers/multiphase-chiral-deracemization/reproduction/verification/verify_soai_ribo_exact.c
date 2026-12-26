#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef __int128 i128;

static void print_i128(i128 v) {
    if (v < 0) { putchar('-'); v = -v; }
    if (v >= 10) print_i128(v / 10);
    putchar('0' + (int)(v % 10));
}

/* Exact integer floor(sqrt(N)) for N >= 0 via binary search */
static i128 isqrt128(i128 n) {
    if (n <= 0) return 0;
    i128 lo = 0, hi = 1;
    while (hi * hi <= n) {
        if (hi > ((i128)1 << 62)) break;
        hi <<= 1;
    }
    if (hi * hi <= n) hi = ((i128)1 << 62) + ((i128)1 << 61);
    while (lo + 1 < hi) {
        i128 mid = lo + (hi - lo) / 2;
        if (mid <= n / mid) lo = mid;
        else hi = mid;
    }
    return lo;
}

/* Fixed-point scale S = 10^9 (all intermediate i128 products <= 10^28 << 1.7e38) */
#define SC ((i128)1000000000LL)

typedef struct {
    i128 ee;     /* scaled by SC */
    i128 mch;    /* scaled by SC */
    i128 yhom;   /* scaled by SC */
    i128 u;      /* cD/cL scaled by SC */
    i128 upole;  /* scaled by SC */
    i128 srac2;  /* 2*Srac scaled by SC */
    i128 cL;     /* scaled by SC */
    i128 max_res;/* max ODE residual scaled by SC*SC */
} SteadyRes;

/* Solve exact 6-state Regime III steady state at alpha_scaled = alpha * 1000 */
static SteadyRes solve_regime3_fp(i128 alpha_milli, int *ok_out) {
    SteadyRes out = {0,0,0,0,0,0,0,0};
    i128 f_ex = 45000000LL;   /* 0.045 * SC */
    i128 kB   = 14000000LL;   /* 0.014 * SC */
    i128 Ksat = 15000000LL;   /* 0.015 * SC */
    i128 k_hr = 1100000000LL; /* 1.10 * SC */
    i128 k_pr = 1050000000LL; /* 1.05 * SC */
    i128 r_sel = 3;

    /* Gamma = (kB * a2_num) / (a2_den * SC + Ksat * a2_num) scaled by SC */
    /* Avoid i128 overflow for large alpha_milli by dividing top/bottom by 10^6 when alpha_milli > 10^5 */
    i128 a2_num = alpha_milli * alpha_milli;
    i128 a2_den = 1000000LL;
    if (alpha_milli > 100000LL) {
        a2_num /= 1000000LL;
        a2_den = 1;
    }
    i128 gam_num = kB * a2_num;
    i128 gam_den = a2_den * SC + Ksat * a2_num;
    i128 Gamma = (gam_num * SC) / gam_den;
    if (Gamma <= f_ex) {
        *ok_out = 0;
        return out;
    }

    /* ee = sqrt(1 - f_ex / Gamma) scaled by SC (overflow-free <= 10^27) */
    i128 ee_sq_sc2 = (SC - (f_ex * SC) / Gamma) * SC;
    i128 ee = isqrt128(ee_sq_sc2);
    i128 xL = (SC + ee) / 2;
    i128 xD = SC - xL;
    i128 rB = 2 * Gamma; /* 2*Gamma scaled by SC */

    /* k_hf = 0.22*(1 + 0.1*(alpha - 1)) = 0.22 * (9000 + alpha_milli)/10000 */
    i128 k_hf = (220000000LL * (9000LL + alpha_milli)) / 10000LL;
    i128 k_pf = (alpha_milli > 1000LL) ? ((900000000LL * (alpha_milli - 1000LL)) / 5000LL) : 0;

    /* Exact pole: u_pole^2 = (2*xD*k_hr + f_ex*SC) / (2*xL*k_hr + f_ex*SC) (keep <= 10^30) */
    i128 pnum = (2 * xD * k_hr) / SC + f_ex;
    i128 pden = (2 * xL * k_hr) / SC + f_ex;
    i128 upole = isqrt128((pnum * SC * SC) / pden);

    /* Matrix A entries scaled cleanly by SC (no SC^3 bloat) */
    i128 kf_tot = k_hr + f_ex;
    i128 xL2 = (xL * xL) / SC;
    i128 xD2 = (xD * xD) / SC;
    i128 A11 = kf_tot + (rB * xD2) / SC; /* scaled by SC */
    i128 A22 = kf_tot + (rB * xL2) / SC;
    i128 negA12 = (rB * xL2) / SC;
    i128 negA21 = (rB * xD2) / SC;
    i128 det = (kf_tot * (kf_tot + (rB * (xL2 + xD2)) / SC)) / SC; /* scaled by SC */

    /* etaP = 1 + k_pf / (k_pr + f_ex) scaled by SC */
    i128 etaP = SC + (k_pf * SC) / (k_pr + f_ex);
    /* B_coeff = 4*r_sel*k_hf*etaP / (k_hr + f_ex*etaP/SC) scaled by SC */
    i128 B_coeff = (4 * r_sel * k_hf * etaP) / (k_hr + (f_ex * etaP) / SC);

    /* Bisection on u in (xD*SC/xL, min(SC, upole)) */
    i128 lo = (xD * SC) / xL + 10;
    i128 hi = (upole < SC ? upole : SC) - 10;
    for (int it = 0; it < 70; ++it) {
        if (lo + 1 >= hi) break;
        i128 u = (lo + hi) / 2;
        i128 u2 = (u * u) / SC;
        i128 aL = (k_hf * (A22 + (negA12 * u2) / SC)) / det;
        i128 aD = (k_hf * (negA21 + (A11 * u2) / SC)) / det;
        i128 num_c = xL * u - xD * SC;
        i128 den_c = 2 * (xD * aL - xL * aD);
        if (den_c <= 0) { hi = u; continue; }
        i128 cL = (num_c * SC) / den_c;
        i128 cL2 = (cL * cL) / SC;
        i128 Mch = (cL * (SC + u)) / SC + (2 * (aL + aD) * cL2) / SC;
        i128 Mtot = Mch + (((B_coeff * u) / SC) * cL2) / SC;
        if (Mtot < SC) lo = u;
        else hi = u;
    }

    i128 u = (lo + hi) / 2;
    i128 u2 = (u * u) / SC;
    i128 aL = (k_hf * (A22 + (negA12 * u2) / SC)) / det;
    i128 aD = (k_hf * (negA21 + (A11 * u2) / SC)) / det;
    i128 cL = ((xL * u - xD * SC) * SC) / (2 * (xD * aL - xL * aD));
    i128 cD = (u * cL) / SC;
    i128 cL2 = (cL * cL) / SC;
    i128 PLL = (aL * cL2) / SC;
    i128 PDD = (aD * cL2) / SC;
    i128 PLD = ((2 * r_sel * k_hf * ((cL * cD) / SC)) / (k_hr + (f_ex * etaP) / SC));
    i128 Srac = (k_pf * PLD) / (k_pr + f_ex);
    i128 Mch = cL + cD + 2 * (PLL + PDD);

    /* Direct check of all 6 ODE steady-state residuals at (cL, cD, PLL, PDD, PLD, Srac) */
    i128 xL_chk = ((cL + 2 * PLL) * SC) / Mch;
    i128 xD_chk = ((cD + 2 * PDD) * SC) / Mch;
    i128 JLL = (k_hf * ((cL * cL) / SC)) / SC - (k_hr * PLL) / SC;
    i128 JDD = (k_hf * ((cD * cD) / SC)) / SC - (k_hr * PDD) / SC;
    i128 JLD = (2 * r_sel * k_hf * ((cL * cD) / SC)) / SC - (k_hr * PLD) / SC;
    i128 Jp  = (k_pf * PLD - k_pr * Srac) / SC;
    i128 xLc2 = (xL_chk * xL_chk) / SC;
    i128 xDc2 = (xD_chk * xD_chk) / SC;
    i128 Jam = (rB * ((cD * xLc2 - cL * xDc2) / SC)) / SC;
    i128 Jad = (rB * ((PDD * xLc2 - PLL * xDc2) / SC)) / SC;

    i128 res[6];
    res[0] = (f_ex / 2) - (f_ex * cL) / SC - 2 * JLL - JLD + Jam;
    res[1] = (f_ex / 2) - (f_ex * cD) / SC - 2 * JDD - JLD - Jam;
    res[2] = JLL - (f_ex * PLL) / SC + Jad;
    res[3] = JDD - (f_ex * PDD) / SC - Jad;
    res[4] = JLD - Jp - (f_ex * PLD) / SC;
    res[5] = Jp - (f_ex * Srac) / SC;
    i128 mres = 0;
    for (int i = 0; i < 6; ++i) {
        i128 a = res[i] < 0 ? -res[i] : res[i];
        if (a > mres) mres = a;
    }

    out.ee = ee;
    out.mch = Mch;
    out.yhom = (ee * Mch) / SC;
    out.u = u;
    out.upole = upole;
    out.srac2 = 2 * Srac;
    out.cL = cL;
    out.max_res = mres;
    *ok_out = 1;
    return out;
}

int main(void) {
    int fails = 0;
    int checks = 0;

    /* Check 1: Exact rational pitchfork threshold & washout wall */
    checks++;
    i128 lhs = (i128)1800 * (14 * 1000 - 45 * 15);
    i128 rhs = (i128)533 * (45 * 1000);
    if (lhs != rhs ||
        (i128)18376916 * 18376916 * 533 >= (i128)1800 * 10000000 * 10000000 ||
        (i128)1800 * 10000000 * 10000000 >= (i128)18376917 * 18376917 * 533) {
        fails++;
    }

    /* Check 2: Washout below threshold (alpha = 1.800 < 1.8377) */
    checks++;
    int ok_sub = 1;
    solve_regime3_fp(1800, &ok_sub);
    if (ok_sub != 0) fails++;

    /* Check 3: Exact 6-state steady state at alpha = 6.000 matches paper & < 1e-5 residual */
    checks++;
    int ok6 = 0;
    SteadyRes r6 = solve_regime3_fp(6000, &ok6);
    if (!ok6 || r6.max_res > 2000 ||
        r6.ee < 928700000LL || r6.ee > 928720000LL ||
        r6.yhom < 818900000LL || r6.yhom > 819100000LL ||
        r6.u <= (((SC - r6.ee) * SC) / (SC + r6.ee)) || r6.u >= r6.upole || r6.upole >= SC) {
        fails++;
    }

    /* Check 4: Non-Monotone Evaporation Yield Collapse: Y*(10.7) > 0.852 > Y*(6) > Y*(50) > Y*(100) > Y*(10^6) */
    checks++;
    int ok10 = 0, ok50 = 0, ok100 = 0, okbig = 0;
    SteadyRes r10 = solve_regime3_fp(10700, &ok10);
    SteadyRes r50 = solve_regime3_fp(50000, &ok50);
    SteadyRes r100 = solve_regime3_fp(100000, &ok100);
    SteadyRes rbig = solve_regime3_fp(100000000, &okbig);
    if (!ok10 || !ok50 || !ok100 || !okbig ||
        !(r10.yhom > 852000000LL && r10.yhom > r6.yhom && r6.yhom > r50.yhom &&
          r50.yhom > r100.yhom && r100.yhom > rbig.yhom && rbig.yhom > 35000000LL)) {
        fails++;
    }

    /* Check 5: Discrete Wet-Dry Dominance & Positivity Wall over 100 steps (integer exact) */
    checks++;
    i128 e_disc = SC / 10;     /* 10% */
    i128 e_cont = SC / 10;
    i128 mu = 40000000LL;      /* 0.04 */
    int dom_ok = 1;
    for (int n = 0; n < 100; ++n) {
        i128 one_m_e2 = SC - (e_disc * e_disc) / SC;
        i128 e_next = (e_disc * SC) / (SC - (mu * one_m_e2) / SC);
        i128 step_disc = e_next - e_disc;
        i128 step_cont = (((mu * SC) / (SC - mu)) * ((e_disc * one_m_e2) / SC)) / SC;
        if (!(step_disc < step_cont)) dom_ok = 0;
        e_disc = e_next;
        /* Euler check */
        i128 c1 = SC - (e_cont * e_cont) / SC;
        e_cont += (((mu * SC) / (SC - mu)) * ((e_cont * c1) / SC)) / SC;
    }
    /* Negative control: mu = 0.60, e = 0.75 => mu*(1+e) = 1.05 > 1 => D_next < 0 */
    i128 mu_bad = 600000000LL, e_bad = 750000000LL;
    i128 D2 = SC - (mu_bad * (SC - (e_bad * e_bad) / SC)) / SC - e_bad;
    if (!dom_ok || D2 >= 0 || e_disc >= e_cont) fails++;

    /* Check 6: Regime II eutectic yield ceiling 1 - 2*0.0175 = 0.965 */
    checks++;
    i128 c_eq = 17500000LL;
    if (SC - 2 * c_eq != 965000000LL) fails++;

    printf("C_STUDY01 alpha6_ee="); print_i128(r6.ee);
    printf(" alpha6_yhom="); print_i128(r6.yhom);
    printf(" alpha10p7_yhom="); print_i128(r10.yhom);
    printf(" alpha50_yhom="); print_i128(r50.yhom);
    printf(" alpha1e5_yhom="); print_i128(rbig.yhom);
    printf(" max_res6="); print_i128(r6.max_res);
    printf("\nC_VERIFY_STATUS=%s checks=%d fails=%d\n", fails == 0 ? "PASS" : "FAIL", checks, fails);
    return fails == 0 ? 0 : 1;
}
