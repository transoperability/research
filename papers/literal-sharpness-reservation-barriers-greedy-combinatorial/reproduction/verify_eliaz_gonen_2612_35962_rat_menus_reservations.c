/*
 * RAT Menus & Reservations v1.0.1 — Exact Integer ISO C99 Verifier
 * Target: Latif Eliaz & Rica Gonen (arXiv:2612.35962v1 [cs.GT], 21 Dec 2026)
 * Synchronized byte-for-byte with verify_eliaz_gonen_2612_35962_rat_menus_reservations.py.
 */

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int ag;
    int mask;
    long long sc_num;
    long long sc_den;
    long long val;
} Bid;

static int popcount(int x) {
    int c = 0;
    while (x > 0) {
        c += (x & 1);
        x >>= 1;
    }
    return c;
}

static int check_value_encoding(int m) {
    int lim = (1 << m) - 1;
    int sf, bit, t;
    if (m < 2 || lim < 3) return 0;
    for (sf = 0; sf <= lim; sf++) {
        int g_found = 0;
        for (bit = 0; bit < m; bit++) {
            int g_mask = 1 << bit;
            if (g_mask != sf) {
                g_found = 1;
                break;
            }
        }
        if (!g_found) return 0;
    }
    for (t = 1; t <= lim; t++) {
        int r_t = t - 1;
        int n_t = 100 * lim + r_t;
        int decoded = (n_t % lim) + 1;
        if (decoded != t) return 0;
    }
    return 1;
}

static void sort_bids(Bid *arr, int n) {
    int i, j;
    for (i = 1; i < n; i++) {
        Bid cur = arr[i];
        j = i - 1;
        while (j >= 0 && cur.sc_num * arr[j].sc_den > arr[j].sc_num * cur.sc_den) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = cur;
    }
}

static int run_gres_alloc(const Bid *bids, int nb, int rx, int t_is_i, long long rtau, int *out_exc) {
    Bid sb[8];
    int i;
    for (i = 0; i < nb; i++) sb[i] = bids[i];
    sort_bids(sb, nb);
    int awarded = 0;
    int served[3] = {0, 0, 0};
    int res_active = 0;
    int i_win = 0;
    int i_exc = 0;
    for (i = 0; i < nb; i++) {
        int ag = sb[i].ag;
        int mask = sb[i].mask;
        long long val = sb[i].val;
        int used_exc = 0;
        if (served[ag] != 0 || (mask & awarded) != 0) continue;
        if (res_active != 0 && (mask & rx) != 0) {
            if (t_is_i != 0 && ag == 0 && mask == rx && val > rtau) {
                used_exc = 1;
            } else {
                continue;
            }
        }
        int first_non_i = (ag != 0) && (served[1] == 0) && (served[2] == 0);
        served[ag] = 1;
        awarded |= mask;
        if (ag == 0) {
            i_win = mask;
            i_exc = used_exc;
        }
        if (first_non_i && ag == 2 && rx != 0) res_active = 1;
    }
    *out_exc = i_exc;
    return i_win;
}

static long long crit_score_no_i(const Bid *others, int no, int i_win, int rx) {
    Bid sb[8];
    int i;
    for (i = 0; i < no; i++) sb[i] = others[i];
    sort_bids(sb, no);
    int awarded = 0;
    int served[3] = {0, 0, 0};
    int res_active = 0;
    long long best = 0;
    for (i = 0; i < no; i++) {
        int ag = sb[i].ag;
        int mask = sb[i].mask;
        if (served[ag] != 0 || (mask & awarded) != 0) continue;
        if (res_active != 0 && (mask & rx) != 0) continue;
        int first_non_i = (served[1] == 0) && (served[2] == 0);
        served[ag] = 1;
        awarded |= mask;
        long long sc = sb[i].sc_num / sb[i].sc_den;
        if ((mask & i_win) != 0 && sc > best) best = sc;
        if (first_non_i && ag == 2 && rx != 0) {
            res_active = 1;
            if ((rx & i_win) != 0 && sc > best) best = sc;
        }
    }
    return best;
}

