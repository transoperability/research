#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <queue>
#include <string>
#include <vector>

using u32 = uint32_t;
using u64 = uint64_t;

struct Edge { u32 q; int side; int child; };
struct NodeMeta {
    uint8_t n, d, k;
    std::string kind;
    std::vector<u32> H;
    std::vector<Edge> edges;
};

static std::vector<u32> parse_u32_array(const std::string& s, size_t pos) {
    std::vector<u32> res;
    size_t lb = s.find('[', pos), rb = s.find(']', lb);
    u32 cur = 0; bool in_num = false;
    for (size_t i = lb + 1; i < rb; ++i) {
        if (s[i] >= '0' && s[i] <= '9') { cur = cur * 10 + (s[i] - '0'); in_num = true; }
        else if (in_num) { res.push_back(cur); cur = 0; in_num = false; }
    }
    if (in_num) res.push_back(cur);
    return res;
}
static int parse_int_after(const std::string& s, const char* key) {
    size_t p = s.find(key) + std::char_traits<char>::length(key);
    int v = 0; while (p < s.size() && s[p] >= '0' && s[p] <= '9') { v = v * 10 + (s[p] - '0'); ++p; }
    return v;
}
static std::string parse_str_after(const std::string& s, const char* key) {
    size_t p = s.find(key) + std::char_traits<char>::length(key);
    size_t q = s.find('"', p);
    return s.substr(p, q - p);
}
static std::vector<Edge> parse_edges(const std::string& s, size_t pos) {
    std::vector<Edge> res;
    size_t i = s.find('[', pos) + 1;
    while (i < s.size()) {
        if (s[i] == ']') break;
        if (s[i] == '[') {
            ++i; u32 q = 0; int side = 0, ch = 0;
            while (s[i] >= '0' && s[i] <= '9') q = q * 10 + (s[i++] - '0');
            ++i; while (s[i] >= '0' && s[i] <= '9') side = side * 10 + (s[i++] - '0');
            ++i; while (s[i] >= '0' && s[i] <= '9') ch = ch * 10 + (s[i++] - '0');
            res.push_back({q, side, ch});
        }
        ++i;
    }
    return res;
}

struct State { int n, d; u32 active; std::vector<u32> H; };

bool simplify_and_canon(State& s, int& out_n, int& out_d, std::vector<u32>& out_H) {
    bool changed = true;
    while (changed) {
        changed = false;
        for (u32& h : s.H) h &= s.active;
        for (u32 h : s.H) {
            if (h == 0) return false;
            if (__builtin_popcount(h) == 1) {
                s.active &= ~h; s.d--;
                if (s.d < 0) return false;
                std::vector<u32> nh;
                for (u32 x : s.H) if ((x & h) == 0) nh.push_back(x);
                s.H.swap(nh); changed = true; break;
            }
        }
    }
    if (__builtin_popcount(s.active) < s.d) return false;
    if (s.d == 0 && !s.H.empty()) return false;
    std::sort(s.H.begin(), s.H.end(), [](u32 a, u32 b) {
        int pa = __builtin_popcount(a), pb = __builtin_popcount(b);
        return pa != pb ? pa < pb : a < b;
    });
    std::vector<u32> minimal;
    for (u32 h : s.H) {
        bool sup = false;
        for (u32 m : minimal) if ((h & m) == m) { sup = true; break; }
        if (!sup) minimal.push_back(h);
    }
    int items[24], ni = 0;
    for (int i = 0; i < s.n; ++i) if ((s.active >> i) & 1) items[ni++] = i;
    std::vector<u64> sig(ni, 0);
    for (size_t j = 0; j < minimal.size(); ++j)
        for (int i = 0; i < ni; ++i)
            if ((minimal[j] >> items[i]) & 1) sig[i] |= (1ULL << j);
    std::vector<int> order(ni); for (int i = 0; i < ni; ++i) order[i] = i;
    std::sort(order.begin(), order.end(), [&](int a, int b) { return sig[a] != sig[b] ? sig[a] < sig[b] : a < b; });
    int inv[24]; for (int i = 0; i < ni; ++i) inv[items[order[i]]] = i;
    out_H.clear();
    for (u32 h : minimal) {
        u32 nh = 0;
        for (int i = 0; i < s.n; ++i) if ((h >> i) & 1) nh |= (1u << inv[i]);
        out_H.push_back(nh);
    }
    std::sort(out_H.begin(), out_H.end());
    out_n = ni; out_d = s.d;
    return true;
}

