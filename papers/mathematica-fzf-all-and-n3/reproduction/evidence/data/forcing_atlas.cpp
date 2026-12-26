#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using Mask = std::uint32_t;
using Edge = std::pair<int,int>;
using Graph = std::array<Mask,15>;

Graph attached_graph(int order, const std::vector<Edge>& edges, int u, int v, int length) {
    Graph graph{};
    const auto connect = [&graph](int a, int b) {
        graph[a] |= Mask(1)<<b;
        graph[b] |= Mask(1)<<a;
    };
    for (const auto& [a,b] : edges) {
        connect(a,b);
    }
    for (int step=0;step<=length;++step) {
        connect(step==0 ? u : order+step-1,step==length ? v : order+step);
    }
    return graph;
}

Mask forced_closure(const Graph& graph, Mask full, Mask colored) {
    while (true) {
        Mask next=colored;
        for (Mask open=colored;open;open &= open-1) {
            Mask available=graph[__builtin_ctz(open)] & (full ^ colored);
            if (available && (available & (available-1))==0) {
                next |= available;
            }
        }
        if (next==colored) {
            return next;
        }
        colored=next;
    }
}

bool full_seed_survives(const Graph& graph, int size) {
    const Mask full=(Mask(1)<<size)-1;
    for (int a=0;a<size;++a) {
        for (int b=a+1;b<size;++b) {
            for (int c=b+1;c<size;++c) {
                Mask missing=(Mask(1)<<a)|(Mask(1)<<b)|(Mask(1)<<c);
                if (forced_closure(graph,full,full ^ missing)!=full) {
                    return false;
                }
            }
        }
    }
    return true;
}

int exact_minimum(const Graph& graph, int size) {
    const Mask full=(Mask(1)<<size)-1;
    std::vector<unsigned char> previous(full+1,0), working(full+1,0);
    for (Mask set=1;set<=full;++set) {
        previous[set]=(forced_closure(graph,full,set)==full);
    }
    for (int deletions=1;deletions<=3;++deletions) {
        for (Mask candidate=1;candidate<=full;++candidate) {
            if (__builtin_popcount(candidate)<=deletions) {
                working[candidate]=0;
                continue;
            }
            bool survives=true;
            for (Mask remaining=candidate;remaining;remaining &= remaining-1) {
                Mask removed=remaining & (~remaining+1);
                if (!previous[candidate ^ removed]) {
                    survives=false;
                    break;
                }
            }
            working[candidate]=survives;
        }
        previous.swap(working);
    }
    int best=size+1;
    for (Mask set=1;set<=full;++set) {
        if (previous[set] && __builtin_popcount(set)<best) {
            best=__builtin_popcount(set);
        }
    }
    return best==size+1 ? -1 : best;
}

int main(int argc,char** argv) {
    if (argc!=2) {
        throw std::invalid_argument("atlas input path required");
    }
    std::ifstream input(argv[1]);
    if (!input) {
        throw std::runtime_error("cannot read atlas");
    }
    std::array<int,8> atlas{}, pairs{}, finite{};
    int order,edge_count;
    while (input >> order >> edge_count) {
        if (order<2 || order>7 || edge_count<0 || edge_count>order*(order-1)/2) {
            throw std::runtime_error("invalid atlas record");
        }
        std::vector<Edge> edges(edge_count);
        for (auto& [u,v] : edges) {
            if (!(input >> u >> v) || u<0 || u>=v || v>=order) {
                throw std::runtime_error("invalid atlas edge");
            }
        }
        ++atlas[order];
        for (int u=0;u<order;++u) {
            for (int v=u+1;v<order;++v) {
                ++pairs[order];
                Graph lo=attached_graph(order,edges,u,v,6);
                Graph hi=attached_graph(order,edges,u,v,7);
                if (!full_seed_survives(lo,order+6) || !full_seed_survives(hi,order+7)) {
                    continue;
                }
                ++finite[order];
                int minimum_lo=exact_minimum(lo,order+6);
                int minimum_hi=exact_minimum(hi,order+7);
                if (minimum_lo<0 || minimum_hi<0 || minimum_lo!=minimum_hi) {
                    std::cout << "COUNTEREXAMPLE " << order << " " << u << " " << v
                              << " " << minimum_lo << " " << minimum_hi << "\n";
                    return 2;
                }
            }
        }
    }
    if (atlas!=std::array<int,8>{0,0,2,4,11,34,156,1044}) {
        throw std::runtime_error("wrong atlas census");
    }
    const std::vector<Edge> witness={{0,3},{0,5},{0,7},{1,2},{1,7},{2,3},{2,5},{3,4},{5,6}};
    if (exact_minimum(attached_graph(8,witness,0,1,6),14)!=11 ||
        exact_minimum(attached_graph(8,witness,0,1,7),15)!=12) {
        throw std::runtime_error("eight-vertex control witness failed");
    }
    for (int n=2;n<=7;++n) {
        std::cout << "order=" << n << " atlas_graphs=" << atlas[n] << " root_pairs=" << pairs[n]
                  << " finite_both=" << finite[n] << " unequal=0\n";
    }
    std::cout << "PASS eight-vertex witness 11 -> 12\n";
}
