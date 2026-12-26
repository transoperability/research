#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <chrono>
#include <string>
#include <iomanip>
#include <numeric>

using i64 = int64_t;
using u64 = uint64_t;
using i128 = __int128_t;

static std::string to_string_i128(i128 v) {
    if (v == 0) return "0";
    bool neg = false;
    if (v < 0) { neg = true; v = -v; }
    std::string s;
    while (v > 0) {
        s.push_back(char('0' + int(v % 10)));
        v /= 10;
    }
    if (neg) s.push_back('-');
    std::reverse(s.begin(), s.end());
    return s;
}

static uint32_t gf_mul(uint32_t a, uint32_t b, int n, uint32_t poly) {
    uint32_t res = 0;
    uint32_t high = 1u << n;
    while (b) {
        if (b & 1u) res ^= a;
        a <<= 1;
        if (a & high) a ^= poly;
        b >>= 1;
    }
    return res;
}

static uint32_t gf_trace(uint32_t a, int n, uint32_t poly) {
    uint32_t t = a;
    uint32_t cur = a;
    for (int i = 1; i < n; ++i) {
        cur = gf_mul(cur, cur, n, poly);
        t ^= cur;
    }
    return t & 1u;
}

static void fwht_i128(std::vector<i128>& a) {
    size_t N = a.size();
    for (size_t len = 1; len < N; len <<= 1) {
        for (size_t i = 0; i < N; i += (len << 1)) {
            for (size_t j = 0; j < len; ++j) {
                i128 u = a[i + j];
                i128 v = a[i + j + len];
                a[i + j] = u + v;
                a[i + j + len] = u - v;
            }
        }
    }
}

static void fwht_i64(std::vector<i64>& a) {
    size_t N = a.size();
    for (size_t len = 1; len < N; len <<= 1) {
        for (size_t i = 0; i < N; i += (len << 1)) {
            for (size_t j = 0; j < len; ++j) {
                i64 u = a[i + j];
                i64 v = a[i + j + len];
                a[i + j] = u + v;
                a[i + j + len] = u - v;
            }
        }
    }
}

static u64 gcd_u64(u64 a, u64 b) {
    while (b) { u64 t = a % b; a = b; b = t; }
    return a;
}

