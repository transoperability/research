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

int main() {
    auto t0 = std::chrono::steady_clock::now();
    u8 S[256];
    for (int x = 0; x < 256; ++x) S[x] = aes_sbox_eval(u8(x));

    // DDT[in][out] / 2
    u8 DH[256][256] = {{0}};
    u8 DH_T[256][256] = {{0}}; // DH_T[out][in] = DH[in][out]
    for (int a = 1; a < 256; ++a) {
        u8 row[256] = {0};
        for (int x = 0; x < 256; ++x) row[S[x] ^ S[x ^ a]]++;
        for (int b = 1; b < 256; ++b) {
            DH[a][b] = row[b] >> 1;
            DH_T[b][a] = row[b] >> 1;
        }
    }

    // MixColumns^{-1} column 0: (0x0e, 0x09, 0x0d, 0x0b)
    // Verify M * (0x0e, 0x09, 0x0d, 0x0b)^T = (1, 0, 0, 0)^T
    u8 c0 = 0x0e, c1 = 0x09, c2 = 0x0d, c3 = 0x0b;
    if ((gf_mul(2, c0) ^ gf_mul(3, c1) ^ c2 ^ c3) != 1 ||
        (c0 ^ gf_mul(2, c1) ^ gf_mul(3, c2) ^ c3) != 0 ||
        (c0 ^ c1 ^ gf_mul(2, c2) ^ gf_mul(3, c3)) != 0 ||
        (gf_mul(3, c0) ^ c1 ^ c2 ^ gf_mul(2, c3)) != 0) {
        std::cerr << "ERROR: InvMixColumns check failed\n";
        return 1;
    }

    u8 m0[256], m1[256], m2[256], m3[256];
    for (int z = 0; z < 256; ++z) {
        m0[z] = gf_mul(c0, u8(z));
        m1[z] = gf_mul(c1, u8(z));
        m2[z] = gf_mul(c2, u8(z));
        m3[z] = gf_mul(c3, u8(z));
    }

    // Active (z, DH[z][b0]) for each b0
    std::vector<std::pair<u8, u8>> active_b0[256];
    for (int b0 = 1; b0 < 256; ++b0)
        for (int z = 1; z < 256; ++z)
            if (DH[z][b0]) active_b0[b0].push_back({u8(z), DH[z][b0]});

    // Active (a3, DH_T[y3][a3]) for each y3
    std::vector<std::pair<u8, u8>> active_y3[256];
    for (int y3 = 1; y3 < 256; ++y3)
        for (int a3 = 1; a3 < 256; ++a3)
            if (DH_T[y3][a3]) active_y3[y3].push_back({u8(a3), DH_T[y3][a3]});

    // 4->1 EDP_2((a0,a1,a2,a3) -> b0) = 2^{-35} * sum_z DH[z][b0] * DH_T[m0[z]][a0] * DH_T[m1[z]][a1] * DH_T[m2[z]][a2] * DH_T[m3[z]][a3]
    u32 best_num = 0;
    u8 best_b0 = 0, best_a0 = 0, best_a1 = 0, best_a2 = 0, best_a3 = 0;
    u8 z_list[128], w_list[128];
    u16 score_a3[256];

    for (int b0 = 1; b0 < 256; ++b0) {
        for (int a0 = 1; a0 < 256; ++a0) {
            u8 z0_list[128], w0_list[128];
            int n0 = 0;
            for (auto& pr : active_b0[b0]) {
                u8 z = pr.first;
                u8 d0 = DH_T[m0[z]][a0];
                if (d0) {
                    z0_list[n0] = z;
                    w0_list[n0] = u8(pr.second * d0);
                    n0++;
                }
            }
            for (int a1 = 1; a1 < 256; ++a1) {
                int cnt = 0;
                u32 sum_w = 0;
                for (int i = 0; i < n0; ++i) {
                    u8 z = z0_list[i];
                    u8 d1 = DH_T[m1[z]][a1];
                    if (d1) {
                        u8 w = u8(w0_list[i] * d1);
                        z_list[cnt] = z;
                        w_list[cnt] = w;
                        sum_w += w;
                        cnt++;
                    }
                }
                if (4 * sum_w <= best_num) continue;
                for (int a2 = 1; a2 < 256; ++a2) {
                    u32 s2 = 0;
                    for (int i = 0; i < cnt; ++i) {
                        s2 += u32(w_list[i]) * u32(DH_T[m2[z_list[i]]][a2]);
                    }
                    if (2 * s2 <= best_num) continue;
                    std::fill(score_a3, score_a3 + 256, 0);
                    for (int i = 0; i < cnt; ++i) {
                        u32 wa2 = u32(w_list[i]) * u32(DH_T[m2[z_list[i]]][a2]);
                        if (!wa2) continue;
                        for (auto& pr3 : active_y3[m3[z_list[i]]]) {
                            score_a3[pr3.first] += u16(wa2 * pr3.second);
                        }
                    }
                    for (int a3 = 1; a3 < 256; ++a3) {
                        if (score_a3[a3] > best_num) {
                            best_num = score_a3[a3];
                            best_b0 = u8(b0);
                            best_a0 = u8(a0);
                            best_a1 = u8(a1);
                            best_a2 = u8(a2);
                            best_a3 = u8(a3);
                        }
                    }
                }
            }
        }
    }

    auto t1 = std::chrono::steady_clock::now();
    double secs = std::chrono::duration<double>(t1 - t0).count();
    std::cout << "EXACT 2-round AES (4->1 active bytes) MEDP_2:\n";
    std::cout << "  best_num (over 2^35) = " << best_num;
    if (best_num % 2 == 0) std::cout << "  =>  " << (best_num / 2) << " * 2^(-34)";
    std::cout << "\n";
    std::cout << "  witness: (a0,a1,a2,a3)=(0x" << std::hex << int(best_a0) << ",0x" << int(best_a1)
              << ",0x" << int(best_a2) << ",0x" << int(best_a3) << ") -> b0=0x" << int(best_b0) << std::dec << "\n";
    std::cout << "  time=" << std::fixed << std::setprecision(3) << secs << "s\n";
    return 0;
}
