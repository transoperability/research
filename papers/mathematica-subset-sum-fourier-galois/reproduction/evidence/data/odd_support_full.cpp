#include <bitset>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>

template<unsigned n> class Census {
    static constexpr unsigned modulus=1u<<n;
    using Residues=std::bitset<modulus>;
    unsigned minimum=modulus;
    std::uint64_t visited=0;

    void enumerate(unsigned used, unsigned first, Residues const &sums) {
        if (used==n) {
            ++visited;
            const unsigned miss=modulus-static_cast<unsigned>(sums.count());
            if (miss<minimum) minimum=miss;
            return;
        }
        for (unsigned added=first;added<modulus/2;added+=2) {
            const Residues expanded=sums|(sums<<added)|(sums>>(modulus-added));
            enumerate(used+1,added,expanded);
        }
    }

public:
    void run(std::uint64_t expected_count,unsigned expected_minimum) {
        Residues initial;
        initial.set(0);
        initial.set(1);
        enumerate(1,1,initial);
        if (visited!=expected_count || minimum!=expected_minimum)
            throw std::runtime_error("unpruned census disagrees");
        std::cout << "n=" << n << " checked=" << visited << " min=" << minimum << '\n';
    }
};

int main() {
    Census<7>().run(2324784,10);
    Census<8>().run(1198774720ULL,17);
}
