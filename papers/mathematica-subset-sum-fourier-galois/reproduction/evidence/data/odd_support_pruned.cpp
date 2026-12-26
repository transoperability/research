#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

std::uint64_t choose(int n, int r) {
    std::uint64_t result = 1;
    for (int i = 1; i <= r; ++i) result = result * (n - i + 1) / i;
    return result;
}

template<int Words> struct Search {
    using Bits = std::array<std::uint64_t, Words>;
    const int length;
    const int modulus = 64 * Words;
    const int choices = modulus / 4;
    const int lower;
    std::vector<int> example;
    std::vector<int> witness;
    int best;
    std::uint64_t checked=0;
    std::uint64_t excluded_by_support_bound=0;

    explicit Search(int n, int bound)
       : length(n), lower(bound), example(n,1), witness(n,1), best(modulus-n-1) {}

    static int count(Bits const &s) {
        int result=0;
        for (auto word : s) result+=__builtin_popcountll(word);
        return result;
    }

    static Bits append(Bits const &s, int shift) {
        Bits result=s;
        const int wordShift=shift/64;
        const int bitShift=shift%64;
        for (int i=0;i<Words;++i) {
            const int j=(i+Words-wordShift)%Words;
            result[i] |= (s[j]<<bitShift)|(s[(j+Words-1)%Words]>>(64-bitShift));
        }
        return result;
    }

    void visit(int depth,int next,Bits const &sums,int cardinality) {
        if (depth==length) {
            ++checked;
            const int deficit=modulus-cardinality;
            if (deficit<best) {
                best=deficit;
                witness=example;
            }
            return;
        }
        if (cardinality*(1<<(length-depth))<=modulus-best) {
            excluded_by_support_bound+=choose(choices-next+length-depth-1,length-depth);
            return;
        }
        for (int index=next;index<choices;++index) {
            const int residue=2*index+1;
            example[depth]=residue;
            const auto image=append(sums,residue);
            visit(depth+1,index,image,count(image));
        }
    }

    void run() {
        Bits seed{};
        seed[0]=3;
        visit(1,0,seed,2);
        const auto total=choose(choices+length-2,length-1);
        if (checked+excluded_by_support_bound!=total || best<lower)
            throw std::runtime_error("census invariant failed");
        std::cout << length << ": candidates=" << total
                  << " checked=" << checked << " pruned=" << excluded_by_support_bound
                  << " min=" << best << " witness";
        for (int entry:witness) std::cout << ' ' << entry;
        std::cout << '\n';
    }
};

int main(int argc,char **argv) {
    if (argc!=2) return 2;
    const int n=std::stoi(argv[1]);
    if (n==7) Search<2>(7,8).run();
    else if (n==8) Search<4>(8,10).run();
    else return 2;
}
