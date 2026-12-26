#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <mutex>
#include <thread>
#include <vector>

// Exact Leibniz determinant + Cramer numerator sieve across all 1,540,944 canonical loopless 6-vertex digraphs.
// Convention matches Curto-Geneson-Morrison & Six Is Minimal (`exact_polys.py`):
// K = I + beta * N + t * J, where N_{ij} = 1 iff i != j and non-edge.

struct PermInfo {
    uint64_t off_mask;
    int8_t sign;
    uint8_t k;
    uint8_t col_off[6]; // 1 if row r has p[r] != r else 0 (so v[col] uses k - 1 if off, else k)
    uint8_t p[6];
};

static std::array<std::array<uint8_t, 5>, 120> PERMS5;
static std::array<std::array<uint8_t, 6>, 720> PERMS6;
static std::array<PermInfo, 720> P6INFO;
static uint64_t COMB[7][7];

void init_tables() {
    for (int n = 0; n <= 6; ++n) {
        COMB[n][0] = COMB[n][n] = 1;
        for (int k = 1; k < n; ++k) COMB[n][k] = COMB[n-1][k-1] + COMB[n-1][k];
    }
    std::array<uint8_t, 5> p5 = {0, 1, 2, 3, 4};
    int idx = 0;
    do { PERMS5[idx++] = p5; } while (std::next_permutation(p5.begin(), p5.end()));

    std::array<uint8_t, 6> p6 = {0, 1, 2, 3, 4, 5};
    idx = 0;
    do {
        PERMS6[idx] = p6;
        int inv = 0;
        for (int i = 0; i < 6; ++i)
            for (int j = i + 1; j < 6; ++j)
                if (p6[i] > p6[j]) inv++;
        PermInfo info{};
        info.sign = (inv % 2) ? -1 : 1;
        uint64_t om = 0;
        uint8_t kc = 0;
        for (int i = 0; i < 6; ++i) {
            info.p[i] = p6[i];
            if (p6[i] != i) {
                om |= (1ULL << (i * 6 + p6[i]));
                kc++;
                info.col_off[p6[i]] = 1;
            }
        }
        info.off_mask = om;
        info.k = kc;
        P6INFO[idx++] = info;
    } while (std::next_permutation(p6.begin(), p6.end()));
}

inline uint64_t permute_graph(int n, uint64_t g, const uint8_t* p) {
    uint64_t full = (1ULL << n) - 1ULL;
    uint64_t ng = 0;
    for (int u = 0; u < n; ++u) {
        uint64_t row = (g >> (u * n)) & full;
        uint64_t nrow = 0;
        for (int v = 0; v < n; ++v) {
            if ((row >> v) & 1ULL) nrow |= (1ULL << p[v]);
        }
        ng |= (nrow << (p[u] * n));
    }
    return ng;
}

inline uint64_t fast_canon_6(uint64_t g) {
    uint8_t inv[6];
    for (int u = 0; u < 6; ++u) {
        uint8_t outd = __builtin_popcount((uint32_t)((g >> (u * 6)) & 63ULL));
        uint8_t ind = 0;
        for (int w = 0; w < 6; ++w) ind += ((g >> (w * 6 + u)) & 1ULL);
        inv[u] = (outd << 3) | ind;
    }
    uint8_t ord[6] = {0, 1, 2, 3, 4, 5};
    std::sort(ord, ord + 6, [&](uint8_t a, uint8_t b) { return inv[a] < inv[b]; });
    uint64_t g0 = permute_graph(6, g, [&](const uint8_t* o){
        static thread_local uint8_t ip[6];
        for(int i=0;i<6;++i) ip[o[i]]=i;
        return ip;
    }(ord));
    // Re-canonicalize using inverse mapping of bucket-preserving perms
    uint8_t grp[6];
    for (int i = 0; i < 6; ++i) grp[i] = inv[ord[i]];
    uint64_t best = ~0ULL;
    std::vector<uint8_t> perm(6);
    std::array<uint8_t, 6> p_idx = {0, 1, 2, 3, 4, 5};
    do {
        bool ok = true;
        for (int i = 0; i < 6; ++i) {
            if (grp[p_idx[i]] != grp[i]) { ok = false; break; }
        }
        if (!ok) continue;
        uint8_t mp[6];
        for (int i = 0; i < 6; ++i) mp[ord[i]] = p_idx[i];
        uint64_t cand = permute_graph(6, g, mp);
        if (cand < best) best = cand;
    } while (std::next_permutation(p_idx.begin(), p_idx.end()));
    return best;
}

