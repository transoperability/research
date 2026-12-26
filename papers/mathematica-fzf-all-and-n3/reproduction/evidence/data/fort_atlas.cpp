#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using Mask = std::uint32_t;
using Edge = std::pair<int, int>;
using Graph = std::array<Mask, 15>;

int pop(Mask mask) {
    return __builtin_popcount(mask);
}

Graph attach(int n, const std::vector<Edge>& edges, int left, int right, int internal) {
    Graph adjacency{};
    const auto add = [&adjacency](int u, int v) {
        adjacency[u] |= Mask(1) << v;
        adjacency[v] |= Mask(1) << u;
    };
    for (auto [u, v] : edges) {
        add(u, v);
    }
    add(left, n);
    for (int i = 1; i < internal; ++i) {
        add(n+i-1,n+i);
    }
    add(n+internal-1,right);
    return adjacency;
}

bool is_fort(const Graph& neighbors, Mask vertices, Mask subset) {
    for (Mask outside = vertices ^ subset; outside; outside &= outside - 1) {
        int v = __builtin_ctz(outside);
        Mask entering = neighbors[v] & subset;
        if (entering && !(entering & (entering - 1))) {
            return false;
        }
    }
    return true;
}

// The minimum number of chosen nodes meeting every fort in k+1 places.
// Return -1 when even the full vertex set fails.
int minimum(const Graph& neighbors, int n, int target) {
    Mask vertices = (Mask(1) << n) - 1;
    for (Mask subset = 1; subset <= vertices; ++subset) {
        if (pop(subset) < target && is_fort(neighbors,vertices,subset)) {
            return -1;
        }
    }

    std::vector<unsigned char> contains_fort(vertices+1,0);
    std::vector<Mask> minimal_forts;
    for (Mask subset = 1; subset <= vertices; ++subset) {
        bool proper = false;
        for (Mask bits = subset; bits; bits &= bits-1) {
            Mask removed = bits & (~bits + 1);
            if (contains_fort[subset ^ removed]) {
                proper = true;
                break;
            }
        }
        if (proper) {
            contains_fort[subset] = 1;
        } else if (is_fort(neighbors,vertices,subset)) {
            contains_fort[subset] = 1;
            minimal_forts.push_back(subset);
        }
    }

    std::sort(minimal_forts.begin(),minimal_forts.end(),[](Mask a, Mask b) {
        return pop(a) < pop(b);
    });
    int best = n;
    for (Mask subset = 1; subset <= vertices; ++subset) {
        int size = pop(subset);
        if (target <= size && size < best &&
                std::all_of(minimal_forts.begin(),minimal_forts.end(),[subset,target](Mask fort) {
                    return pop(subset & fort) >= target;
                })) {
            best = size;
        }
    }
    return best;
}

int main(int argc, char** argv) {
    if (argc != 2) {
        throw std::invalid_argument("atlas input path required");
    }
    std::ifstream file(argv[1]);
    if (!file) {
        throw std::runtime_error("cannot read atlas");
    }
    std::array<int,8> roots{};
    std::array<int,8> finite{};
    std::array<int,8> graphs{};
    int n,m;
    while (file >> n >> m) {
        if (n < 2 || n > 7 || m < 0 || m > n*(n-1)/2) {
            throw std::runtime_error("invalid atlas record");
        }
        ++graphs[n];
        std::vector<Edge> edges(m);
        for (auto& [u,v] : edges) {
            if (!(file >> u >> v) || u < 0 || u >= v || v >= n) {
                throw std::runtime_error("invalid atlas edge");
            }
        }
        for (int left=0; left<n; ++left) {
            for (int right=left+1; right<n; ++right) {
                ++roots[n];
                const int lo=minimum(attach(n,edges,left,right,6),n+6,4);
                if (lo < 0) {
                    continue;
                }
                const int hi=minimum(attach(n,edges,left,right,7),n+7,4);
                if (hi < 0) {
                    continue;
                }
                ++finite[n];
                if (lo != hi) {
                    std::cout << "COUNTEREXAMPLE " << n << " " << left << " " << right
                              << " " << lo << " " << hi << "\n";
                    for (auto [u,v] : edges) {
                        std::cout << u << "-" << v << " ";
                    }
                    std::cout << "\n";
                    return 2;
                }
            }
        }
    }
    if (graphs != std::array<int,8>{0,0,2,4,11,34,156,1044}) {
        throw std::runtime_error("wrong atlas census");
    }
    const std::vector<Edge> witness={{0,3},{0,5},{0,7},{1,2},{1,7},{2,3},{2,5},{3,4},{5,6}};
    const int lo=minimum(attach(8,witness,0,1,6),14,4);
    const int hi=minimum(attach(8,witness,0,1,7),15,4);
    if (lo != 11 || hi != 12) {
        throw std::runtime_error("eight-vertex control witness failed");
    }
    for (int k=2;k<=7;++k) {
        std::cout << "order=" << k << " atlas_graphs=" << graphs[k] << " root_pairs=" << roots[k]
                  << " finite_both=" << finite[k] << " unequal=0\n";
    }
    std::cout << "PASS eight-vertex witness " << lo << " -> " << hi << "\n";
}
