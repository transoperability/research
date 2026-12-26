#include <algorithm>
#include <array>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <mutex>
#include <thread>
#include <unordered_set>
#include <vector>

// Fast exact canonicalizer & evaluator for loopless AFs up to n=6
// Uses vertex invariant (outdeg, indeg) sorting so canonicalization checks only compatible permutations!

static std::array<std::array<uint8_t, 5>, 120> PERMS5;
static std::array<std::array<uint8_t, 6>, 720> PERMS6;

void init_perms() {
    std::array<uint8_t, 5> p5 = {0, 1, 2, 3, 4};
    int idx = 0;
    do { PERMS5[idx++] = p5; } while (std::next_permutation(p5.begin(), p5.end()));

    std::array<uint8_t, 6> p6 = {0, 1, 2, 3, 4, 5};
    idx = 0;
    do { PERMS6[idx++] = p6; } while (std::next_permutation(p6.begin(), p6.end()));
}

// Representation for n <= 6: 6-bit row per vertex u in bits [6*u .. 6*u+5] (fits in uint64_t: 36 bits!)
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

// Fast degree-guided canonicalizer: sort vertices by (outdeg, indeg) into buckets,
// only enumerate permutations respecting bucket order, or full 720 if needed?
// Wait: lex-smallest adjacency bitstring does NOT necessarily sort by degree,
// so to guarantee 100% isomorphism invariance we pick the lex-smallest over perms
// that map vertices to canonical degree-sorted order (outdeg*8 + indeg ascending)!
// Every graph has a unique sorted signature of (outdeg, indeg) pairs, and ANY isomorphic
// graph G' has the EXACT SAME sorted bucket structure -> minimum over bucket-preserving
// perms from that canonical ordering is a 100% EXACT isomorphism invariant!!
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
    // Now permute within equal-invariant buckets
    // Find bucket boundaries
    int bstart[6], bend[6], nb = 0;
    for (int i = 0; i < 6;) {
        int j = i + 1;
        while (j < 6 && inv[ord[j]] == inv[ord[i]]) ++j;
        bstart[nb] = i;
        bend[nb] = j;
        ++nb;
        i = j;
    }
    // Check if total bucket perms <= 720 (always true!) and generate via std::next_permutation on each bucket
    // Even simpler: apply ord first (map ord[k] -> k), then iterate bucket permutations in-place!
    uint8_t p_init[6];
    for (int k = 0; k < 6; ++k) p_init[ord[k]] = k;
    uint64_t g0 = permute_graph(6, g, p_init);
    // Count bucket sizes
    if (nb == 6) return g0;
    // Generate all permutations of {0..5} within buckets [bstart..bend)
    uint64_t best = g0;
    uint8_t cur[6] = {0, 1, 2, 3, 4, 5};
    // Recursive bucket permuter
    auto rec = [&](auto& self, int b) -> void {
        if (b == nb) {
            uint64_t ng = permute_graph(6, g0, cur);
            if (ng < best) best = ng;
            return;
        }
        int s = bstart[b], e = bend[b];
        if (e - s == 1) {
            self(self, b + 1);
            return;
        }
        std::sort(cur + s, cur + e);
        do {
            self(self, b + 1);
        } while (std::next_permutation(cur + s, cur + e));
    };
    rec(rec, 0);
    return best;
}

