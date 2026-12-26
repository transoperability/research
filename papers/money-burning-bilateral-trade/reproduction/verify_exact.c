/*
 * Exact Integer ISO C99 Verifier: Money Burning in Bilateral Trade
 * Babaioff, Nisan, & Shaulker (arXiv:2611.05505v1):
 *   R_TU^indep = sup_{F_S, F_B} TU_WBB-DSIC / TU_SBB-DSIC >= 4/3.
 *
 * Strictly float-free (0 float, 0 double, 0 long double, 0 math.h).
 * Uses exact 64-bit / 128-bit integer arithmetic.
 * Build: gcc -std=c99 -O2 -Wall -Wextra -Werror -o verify_exact verify_exact.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef __int128 i128;

typedef struct {
    i128 x;
    i128 pb;
    i128 ps;
} Outcome;

static void fail_exit(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static Outcome mech_scaled(i128 n, i128 s, i128 b) {
    i128 g1 = n * n;
    i128 g2 = g1 + 1;
    i128 g3 = g1 + n;
    Outcome out = {0, 0, 0};
    if (s <= g1) {
        if (b < g1) {
            return out;
        }
        if (b < g3) {
            out.x = n - 1;
            out.pb = (n - 1) * g1;
            out.ps = (n - 1) * g1;
            return out;
        }
        out.x = n;
        out.pb = n * g2;
        out.ps = n * g2;
        return out;
    }
    if (s <= g2) {
        if (b < g3) {
            return out;
        }
        out.x = n;
        out.pb = n * g3;
        out.ps = n * g2;
        return out;
    }
    return out;
}

static long check_dsic_ir_wbb(i128 n) {
    i128 g1 = n * n;
    i128 g2 = g1 + 1;
    i128 g3 = g1 + n;
    i128 b2 = g1 * g1 * g1;

    i128 s_grid[8] = {0, 1, g1 - 1, g1, g2, g2 + 1, g3, b2};
    i128 b_grid[9] = {0, 1, g1 - 1, g1, g2, g3 - 1, g3, g3 + 1, b2};

    long checks = 0;
    for (int i = 0; i < 8; i++) {
        for (int j = 0; j < 9; j++) {
            i128 s = s_grid[i];
            i128 b = b_grid[j];
            Outcome o = mech_scaled(n, s, b);
            if (o.x < 0 || o.x > n) {
                fail_exit("Allocation out of bounds");
            }
            if (o.pb < o.ps) {
                fail_exit("Ex-post WBB violated");
            }
            i128 u_b = b * o.x - o.pb;
            i128 u_s = o.ps - s * o.x;
            if (u_b < 0 || u_s < 0) {
                fail_exit("Ex-post IR violated");
            }
            for (int jr = 0; jr < 9; jr++) {
                Outcome orp = mech_scaled(n, s, b_grid[jr]);
                if (b * orp.x - orp.pb > u_b) {
                    fail_exit("Buyer DSIC violated");
                }
                checks++;
            }
            for (int ir = 0; ir < 8; ir++) {
                Outcome orp = mech_scaled(n, s_grid[ir], b);
                if (orp.ps - s * orp.x > u_s) {
                    fail_exit("Seller DSIC violated");
                }
                checks++;
            }
        }
    }
    return checks;
}

static i128 tu_wbb_scaled(i128 n) {
    i128 g1 = n * n;
    i128 g2 = g1 + 1;
    i128 n4 = g1 * g1;
    i128 b2 = n4 * g1;
    i128 ss[4] = {0, 0, g2, g2};
    i128 bs[4] = {g1, b2, g1, b2};
    i128 ws[4] = {n4 - 1, 1, n4 - 1, 1};
    i128 total = 0;
    for (int k = 0; k < 4; k++) {
        Outcome o = mech_scaled(n, ss[k], bs[k]);
        i128 tu_n = n * ss[k] + (bs[k] - ss[k]) * o.x - (o.pb - o.ps);
        total += ws[k] * tu_n;
    }
    return total;
}

static i128 tu_posted_scaled(i128 n, i128 price) {
    i128 g1 = n * n;
    i128 g2 = g1 + 1;
    i128 n4 = g1 * g1;
    i128 b2 = n4 * g1;
    i128 ss[4] = {0, 0, g2, g2};
    i128 bs[4] = {g1, b2, g1, b2};
    i128 ws[4] = {n4 - 1, 1, n4 - 1, 1};
    i128 total = 0;
    for (int k = 0; k < 4; k++) {
        if (ss[k] <= price && price <= bs[k]) {
            total += ws[k] * (n * bs[k]);
        } else {
            total += ws[k] * (n * ss[k]);
        }
    }
    return total;
}

static i128 tu_sbb_opt_scaled(i128 n) {
    i128 g1 = n * n;
    i128 g2 = g1 + 1;
    i128 b2 = g1 * g1 * g1;
    i128 cands[6] = {-1, 0, g1, g2, b2, b2 + 1};
    i128 best = -1;
    for (int i = 0; i < 6; i++) {
        i128 v = tu_posted_scaled(n, cands[i]);
        if (v > best) {
            best = v;
        }
    }
    return best;
}

int main(int argc, char **argv) {
    int tamper = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) {
            tamper = 1;
        }
    }

    int ns[4] = {2, 10, 100, 1002};
    long total_checks = 0;
    printf("EXACT INTEGER ISO C99 VERIFIER: MONEY BURNING IN BILATERAL TRADE\n");
    for (int i = 0; i < 4; i++) {
        i128 n = ns[i];
        long c = check_dsic_ir_wbb(n);
        total_checks += c;
        i128 w_dir = tu_wbb_scaled(n);
        i128 s_dir = tu_sbb_opt_scaled(n);
        i128 n3 = n * n * n;
        i128 n5 = n3 * n * n;
        i128 n6 = n5 * n;
        i128 n7 = n6 * n;
        i128 w_poly = 4 * n7 - n6 + n5 - 2 * n3;
        i128 s_poly = 3 * n7 + n5 - n3;

        if (tamper && ns[i] == 1002) {
            if (3 * w_poly >= 4 * s_poly) {
                fail_exit("Tamper unexpectedly passed");
            }
            fail_exit("NEGATIVE_TEST_TRIGGERED: 3*W(1002) < 4*S(1002)");
        }

        if (w_dir != w_poly || s_dir != s_poly) {
            fail_exit("Direct vs polynomial mismatch");
        }
        if (4 * s_poly - 3 * w_poly != 3 * n6 + n5 + 2 * n3) {
            fail_exit("Exact gap identity failed");
        }
        if (6 * n * w_poly <= (8 * n - 3) * s_poly) {
            fail_exit("Universal 4/3 - 1/(2N) bound failed");
        }
        if (ns[i] == 1002 && 1000 * w_poly <= 1333 * s_poly) {
            fail_exit("N=1002 > 1333/1000 witness failed");
        }
        printf("N=%d | DSIC_IR_WBB_CHECKS=%ld | PASS\n", ns[i], c);
    }
    printf("MILESTONE_N1002: W(1002)/S(1002) > 1333/1000 PASS\n");
    printf("TOTAL_DSIC_IR_WBB_CHECKS: %ld\n", total_checks);
    printf("STATUS: PASS_ALL\n");
    return 0;
}
