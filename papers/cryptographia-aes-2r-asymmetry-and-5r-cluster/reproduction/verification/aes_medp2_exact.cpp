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

// Standard AES S-box over GF(2^8) with poly x^8+x^4+x^3+x+1 (0x11b)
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
    // a^254
    u8 res = 1, base = a;
    int e = 254;
    while (e) {
        if (e & 1) res = gf_mul(res, base);
        base = gf_mul(base, base);
        e >>= 1;
    }
    return res;
}

static u8 rotl8(u8 x, int k) {
    return u8((x << k) | (x >> (8 - k)));
}

static u8 aes_sbox_eval(u8 x) {
    u8 y = gf_inv(x);
    return u8(y ^ rotl8(y, 1) ^ rotl8(y, 2) ^ rotl8(y, 3) ^ rotl8(y, 4) ^ 0x63);
}

int main() {
    auto t0 = std::chrono::steady_clock::now();
    u8 S[256];
    for (int x = 0; x < 256; ++x) S[x] = aes_sbox_eval(u8(x));

    // Sanity check known AES S-box entries
    if (S[0x00] != 0x63 || S[0x01] != 0x7c || S[0x53] != 0xed || S[0xff] != 0x16) {
        std::cerr << "ERROR: AES S-box mismatch\n";
        return 1;
    }

    // Build exact DDT[a][b] = #{x : S[x] ^ S[x^a] == b}
    u8 DDT[256][256] = {{0}};
    for (int a = 0; a < 256; ++a) {
        for (int x = 0; x < 256; ++x) {
            DDT[a][S[x] ^ S[x ^ a]]++;
        }
    }

    // Precompute scaled DDT_half[a][b] = DDT[a][b] / 2 in {0, 1, 2} for a != 0
    u8 DH[256][256] = {{0}};
    for (int a = 1; a < 256; ++a) {
        for (int b = 1; b < 256; ++b) {
            DH[a][b] = DDT[a][b] >> 1;
        }
    }

    // Exact maximum of 2-round 1-active-input-byte -> 4-active-output-bytes EDP:
    // EDP_2(a0 -> (b0,b1,b2,b3)) = 2^{-35} * sum_{y} DH[a0][y] * DH[2y][b0] * DH[y][b1] * DH[y][b2] * DH[3y][b3]
    // Notice we want max over a0, b0, b1, b2, b3 in 1..255.
    // For fixed (a0, b0, b3), collect active y with w = DH[a0][y]*DH[2y][b0]*DH[3y][b3] > 0 (avg ~32 values of y!).
    // Then for each such y, we need max_{b1, b2} sum_y w(y) * DH[y][b1] * DH[y][b2]!
    // Even faster: for fixed (a0, b0, b3), compute upper bound U = 4 * sum_y w(y).
    // If U <= best, PRUNE IMMEDIATELY!
    // Otherwise compute exact max over (b1, b2) in 1..255 using a 256-entry inner loop (or outer b1 with upper bound 2*sum w*DH[y][b1]).

    u8 mul2[256], mul3[256];
    for (int y = 0; y < 256; ++y) {
        mul2[y] = gf_mul(2, u8(y));
        mul3[y] = gf_mul(3, u8(y));
    }

    u32 best_num = 0; // numerator over 2^35 (so 53 * 2^-34 = 106 * 2^-35)
    u8 best_a0 = 0, best_b0 = 0, best_b1 = 0, best_b2 = 0, best_b3 = 0;
    u64 pruned_outer = 0, evaluated_outer = 0;

    // Precompute for each a0 the list of active (y, dh_a0_y)
    std::vector<std::pair<u8, u8>> active_a0[256];
    for (int a0 = 1; a0 < 256; ++a0) {
        for (int y = 1; y < 256; ++y) {
            if (DH[a0][y]) active_a0[a0].push_back({u8(y), DH[a0][y]});
        }
    }

    // For fast inner loop: for each y, list of (b, DH[y][b])
    std::vector<std::pair<u8, u8>> active_y[256];
    for (int y = 1; y < 256; ++y) {
        for (int b = 1; b < 256; ++b) {
            if (DH[y][b]) active_y[y].push_back({u8(b), DH[y][b]});
        }
    }

    u8 y_list[128];
    u8 w_list[128];
    u16 score_b2[256];

    // Quick warm start: check b1 == b2 first? No, just run directly with pruning!
    // Actually warm-start best_num from a0=1..255 with b1=b2 to get instant strong bound!
    for (int a0 = 1; a0 < 256; ++a0) {
        for (int b0 = 1; b0 < 256; ++b0) {
            // Filter y by DH[2y][b0] > 0
            u8 y0_list[128], w0_list[128];
            int n0 = 0;
            for (auto& pr : active_a0[a0]) {
                u8 y = pr.first;
                u8 d0 = DH[mul2[y]][b0];
                if (d0) {
                    y0_list[n0] = y;
                    w0_list[n0] = u8(pr.second * d0);
                    n0++;
                }
            }
            for (int b3 = 1; b3 < 256; ++b3) {
                int cnt = 0;
                u32 sum_w = 0;
                for (int i = 0; i < n0; ++i) {
                    u8 y = y0_list[i];
                    u8 d3 = DH[mul3[y]][b3];
                    if (d3) {
                        u8 w = u8(w0_list[i] * d3);
                        y_list[cnt] = y;
                        w_list[cnt] = w;
                        sum_w += w;
                        cnt++;
                    }
                }
                // Tight upper bound on max_{b1,b2} sum_i w_i * DH[y_i][b1] * DH[y_i][b2]:
                // For any fixed b1, DH[y_i][b1] <= 2, and DH[y_i][b2] <= 2.
                // Even tighter: for each y_i, only ONE b has DH[y_i][b] == 2, all others <= 1!
                // Wait: safe upper bound is 4 * sum_w (or better: if sum_w + 3*max_w <= best_num? No, 4*sum_w is always safe!)
                // Actually: for a fixed b1, at most ONE y_i can have DH[y_i][b1] == 2? No, multiple y_i can map to the same b1 with DH=2?
                // Wait: DDT[y][b1] == 4 happens for at most 1 y per b1 because S^{-1} is also APN-like (4-uniform)!
                // Wait: let's just use completely elementary safe upper bound: 4 * sum_w? Wait: if sum_w ~ 35, 4*35 = 140 > 106.
                // Even better: for each b1, compute s1 = sum_i w_i * DH[y_i][b1]; max possible over b2 is <= 2 * s1 (actually s1 + max_i w_i*DH[y_i][b1] since at most one y_i has DH[y_i][b2]=2? Let's verify!).
                // Let's use 100% safe bound 2 * s1 first!
                if (4 * sum_w <= best_num) {
                    pruned_outer++;
                    continue;
                }
                evaluated_outer++;
                for (int b1 = 1; b1 < 256; ++b1) {
                    u32 s1 = 0;
                    for (int i = 0; i < cnt; ++i) {
                        s1 += u32(w_list[i]) * u32(DH[y_list[i]][b1]);
                    }
                    if (2 * s1 <= best_num) continue;
                    // Accumulate exact score for all b2 in 1..255
                    std::fill(score_b2, score_b2 + 256, 0);
                    for (int i = 0; i < cnt; ++i) {
                        u32 wb1 = u32(w_list[i]) * u32(DH[y_list[i]][b1]);
                        if (!wb1) continue;
                        for (auto& pr2 : active_y[y_list[i]]) {
                            score_b2[pr2.first] += u16(wb1 * pr2.second);
                        }
                    }
                    for (int b2 = b1; b2 < 256; ++b2) {
                        if (score_b2[b2] > best_num) {
                            best_num = score_b2[b2];
                            best_a0 = u8(a0);
                            best_b0 = u8(b0);
                            best_b1 = u8(b1);
                            best_b2 = u8(b2);
                            best_b3 = u8(b3);
                        }
                    }
                }
            }
        }
    }

    auto t1 = std::chrono::steady_clock::now();
    double secs = std::chrono::duration<double>(t1 - t0).count();
    std::cout << "EXACT 2-round AES (1->4 active bytes) MEDP_2:\n";
    std::cout << "  best_num (over 2^35) = " << best_num;
    if (best_num % 2 == 0) {
        std::cout << "  =>  " << (best_num / 2) << " * 2^(-34)";
    }
    std::cout << "\n";
    std::cout << "  witness: a0=0x" << std::hex << int(best_a0)
              << " -> (b0,b1,b2,b3)=(0x" << int(best_b0) << ",0x" << int(best_b1)
              << ",0x" << int(best_b2) << ",0x" << int(best_b3) << ")" << std::dec << "\n";
    std::cout << "  evaluated_outer=" << evaluated_outer << ", pruned_outer=" << pruned_outer
              << ", time=" << std::fixed << std::setprecision(3) << secs << "s\n";
    return 0;
}