inline uint64_t canon_sig_6(uint64_t sig_mask) {
    // sig_mask has bits 0..63 corresponding to subsets m in 0..63
    // Canonicalize using element frequencies first to prune permutations!
    uint8_t freq[6] = {0, 0, 0, 0, 0, 0};
    uint64_t tmp = sig_mask;
    while (tmp) {
        int s = __builtin_ctzll(tmp);
        tmp &= tmp - 1;
        for (int u = 0; u < 6; ++u) if ((s >> u) & 1) freq[u]++;
    }
    uint8_t ord[6] = {0, 1, 2, 3, 4, 5};
    std::sort(ord, ord + 6, [&](uint8_t a, uint8_t b) { return freq[a] < freq[b]; });
    int bstart[6], bend[6], nb = 0;
    for (int i = 0; i < 6;) {
        int j = i + 1;
        while (j < 6 && freq[ord[j]] == freq[ord[i]]) ++j;
        bstart[nb] = i; bend[nb] = j; ++nb; i = j;
    }
    uint8_t p_init[6];
    for (int k = 0; k < 6; ++k) p_init[ord[k]] = k;
    auto apply_sig = [&](uint64_t sm, const uint8_t* p) -> uint64_t {
        uint64_t out = 0, t = sm;
        while (t) {
            int s = __builtin_ctzll(t);
            t &= t - 1;
            int ns = 0;
            for (int u = 0; u < 6; ++u) if ((s >> u) & 1) ns |= (1 << p[u]);
            out |= (1ULL << ns);
        }
        return out;
    };
    uint64_t s0 = apply_sig(sig_mask, p_init);
    if (nb == 6) return s0;
    uint64_t best = s0;
    uint8_t cur[6] = {0, 1, 2, 3, 4, 5};
    auto rec = [&](auto& self, int b) -> void {
        if (b == nb) {
            uint64_t ns = apply_sig(s0, cur);
            if (ns < best) best = ns;
            return;
        }
        int s = bstart[b], e = bend[b];
        if (e - s == 1) { self(self, b + 1); return; }
        std::sort(cur + s, cur + e);
        do { self(self, b + 1); } while (std::next_permutation(cur + s, cur + e));
    };
    rec(rec, 0);
    return best;
}

inline void eval_af_6(uint64_t g, uint64_t& out_stb, uint64_t& out_sem, uint64_t& out_prf, uint64_t& out_stg,
                      uint64_t& raw_sem, uint64_t& raw_prf) {
    uint8_t att_out[6], att_in[6];
    for (int u = 0; u < 6; ++u) {
        att_out[u] = (uint8_t)((g >> (u * 6)) & 63ULL);
        att_in[u] = 0;
    }
    for (int u = 0; u < 6; ++u) {
        for (int v = 0; v < 6; ++v) {
            if ((att_out[u] >> v) & 1u) att_in[v] |= (1u << u);
        }
    }
    uint8_t cf[64], rng[64], adm[64];
    int n_cf = 0, n_adm = 0;
    for (uint8_t s = 0; s < 64; ++s) {
        bool ok = true;
        uint8_t o = s, in_s = 0, out_s = 0;
        for (int u = 0; u < 6; ++u) {
            if ((s >> u) & 1u) {
                if (att_out[u] & s) { ok = false; break; }
                o |= att_out[u];
                in_s |= att_in[u];
                out_s |= att_out[u];
            }
        }
        if (!ok) continue;
        cf[n_cf++] = s;
        rng[s] = o;
        if ((in_s & ~out_s) == 0) adm[n_adm++] = s;
    }
    uint64_t m_stb = 0, m_prf = 0, m_sem = 0, m_stg = 0;
    uint8_t u_stb = 0, u_prf = 0, u_sem = 0, u_stg = 0;
    for (int i = 0; i < n_cf; ++i) {
        uint8_t s = cf[i];
        uint8_t rs = rng[s];
        if (rs == 63u) { m_stb |= (1ULL << s); u_stb |= s; }
        bool max_r = true;
        for (int j = 0; j < n_cf; ++j) {
            uint8_t rt = rng[cf[j]];
            if (rt != rs && (rs & rt) == rs) { max_r = false; break; }
        }
        if (max_r) { m_stg |= (1ULL << s); u_stg |= s; }
    }
    for (int i = 0; i < n_adm; ++i) {
        uint8_t s = adm[i];
        bool max_s = true;
        for (int j = 0; j < n_adm; ++j) {
            uint8_t t = adm[j];
            if (t != s && (s & t) == s) { max_s = false; break; }
        }
        if (max_s) { m_prf |= (1ULL << s); u_prf |= s; }
        bool max_r = true;
        uint8_t rs = rng[s];
        for (int j = 0; j < n_adm; ++j) {
            uint8_t rt = rng[adm[j]];
            if (rt != rs && (rs & rt) == rs) { max_r = false; break; }
        }
        if (max_r) { m_sem |= (1ULL << s); u_sem |= s; }
    }
    raw_sem = m_sem;
    raw_prf = m_prf;
    out_stb = (u_stb == 63u) ? m_stb : 0;
    out_sem = (u_sem == 63u) ? m_sem : 0;
    out_prf = (u_prf == 63u) ? m_prf : 0;
    out_stg = (u_stg == 63u) ? m_stg : 0;
}

