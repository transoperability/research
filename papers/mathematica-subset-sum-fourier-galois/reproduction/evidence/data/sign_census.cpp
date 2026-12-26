#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

struct Census {
    int length;
    int modulus;
    std::vector<int> canonical_representative;
    std::vector<int> sample;
    std::vector<int> tight_odd_witness;
    std::uint64_t count = 0;
    std::uint64_t singles = 0;
    std::uint64_t odd_count = 0;
    int min_odd_deficit = std::numeric_limits<int>::max();

    int canonical_sign(int entry) const {
        const int residue = entry % modulus;
        return std::min(residue, modulus - residue);
    }

    std::vector<int> orbit_key(const std::vector<int>& values) const {
        std::vector<int> least(length, modulus);
        for (int unit = 1; unit < modulus; unit += 2) {
            std::vector<int> scaled;
            for (int entry : values) {
                scaled.push_back(canonical_sign(unit * entry));
            }
            std::sort(scaled.begin(), scaled.end());
            least = std::min(least, scaled);
        }
        return least;
    }

    std::uint64_t rotate(std::uint64_t mask, int shift) const {
        const std::uint64_t domain = modulus == 64
            ? std::numeric_limits<std::uint64_t>::max()
            : (std::uint64_t(1) << modulus) - 1;
        return ((mask << shift) | (mask >> (modulus - shift))) & domain;
    }

    void visit(int depth, int next, std::uint64_t sums, bool all_odd) {
        if (depth == length) {
            ++count;
            const int deficit = modulus - __builtin_popcountll(sums);
            if (deficit == 1) {
                if (orbit_key(sample) != canonical_representative) {
                    throw std::runtime_error("unexpected deficit-one class");
                }
                ++singles;
            }
            if (all_odd) {
                ++odd_count;
                if (deficit < min_odd_deficit) {
                    min_odd_deficit = deficit;
                    tight_odd_witness = sample;
                }
            }
            return;
        }
        for (int entry = next; entry <= modulus / 2; ++entry) {
            sample[depth] = entry;
            visit(depth + 1, entry, sums | rotate(sums, entry), all_odd && entry % 2);
        }
    }

    explicit Census(int n) : length(n), modulus(1 << n), sample(n) {
        std::vector<int> seed;
        for (int k = 0; k < n - 1; ++k) seed.push_back(1 << k);
        seed.push_back(modulus / 2 - 1);
        canonical_representative = orbit_key(seed);
    }
};

std::uint64_t choose(int population, int size) {
    std::uint64_t result = 1;
    for (int i = 1; i <= size; ++i) {
        result = result * (population - i + 1) / i;
    }
    return result;
}

int main() {
    for (int n = 2; n <= 6; ++n) {
        Census census(n);
        census.visit(0, 1, 1, true);
        const int half = census.modulus / 2;
        if (census.count != choose(half + n - 1, n) ||
            census.odd_count != choose(half / 2 + n - 1, n) || !census.singles) {
            throw std::runtime_error("census size mismatch");
        }
        if (census.min_odd_deficit < (1 << ((n - 1) / 2))) {
            throw std::runtime_error("all-odd lower bound failed");
        }
        std::cout << "n=" << n << " tuples=" << census.count
                  << " deficit_one=" << census.singles
                  << " odd=" << census.odd_count << " min_odd=" << census.min_odd_deficit
                  << " witness=";
        for (int entry : census.tight_odd_witness) std::cout << ' ' << entry;
        std::cout << '\n';
    }
}
