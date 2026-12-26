#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <chrono>
#include <iomanip>

using u8 = uint8_t;
using u16 = uint16_t;
using u32 = uint32_t;
using u64 = uint64_t;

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

static u8 DH[256][256];
static u8 DH_T[256][256];

static void solve_2to3_pattern(int r1, int r2) {
    auto t0 = std::chrono::steady_clock::now();
    // Fix zero output row = 3.
    // M[3][r1]*y1 ^ M[3][r2]*y2 = 0 => let y1 = y, y2 = (M[3][r1] / M[3][r2]) * y
    u8 c0 = 1;
    u8 c1 = gf_mul(M_MAT[3][r1], gf_inv(M_MAT[3][r2]));
    u8 zc[3];
    for (int i = 0; i < 3; ++i) {
        zc[i] = u8(gf_mul(M_MAT[i][r1], c0) ^ gf_mul(M_MAT[i][r2], c1));
    }
    // Verify z_3 == 0
    if ((gf_mul(M_MAT[3][r1], c0) ^ gf_mul(M_MAT[3][r2], c1)) != 0) {
        std::cerr << "ERROR: z3 != 0\n";
        return;
    }

    u8 m0[256], m1[256], mz0[256], mz1[256], mz2[256];
    for (int y = 0; y < 256; ++y) {
        m0[y] = gf_mul(c0, u8(y));
        m1[y] = gf_mul(c1, u8(y));
        mz0[y] = gf_mul(zc[0], u8(y));
        mz1[y] = gf_mul(zc[1], u8(y));
        mz2[y] = gf_mul(zc[2], u8(y));
    }

    // Active (y, DH[a0][m0[y]]) for each a0
    std::vector<std::pair<u8, u8>> act_a0[256];
    for (int a0 = 1; a0 < 256; ++a0)
        for (int y = 1; y < 256; ++y)
            if (DH[a0][m0[y]]) act_a0[a0].push_back({u8(y), DH[a0][m0[y]]});

    // Active (b2, DH[mz2[y]][b2]) for each y
    std::vector<std::pair<u8, u8>> act_y_b2[256];
    for (int y = 1; y < 256; ++y)
        for (int b2 = 1; b2 < 256; ++b2)
            if (DH[mz2[y]][b2]) act_y_b2[y].push_back({u8(b2), DH[mz2[y]][b2]});

    // Warm start: check a0=1..255 with b0=b1=b2=1..255? No, just start at 0 (fast enough with tight pruning!).
    // Even better: warm start with a0=0x01..0x04 to get best_num >= 60 immediately? No, 0 is fast, let's check!
    u32 best_num = 0;
    u8 ba0 = 0, ba1 = 0, bb0 = 0, bb1 = 0, bb2 = 0;
    u8 y_list[128], w_list[128];
    u16 score_b2[256];

    for (int a0 = 1; a0 < 256; ++a0) {
        for (int a1 = 1; a1 < 256; ++a1) {
            u8 y0_list[128], w0_list[128];
            int n0 = 0;
            for (auto& pr : act_a0[a0]) {
                u8 y = pr.first;
                u8 d1 = DH[a1][m1[y]];
                if (d1) {
                    y0_list[n0] = y;
                    w0_list[n0] = u8(pr.second * d1);
                    n0++;
                }
            }
            for (int b0 = 1; b0 < 256; ++b0) {
                int cnt = 0;
                u32 sum_w = 0;
                for (int i = 0; i < n0; ++i) {
                    u8 y = y0_list[i];
                    u8 d2 = DH[mz0[y]][b0];
                    if (d2) {
                        u8 w = u8(w0_list[i] * d2);
                        y_list[cnt] = y;
                        w_list[cnt] = w;
                        sum_w += w;
                        cnt++;
                    }
                }
                if (4 * sum_w <= best_num) continue;
                for (int b1 = 1; b1 < 256; ++b1) {
                    u32 s1 = 0;
                    for (int i = 0; i < cnt; ++i) {
                        s1 += u32(w_list[i]) * u32(DH[mz1[y_list[i]]][b1]);
                    }
                    if (2 * s1 <= best_num) continue;
                    std::fill(score_b2, score_b2 + 256, 0);
                    for (int i = 0; i < cnt; ++i) {
                        u32 wb1 = u32(w_list[i]) * u32(DH[mz1[y_list[i]]][b1]);
                        if (!wb1) continue;
                        for (auto& pr2 : act_y_b2[y_list[i]]) {
                            score_b2[pr2.first] += u16(wb1 * pr2.second);
                        }
                    }
                    for (int b2 = 1; b2 < 256; ++b2) {
                        if (score_b2[b2] > best_num) {
                            best_num = score_b2[b2];
                            ba0 = u8(a0); ba1 = u8(a1);
                            bb0 = u8(b0); bb1 = u8(b1); bb2 = u8(b2);
                        }
                    }
                }
            }
        }
    }

    auto t1 = std::chrono::steady_clock::now();
    double secs = std::chrono::duration<double>(t1 - t0).count();
    std::cout << "EXACT 2->3 pattern in=(" << r1 << "," << r2 << "), out_zero=3 "
              << "[coeffs y:(" << int(c0) << "," << int(c1) << ") -> z:("
              << int(zc[0]) << "," << int(zc[1]) << "," << int(zc[2]) << ")]: "
              << "best_num=" << best_num << " * 2^(-35)";
    if (best_num % 2 == 0) std::cout << " = " << (best_num / 2) << " * 2^(-34)";
    std::cout << " witness (0x" << std::hex << int(ba0) << ",0x" << int(ba1)
              << ")->(0x" << int(bb0) << ",0x" << int(bb1) << ",0x" << int(bb2) << ")"
              << std::dec << " time=" << std::fixed << std::setprecision(2) << secs << "s\n" << std::flush;
}

int main(int argc, char** argv) {
    u8 S[256];
    for (int x = 0; x < 256; ++x) S[x] = aes_sbox_eval(u8(x));
    for (int a = 1; a < 256; ++a) {
        u8 row[256] = {0};
        for (int x = 0; x < 256; ++x) row[S[x] ^ S[x ^ a]]++;
        for (int b = 1; b < 256; ++b) {
            DH[a][b] = row[b] >> 1;
            DH_T[b][a] = row[b] >> 1;
        }
    }
    int which = (argc >= 2) ? std::stoi(argv[1]) : 0;
    int pairs[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
    if (which >= 0 && which < 6) {
        solve_2to3_pattern(pairs[which][0], pairs[which][1]);
    } else {
        for (int k = 0; k < 6; ++k) solve_2to3_pattern(pairs[k][0], pairs[k][1]);
    }
    return 0;
}
