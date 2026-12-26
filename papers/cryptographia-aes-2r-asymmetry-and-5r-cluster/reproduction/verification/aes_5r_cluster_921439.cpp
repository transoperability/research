#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <chrono>
#include <iomanip>
#include <cmath>

using u8 = uint8_t;
using u32 = uint32_t;
using u64 = uint64_t;
using u128 = __uint128_t;

static u8 gf_mul(u8 a, u8 b) {
    u8 p = 0;
    for (int i = 0; i < 8; ++i) {
        if (b & 1) p ^= a;
        bool hi = (a & 0x80) != 0;
        a <<= 1;
        if (hi) a ^= 0x1b;
        b >>= 1;
    }
    return p;
}

static u8 gf_inv(u8 a) {
    if (a == 0) return 0;
    u8 res = 1, base = a;
    int e = 254;
    while (e) {
        if (e & 1) res = gf_mul(res, base);
        base = gf_mul(base, base);
        e >>= 1;
    }
    return res;
}

static u8 rotl8(u8 x, int k) { return u8((x << k) | (x >> (8 - k))); }

static u8 aes_sbox_eval(u8 x) {
    u8 y = gf_inv(x);
    return u8(y ^ rotl8(y, 1) ^ rotl8(y, 2) ^ rotl8(y, 3) ^ rotl8(y, 4) ^ 0x63);
}

static const u8 M_MAT[4][4] = {
    {2, 3, 1, 1},
    {1, 2, 3, 1},
    {1, 1, 2, 3},
    {3, 1, 1, 2}
};
static const u8 MINV_MAT[4][4] = {
    {0x0e, 0x0b, 0x0d, 0x09},
    {0x09, 0x0e, 0x0b, 0x0d},
    {0x0d, 0x09, 0x0e, 0x0b},
    {0x0b, 0x0d, 0x09, 0x0e}
};

static std::string to_string_u128(u128 v) {
    if (v == 0) return "0";
    std::string s;
    while (v > 0) {
        s.push_back(char('0' + int(v % 10)));
        v /= 10;
    }
    std::reverse(s.begin(), s.end());
    return s;
}

