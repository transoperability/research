#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <unordered_set>
#include <cstdint>

using u128 = unsigned __int128;
struct u128_hash {
    size_t operator()(u128 x) const {
        return std::hash<uint64_t>()((uint64_t)x ^ ((uint64_t)(x >> 64) * 0x9e3779b97f4a7c15ULL));
    }
};
int popcnt(u128 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }

int main() {
    std::vector<std::array<int, 5>> P;
    std::array<int, 5> base = {0,1,2,3,4};
    do { P.push_back(base); } while (std::next_permutation(base.begin(), base.end()));
    std::vector<std::array<int, 5>> pos(120);
    for (int i = 0; i < 120; i++) for (int idx = 0; idx < 5; idx++) pos[i][P[i][idx]] = idx;

    std::unordered_set<u128, u128_hash> ds;
    ds.insert((((u128)1) << 120) - 1);
    for (int a=0;a<5;a++) for(int b=a+1;b<5;b++) for(int c=b+1;c<5;c++) {
        int tri[3] = {a, b, c};
        std::array<u128, 9> rules = {};
        for (int xi = 0; xi < 3; xi++) for (int r = 0; r < 3; r++) {
            u128 m = 0;
            for (int i = 0; i < 120; i++) {
                int rank = 0;
                for (int yi = 0; yi < 3; yi++) if (yi != xi && pos[i][tri[yi]] < pos[i][tri[xi]]) rank++;
                if (rank != r) m |= ((u128)1 << i);
            }
            rules[xi*3 + r] = m;
        }
        std::unordered_set<u128, u128_hash> nxt;
        nxt.reserve(ds.size() * 3);
        for (u128 d : ds) for (u128 r : rules) { u128 z = d & r; if (z) nxt.insert(z); }
        ds.swap(nxt);
    }

    std::vector<std::pair<int,int>> E;
    for (int a=0;a<5;a++) for(int b=a+1;b<5;b++) E.push_back({a,b});

    long long checked = 0, cliques = 0, overlaps = 0, a4_ok = 0;
    for (u128 d : ds) {
        int sz = popcnt(d);
        if (sz < 12) continue; // check all large domains size 12..20!
        checked++;
        std::vector<int> ix;
        for (int i = 0; i < 120; i++) if ((d >> i) & 1) ix.push_back(i);
        auto& root = pos[ix[0]];
        std::vector<uint32_t> masks;
        std::vector<std::vector<int>> B_em; // edge masks (5-bit!)
        std::vector<int> L_mask;
        for (int ei = 0; ei < 10; ei++) {
            int a = E[ei].first, b = E[ei].second;
            uint32_t k = 0;
            for (int j = 0; j < sz; j++) {
                int pi = ix[j];
                if ((pos[pi][a] < pos[pi][b]) != (root[a] < root[b])) k |= (1u << j);
            }
            if (k) {
                int found = -1;
                for (int t = 0; t < (int)masks.size(); t++) if (masks[t] == k) { found = t; break; }
                int em = (1 << a) | (1 << b);
                if (found == -1) {
                    masks.push_back(k);
                    B_em.push_back({em});
                    L_mask.push_back(em);
                } else {
                    B_em[found].push_back(em);
                    L_mask[found] &= em;
                }
            }
        }
        int m_blk = masks.size();
        uint32_t full = (1u << sz) - 1u;
        std::vector<std::vector<int>> adj(m_blk);
        for (int i = 0; i < m_blk; i++) for (int j = i + 1; j < m_blk; j++) {
            uint32_t a = masks[i], b = masks[j];
            if ((a & b) && (a & ~b) && (b & ~a) && (full & ~(a | b))) {
                adj[i].push_back(j);
                adj[j].push_back(i);
            }
        }
        // Build cliques
        std::vector<std::vector<int>> cl = {{}};
        for (int bi = 0; bi < m_blk; bi++) {
            int cur_n = cl.size();
            for (int ci = 0; ci < cur_n; ci++) {
                bool ok = true;
                for (int u : cl[ci]) {
                    bool is_adj = false;
                    for (int v : adj[bi]) if (v == u) { is_adj = true; break; }
                    if (!is_adj) { ok = false; break; }
                }
                if (ok) {
                    auto nc = cl[ci];
                    nc.push_back(bi);
                    cl.push_back(nc);
                }
            }
        }
        // Precompute 2-vertex cover bitmask (over the 10 pairs of {0..4}) for each block!
        std::vector<int> cov2(m_blk, 0);
        for (int bi = 0; bi < m_blk; bi++) {
            for (int pi = 0; pi < 10; pi++) {
                int pm = (1 << E[pi].first) | (1 << E[pi].second);
                bool hits_all = true;
                for (int em : B_em[bi]) if ((em & pm) == 0) { hits_all = false; break; }
                if (hits_all) cov2[bi] |= (1 << pi);
            }
        }
        for (auto& c : cl) {
            cliques++;
            int LK = 0;
            for (int bi : c) LK |= L_mask[bi];
            // Check pairwise overlap of cov2[bi] on pairs disjoint from LK!
            for (int x = 0; x < 10; x++) {
                int pm = (1 << E[x].first) | (1 << E[x].second);
                if (pm & LK) continue;
                int hits = 0;
                for (int bi : c) if ((cov2[bi] >> x) & 1) hits++;
                if (hits >= 2) {
                    overlaps++;
                    if (overlaps <= 3) {
                        std::cout << "OVERLAP FOUND at sz=" << sz << "!\n";
                    }
                }
            }
        }
    }
    std::cout << "n=5 (sz>=12): checked=" << checked << " domains, cliques=" << cliques << ", r2_overlaps=" << overlaps << "\n";
    return 0;
}
