#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;

static const int64_t P1 = 1000000007LL;
static const int64_t P2 = 1000000009LL;

int64_t mod_pow(int64_t a, int64_t e, int64_t mod) {
    int64_t r = 1;
    a %= mod;
    if (a < 0) a += mod;
    while (e > 0) {
        if (e & 1) r = (r * a) % mod;
        a = (a * a) % mod;
        e >>= 1;
    }
    return r;
}

vector<int64_t> charpoly_mod(int F, const vector<vector<int>>& adj, int q, int p, int64_t mod) {
    vector<vector<int64_t>> M(F, vector<int64_t>(F, 0));
    for (int i = 0; i < F; ++i) {
        M[i][i] = ((int64_t)p * (int64_t)adj[i].size()) % mod;
        for (int j : adj[i]) M[i][j] = (M[i][j] + q) % mod;
    }
    for (int k = 0; k < F - 2; ++k) {
        int piv = -1;
        for (int i = k + 1; i < F; ++i) {
            if (M[i][k] != 0) { piv = i; break; }
        }
        if (piv == -1) continue;
        if (piv != k + 1) {
            swap(M[k + 1], M[piv]);
            for (int r = 0; r < F; ++r) swap(M[r][k + 1], M[r][piv]);
        }
        int64_t inv = mod_pow(M[k + 1][k], mod - 2, mod);
        for (int i = k + 2; i < F; ++i) {
            if (M[i][k] == 0) continue;
            int64_t factor = (M[i][k] * inv) % mod;
            for (int j = k; j < F; ++j) {
                M[i][j] = (M[i][j] - factor * M[k + 1][j]) % mod;
                if (M[i][j] < 0) M[i][j] += mod;
            }
            for (int r = 0; r < F; ++r) M[r][k + 1] = (M[r][k + 1] + factor * M[r][i]) % mod;
        }
    }
    vector<vector<int64_t>> P(F + 1);
    P[0] = {1};
    for (int k = 1; k <= F; ++k) {
        vector<int64_t> cur(k + 1, 0);
        for (int d = 0; d < k; ++d) {
            cur[d + 1] = (cur[d + 1] + P[k - 1][d]) % mod;
            int64_t sub = (M[k - 1][k - 1] * P[k - 1][d]) % mod;
            cur[d] = (cur[d] - sub + mod) % mod;
        }
        int64_t subdiag_prod = 1;
        for (int i = k - 1; i >= 1; --i) {
            subdiag_prod = (subdiag_prod * M[i][i - 1]) % mod;
            if (subdiag_prod == 0) break;
            int64_t coef = (M[i - 1][k - 1] * subdiag_prod) % mod;
            if (coef == 0) continue;
            for (int d = 0; d < i; ++d) {
                cur[d] = (cur[d] - coef * P[i - 1][d]) % mod;
                if (cur[d] < 0) cur[d] += mod;
            }
        }
        P[k] = std::move(cur);
    }
    return P[F];
}

uint64_t hash_vec(const vector<int64_t>& v1, const vector<int64_t>& v2) {
    uint64_t h = 1469598103934665603ULL;
    for (int64_t x : v1) h ^= (uint64_t)x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2);
    for (int64_t x : v2) h ^= (uint64_t)x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2);
    return h;
}

uint64_t charpoly_hash(int F, const vector<vector<int>>& adj, int q, int p) {
    return hash_vec(charpoly_mod(F, adj, q, p, P1), charpoly_mod(F, adj, q, p, P2));
}