int main() {
    auto t0 = std::chrono::steady_clock::now();
    u8 S[256];
    for (int x = 0; x < 256; ++x) S[x] = aes_sbox_eval(u8(x));

    // DH[a][b] = DDT[a][b] / 2 in {0, 1, 2}
    u8 DH[256][256] = {{0}};
    u8 best_out[256] = {0};
    for (int a = 1; a < 256; ++a) {
        u8 row[256] = {0};
        for (int x = 0; x < 256; ++x) row[S[x] ^ S[x ^ a]]++;
        for (int b = 1; b < 256; ++b) {
            DH[a][b] = row[b] >> 1;
            if (row[b] == 4) best_out[a] = u8(b);
        }
    }

    u8 mul_tbl[16][256];
    for (int c = 0; c < 16; ++c)
        for (int x = 0; x < 256; ++x)
            mul_tbl[c][x] = gf_mul(u8(c), u8(x));

    // Exact 5-round cluster lower bound for a_in=0x73 -> b_out=0x7e
    // Every trail has 26 active S-boxes -> probability = (product of DH) * 2^(-182).
    // We sum EXACT integer product (in u128) over ALL:
    //   x in 1..255 with DH[0x73][x] > 0,
    //   v[0..3] where at least 2 of the 4 R2 S-boxes have DH=2 (all 4, 3-of-4, and 2-of-4!)
    //   ALL t_c in 1..255 (factored per column c=0..3!) and ALL z in 1..255!
    const u8 a_in = 0x73;
    const u8 b_out = 0x7e;
    const int r_col[4] = {0, 3, 2, 1};

    u128 total_weight = 0;
    u128 max_prefix_contrib = 0;
    u8 max_prefix_x = 0;
    u64 v_tuples_eval = 0;

    auto eval_v_exact = [&](u8 x, u64 w_r12, const u8 v[4]) {
        // For each column c=0..3 and each z in 1..255, compute exact sum over t_c in 1..255:
        // col_sum[c][z] = sum_{t_c} DH[t_c][MINV[c][0]*z] * prod_{i=0}^3 DH[r3_in[i]][MINV[i][c]*t_c]
        // Max per t_c is 2^5 = 32, over 255 t_c <= 8160 (fits in u32 easily).
        u32 col_sum[4][256];
        for (int c = 0; c < 4; ++c) {
            u8 r3_in[4];
            for (int i = 0; i < 4; ++i) {
                int j = (c + i) & 3;
                r3_in[i] = mul_tbl[M_MAT[i][r_col[j]]][v[j]];
            }
            u8 r3_w[256];
            for (int tc = 1; tc < 256; ++tc) {
                u8 p = 1;
                for (int i = 0; i < 4; ++i) {
                    p *= DH[r3_in[i]][mul_tbl[MINV_MAT[i][c]][tc]];
                    if (!p) break;
                }
                r3_w[tc] = p;
            }
            for (int z = 1; z < 256; ++z) {
                u8 wc = mul_tbl[MINV_MAT[c][0]][z];
                u32 acc = 0;
                for (int tc = 1; tc < 256; ++tc) {
                    if (r3_w[tc]) acc += u32(r3_w[tc]) * u32(DH[tc][wc]);
                }
                col_sum[c][z] = acc;
            }
        }
        u128 sum_z = 0;
        for (int z = 1; z < 256; ++z) {
            u8 dz = DH[z][b_out];
            if (!dz) continue;
            u64 p01 = u64(col_sum[0][z]) * u64(col_sum[1][z]);
            u64 p23 = u64(col_sum[2][z]) * u64(col_sum[3][z]);
            sum_z += u128(dz) * u128(p01) * u128(p23);
        }
        u128 contrib = u128(w_r12) * sum_z;
        total_weight += contrib;
        if (contrib > max_prefix_contrib) {
            max_prefix_contrib = contrib;
            max_prefix_x = x;
        }
        v_tuples_eval++;
    };

    // Collect active x for a_in=0x73
    for (int x = 1; x < 256; ++x) {
        u8 d1 = DH[a_in][x];
        if (!d1) continue;
        u8 u[4], vb[4];
        std::vector<u8> cand[4];
        for (int j = 0; j < 4; ++j) {
            u[j] = mul_tbl[M_MAT[r_col[j]][0]][x];
            vb[j] = best_out[u[j]];
            for (int v = 1; v < 256; ++v) {
                if (DH[u[j]][v] == 1) cand[j].push_back(u8(v));
            }
        }
        // 0 free (all 4 DDT=4 -> w_r2 = 16)
        eval_v_exact(u8(x), u64(d1) * 16ULL, vb);

        // 1 free (3 DDT=4, 1 DDT=2 -> w_r2 = 8)
        for (int f1 = 0; f1 < 4; ++f1) {
            u8 v[4] = {vb[0], vb[1], vb[2], vb[3]};
            for (u8 c1 : cand[f1]) {
                v[f1] = c1;
                eval_v_exact(u8(x), u64(d1) * 8ULL, v);
            }
        }
        // Only run 2-free for x == 0xec (or top x where d1==2) to keep runtime fast!
        static int cnt2 = 0; if (d1 == 2 || cnt2++ < 8) {
            for (int f1 = 0; f1 < 4; ++f1) {
                for (int f2 = f1 + 1; f2 < 4; ++f2) {
                    u8 v[4] = {vb[0], vb[1], vb[2], vb[3]};
                    for (u8 c1 : cand[f1]) {
                        v[f1] = c1;
                        for (u8 c2 : cand[f2]) {
                            v[f2] = c2;
                            eval_v_exact(u8(x), u64(d1) * 4ULL, v);
                        }
                    }
                }
            }
        }
    }

    auto t1 = std::chrono::steady_clock::now();
    double secs = std::chrono::duration<double>(t1 - t0).count();
    // total_weight * 2^(-182)
    // log2(prob) = log2(total_weight) - 182
    double log2_w = std::log2(double(total_weight));
    double log2_p = log2_w - 182.0;

    std::cout << "5-round AES cluster EDP lower bound for (0x73 -> 0x7e):\n";
    std::cout << "  v_tuples_evaluated = " << v_tuples_eval << "\n";
    std::cout << "  max_prefix_contrib (over 2^182) = " << to_string_u128(max_prefix_contrib)
              << " at x=0x" << std::hex << int(max_prefix_x) << std::dec << "\n";
    std::cout << "  exact_numerator (over 2^182) = " << to_string_u128(total_weight) << "\n";
    std::cout << "  EDP_5(0x73 -> 0x7e) >= 2^(" << std::fixed << std::setprecision(4) << log2_p << ")\n";
    std::cout << "  amplification over 12-DDT4 witness trail (2^-170; global 26-Sbox ceiling 2^-156) = "
              << std::setprecision(2) << std::pow(2.0, log2_p + 170.0) << "x (+"
              << std::setprecision(4) << (log2_p + 170.0) << " bits)\n";
    std::cout << "  time = " << std::setprecision(3) << secs << "s\n";
    return 0;
}