void gen_cands(int n, int d, const std::vector<u32>& H, std::vector<u32>& out) {
    out.clear();
    if (d == 0) { if (H.empty()) out.push_back(0); return; }
    if (n < d) return;
    auto dfs = [&](auto& self, int idx, int rem, u32 cur) -> void {
        if (rem == 0) { for (u32 h : H) if ((cur & h) == 0) return; out.push_back(cur); return; }
        if (n - idx < rem) return;
        self(self, idx + 1, rem - 1, cur | (1u << idx));
        self(self, idx + 1, rem, cur);
    };
    dfs(dfs, 0, d, 0);
}

bool verify_one(const std::string& name, const std::string& path, State root_st, int exp_k) {
    auto t0 = std::chrono::steady_clock::now();
    std::ifstream in(path);
    std::string line;
    std::getline(in, line);
    int root_id = parse_int_after(line, "\"root\":");
    std::vector<NodeMeta> nodes;
    while (std::getline(in, line)) {
        if (line.empty() || line[0] != '{') continue;
        NodeMeta nm;
        nm.n = (uint8_t)parse_int_after(line, "\"n\":");
        nm.d = (uint8_t)parse_int_after(line, "\"d\":");
        nm.H = parse_u32_array(line, line.find("\"H\":"));
        nm.k = (uint8_t)parse_int_after(line, "\"k\":");
        nm.kind = parse_str_after(line, "\"kind\":\"");
        size_t ep = line.find("\"edges\":");
        if (ep != std::string::npos) nm.edges = parse_edges(line, ep);
        nodes.push_back(std::move(nm));
    }
    int rn, rd; std::vector<u32> rH;
    if (!simplify_and_canon(root_st, rn, rd, rH)) return false;
    if (root_id < 0 || static_cast<size_t>(root_id) >= nodes.size()) return false;
    const auto& rnode = nodes[root_id];
    if (rnode.n != rn || rnode.d != rd || rnode.k != exp_k || rnode.H != rH) {
        std::cerr << name << " ROOT MISMATCH!\n"; return false;
    }
    std::vector<uint8_t> reach(nodes.size(), 0);
    std::queue<int> q; reach[root_id] = 1; q.push(root_id);
    size_t reach_cnt = 0;
    while (!q.empty()) {
        int u = q.front(); q.pop(); reach_cnt++;
        for (const auto& e : nodes[u].edges) {
            if (e.child < 0 || e.child >= u) { std::cerr << name << " CYCLE\n"; return false; }
            if (!reach[e.child]) { reach[e.child] = 1; q.push(e.child); }
        }
    }
    size_t total_edges = 0;
    std::vector<u32> cands;
    for (size_t idx = 0; idx < nodes.size(); ++idx) {
        if (!reach[idx]) continue;
        const auto& nd = nodes[idx];
        auto fail = [&](const char* problem) {
            std::cerr << name << " node " << idx << ": " << problem << '\n';
            return false;
        };
        if (nd.n > 24 || nd.d > nd.n || nd.k >= 64)
            return fail("invalid state or budget");
        if (nd.kind == "count") {
            gen_cands(nd.n, nd.d, nd.H, cands);
            if (cands.size() <= (1ULL << nd.k)) return fail("invalid counting leaf");
        } else if (nd.kind == "auto") {
            gen_cands(nd.n, nd.d, nd.H, cands);
            size_t nc = cands.size();
            if (nc < 2 || nd.k <= 1) return fail("invalid auto state");
            u64 sig[24] = {};
            for (size_t j = 0; j < nd.H.size(); ++j)
                for (int i = 0; i < nd.n; ++i) if ((nd.H[j] >> i) & 1) sig[i] |= (1ULL << j);
            int order[24]; for (int i = 0; i < nd.n; ++i) order[i] = i;
            std::sort(order, order + nd.n, [&](int a, int b) { return sig[a] != sig[b] ? sig[a] < sig[b] : a < b; });
            std::vector<std::vector<int>> groups;
            for (int p = 0; p < nd.n; ++p) {
                if (p == 0 || sig[order[p]] != sig[order[p - 1]]) groups.emplace_back();
                groups.back().push_back(order[p]);
            }
            size_t W = (nc + 63) >> 6;
            std::vector<u64> item_bits(24 * W, 0);
            for (size_t c_i = 0; c_i < nc; ++c_i) {
                u32 m = cands[c_i]; u64 b = 1ULL << (c_i & 63); size_t w = c_i >> 6;
                while (m) { int bit = __builtin_ctz(m); m &= m - 1; item_bits[bit * W + w] |= b; }
            }
            size_t half = 1ULL << (nd.k - 1);
            size_t min_pos = (nc > half) ? (nc - half) : 0;
            u32 active = (1u << nd.n) - 1u;
            // Within each signature cell the items are interchangeable. An
            // orbit is determined by one selection count per cell.
            auto query_shape = [&](u32 query) {
                std::vector<int> shape;
                for (const auto& group : groups) {
                    int count = 0;
                    for (int bit : group) count += (query >> bit) & 1u;
                    shape.push_back(count);
                }
                return shape;
            };
            std::vector<std::vector<int>> valid_shapes;
            std::vector<std::vector<u64>> stack_bits(groups.size() + 1, std::vector<u64>(W, 0));
            auto dfs = [&](auto& self, size_t g, u32 cur_q, size_t cur_pos) -> void {
                if (cur_pos > half) return;
                if (g == groups.size()) {
                    if (cur_q != 0 && cur_q != active && cur_pos >= min_pos && cur_pos > 0 && cur_pos < nc)
                        valid_shapes.push_back(query_shape(cur_q));
                    return;
                }
                std::copy(stack_bits[g].begin(), stack_bits[g].end(), stack_bits[g + 1].begin());
                self(self, g + 1, cur_q, cur_pos);
                u32 nq = cur_q;
                for (int bit : groups[g]) {
                    nq |= (1u << bit);
                    const u64* ib = &item_bits[bit * W];
                    u64* nb = stack_bits[g + 1].data();
                    size_t pop = 0;
                    for (size_t w = 0; w < W; ++w) { nb[w] |= ib[w]; pop += __builtin_popcountll(nb[w]); }
                    if (pop > half) break;
                    self(self, g + 1, nq, pop);
                }
            };
            dfs(dfs, 0, 0, 0);
            std::vector<std::vector<int>> edge_shapes;
            edge_shapes.reserve(nd.edges.size());
            for (const auto& e : nd.edges) {
                if (e.q & ~active || (e.side != 0 && e.side != 1))
                    return fail("query or reply outside the state");
                edge_shapes.push_back(query_shape(e.q));
                State cs{nd.n, nd.d, active, nd.H};
                if (e.side == 0) cs.active &= ~e.q; else cs.H.push_back(e.q);
                int cn, cd; std::vector<u32> cH;
                if (!simplify_and_canon(cs, cn, cd, cH)) return fail("invalid reply child");
                const auto& ch = nodes[e.child];
                if (ch.n != cn || ch.d != cd || ch.k != nd.k - 1 || ch.H != cH)
                    return fail("reply child or budget mismatch");
                total_edges++;
            }
            std::sort(valid_shapes.begin(), valid_shapes.end());
            std::sort(edge_shapes.begin(), edge_shapes.end());
            if (valid_shapes != edge_shapes) return fail("missing or duplicate query orbit");
        } else {
            return fail("unsupported record kind: only auto and count are allowed");
        }
    }
    auto t1 = std::chrono::steady_clock::now();
    std::cout << "PASS " << name << " nodes=" << reach_cnt << " edges=" << total_edges
              << "; external numerical leaves=0\n" << std::flush;
    return true;
}

int main() {
    std::string dir = std::ifstream("out3_n14d3_auto.json").good() ? "./" : "premises/";
    struct Job { std::string name; State st; int k; };
    std::vector<Job> jobs = {
        {"n14d3",{14,3,(1u<<14)-1,{}},9},
        {"n15d4",{15,4,(1u<<15)-1,{}},11},
        {"n17d4",{17,4,(1u<<17)-1,{}},12},
    };
    for (auto& j : jobs) {
        if (!verify_one(j.name, dir + "out3_" + j.name + "_auto.json", j.st, j.k)) return 1;
    }
    std::cout << "PASS: three external numerical lower bounds\n";
    return 0;
}