// Compute ch_{alpha,beta} = tr(exp(alpha*A + beta*D)) via symmetric Jacobi rotations (F <= 32).
double calc_ch_jacobi(int F, const vector<vector<int>>& adj, double alpha, double beta) {
    vector<vector<double>> M(F, vector<double>(F, 0.0));
    for (int i = 0; i < F; ++i) {
        M[i][i] = beta * (double)adj[i].size();
        for (int j : adj[i]) M[i][j] += alpha;
    }
    for (int sweep = 0; sweep < 60; ++sweep) {
        double off = 0.0;
        for (int i = 0; i < F; ++i)
            for (int j = i + 1; j < F; ++j) off += fabs(M[i][j]);
        if (off < 1e-13) break;
        for (int p = 0; p < F; ++p) {
            for (int q = p + 1; q < F; ++q) {
                double apq = M[p][q];
                if (fabs(apq) < 1e-15) continue;
                double tau = (M[q][q] - M[p][p]) / (2.0 * apq);
                double t = (tau >= 0.0) ? (1.0 / (tau + sqrt(1.0 + tau * tau)))
                                        : (-1.0 / (-tau + sqrt(1.0 + tau * tau)));
                double c = 1.0 / sqrt(1.0 + t * t);
                double s = t * c;
                double app = M[p][p] - t * apq;
                double aqq = M[q][q] + t * apq;
                M[p][p] = app;
                M[q][q] = aqq;
                M[p][q] = M[q][p] = 0.0;
                for (int r = 0; r < F; ++r) {
                    if (r == p || r == q) continue;
                    double arp = M[r][p], arq = M[r][q];
                    M[r][p] = M[p][r] = c * arp - s * arq;
                    M[r][q] = M[q][r] = s * arp + c * arq;
                }
            }
        }
    }
    double sum = 0.0;
    for (int i = 0; i < F; ++i) sum += exp(M[i][i]);
    return sum;
}

string canonical_graph_label(int F, const vector<vector<int>>& adj) {
    vector<vector<int>> A(F, vector<int>(F, 0));
    for (int u = 0; u < F; ++u)
        for (int v : adj[u]) A[u][v] = 1;

    auto refine = [&](vector<int>& col) -> vector<vector<int>> {
        while (true) {
            int max_c = *max_element(col.begin(), col.end()) + 1;
            vector<vector<int>> sig(F);
            for (int i = 0; i < F; ++i) {
                sig[i].reserve(adj[i].size() + 2);
                sig[i].push_back(col[i]);
                vector<int> nb;
                for (int v : adj[i]) nb.push_back(col[v]);
                sort(nb.begin(), nb.end());
                sig[i].insert(sig[i].end(), nb.begin(), nb.end());
            }
            vector<vector<int>> uniq = sig;
            sort(uniq.begin(), uniq.end());
            uniq.erase(unique(uniq.begin(), uniq.end()), uniq.end());
            vector<int> nxt(F);
            for (int i = 0; i < F; ++i)
                nxt[i] = (int)(lower_bound(uniq.begin(), uniq.end(), sig[i]) - uniq.begin());
            bool same = ((int)uniq.size() == max_c);
            col = std::move(nxt);
            if (same) {
                vector<vector<int>> cells(uniq.size());
                for (int i = 0; i < F; ++i) cells[col[i]].push_back(i);
                return cells;
            }
        }
    };

    vector<int> init_col(F);
    for (int i = 0; i < F; ++i) init_col[i] = (int)adj[i].size();

    string best;
    auto search = [&](auto&& self, vector<int> col) -> void {
        auto cells = refine(col);
        int target_cell = -1, target_sz = F + 1;
        for (int c = 0; c < (int)cells.size(); ++c) {
            if (cells[c].size() > 1 && (int)cells[c].size() < target_sz) {
                target_sz = (int)cells[c].size();
                target_cell = c;
            }
        }
        if (target_cell == -1) {
            vector<int> perm(F);
            for (int c = 0; c < F; ++c) perm[c] = cells[c][0];
            string s(F * (F - 1) / 2, '0');
            int k = 0;
            for (int i = 0; i < F; ++i)
                for (int j = i + 1; j < F; ++j) {
                    if (A[perm[i]][perm[j]]) s[k] = '1';
                    ++k;
                }
            if (best.empty() || s < best) best = std::move(s);
            return;
        }
        int num_c = (int)cells.size();
        for (int v : cells[target_cell]) {
            vector<int> nxt_col = col;
            for (int u : cells[target_cell]) if (u != v) nxt_col[u] = num_c;
            self(self, std::move(nxt_col));
        }
    };
    search(search, init_col);
    return best;
}