static int run_dobbertin(int t, uint32_t poly) {
    auto t0 = std::chrono::steady_clock::now();
    int n = 5 * t;
    uint32_t N = 1u << n;
    uint32_t order = N - 1;
    u64 d = (1ULL << (4 * t)) + (1ULL << (3 * t)) + (1ULL << (2 * t)) + (1ULL << t) - 1ULL;
    u64 d_mod = d % order;
    uint32_t g_cosets = uint32_t(gcd_u64(d_mod, order));

    // 1. Verify primitive polynomial and build exp/log tables
    std::vector<uint32_t> exp_tbl(order);
    std::vector<uint32_t> log_tbl(N, order);
    uint32_t cur = 1;
    for (uint32_t i = 0; i < order; ++i) {
        if (log_tbl[cur] != order) {
            std::cerr << "ERROR: poly not primitive for n=" << n << " at i=" << i << "\n";
            return 1;
        }
        exp_tbl[i] = cur;
        log_tbl[cur] = i;
        cur <<= 1;
        if (cur & N) cur ^= poly;
    }
    if (cur != 1) {
        std::cerr << "ERROR: poly cycle did not return to 1 for n=" << n << "\n";
        return 1;
    }

    // 2. Build Trace matrix M where Tr(x * y) = <M*x, y>
    uint32_t M_col[32] = {0};
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            uint32_t prod = gf_mul(1u << i, 1u << j, n, poly);
            if (gf_trace(prod, n, poly)) {
                M_col[j] |= (1u << i);
            }
        }
    }
    std::vector<uint32_t> M_map(N, 0);
    for (uint32_t x = 1; x < N; ++x) {
        int lsb = __builtin_ctz(x);
        M_map[x] = M_map[x ^ (1u << lsb)] ^ M_col[lsb];
    }

    uint32_t tr_basis[32] = {0};
    for (int i = 0; i < n; ++i) tr_basis[i] = gf_trace(1u << i, n, poly);
    std::vector<uint8_t> tr_tbl(N, 0);
    for (uint32_t x = 1; x < N; ++x) {
        int lsb = __builtin_ctz(x);
        tr_tbl[x] = tr_tbl[x ^ (1u << lsb)] ^ uint8_t(tr_basis[lsb]);
    }

    i128 pow2n = i128(1) << (2 * n);
    i128 pow3n = i128(1) << (3 * n);

    // S(beta) array
    std::vector<i128> S(N, 0);
    S[0] = pow3n;

    std::vector<i128> sum_w3_coset(g_cosets, 0);
    i64 max_abs_w = 0;

    // For each coset r in 0..g_cosets-1, compute w_r(u) = W_F(u, zeta^r) and H_r = FWHT(w_r^3)
    for (uint32_t r = 0; r < g_cosets; ++r) {
        std::vector<i64> g_arr(N, 0);
        g_arr[0] = 1;
        for (uint32_t i = 0; i < order; ++i) {
            uint32_t x = exp_tbl[i];
            uint32_t zeta_r_xd = exp_tbl[(r + (u64(i) * d_mod) % order) % order];
            g_arr[x] = tr_tbl[zeta_r_xd] ? -1 : 1;
        }
        fwht_i64(g_arr);

        std::vector<i128> f2(N, 0);
        i128 sw3 = 0;
        for (uint32_t a = 0; a < N; ++a) {
            i64 wa = g_arr[M_map[a]];
            i64 absw = wa < 0 ? -wa : wa;
            if (absw > max_abs_w) max_abs_w = absw;
            i128 w3 = i128(wa) * i128(wa) * i128(wa);
            f2[a] = w3;
            sw3 += w3;
        }
        sum_w3_coset[r] = sw3;
        std::vector<i64>().swap(g_arr);

        fwht_i128(f2);

        // Fill S(beta) for beta in coset r: beta = zeta^r * c^d
        for (uint32_t i = 0; i < order / g_cosets; ++i) {
            uint32_t c = exp_tbl[i];
            uint32_t beta = exp_tbl[(r + (u64(i) * d_mod) % order) % order];
            S[beta] = f2[M_map[c]];
        }
    }

    // Check mult(0, b) for representative b = zeta^k (k = 0..g_cosets-1)
    i128 min_mult0 = -1;
    i128 max_mult0 = -1;
    for (uint32_t k = 0; k < g_cosets; ++k) {
        i128 acc = pow3n;
        for (uint32_t r = 0; r < g_cosets; ++r) {
            i64 char_sum = 0;
            for (uint32_t j = r; j < order; j += g_cosets) {
                uint32_t prod = exp_tbl[(j + k) % order];
                char_sum += tr_tbl[prod] ? -1 : 1;
            }
            acc += sum_w3_coset[r] * i128(char_sum);
        }
        if (acc % pow2n != 0) {
            std::cerr << "ERROR: N(0, zeta^" << k << ") not divisible by 2^(2n)\n";
            return 1;
        }
        i128 N0b = acc / pow2n;
        if (N0b % 6 != 0) {
            std::cerr << "ERROR: N(0, zeta^" << k << ") not divisible by 6: " << to_string_i128(N0b) << "\n";
            return 1;
        }
        i128 m0 = N0b / 6;
        if (min_mult0 < 0 || m0 < min_mult0) min_mult0 = m0;
        if (max_mult0 < 0 || m0 > max_mult0) max_mult0 = m0;
    }

    // Final FWHT on S -> N(1, b) = S_hat[M_map[b]] / 2^(2n)
    fwht_i128(S);

    i128 N11_raw = S[M_map[1]];
    if (N11_raw % pow2n != 0) {
        std::cerr << "ERROR: N(1,1) not divisible by 2^(2n)\n";
        return 1;
    }
    i128 N11 = N11_raw / pow2n;
    i128 expected_N11 = 3 * i128(N) - 2;
    if (N11 != expected_N11) {
        std::cerr << "ERROR: N(1,1) mismatch! got " << to_string_i128(N11)
                  << " expected " << to_string_i128(expected_N11) << "\n";
        return 1;
    }

    i128 e_min = min_mult0;
    i128 e_max = max_mult0;
    uint32_t argmin_b = 0;
    bool min_at_a0 = true;
    u64 count_min = 0;

    for (uint32_t b = 0; b < N; ++b) {
        if (b == 1) continue;
        i128 raw = S[M_map[b]];
        if (raw % pow2n != 0) {
            std::cerr << "ERROR: N(1,b) not divisible by 2^(2n) at b=" << b << "\n";
            return 1;
        }
        i128 N1b = raw / pow2n;
        if (N1b % 6 != 0) {
            std::cerr << "ERROR: N(1,b) not divisible by 6 at b=" << b << "\n";
            return 1;
        }
        i128 m = N1b / 6;
        if (m < e_min) {
            e_min = m;
            argmin_b = b;
            min_at_a0 = false;
            count_min = 1;
        } else if (m == e_min) {
            count_min++;
        }
        if (m > e_max) e_max = m;
    }

    auto t1 = std::chrono::steady_clock::now();
    double secs = std::chrono::duration<double>(t1 - t0).count();

    std::cout << "n=" << n << " (t=" << t << ", d=" << d << ", gcd=" << g_cosets << "): "
              << "e_min=" << to_string_i128(e_min)
              << ", d_lower_bound=" << to_string_i128(e_min + 1)
              << ", e_max=" << to_string_i128(e_max)
              << ", mult0_min=" << to_string_i128(min_mult0)
              << ", mult0_max=" << to_string_i128(max_mult0)
              << ", max|W|=" << max_abs_w
              << ", N(1,1)=" << to_string_i128(N11) << " [OK]"
              << ", min_at_a0=" << (min_at_a0 ? "yes" : "no")
              << ", count_min_in_a1=" << count_min
              << ", argmin_b=0x" << std::hex << argmin_b << std::dec
              << ", time=" << std::fixed << std::setprecision(3) << secs << "s\n";
    return 0;
}

int main(int argc, char** argv) {
    int max_t = 4;
    if (argc >= 2) max_t = std::stoi(argv[1]);
    struct Case { int t; uint32_t poly; };
    Case cases[] = {
        {1, 0x25u},
        {2, 0x409u},
        {3, 0x8003u},
        {4, 0x100009u},
        {5, 0x2000009u}
    };
    for (auto& c : cases) {
        if (c.t <= max_t) {
            int rc = run_dobbertin(c.t, c.poly);
            if (rc != 0) return rc;
        }
    }
    return 0;
}
