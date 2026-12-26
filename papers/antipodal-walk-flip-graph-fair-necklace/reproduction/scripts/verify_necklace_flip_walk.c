/*
 * verify_necklace_flip_walk.c
 * Float-free ISO C99 verifier for:
 * "An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts".
 *
 * Exhaustively verifies in pure integer bitmask arithmetic:
 *   1. All 5,454 canonical k = 2 necklaces for n in {4, 6, 8, 10, 12, 14}:
 *      100% admit an antipodal walk in G_3(N) (with per-n G_2 failure counts).
 *   2. All 2,430 canonical k = 3 necklaces for n in {6, 8, 10}:
 *      100% admit an antipodal walk in G_4(N) (with per-n G_3 failure counts).
 *   3. Explicit length-14 antipodal walk in G_5(N_1) on the k = 4, n = 20
 *      double-gadget N_1 = a^6 b^2 a^2 c^6 d^2 c^2.
 *   4. Negative control (--negative, exit code 2).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static void die(const char *msg, int code) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(code);
}

static int popcnt32(uint32_t x) {
    int c = 0;
    while (x) { x &= x - 1; c++; }
    return c;
}

static int cuts_mask(uint32_t m, int n) {
    uint32_t x = (m ^ (m >> 1)) & (((uint32_t)1 << (n - 1)) - 1);
    return popcnt32(x);
}

static uint8_t in_verts[16384];
static uint8_t vis[16384];
static uint32_t vlist[16384];
static uint32_t queue_buf[16384];

static int has_antipodal_walk(const int *neck, int n, int k, int r) {
    int col_idx[3][14];
    int col_len[3] = {0, 0, 0};
    for (int i = 0; i < n; i++) col_idx[neck[i]][col_len[neck[i]]++] = i;

    int nv = 0;
    uint32_t full = ((uint32_t)1 << n) - 1;

    int half0 = col_len[0] / 2, half1 = col_len[1] / 2, half2 = (k == 3) ? col_len[2] / 2 : 0;
    int lim0 = 1 << col_len[0], lim1 = 1 << col_len[1], lim2 = (k == 3) ? (1 << col_len[2]) : 1;

    uint32_t sub0[3432], sub1[3432], sub2[252];
    int ns0 = 0, ns1 = 0, ns2 = 0;
    for (int m = 0; m < lim0; m++) {
        if (popcnt32((uint32_t)m) == half0) {
            uint32_t bits = 0;
            for (int j = 0; j < col_len[0]; j++) if ((m >> j) & 1) bits |= ((uint32_t)1 << col_idx[0][j]);
            sub0[ns0++] = bits;
        }
    }
    for (int m = 0; m < lim1; m++) {
        if (popcnt32((uint32_t)m) == half1) {
            uint32_t bits = 0;
            for (int j = 0; j < col_len[1]; j++) if ((m >> j) & 1) bits |= ((uint32_t)1 << col_idx[1][j]);
            sub1[ns1++] = bits;
        }
    }
    if (k == 3) {
        for (int m = 0; m < lim2; m++) {
            if (popcnt32((uint32_t)m) == half2) {
                uint32_t bits = 0;
                for (int j = 0; j < col_len[2]; j++) if ((m >> j) & 1) bits |= ((uint32_t)1 << col_idx[2][j]);
                sub2[ns2++] = bits;
            }
        }
    } else {
        sub2[0] = 0; ns2 = 1;
    }

    for (int a = 0; a < ns0; a++) {
        uint32_t ma = sub0[a];
        for (int b = 0; b < ns1; b++) {
            uint32_t mab = ma | sub1[b];
            for (int c = 0; c < ns2; c++) {
                uint32_t m = mab | sub2[c];
                if (cuts_mask(m, n) <= r) {
                    in_verts[m] = 1;
                    vlist[nv++] = m;
                }
            }
        }
    }

    int found = 0;
    for (int vi = 0; vi < nv && !found; vi++) {
        uint32_t start = vlist[vi];
        if (vis[start]) continue;
        uint32_t target = start ^ full;
        int qh = 0, qt = 0;
        queue_buf[qt++] = start;
        vis[start] = 1;
        while (qh < qt) {
            uint32_t u = queue_buf[qh++];
            if (u == target) { found = 1; break; }
            for (int c = 0; c < k; c++) {
                int len = col_len[c];
                for (int ii = 0; ii < len; ii++) {
                    int idx_i = col_idx[c][ii];
                    if (!((u >> idx_i) & 1)) continue;
                    uint32_t ui = u ^ ((uint32_t)1 << idx_i);
                    for (int jj = 0; jj < len; jj++) {
                        int idx_j = col_idx[c][jj];
                        if ((u >> idx_j) & 1) continue;
                        uint32_t v = ui ^ ((uint32_t)1 << idx_j);
                        if (in_verts[v] && !vis[v]) {
                            vis[v] = 1;
                            queue_buf[qt++] = v;
                        }
                    }
                }
            }
        }
    }

    for (int vi = 0; vi < nv; vi++) {
        in_verts[vlist[vi]] = 0;
        vis[vlist[vi]] = 0;
    }
    return found;
}

int main(int argc, char **argv) {
    int neg = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) neg = 1;
    }

    if (neg) {
        const int n0[10] = {0,0,0,0,0,0,1,1,0,0};
        if (!has_antipodal_walk(n0, 10, 2, 2)) {
            printf("NEGATIVE_CONTROL: PASS (G_2(N_0) has no antipodal walk; expected exit 2)\n");
            return 2;
        }
        die("negative control failed to trigger", 1);
    }

    int tot2 = 0, ok2 = 0, fail_g2 = 0;
    int neck[20];
    for (int n = 4; n <= 14; n += 2) {
        int tn = 0, fn = 0;
        int lim = 1 << (n - 1);
        for (int mask = 0; mask < lim; mask++) {
            uint32_t full_col0 = 1u | ((uint32_t)mask << 1);
            int c0 = popcnt32(full_col0);
            if (c0 < 2 || c0 == n || (c0 & 1)) continue;
            for (int i = 0; i < n; i++) neck[i] = ((full_col0 >> i) & 1) ? 0 : 1;
            tn++; tot2++;
            if (!has_antipodal_walk(neck, n, 2, 3)) die("k=2 counterexample in G_3", 1);
            ok2++;
            if (!has_antipodal_walk(neck, n, 2, 2)) { fn++; fail_g2++; }
        }
        printf("C99_K2_N%02d: G3=%d/%d G2_fail=%d/%d\n", n, tn, tn, fn, tn);
    }
    if (tot2 != 5454 || ok2 != 5454) die("k=2 count mismatch", 1);
    printf("C99_K2_TOTAL: G3=%d/%d G2_fail=%d/%d PASS\n", ok2, tot2, fail_g2, tot2);

    int tot3 = 0, ok3 = 0, fail_g3 = 0;
    for (int n = 6; n <= 10; n += 2) {
        int tn = 0, fn = 0;
        int p3 = 1;
        for (int i = 0; i < n - 1; i++) p3 *= 3;
        for (int code = 0; code < p3; code++) {
            neck[0] = 0;
            int tmp = code, cnt[3] = {1, 0, 0}, first_nz = -1;
            for (int i = 1; i < n; i++) {
                int c = tmp % 3; tmp /= 3;
                neck[i] = c;
                cnt[c]++;
                if (c != 0 && first_nz < 0) first_nz = c;
            }
            if (first_nz != 1) continue;
            if (cnt[0] < 2 || cnt[1] < 2 || cnt[2] < 2) continue;
            if ((cnt[0] & 1) || (cnt[1] & 1) || (cnt[2] & 1)) continue;
            tn++; tot3++;
            if (!has_antipodal_walk(neck, n, 3, 4)) die("k=3 counterexample in G_4", 1);
            ok3++;
            if (!has_antipodal_walk(neck, n, 3, 3)) { fn++; fail_g3++; }
        }
        printf("C99_K3_N%02d: G4=%d/%d G3_fail=%d/%d\n", n, tn, tn, fn, tn);
    }
    if (tot3 != 2430 || ok3 != 2430) die("k=3 count mismatch", 1);
    printf("C99_K3_TOTAL: G4=%d/%d G3_fail=%d/%d PASS\n", ok3, tot3, fail_g3, tot3);

    const uint32_t w0[8] = {899, 391, 143, 79, 103, 115, 121, 124};
    uint32_t w1[15];
    for (int i = 0; i < 8; i++) w1[i] = w0[i] | (124u << 10);
    for (int i = 1; i < 8; i++) w1[7 + i] = 124u | ((1023u ^ w0[i]) << 10);
    const int n1[20] = {0,0,0,0,0,0,1,1,0,0, 2,2,2,2,2,2,3,3,2,2};
    if ((w1[0] ^ (((uint32_t)1 << 20) - 1)) != w1[14]) die("N1 endpoints not complements", 1);
    for (int s = 0; s < 15; s++) {
        if (cuts_mask(w1[s], 20) > 5) die("N1 cut bound exceeded", 1);
        int cc[4] = {0, 0, 0, 0};
        for (int i = 0; i < 20; i++) if ((w1[s] >> i) & 1) cc[n1[i]]++;
        if (cc[0] != 4 || cc[1] != 1 || cc[2] != 4 || cc[3] != 1) die("N1 not fair", 1);
        if (s > 0) {
            uint32_t d = w1[s] ^ w1[s - 1];
            if (popcnt32(d) != 2) die("N1 not 2-bead flip", 1);
            int b0 = -1, b1 = -1;
            for (int i = 0; i < 20; i++) if ((d >> i) & 1) { if (b0 < 0) b0 = i; else b1 = i; }
            if (n1[b0] != n1[b1]) die("N1 cross-colour flip", 1);
        }
    }
    printf("C99_N1_DOUBLE_GADGET: k=4 n=20 len=14 in G_5(N_1) PASS\n");
    printf("OVERALL: PASS\n");
    return 0;
}