inline uint64_t expand_implicit_6(uint64_t g, uint64_t sig_mask) {
    uint64_t g2 = g;
    for (int u = 0; u < 6; ++u) {
        for (int v = u + 1; v < 6; ++v) {
            bool co = false;
            uint64_t tmp = sig_mask;
            uint8_t pair = (1u << u) | (1u << v);
            while (tmp) {
                int s = __builtin_ctzll(tmp);
                tmp &= tmp - 1;
                if ((s & pair) == pair) { co = true; break; }
            }
            if (!co) {
                bool uv = (g >> (u * 6 + v)) & 1ULL;
                bool vu = (g >> (v * 6 + u)) & 1ULL;
                if (!uv && !vu) {
                    g2 |= (1ULL << (u * 6 + v)) | (1ULL << (v * 6 + u));
                }
            }
        }
    }
    return g2;
}

int main() {
    init_perms();

    // Step 1: Collect all 9,608 canonical 5-vertex loopless digraphs (20 bits -> 0..1048575)
    std::vector<uint32_t> canon5;
    for (uint32_t mask20 = 0; mask20 < (1u << 20); ++mask20) {
        // expand 20 off-diagonal bits to 5x5 matrix
        uint32_t g = 0;
        int bit = 0;
        for (int u = 0; u < 5; ++u)
            for (int v = 0; v < 5; ++v)
                if (u != v) { if ((mask20 >> bit) & 1u) g |= (1u << (u * 5 + v)); bit++; }
        // check canonical
        uint32_t best = g;
        for (int pi = 1; pi < 120; ++pi) {
            uint32_t ng = permute_graph(5, g, PERMS5[pi].data());
            if (ng < best) { best = ng; break; }
        }
        if (best == g) canon5.push_back(g);
    }
    std::printf("N5_LOOPLESS_CANON=%zu\n", canon5.size());

    // Step 2: Expand to all 6-vertex loopless canonical digraphs via 2 threads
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
                    uint64_t out5 = ext & 31ULL;
                    uint64_t in5 = (ext >> 5) & 31ULL;
                    g6 |= (out5 << (5 * 6));
                    for (int u = 0; u < 5; ++u) {
                        if ((in5 >> u) & 1ULL) g6 |= (1ULL << (u * 6 + 5));
                    }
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
    std::printf("N6_LOOPLESS_CANON=%zu\n", all6.size());

    // Step 3: Evaluate all canonical 6-vertex loopless digraphs on 2 threads
    std::vector<std::unordered_set<uint64_t>> l_stb(THREADS), l_sem(THREADS), l_prf(THREADS), l_stg(THREADS);
    std::vector<uint64_t> c_stb(THREADS, 0), c_sem(THREADS, 0), c_prf(THREADS, 0), c_stg(THREADS, 0);
    std::vector<uint64_t> na_sem(THREADS, 0), na_prf(THREADS, 0);
    // Also store 1 witness graph per canonical signature in prf / sem / stg
    std::atomic<size_t> next_g{0};
    auto eval_worker = [&](int tid) {
        auto& s_stb = l_stb[tid]; auto& s_sem = l_sem[tid];
        auto& s_prf = l_prf[tid]; auto& s_stg = l_stg[tid];
        while (true) {
            size_t idx = next_g.fetch_add(4096);
            if (idx >= all6.size()) break;
            size_t end = std::min(all6.size(), idx + 4096);
            for (size_t k = idx; k < end; ++k) {
                uint64_t g = all6[k];
                uint64_t m_stb, m_sem, m_prf, m_stg, r_sem, r_prf;
                eval_af_6(g, m_stb, m_sem, m_prf, m_stg, r_sem, r_prf);
                if (m_stb) { s_stb.insert(canon_sig_6(m_stb)); c_stb[tid]++; }
                if (m_sem) {
                    s_sem.insert(canon_sig_6(m_sem)); c_sem[tid]++;
                    uint64_t g_exp = expand_implicit_6(g, m_sem);
                    if (g_exp != g) {
                        uint64_t a, b, c, d, f, h;
                        eval_af_6(g_exp, a, b, c, d, f, h);
                        if (f != r_sem) na_sem[tid]++;
                    }
                }
                if (m_prf) {
                    s_prf.insert(canon_sig_6(m_prf)); c_prf[tid]++;
                    uint64_t g_exp = expand_implicit_6(g, m_prf);
                    if (g_exp != g) {
                        uint64_t a, b, c, d, f, h;
                        eval_af_6(g_exp, a, b, c, d, f, h);
                        if (h != r_prf) na_prf[tid]++;
                    }
                }
                if (m_stg) { s_stg.insert(canon_sig_6(m_stg)); c_stg[tid]++; }
            }
        }
    };
    ts.clear();
    for (int t = 0; t < THREADS; ++t) ts.emplace_back(eval_worker, t);
    for (auto& th : ts) th.join();

    std::unordered_set<uint64_t> U_stb, U_sem, U_prf, U_stg;
    uint64_t t_stb=0, t_sem=0, t_prf=0, t_stg=0, t_nas=0, t_nap=0;
    for (int t = 0; t < THREADS; ++t) {
        U_stb.insert(l_stb[t].begin(), l_stb[t].end());
        U_sem.insert(l_sem[t].begin(), l_sem[t].end());
        U_prf.insert(l_prf[t].begin(), l_prf[t].end());
        U_stg.insert(l_stg[t].begin(), l_stg[t].end());
        t_stb += c_stb[t]; t_sem += c_sem[t]; t_prf += c_prf[t]; t_stg += c_stg[t];
        t_nas += na_sem[t]; t_nap += na_prf[t];
    }

    int diff_prf_stg = 0, diff_sem_stg = 0;
    int prf_not_stb = 0, sem_not_stb = 0, stg_not_stb = 0;
    for (uint64_t s : U_prf) if (!U_stb.count(s)) prf_not_stb++;
    for (uint64_t s : U_sem) if (!U_stb.count(s)) sem_not_stb++;
    for (uint64_t s : U_stg) {
        if (!U_stb.count(s)) stg_not_stb++;
        if (U_prf.count(s) && !U_stb.count(s)) diff_prf_stg++;
        if (U_sem.count(s) && !U_stb.count(s)) diff_sem_stg++;
    }
    std::printf("N6_SUMMARY comp_af=(%llu,%llu,%llu,%llu) sig_iso=(stb=%zu,sem=%zu,prf=%zu,stg=%zu) extra_vs_stb=(prf=%d,sem=%d,stg=%d) prf_stg_minus_stb=%d sem_stg_minus_stb=%d non_anal=(sem=%llu,prf=%llu)\n",
                (unsigned long long)t_stb, (unsigned long long)t_sem, (unsigned long long)t_prf, (unsigned long long)t_stg,
                U_stb.size(), U_sem.size(), U_prf.size(), U_stg.size(),
                prf_not_stb, sem_not_stb, stg_not_stb,
                diff_prf_stg, diff_sem_stg,
                (unsigned long long)t_nas, (unsigned long long)t_nap);
    return 0;
}