struct Patch {
    vector<vector<int>> adj;
    vector<int> rem;
    vector<int> C;
};

struct LazyNode {
    vector<vector<int>> adj;
    string canon;
};

struct SpecRec {
    string canon;
    vector<vector<int>> adj;
};

string deg_str(const vector<vector<int>>& adj) {
    string s;
    for (const auto& nb : adj) s.push_back((char)('0' + nb.size()));
    return s;
}

int main() {
    int n_min = 20, n_max = 60;

    for (int n = n_min; n <= n_max; n += 2) {
        if (n == 22) { cout << "C22 (F=13): spirals=0 iso=0 col21=0 col11=0 col12=0 col31=0 col13=0 colA=0 min_ch_gap=inf dt=0s\n" << flush; continue; }
        int F = n / 2 + 2;
        auto t0 = chrono::steady_clock::now();

        // Lazy isomorphism deduplication keyed by charpoly_hash(2A+D):
        // isomorphic graphs ALWAYS have equal h21, so canonical_graph_label runs ONLY on h21 collisions!
        unordered_map<uint64_t, vector<LazyNode>> lazy_iso;
        unordered_map<uint64_t, vector<SpecRec>> by_21, by_11, by_12, by_31, by_13, by_10;
        vector<double> ch_vals;
        long long spirals = 0;
        long long iso_count = 0;

        Patch st;
        st.adj.assign(F, {});
        st.rem.assign(F, 0);

        auto do_add = [&](Patch& p, int u, int v) -> bool {
            if (u == v || p.rem[u] <= 0 || p.rem[v] <= 0) return false;
            for (int w : p.adj[u]) if (w == v) return false;
            p.adj[u].push_back(v);
            p.adj[v].push_back(u);
            p.rem[u]--;
            p.rem[v]--;
            return true;
        };

        auto dfs = [&](auto&& self, int v, int p5, int p6, Patch p) -> void {
            if (v == F) {
                if (p.C.size() != 3) return;
                for (int i = 0; i < F; ++i) if (p.rem[i] != 0) return;
                spirals++;

                uint64_t h21 = charpoly_hash(F, p.adj, 2, 1);
                auto& bucket = lazy_iso[h21];
                string cur_canon;
                bool is_new = false;
                if (bucket.empty()) {
                    bucket.push_back({p.adj, ""});
                    is_new = true;
                } else {
                    if (bucket[0].canon.empty()) bucket[0].canon = canonical_graph_label(F, bucket[0].adj);
                    cur_canon = canonical_graph_label(F, p.adj);
                    bool found = false;
                    for (const auto& node : bucket) {
                        if (node.canon == cur_canon) { found = true; break; }
                    }
                    if (!found) {
                        bucket.push_back({p.adj, cur_canon});
                        is_new = true;
                    }
                }
                if (!is_new) return;
                iso_count++;

                ch_vals.push_back(calc_ch_jacobi(F, p.adj, 0.5, 0.25));

                uint64_t h11 = charpoly_hash(F, p.adj, 1, 1);
                uint64_t h12 = charpoly_hash(F, p.adj, 1, 2);
                uint64_t h31 = charpoly_hash(F, p.adj, 3, 1);
                uint64_t h13 = charpoly_hash(F, p.adj, 1, 3);
                uint64_t h10 = charpoly_hash(F, p.adj, 1, 0);

                auto check_col = [&](unordered_map<uint64_t, vector<SpecRec>>& mp, uint64_t h, const char* lbl) {
                    auto& vec = mp[h];
                    for (const auto& prev : vec) {
                        cout << "COLLISION [" << lbl << "] C" << n << " (F=" << F << "):\n";
                        cout << "  iso1 degs=" << deg_str(prev.adj) << "\n";
                        cout << "  iso2 degs=" << deg_str(p.adj) << "\n";
                        if (string(lbl) != "A_ONLY") {
                            for (int i = 0; i < F; ++i) { cout << "    A " << i << ":"; for (int w : prev.adj[i]) cout << " " << w; cout << "\n"; }
                            for (int i = 0; i < F; ++i) { cout << "    B " << i << ":"; for (int w : p.adj[i]) cout << " " << w; cout << "\n"; }
                        }
                        cout << flush;
                    }
                    if (vec.size() < 4) vec.push_back({cur_canon, p.adj});
                };
                check_col(by_21, h21, "2A+D");
                check_col(by_11, h11, "A+D");
                check_col(by_12, h12, "A+2D");
                check_col(by_31, h31, "3A+D");
                check_col(by_13, h13, "A+3D");
                check_col(by_10, h10, "A_ONLY");
                return;
            }
            for (int d : {5, 6}) {
                if (v == 0 && d != 5) continue;
                if (d == 5 && p5 == 0) continue;
                if (d == 6 && p6 == 0) continue;
                Patch np = p;
                np.rem[v] = d;
                if (v == 0) {
                    self(self, 1, p5 - (d == 5), p6 - (d == 6), std::move(np));
                } else if (v == 1) {
                    if (!do_add(np, 0, 1)) continue;
                    self(self, 2, p5 - (d == 5), p6 - (d == 6), std::move(np));
                } else if (v == 2) {
                    if (!do_add(np, 0, 2) || !do_add(np, 1, 2)) continue;
                    np.C = {0, 1, 2};
                    self(self, 3, p5 - (d == 5), p6 - (d == 6), std::move(np));
                } else {
                    if (np.C.size() < 2) continue;
                    if (!do_add(np, v, np.C.back()) || !do_add(np, v, np.C.front())) continue;
                    np.C.push_back(v);
                    bool ok = true, changed = true;
                    while (changed && np.C.size() > 3) {
                        changed = false;
                        if (np.rem[np.C.front()] == 0) {
                            if (!do_add(np, np.C.back(), np.C[1])) { ok = false; break; }
                            np.C.erase(np.C.begin());
                            changed = true;
                            continue;
                        }
                        if (np.C.size() >= 4 && np.rem[np.C[np.C.size() - 2]] == 0) {
                            int idx = (int)np.C.size() - 2;
                            if (!do_add(np, np.C.back(), np.C[idx - 1])) { ok = false; break; }
                            np.C.erase(np.C.begin() + idx);
                            changed = true;
                            continue;
                        }
                    }
                    if (!ok) continue;
                    if (v < F - 1 && np.C.size() < 3) continue;
                    int rem_sum = 0;
                    for (int u : np.C) rem_sum += np.rem[u];
                    if (v < F - 1 && rem_sum == 0) continue;
                    self(self, v + 1, p5 - (d == 5), p6 - (d == 6), std::move(np));
                }
            }
        };

        dfs(dfs, 0, 12, F - 12, st);
        sort(ch_vals.begin(), ch_vals.end());
        double min_gap = numeric_limits<double>::infinity();
        for (size_t i = 1; i < ch_vals.size(); ++i) {
            double g = ch_vals[i] - ch_vals[i - 1];
            if (g < min_gap) min_gap = g;
        }
        double dt = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        cout << "C" << n << " (F=" << F << "): spirals=" << spirals << " iso=" << iso_count
             << " col21=" << (iso_count - (long long)by_21.size())
             << " col11=" << (iso_count - (long long)by_11.size())
             << " col12=" << (iso_count - (long long)by_12.size())
             << " col31=" << (iso_count - (long long)by_31.size())
             << " col13=" << (iso_count - (long long)by_13.size())
             << " colA="  << (iso_count - (long long)by_10.size())
             << " min_ch_gap=" << setprecision(6) << min_gap
             << " dt=" << dt << "s\n" << flush;
    }
    return 0;
}