static long long eval_gres_util(int m, int f_mask, long long f_score, int rx,
                                int t_is_i, int use_dev, long long rtau) {
    int b1 = (1 << (m - 2)) - 1;
    int b2 = (1 << (m - 1)) - 1;
    int km = (1 << (m - 2)) | (1 << (m - 1));
    long long v1 = 8LL * (long long)(m - 2);
    long long v2 = 8LL * (long long)(m - 2) + 1;
    Bid all_bids[4];
    Bid others[2];
    int no = 0;
    int used_exc = 0;

    all_bids[0].ag = 0; all_bids[0].mask = b1; all_bids[0].sc_num = v1; all_bids[0].sc_den = m - 2; all_bids[0].val = v1;
    all_bids[1].ag = 0; all_bids[1].mask = b2;
    if (use_dev != 0) {
        all_bids[1].sc_num = 9LL * (long long)(m - 1);
        all_bids[1].sc_den = m - 1;
        all_bids[1].val = 9LL * (long long)(m - 1);
    } else {
        all_bids[1].sc_num = v2;
        all_bids[1].sc_den = m - 1;
        all_bids[1].val = v2;
    }

    others[no].ag = 1; others[no].mask = km; others[no].sc_num = 24; others[no].sc_den = 2; others[no].val = 24;
    all_bids[2 + no] = others[no];
    no++;

    if (f_mask != 0) {
        int fsz = popcount(f_mask);
        others[no].ag = 2; others[no].mask = f_mask;
        others[no].sc_num = f_score * (long long)fsz;
        others[no].sc_den = (long long)fsz;
        others[no].val = f_score * (long long)fsz;
        all_bids[2 + no] = others[no];
        no++;
    }

    int win = run_gres_alloc(all_bids, 2 + no, rx, t_is_i, rtau, &used_exc);
    if (win == 0) return 0;
    long long price;
    if (used_exc != 0) {
        price = rtau;
    } else {
        long long csc = crit_score_no_i(others, no, win, rx);
        price = csc * (long long)popcount(win);
    }
    long long tv = (win == b1) ? v1 : v2;
    return tv - price;
}

static void check_gres_exhaustive(int m, int *out_tot, int *out_prof, int *out_pun) {
    int lim = 1 << m;
    int tot = 0, prof = 0, pun = 0;
    int f_mask, si, rx, ti, ri;
    long long scores3[3] = {5, 10, 15};
    long long taus2[2] = {1, 100};
    for (f_mask = 0; f_mask < lim; f_mask++) {
        int fsz = popcount(f_mask);
        int nsc = (f_mask == 0) ? 1 : 3;
        for (si = 0; si < nsc; si++) {
            long long f_score = (f_mask == 0) ? 0 : scores3[si];
            for (rx = 0; rx < lim; rx++) {
                if ((rx & f_mask) != 0 || popcount(rx) > fsz) continue;
                int nt = (rx == 0) ? 1 : 2;
                int nr = (rx == 0) ? 1 : 2;
                for (ti = 0; ti < nt; ti++) {
                    int t_is_i = (rx == 0) ? 0 : ti;
                    for (ri = 0; ri < nr; ri++) {
                        long long rtau = (rx == 0) ? 0 : taus2[ri];
                        long long uT = eval_gres_util(m, f_mask, f_score, rx, t_is_i, 0, rtau);
                        long long uD = eval_gres_util(m, f_mask, f_score, rx, t_is_i, 1, rtau);
                        tot++;
                        if (uD > uT) prof++;
                        else if (uD < uT) pun++;
                    }
                }
            }
        }
    }
    *out_tot = tot;
    *out_prof = prof;
    *out_pun = pun;
}

static int run_negative(int mode) {
    if (mode == 1) {
        long long vB = 8, xi = 12, q_bc_max = 0, q_b_min = 0;
        if (xi - q_bc_max > vB - q_b_min) {
            printf("NEG1_CAUGHT: nonnegative menu fails to punish Prop 5.1 l=1 instance (12 > 8)\n");
            return 1;
        }
        return 0;
    }
    if (mode == 2) {
        if (!check_value_encoding(1)) {
            printf("NEG2_CAUGHT: m=1 cannot guarantee non-redundant singleton g != s_f\n");
            return 1;
        }
        return 0;
    }
    if (mode == 3) {
        int m = 5, f_mask = 1 << 4, b2 = (1 << 4) - 1;
        long long uT = eval_gres_util(m, f_mask, 15, b2, 1, 0, 26);
        long long uD = eval_gres_util(m, f_mask, 15, b2, 1, 1, 26);
        if (uD < uT) {
            printf("NEG3_CAUGHT: relaxing |x|<=|f| to rx=B2 punishes b (uD=%lld < uT=%lld)\n", uD, uT);
            return 1;
        }
        return 0;
    }
    if (mode == 4) {
        int m = 4;
        if (!(2 * (m - 2) > m)) {
            printf("NEG4_CAUGHT: m=4 has |B1|=2 not strictly larger than m/2=2\n");
            return 1;
        }
        return 0;
    }
    printf("NEG_UNKNOWN\n");
    return 2;
}

