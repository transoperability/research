#include <algorithm>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using Edge = uint32_t;
using Bits = std::vector<uint64_t>;

class Search {
    int k, quota, board, target, words;
    bool coverFour;
    std::vector<Bits> weightGroups;
    std::vector<int> weights;
    static int binomial(int n, int k) {
        int64_t value = 1;
        for (int i = 1; i <= k; ++i) value = value * (n - i + 1) / i;
        return static_cast<int>(value);
    }
    Edge allBoard;
    std::vector<Edge> edges;
    std::vector<int> index;
    std::vector<Bits> upper;
    std::vector<int> failedThreshold;
    std::vector<uint64_t> failureNode;
    std::vector<std::vector<int>> splitChoices;
    std::ostream* certificate;
    uint64_t nodes = 0;
    uint64_t matchNodes = 0;



    static bool has(const Bits& bits, int i) {
        return ((bits[i / 64] >> (i % 64)) & 1) != 0;
    }

    static void add(Bits& bits, int i) {
        bits[i / 64] |= uint64_t{1} << (i % 64);
    }

    static bool leq(Edge a, Edge b) {
        while (a != 0) {
            if (std::countr_zero(a) > std::countr_zero(b)) return false;
            a &= a - 1;
            b &= b - 1;
        }
        return true;
    }

    bool permitted(Edge edge) const {
        if (coverFour) return std::popcount(edge & 15u) == 1;
        for (int rank = 1; edge; ++rank) {
            if (std::countr_zero(edge) + 1 < rank * quota) return true;
            edge &= edge - 1;
        }
        return false;
    }

    int loss(const Bits& allowed, int i) const {
        int out = 0;
        for (size_t b = 0; b < weights.size(); ++b) {
            int multiplicity = 0;
            for (int j = 0; j < words; ++j)
                multiplicity += std::popcount(allowed[j] & upper[i][j] & weightGroups[b][j]);
            out += multiplicity * weights[b];
        }
        return out;
    }

    void buildChoices(Edge rem) {
        const Edge first = std::bit_floor(rem);
        const Edge tail = rem ^ first;
        Edge positions[30];
        int m = 0;
        for (Edge tmp = tail; tmp; tmp &= tmp - 1) positions[m++] = tmp & (0u - tmp);
        Edge subset = (Edge{1} << (k - 1)) - 1;
        if (k == 1) throw std::runtime_error("rank one is not supported");
        const Edge end = Edge{1} << m;
        while (subset < end) {
            Edge edge = first;
            for (Edge tmp = subset; tmp; tmp &= tmp - 1) edge |= positions[std::countr_zero(tmp)];
            const int id = index[edge];
            if (id >= 0 && (std::popcount(rem) != 2 * k || index[rem ^ edge] >= 0))
                splitChoices[rem].push_back(id);
            const Edge low = subset & (0u - subset);
            const Edge extended = subset + low;
            subset = extended | (((extended ^ subset) >> 2) / low);
        }
        splitChoices[rem].push_back(-1);
    }

    bool partition(Edge rem, int q, const std::vector<int>& losses, int minLoss,
                   std::vector<int>& chosen) {
        ++matchNodes;
        if (failureNode[rem] == nodes && failedThreshold[rem] <= minLoss) return false;
        if (splitChoices[rem].empty()) buildChoices(rem);
        for (int id : splitChoices[rem]) {
            if (id < 0) break;
            if (losses[id] < minLoss) continue;
            if (q == 2) {
                const int partner = index[rem ^ edges[id]];
                if (losses[partner] < minLoss) continue;
                chosen.push_back(id);
                chosen.push_back(partner);
                return true;
            } else {
                chosen.push_back(id);
                if (partition(rem ^ edges[id], q - 1, losses, minLoss, chosen)) return true;
                chosen.pop_back();
            }
        }
        failureNode[rem] = nodes;
        failedThreshold[rem] = minLoss;
        return false;
    }

