/*
 * Exact Integer ISO C99 Verifier for
 * Deppert, Jansen, Loose, Pirotton & Schiller (arXiv:2612.35888v1)
 * Section 5 Open Questions (1b, 2a, 2b).
 *
 * Strictly integer-only arithmetic using 64-bit and 128-bit integers,
 * producing byte-identical stdout and FNV-1a 64-bit hash to the Python verifier.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;
typedef unsigned __int128 u128;

typedef struct {
    int64_t c;
    int64_t t;
    int64_t j;
} Task;

static void check_cond(int cond, const char *msg) {
    if (!cond) {
        fprintf(stderr, "FAIL: %s\n", msg);
        exit(1);
    }
}

static int64_t ceil_div64(int64_t a, int64_t b) {
    int64_t q = a / b;
    int64_t r = a % b;
    return q + (r > 0 ? 1 : 0);
}

static u128 gcd_u128(u128 a, u128 b) {
    while (b != 0) {
        u128 r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static uint64_t fnv1a_init(void) {
    return 14695981039346656037ULL;
}

static uint64_t fnv1a_u64(uint64_t h, uint64_t x) {
    const uint64_t prime = 1099511628211ULL;
    for (int i = 0; i < 8; i++) {
        uint64_t b = x & 255ULL;
        h = (h ^ b) * prime;
        x >>= 8;
    }
    return h;
}

static int64_t rta_demand(const Task *tasks, int idx, int64_t t) {
    int64_t total = tasks[idx].c;
    for (int j = 0; j < idx; j++) {
        total += ceil_div64(t + tasks[j].j, tasks[j].t) * tasks[j].c;
    }
    return total;
}

static int is_task_schedulable_exact(const Task *tasks, int idx) {
    int64_t ci = tasks[idx].c;
    int64_t li = tasks[idx].t - tasks[idx].j;
    if (li < ci || ci <= 0) return 0;
    int64_t w = ci;
    while (w <= li) {
        int64_t nw = rta_demand(tasks, idx, w);
        if (nw == w) return 1;
        if (nw > li) return 0;
        w = nw;
    }
    return 0;
}

static int is_set_schedulable_exact(const Task *tasks, int n) {
    for (int i = 0; i < n; i++) {
        if (!is_task_schedulable_exact(tasks, i)) return 0;
    }
    return 1;
}

static int is_task_unschedulable_all_int(const Task *tasks, int idx) {
    int64_t li = tasks[idx].t - tasks[idx].j;
    for (int64_t t = 1; t <= li; t++) {
        if (rta_demand(tasks, idx, t) <= t) return 0;
    }
    return 1;
}

static int check_valid_rms_set(const Task *tasks, int n) {
    for (int i = 0; i < n; i++) {
        if (!(tasks[i].c >= 1 && tasks[i].t >= 1 && tasks[i].j >= 0 &&
              tasks[i].j <= tasks[i].t - tasks[i].c)) {
            return 0;
        }
        if (i > 0 && tasks[i - 1].t > tasks[i].t) return 0;
    }
    return 1;
}

static int exact_hyperbolic_pass(const Task *tasks, int n) {
    for (int i = 0; i < n; i++) {
        int64_t li = tasks[i].t - tasks[i].j;
        int64_t c_base = tasks[i].c;
        u128 num = 1, den = 1;
        for (int j = 0; j < i; j++) {
            int64_t lj = tasks[j].t - tasks[j].j;
            if (lj > li) {
                c_base += tasks[j].c;
            } else {
                num *= (u128)(lj + tasks[j].c);
                den *= (u128)lj;
                u128 g = gcd_u128(num, den);
                num /= g;
                den /= g;
            }
        }
        num *= (u128)(li + c_base);
        den *= (u128)li;
        u128 g = gcd_u128(num, den);
        num /= g;
        den /= g;
        if (num > 2 * den) return 0;
    }
    return 1;
}

static int linear_jitter_thm3_pass(const Task *tasks, int n) {
    for (int i = 0; i < n; i++) {
        u128 ti = (u128)tasks[i].t;
        u128 ji = (u128)tasks[i].j;
        u128 num = (u128)tasks[i].c;
        u128 den = ti;
        for (int j = 0; j < i; j++) {
            u128 cj = (u128)tasks[j].c;
            u128 tj = (u128)tasks[j].t;
            u128 jj = (u128)tasks[j].j;
            u128 c_num = (2 * ti * tj - ji * tj + jj * ti) * cj;
            u128 c_den = ti * tj * tj;
            num = num * c_den + c_num * den;
            den = den * c_den;
            u128 g = gcd_u128(num, den);
            num /= g;
            den /= g;
        }
        if (num * ti > (ti - ji) * den) return 0;
    }
    return 1;
}

static u128 ipow_u128(u128 base, int e) {
    u128 res = 1;
    for (int i = 0; i < e; i++) res *= base;
    return res;
}

static int jitter_elim_thm4_pass(const Task *tasks, int n) {
    u128 s_num = 0, s_den = 1;
    for (int i = 0; i < n; i++) {
        u128 ji = (u128)tasks[i].j;
        u128 ti = (u128)tasks[i].t;
        if (ji * s_den > s_num * ti) {
            s_num = ji;
            s_den = ti;
            u128 g = gcd_u128(s_num, s_den);
            s_num /= g;
            s_den /= g;
        }
    }
    u128 u_num = 0, u_den = 1;
    for (int i = 0; i < n; i++) {
        u128 ci = (u128)tasks[i].c;
        u128 ti = (u128)tasks[i].t;
        u_num = u_num * ti + ci * u_den;
        u_den = u_den * ti;
        u128 g = gcd_u128(u_num, u_den);
        u_num /= g;
        u_den /= g;
    }
    u128 one_m_s_num = s_den - s_num;
    u128 lhs_num = u_num * s_den + u_den * one_m_s_num * (u128)n;
    u128 lhs_den = u_den * one_m_s_num * (u128)n;
    u128 g = gcd_u128(lhs_num, lhs_den);
    lhs_num /= g;
    lhs_den /= g;
    return ipow_u128(lhs_num, n) <= 2 * ipow_u128(lhs_den, n);
}

static void total_util_frac(const Task *tasks, int n, uint64_t *out_num, uint64_t *out_den) {
    u128 u_num = 0, u_den = 1;
    for (int i = 0; i < n; i++) {
        u128 ci = (u128)tasks[i].c;
        u128 ti = (u128)tasks[i].t;
        u_num = u_num * ti + ci * u_den;
        u_den = u_den * ti;
        u128 g = gcd_u128(u_num, u_den);
        u_num /= g;
        u_den /= g;
    }
    *out_num = (uint64_t)u_num;
    *out_den = (uint64_t)u_den;
}

static int64_t int_cbrt_floor(uint64_t val) {
    uint64_t lo = 0, hi = 1;
    while ((u128)hi * (u128)hi * (u128)hi <= (u128)val) hi *= 2;
    while (lo + 1 < hi) {
        uint64_t mid = (lo + hi) / 2;
        if ((u128)mid * (u128)mid * (u128)mid <= (u128)val) lo = mid;
        else hi = mid;
    }
    return (int64_t)lo;
}

static int run_negative_tests(void) {
    int64_t b1_L1 = 1992, b1_L2 = 3456;
    int64_t b1_T1 = b1_L1 * 2;
    int64_t b1_T2 = (b1_L2 * 4) / 3;
    Task b1_tasks[3] = {
        {b1_L2 - b1_L1, b1_T1, b1_T1 - b1_L1},
        {2 * b1_L1 - b1_L2 + 1, b1_T2, b1_T2 - b1_L2},
        {1, 1000000, 0}
    };
    int neg1 = !is_set_schedulable_exact(b1_tasks, 3);

    Task w_neg2[2] = {{20, 100, 80}, {81, 140, 0}};
    uint64_t u2n = 0, u2d = 1;
    total_util_frac(w_neg2, 2, &u2n, &u2d);
    int neg2 = (u2n * 5ULL < 4ULL * u2d) && (!is_set_schedulable_exact(w_neg2, 2));

    Task a1_tasks[2] = {{10, 40, 8}, {50, 100, 0}};
    int neg3 = !jitter_elim_thm4_pass(a1_tasks, 2);

    printf("NEGATIVE_CONTROL NEG1=%d NEG2=%d NEG3=%d\n", neg1, neg2, neg3);
    return (neg1 && neg2 && neg3) ? 1 : 2;
}

int main(int argc, char **argv) {
    if (argc == 2 && strcmp(argv[1], "--negative") == 0) {
        return run_negative_tests();
    } else if (argc != 1) {
        fprintf(stderr, "Usage: %s [--negative]\n", argv[0]);
        return 2;
    }

    uint64_t h = fnv1a_init();

    /* SUITE A */
    const char *a_names[6] = {
        "A1_n2_het", "A2_n2_uni", "A3_n3_het",
        "A4_n3_Hgt", "A5_n4_het", "A6_n3_low"
    };
    int a_lens[6] = {2, 2, 3, 3, 4, 3};
    Task a_sets[6][4] = {
        {{10, 40, 8}, {50, 100, 0}, {0, 0, 0}, {0, 0, 0}},
        {{2, 30, 6}, {67, 100, 20}, {0, 0, 0}, {0, 0, 0}},
        {{4, 20, 4}, {7, 30, 3}, {25, 100, 0}, {0, 0, 0}},
        {{10, 30, 0}, {10, 31, 0}, {1, 32, 10}, {0, 0, 0}},
        {{2, 10, 2}, {3, 20, 2}, {5, 40, 2}, {17, 100, 0}},
        {{4, 20, 0}, {6, 30, 0}, {33, 100, 10}, {0, 0, 0}}
    };
    int a_pass_cnt = 0, a_dom_cnt = 0;
    for (int idx = 0; idx < 6; idx++) {
        int n = a_lens[idx];
        check_cond(check_valid_rms_set(a_sets[idx], n), "Suite A invalid RMS");
        int hyp = exact_hyperbolic_pass(a_sets[idx], n);
        int lin = linear_jitter_thm3_pass(a_sets[idx], n);
        int jel = jitter_elim_thm4_pass(a_sets[idx], n);
        int rta = is_set_schedulable_exact(a_sets[idx], n);
        check_cond(hyp && rta, "Suite A hyp/RTA failed");
        check_cond((!lin) && (!jel), "Suite A did not dominate");
        a_pass_cnt++;
        a_dom_cnt++;
        uint64_t un = 0, ud = 1;
        total_util_frac(a_sets[idx], n, &un, &ud);
        h = fnv1a_u64(h, un);
        h = fnv1a_u64(h, ud);
        printf("SUITE_A %s HYP=1 RTA=1 THM3=0 THM4=0 U=%llu/%llu\n",
               a_names[idx], (unsigned long long)un, (unsigned long long)ud);
    }

    /* SUITE B */
    {
        int64_t b1_L1 = 1992, b1_L2 = 3456;
        int64_t b1_T1 = b1_L1 * 2;
        int64_t b1_T2 = (b1_L2 * 4) / 3;
        Task b1_tasks[3] = {
            {b1_L2 - b1_L1, b1_T1, b1_T1 - b1_L1},
            {2 * b1_L1 - b1_L2 + 1, b1_T2, b1_T2 - b1_L2},
            {1, 1000000, 0}
        };
        check_cond(check_valid_rms_set(b1_tasks, 3), "B1 invalid RMS");
        check_cond(is_task_unschedulable_all_int(b1_tasks, 1), "B1 must miss");
        uint64_t b1_un = 0, b1_ud = 1;
        total_util_frac(b1_tasks, 3, &b1_un, &b1_ud);
        u128 b1_lhs = (u128)b1_un * 1000 + (u128)b1_ud * 1249;
        u128 b1_rhs = (u128)b1_ud * 1000;
        check_cond(b1_lhs * b1_lhs < 3 * b1_rhs * b1_rhs, "B1 util gap");
        h = fnv1a_u64(h, b1_un);
        h = fnv1a_u64(h, b1_ud);
        printf("SUITE_B B1_1_2_1_4_0 UNSCHED=1 U=%llu/%llu\n",
               (unsigned long long)b1_un, (unsigned long long)b1_ud);
    }
    {
        int64_t b2_L1 = 3000;
        int64_t b2_L2_raw = int_cbrt_floor(101250000000ULL);
        int64_t b2_L3_raw = int_cbrt_floor(194400000000ULL);
        int64_t b2_L2 = b2_L2_raw - (b2_L2_raw % 10);
        int64_t b2_L3 = b2_L3_raw - (b2_L3_raw % 10);
        int64_t b2_T1 = (b2_L1 * 3) / 2;
        int64_t b2_T2 = (b2_L2 * 6) / 5;
        int64_t b2_T3 = b2_L3;
        Task b2_tasks[3] = {
            {b2_L2 - b2_L1 + 1, b2_T1, b2_T1 - b2_L1},
            {b2_L3 - b2_L2 + 1, b2_T2, b2_T2 - b2_L2},
            {2 * b2_L1 - b2_L3 + 1, b2_T3, 0}
        };
        check_cond(check_valid_rms_set(b2_tasks, 3), "B2 invalid RMS");
        check_cond(is_task_unschedulable_all_int(b2_tasks, 2), "B2 must miss");
        uint64_t b2_un = 0, b2_ud = 1;
        total_util_frac(b2_tasks, 3, &b2_un, &b2_ud);
        u128 b2_lhs = (u128)b2_un * 200 + (u128)b2_ud * 499;
        u128 b2_rhs = (u128)b2_ud * 200;
        check_cond(ipow_u128(b2_lhs, 3) < 30 * ipow_u128(b2_rhs, 3), "B2 util gap");
        h = fnv1a_u64(h, b2_un);
        h = fnv1a_u64(h, b2_ud);
        printf("SUITE_B B2_1_3_1_6_0 UNSCHED=1 U=%llu/%llu\n",
               (unsigned long long)b2_un, (unsigned long long)b2_ud);
    }

    /* SUITE C */
    for (int r_pos = 1; r_pos <= 3; r_pos++) {
        int64_t c_L1 = 2000, c_L2 = 0, c_L3 = 0;
        if (r_pos == 1) {
            c_L2 = int_cbrt_floor(36000000000ULL);
            c_L3 = int_cbrt_floor(48000000000ULL);
        } else if (r_pos == 2) {
            c_L2 = int_cbrt_floor(10666666666ULL);
            c_L3 = int_cbrt_floor(48000000000ULL);
        } else {
            c_L2 = int_cbrt_floor(10666666666ULL);
            c_L3 = int_cbrt_floor(14222222222ULL);
        }
        c_L2 -= (c_L2 % 2);
        c_L3 -= (c_L3 % 2);
        int64_t L_arr[3] = {c_L1, c_L2, c_L3};
        int64_t C_arr[3] = {c_L2 - c_L1 + 1, c_L3 - c_L2 + 1, 2 * c_L1 - c_L3 + 1};
        Task c_tasks[3];
        for (int idx = 0; idx < 3; idx++) {
            int64_t lk = L_arr[idx];
            int64_t ck = C_arr[idx];
            int64_t tk = (idx + 1 == r_pos) ? ((lk * 3) / 2) : lk;
            int64_t jk = (idx + 1 == r_pos) ? (tk - lk) : 0;
            c_tasks[idx].c = ck;
            c_tasks[idx].t = tk;
            c_tasks[idx].j = jk;
        }
        check_cond(check_valid_rms_set(c_tasks, 3), "C low-s invalid RMS");
        check_cond(is_task_unschedulable_all_int(c_tasks, 2), "C low-s must miss");
        uint64_t cu = 0, cd = 1;
        total_util_frac(c_tasks, 3, &cu, &cd);
        u128 clhs = (u128)cu * 600 + (u128)cd * 1597;
        u128 crhs = (u128)cd * 600;
        check_cond(ipow_u128(clhs, 3) < 36 * ipow_u128(crhs, 3), "C low-s util gap");
        h = fnv1a_u64(h, cu);
        h = fnv1a_u64(h, cd);
        printf("SUITE_C C_n3_s1_3_r%d UNSCHED=1 U=%llu/%llu\n",
               r_pos, (unsigned long long)cu, (unsigned long long)cd);
    }

    int high_sp[2] = {3, 4};
    int high_sq[2] = {5, 5};
    for (int si = 0; si < 2; si++) {
        int64_t sp = high_sp[si], sq = high_sq[si];
        for (int r_pos = 2; r_pos <= 3; r_pos++) {
            int64_t N_sc = 500;
            int64_t T_base = sq * N_sc;
            int64_t L_r = (sq - sp) * N_sc;
            Task c_tasks[3];
            if (r_pos == 2) {
                c_tasks[0] = (Task){L_r, T_base, 0};
                c_tasks[1] = (Task){1, T_base, sp * N_sc};
                c_tasks[2] = (Task){1, T_base * 1000, 0};
            } else {
                c_tasks[0] = (Task){1, T_base - 1, 0};
                c_tasks[1] = (Task){L_r, T_base, 0};
                c_tasks[2] = (Task){1, T_base, sp * N_sc};
            }
            check_cond(check_valid_rms_set(c_tasks, 3), "C high-s invalid");
            check_cond(is_task_unschedulable_all_int(c_tasks, r_pos - 1), "C high-s must miss");
            uint64_t cu = 0, cd = 1;
            total_util_frac(c_tasks, 3, &cu, &cd);
            check_cond((u128)cu * (u128)sq * 100 < (u128)((sq - sp) * 100 + sq) * (u128)cd,
                       "C high-s util gap");
            h = fnv1a_u64(h, cu);
            h = fnv1a_u64(h, cd);
            printf("SUITE_C C_n3_s%lld_%lld_r%d UNSCHED=1 U=%llu/%llu\n",
                   (long long)sp, (long long)sq, r_pos,
                   (unsigned long long)cu, (unsigned long long)cd);
        }
    }

    /* SUITE D */
    int64_t d_sp[6] = {1, 3, 2, 3, 4, 9};
    int64_t d_sq[6] = {2, 5, 3, 4, 5, 10};
    for (int di = 0; di < 6; di++) {
        int64_t sp = d_sp[di], sq = d_sq[di];
        uint64_t b_num = 0, b_den = 1;
        if (4 * sp <= 3 * sq) {
            b_num = (uint64_t)sp;
            b_den = (uint64_t)sq;
        } else {
            b_num = (uint64_t)(2 * sp * sp - 4 * sp * sq + 3 * sq * sq);
            b_den = (uint64_t)(sq * (3 * sq - 2 * sp));
        }
        u128 bg = gcd_u128(b_num, b_den);
        b_num = (uint64_t)(b_num / bg);
        b_den = (uint64_t)(b_den / bg);

        int64_t N_d = 100;
        Task w0s[2] = {
            {(sq - sp) * N_d, sq * N_d, 0},
            {1, sq * N_d, sp * N_d}
        };
        check_cond(check_valid_rms_set(w0s, 2), "D (0,s) invalid");
        check_cond(is_task_unschedulable_all_int(w0s, 1), "D (0,s) must miss");
        uint64_t u0n = 0, u0d = 1;
        total_util_frac(w0s, 2, &u0n, &u0d);

        Task ws0[2];
        if (4 * sp <= 3 * sq) {
            ws0[0] = (Task){(sq - sp) * N_d, sq * N_d, sp * N_d};
            ws0[1] = (Task){(2 * sp - sq) * N_d + 1, sq * N_d, 0};
        } else {
            ws0[0] = (Task){(sq - sp) * N_d, sq * N_d, sp * N_d};
            ws0[1] = (Task){sp * N_d + 1, (3 * sq - 2 * sp) * N_d, 0};
        }
        check_cond(check_valid_rms_set(ws0, 2), "D (s,0) invalid");
        check_cond(is_task_unschedulable_all_int(ws0, 1), "D (s,0) must miss");
        uint64_t u1n = 0, u1d = 1;
        total_util_frac(ws0, 2, &u1n, &u1d);
        uint64_t T2_w = (uint64_t)ws0[1].t;
        check_cond((u128)u1n * (u128)b_den * (u128)T2_w ==
                   ((u128)b_num * (u128)T2_w + (u128)b_den) * (u128)u1d,
                   "D (s,0) exact gap 1/T2");

        uint64_t tested_sched = 0;
        for (int64_t mult = 1; mult <= 3; mult++) {
            int64_t T1 = sq * mult;
            int64_t J1 = sp * mult;
            int64_t L1 = T1 - J1;
            for (int64_t T2 = T1; T2 <= 3 * T1; T2++) {
                for (int64_t C1 = 1; C1 <= L1; C1++) {
                    i128 rhs_c2_num = ((i128)b_num * (i128)T1 - (i128)b_den * (i128)C1) * (i128)T2;
                    if (rhs_c2_num <= 0) continue;
                    int64_t max_c2 = (int64_t)(rhs_c2_num / ((i128)b_den * (i128)T1));
                    if (max_c2 > T2) max_c2 = T2;
                    if (max_c2 >= 1) {
                        Task cand[2] = {{C1, T1, J1}, {max_c2, T2, 0}};
                        check_cond(is_set_schedulable_exact(cand, 2), "D grid counterexample!");
                        tested_sched++;
                    }
                }
            }
        }
        h = fnv1a_u64(h, b_num);
        h = fnv1a_u64(h, b_den);
        h = fnv1a_u64(h, u0n);
        h = fnv1a_u64(h, u1n);
        h = fnv1a_u64(h, tested_sched);
        printf("SUITE_D s=%lld/%lld BOUND_S0=%llu/%llu U0S=%llu/%llu US0=%llu/%llu GRID_OK=%llu\n",
               (long long)sp, (long long)sq,
               (unsigned long long)b_num, (unsigned long long)b_den,
               (unsigned long long)u0n, (unsigned long long)u0d,
               (unsigned long long)u1n, (unsigned long long)u1d,
               (unsigned long long)tested_sched);
    }

    printf("SUMMARY A=%d A_DOM=%d B=2 C=7 D=6\n", a_pass_cnt, a_dom_cnt);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