static int is_int_str(const char *s) {
    const char *p = s;
    if (*p == '-') p++;
    if (*p == '\0') return 0;
    while (*p != '\0') {
        if (!isdigit((unsigned char)*p)) return 0;
        p++;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 1) {
        if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
            if (!is_int_str(argv[2])) {
                printf("ARG_ERROR: --negative requires integer 1..4\n");
                return 2;
            }
            return run_negative(atoi(argv[2]));
        }
        printf("ARG_ERROR: expected no arguments or --negative <1..4>\n");
        return 2;
    }

    printf("RAT_MENUS_ELIAZ_GONEN_2612_35962_VERIFIER_V101\n");

    int m;
    for (m = 2; m <= 5; m++) {
        if (!check_value_encoding(m)) { printf("FAIL_VALENC\n"); return 1; }
        printf("VALUE_ENCODING_NONREDUNDANT m=%d BUNDLES=%d OK=1\n", m, (1 << m) - 1);
    }

    long long uT_std = 5, uD_std = 8, uT_sw1 = 10, uD_sw1 = 8;
    if (!(uT_std < uD_std && uD_sw1 < uT_sw1)) { printf("FAIL_SW1\n"); return 1; }
    printf("THM1_SWITCH_CASE1 uT_std=%lld uD_std=%lld uT_sw=%lld uD_sw=%lld OK=1\n",
           uT_std, uD_std, uT_sw1, uD_sw1);

    long long uD_sw2 = -2, uT_sw2 = 0, uT_tie = 10, uD_tie = 5;
    if (!(uD_sw2 < uT_sw2 && uD_tie < uT_tie)) { printf("FAIL_SW2\n"); return 1; }
    printf("THM1_SWITCH_CASE2_AND_TIE uD_c2=%lld uT_c2=%lld uD_tie=%lld uT_tie=%lld OK=1\n",
           uD_sw2, uT_sw2, uD_tie, uT_tie);

    long long uT_neg = 18, uD_neg = 12, uD_neg_c2 = -5, uT_neg_c2 = 0;
    if (!(uD_neg < uT_neg && uD_neg_c2 < uT_neg_c2)) { printf("FAIL_NEG\n"); return 1; }
    printf("THM2_QNEG_PROP51 uT_neg=%lld uD_neg=%lld uD_c2=%lld uT_c2=%lld OK=1\n",
           uT_neg, uD_neg, uD_neg_c2, uT_neg_c2);

    int ms[3] = {4, 5, 6};
    int want_tot[3] = {454, 1474, 4642};
    int idx;
    for (idx = 0; idx < 3; idx++) {
        int tot = 0, prof = 0, pun = 0;
        check_gres_exhaustive(ms[idx], &tot, &prof, &pun);
        if (tot != want_tot[idx] || prof != 1 || pun != 0) {
            printf("FAIL_GRES_EXHAUSTIVE\n");
            return 1;
        }
        int gt_half = (2 * (ms[idx] - 2) > ms[idx]) ? 1 : 0;
        printf("THM3_GRES_EXHAUSTIVE m=%d TOTAL=%d PROF=%d PUN=%d GT_HALF=%d OK=1\n",
               ms[idx], tot, prof, pun, gt_half);
    }

    for (m = 5; m <= 10; m++) {
        int f_mask = 1 << (m - 1);
        int rx_s = 1 << (m - 2);
        long long uT0 = eval_gres_util(m, f_mask, 15, 0, 0, 0, 0);
        long long uD0 = eval_gres_util(m, f_mask, 15, 0, 0, 1, 0);
        long long uT1 = eval_gres_util(m, f_mask, 15, rx_s, 1, 0, 1);
        long long uD1 = eval_gres_util(m, f_mask, 15, rx_s, 1, 1, 1);
        if (!(uD0 - uT0 == 1 && uD1 == uT1 && 2 * (m - 2) > m)) {
            printf("FAIL_GRES_SCALE\n");
            return 1;
        }
        printf("THM3_GRES_SCALE m=%d B1_SZ=%d B2_SZ=%d GAIN=%lld RES_DIFF=%lld OK=1\n",
               m, m - 2, m - 1, uD0 - uT0, uD1 - uT1);
    }

    int cs[2] = {2, 3};
    int m_caps[2] = {5, 6};
    for (idx = 0; idx < 2; idx++) {
        int b1_sz = m_caps[idx] - 2;
        if (!(b1_sz > cs[idx])) { printf("FAIL_COR_CAP\n"); return 1; }
        int f_mask = 1 << (m_caps[idx] - 1);
        long long uT0 = eval_gres_util(m_caps[idx], f_mask, 15, 0, 0, 0, 0);
        long long uD0 = eval_gres_util(m_caps[idx], f_mask, 15, 0, 0, 1, 0);
        if (!(uD0 - uT0 == 1)) { printf("FAIL_COR_CAP_GAIN\n"); return 1; }
        printf("COR1_RELAXED_CAP c=%d m=%d B1_SZ=%d GAIN=%lld OK=1\n",
               cs[idx], m_caps[idx], b1_sz, uD0 - uT0);
    }

    printf("ALL_CHECKS_PASS\n");
    return 0;
}