    bool bound(Bits allowed, Bits required, int size) {
        ++nodes;
        if (nodes % 1000 == 0)
            std::cerr << "nodes=" << nodes << " partition_nodes=" << matchNodes << " size=" << size << "\n";
        if (size <= target) return true;
        std::vector<int> losses(edges.size(), -1);
        const int need = size - target;
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            if ((edges[i] & ~allBoard) != 0 || !has(allowed, i)) continue;
            const int removal = loss(allowed, i);
            if (removal >= need) add(required, i);
            losses[i] = has(required, i) ? std::max(removal, need) : removal;
        }
        std::vector<int> conflict;
        if (partition(allBoard, quota, losses, need, conflict)) {
            writeConflict(conflict);
            return true;
        }
        if (!partition(allBoard, quota, losses, 1, conflict)) {
            std::cout << "COUNTEREXAMPLE size=" << size << "\n";
            for (int i = 0; i < static_cast<int>(edges.size()); ++i)
                if (has(allowed, i)) std::cout << edges[i] << '\n';
            return false;
        }
        int low = need;
        for (int i : conflict) low = std::min(low, losses[i]);
        int high = need;
        while (low + 1 < high) {
            int mid = (low + high) / 2;
            std::vector<int> candidate;
            if (partition(allBoard, quota, losses, mid, candidate)) {
                conflict = std::move(candidate);
                low = mid;
            } else {
                high = mid;
            }
        }
        std::sort(conflict.begin(), conflict.end(), [&](int a, int b) { return losses[a] > losses[b]; });
        writeConflict(conflict);
        for (int i : conflict) {
            if (losses[i] >= need) continue;
            bool canOmit = true;
            for (int j = 0; j < words && canOmit; ++j)
                canOmit = (required[j] & upper[i][j]) == 0;
            if (canOmit) {
                Bits child = allowed;
                for (int j = 0; j < words; ++j) child[j] &= ~upper[i][j];
                if (!bound(std::move(child), required, size - losses[i])) return false;
            }
            for (int j = 0; j <= i; ++j)
                if ((edges[j] & ~allBoard) == 0 && leq(edges[j], edges[i])) add(required, j);
        }
        return true;
    }

    void writeConflict(const std::vector<int>& conflict) const {
        if (certificate == nullptr) return;
        for (int id : conflict) *certificate << edges[id] << ' ';
        *certificate << '\n';
    }

public:
    Search(int n, int k, int quota, int target, std::ostream* certificate, bool coverFour)
        : k(k), quota(quota), board(k * quota), target(target), words(0), coverFour(coverFour),
          allBoard((Edge{1} << board) - 1), index(Edge{1} << board, -1),
          failedThreshold(Edge{1} << board), failureNode(Edge{1} << board),
          splitChoices(Edge{1} << board), certificate(certificate) {
        for (Edge e = 0; e <= allBoard; ++e) {
            if (std::popcount(e) != k || !permitted(e)) continue;
            if ((e & ~allBoard) == 0) index[e] = static_cast<int>(edges.size());
            edges.push_back(e);
        }
        words = (static_cast<int>(edges.size()) + 63) / 64;
        weightGroups.assign(k + 1, Bits(words));
        for (int b = 0; b <= k; ++b) weights.push_back(binomial(n - board + b, b));
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            int b = 0;
            while (b < k && (edges[i] & (Edge{1} << (board - 1 - b)))) ++b;
            add(weightGroups[b], i);
        }
        upper.resize(edges.size());
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) {
            if ((edges[i] & ~allBoard) != 0) continue;
            upper[i].resize(words);
            for (int j = i; j < static_cast<int>(edges.size()); ++j)
                if (leq(edges[i], edges[j])) add(upper[i], j);
        }
        std::cerr << "admissible=" << edges.size() << " target=" << target << '\n';
    }

    bool run(const std::vector<Edge>& forcedEdges) {
        Bits all(words);
        for (int i = 0; i < static_cast<int>(edges.size()); ++i) add(all, i);
        Bits required(words);
        for (Edge forced : forcedEdges) {
            if ((forced & ~allBoard) != 0 || index[forced] < 0) return false;
            for (int i = 0; i <= index[forced]; ++i)
                if ((edges[i] & ~allBoard) == 0 && leq(edges[i], forced)) add(required, i);
        }
        int initial = 0;
        for (size_t b = 0; b < weights.size(); ++b)
            for (auto word : weightGroups[b]) initial += std::popcount(word) * weights[b];
        const bool ok = bound(std::move(all), std::move(required), initial);
        std::cout << "nodes=" << nodes << " partition_nodes=" << matchNodes << '\n';
        return ok;
    }
};

int main(int argc, char** argv) {
    if (argc != 5) return 2;
    const int n = std::stoi(argv[1]);
    const int target = std::stoi(argv[2]);
    const int mode = std::stoi(argv[3]);
    if (n < 21 || n > 140 || target < 0 || (mode != 0 && mode != 1)) return 2;
    std::ofstream certificate(argv[4]);
    if (!certificate) return 2;
    certificate << n << ' ' << mode << ' ' << target << " 248\n";
    if (!Search(n, 5, 4, target, &certificate, mode == 1).run({248u})) return 1;
    if (!certificate) return 2;
    std::cout << "EXACT_UPPER_BOUND_PASS\n";
}