// Check if all shifted coefficients p(2 + u) are <= 0
inline bool all_nonpos_shift2(const int64_t* p, int deg) {
    for (int m = 0; m <= deg; ++m) {
        int64_t coeff = 0;
        int64_t pw2 = 1;
        for (int k = m; k <= deg; ++k) {
            coeff += p[k] * (int64_t)COMB[k][m] * pw2;
            pw2 <<= 1;
        }
        if (coeff > 0) return false;
    }
    return true;
}

int main() {
    auto t0 = std::chrono::steady_clock::now();
    init_tables();

    std::vector<uint32_t> canon5;
    for (uint32_t mask20 = 0; mask20 < (1u << 20); ++mask20) {
        uint32_t g = 0; int bit = 0;
        for (int u = 0; u < 5; ++u)
            for (int v = 0; v < 5; ++v)
                if (u != v) { if ((mask20 >> bit) & 1u) g |= (1u << (u * 5 + v)); bit++; }
        uint32_t best = g;
        for (int pi = 1; pi < 120; ++pi) {
            uint32_t ng = permute_graph(5, g, PERMS5[pi].data());
            if (ng < best) { best = ng; break; }
        }
        if (best == g) canon5.push_back(g);
    }

    const int THREADS = 2;
    std::vector<std::vector<uint64_t>> thread_graphs(THREADS);
    std::atomic<size_t> next_i{0};
    auto gen_worker = [&](int tid) {
        auto& vec = thread_graphs[tid];
        vec.reserve(5000000);
        while (true) {
            size_t idx = next_i.fetch_add(16);
            if (idx >= canon5.size()) break;
            size_t end = std::min(canon5.size(), idx + 16);
            for (size_t k = idx; k < end; ++k) {
                uint32_t g5 = canon5[k];
                uint64_t base6 = 0;
                for (int u = 0; u < 5; ++u) {
                    uint64_t row = (g5 >> (u * 5)) & 31ULL;
                    base6 |= (row << (u * 6));
                }
                for (uint32_t ext = 0; ext < 1024; ++ext) {
                    uint64_t g6 = base6;
                    uint64_t out5 = ext & 31ULL, in5 = (ext >> 5) & 31ULL;
                    g6 |= (out5 << (5 * 6));
                    for (int u = 0; u < 5; ++u)
                        if ((in5 >> u) & 1ULL) g6 |= (1ULL << (u * 6 + 5));
                    vec.push_back(fast_canon_6(g6));
                }
            }
        }
    };
    std::vector<std::thread> ts;
    for (int t = 0; t < THREADS; ++t) ts.emplace_back(gen_worker, t);
    for (auto& th : ts) th.join();

    std::vector<uint64_t> all6;
    all6.reserve(canon5.size() * 1024);
    for (auto& v : thread_graphs) { all6.insert(all6.end(), v.begin(), v.end()); v.clear(); v.shrink_to_fit(); }
    std::sort(all6.begin(), all6.end());
    all6.erase(std::unique(all6.begin(), all6.end()), all6.end());
    std::printf("N6_CANON=%zu\n", all6.size());

    // Exact sieve across all N_mask in all6 (interpret bitmask directly as non-edge matrix N!)
    std::atomic<size_t> next_g{0};
    std::atomic<uint64_t> cnt_clique{0}, cnt_v_elim{0}, cnt_c_elim{0}, cnt_surv{0};
    std::mutex mtx;
    std::vector<uint64_t> survivors;

    auto sieve_worker = [&]() {
        std::vector<uint64_t> local_surv;
        while (true) {
            size_t idx = next_g.fetch_add(4096);
            if (idx >= all6.size()) break;
            size_t end = std::min(all6.size(), idx + 4096);
            for (size_t gi = idx; gi < end; ++gi) {
                uint64_t N = all6[gi];
                if (N == 0) { cnt_clique.fetch_add(1, std::memory_order_relaxed); continue; }
                int64_t d[7] = {0};
                int64_t v[6][6] = {{0}};
                for (int pi = 0; pi < 720; ++pi) {
                    const PermInfo& P = P6INFO[pi];
                    uint64_t z = P.off_mask & ~N;
                    if (z == 0) {
                        d[P.k] += P.sign;
                        for (int c = 0; c < 6; ++c) v[c][P.k - P.col_off[c]] += P.sign;
                    } else if ((z & (z - 1)) == 0) {
                        int b = __builtin_ctzll(z);
                        int col = b % 6;
                        v[col][P.k - 1] += P.sign;
                    }
                }
                bool v_bad = false;
                for (int r = 0; r < 6; ++r) {
                    if (all_nonpos_shift2(v[r], 5)) { v_bad = true; break; }
                }
                if (v_bad) { cnt_v_elim.fetch_add(1, std::memory_order_relaxed); continue; }

                // e[k] = sum_r v[r][k]
                int64_t e[6] = {0};
                for (int k = 0; k < 6; ++k)
                    for (int r = 0; r < 6; ++r) e[k] += v[r][k];

                // Spectral polynomial det(zI + I + beta*N + t*J) = sum_{j=0}^6 (cj0(beta) + t*cj1(beta)) z^{6-j}
                // Strip unit roots z = -1 while all coeffs of z=-1 eval are zero!
                int64_t c0[7] = {0}, c1[7] = {0}; // coeffs of beta^k in c_j
                int64_t p0[7][7] = {{0}}, p1[7][7] = {{0}}; // p0[j][k] = coeff of beta^k in c_j(z^{6-j})
                for (int j = 0; j <= 6; ++j) {
                    for (int k = 0; k <= j; ++k) p0[j][k] = d[k] * (int64_t)COMB[6 - k][6 - j];
                    for (int k = 0; k < j; ++k) p1[j][k] = e[k] * (int64_t)COMB[5 - k][6 - j];
                }
                int deg_z = 6;
                while (deg_z > 1) {
                    int64_t ev0[7] = {0}, ev1[7] = {0};
                    for (int j = 0; j <= deg_z; ++j) {
                        int64_t sgn = ((deg_z - j) % 2) ? -1 : 1; // evaluated at z = -1 -> (-1)^{deg_z - j}
                        for (int k = 0; k <= 6; ++k) {
                            ev0[k] += sgn * p0[j][k];
                            ev1[k] += sgn * p1[j][k];
                        }
                    }
                    bool is_zero = true;
                    for (int k = 0; k <= 6; ++k) if (ev0[k] != 0 || ev1[k] != 0) { is_zero = false; break; }
                    if (!is_zero) break;
                    // Divide by (z + 1)
                    for (int j = 1; j <= deg_z; ++j) {
                        for (int k = 0; k <= 6; ++k) {
                            p0[j][k] -= p0[j-1][k];
                            p1[j][k] -= p1[j-1][k];
                        }
                    }
                    deg_z--;
                }

                // Legal substitution: u * c_j(2 + u, (1 + v)/u) = u * p0_j(2+u) + p1_j(2+u) + v * p1_j(2+u)
                // Must not be nonpositive for ANY j = 1..deg_z!
                bool c_bad = false;
                for (int j = 1; j <= deg_z; ++j) {
                    int64_t q0_u[7] = {0}, q1_u[7] = {0}; // in u: (2+u) shifted
                    for (int m = 0; m <= 6; ++m) {
                        int64_t s0 = 0, s1 = 0, pw2 = 1;
                        for (int k = m; k <= 6; ++k) {
                            s0 += p0[j][k] * (int64_t)COMB[k][m] * pw2;
                            s1 += p1[j][k] * (int64_t)COMB[k][m] * pw2;
                            pw2 <<= 1;
                        }
                        q0_u[m] = s0;
                        q1_u[m] = s1;
                    }
                    // Coefficient of v^0 is u * q0_u(u) + q1_u(u); coeff of v^1 is q1_u(u)
                    bool has_pos = false;
                    for (int m = 0; m <= 6; ++m) {
                        if (q1_u[m] > 0) { has_pos = true; break; }
                        int64_t v0_m = q1_u[m] + (m > 0 ? q0_u[m - 1] : 0);
                        if (v0_m > 0) { has_pos = true; break; }
                    }
                    if (!has_pos && q0_u[6] > 0) has_pos = true; // m = 7 term from u * q0_u
                    if (!has_pos) { c_bad = true; break; }
                }
                if (c_bad) { cnt_c_elim.fetch_add(1, std::memory_order_relaxed); continue; }
                cnt_surv.fetch_add(1, std::memory_order_relaxed);
                local_surv.push_back(N);
            }
        }
        std::lock_guard<std::mutex> lk(mtx);
        survivors.insert(survivors.end(), local_surv.begin(), local_surv.end());
    };

    ts.clear();
    for (int t = 0; t < THREADS; ++t) ts.emplace_back(sieve_worker);
    for (auto& th : ts) th.join();

    auto t1 = std::chrono::steady_clock::now();
    double dt = std::chrono::duration<double>(t1 - t0).count();
    std::printf("SIEVE_SUMMARY total=%zu clique=%llu v_elim=%llu c_elim=%llu surv=%llu dt=%.3fs\n",
                all6.size(),
                (unsigned long long)cnt_clique.load(),
                (unsigned long long)cnt_v_elim.load(),
                (unsigned long long)cnt_c_elim.load(),
                (unsigned long long)cnt_surv.load(),
                dt);
    std::sort(survivors.begin(), survivors.end());
    FILE* f = std::fopen("raw/n6_sieve_survivors.txt", "w");
    for (uint64_t N : survivors) std::fprintf(f, "%llu\n", (unsigned long long)N);
    std::fclose(f);
    return 0;
}
