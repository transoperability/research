#include <array>
#include <bit>
#include <bitset>
#include <charconv>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Mask = std::uint32_t;
using Count = std::uint64_t;
using EdgeSet = std::bitset<20349>;  // binomial(21, 5)
using Header = std::vector<Count>;
using OrderCones = std::pair<EdgeSet, EdgeSet>;
using Partition = std::array<Mask, 4>;

Count choose(int n, int k) {
    if (n < k || k < 0) return 0;
    Count result = 1;
    for (int step = 1; step <= k; ++step) {
        result = result * (n - step + 1) / step;
    }
    return result;
}

// For equal-rank subsets, a lies below b iff each initial segment
// contains at least as many elements of a as of b.
bool below(Mask a, Mask b) {
    while (a && b) {
        if (std::countr_zero(a) > std::countr_zero(b)) return false;
        a &= a - 1;
        b &= b - 1;
    }
    return true;
}

struct State {
    EdgeSet available;
    EdgeSet required;
};

class Domain {
public:
    Domain(int points, int rank, bool four_cover)
        : partition_union_((Mask{1} << (4 * rank)) - 1) {
        const Mask end = Mask{1} << points;
        const Mask first_forbidden = every_fourth(rank);
        edge_index_.resize(end, -1);
        for (Mask mask = 1; mask < end; ++mask) {
            if (std::popcount(mask) != rank) continue;
            if (four_cover ? std::popcount(mask & 15u) != 1
                           : below(first_forbidden, mask)) continue;
            const auto index = labels_.size();
            edge_index_[mask] = static_cast<int>(index);
            labels_.push_back(mask);
            initial_.set(index);
            int tail = 0;
            for (int point = points - 1; point >= 0 && (mask & (Mask{1} << point)); --point) {
                ++tail;
            }
            by_tail_[tail].set(index);
        }
    }

    Count verify(std::istream& input, const Header& expected, Count budget,
                 const std::vector<Mask>& forced, int extension) {
        if (read_record(input) != expected) throw std::runtime_error("incorrect header");
        std::array<Count, 6> weights{};
        for (int tail = 0; tail <= 5; ++tail) {
            weights[tail] = extension < 0 ? 1 : choose(extension + tail, tail);
        }
        State start{initial_, {}};
        for (Mask mask : forced) start.required |= cones(mask).first;
        std::vector<State> pending{std::move(start)};
        Count partitions = 0;
        while (!pending.empty()) {
            auto state = std::move(pending.back());
            pending.pop_back();
            if (weight(state.available, weights) <= budget) continue;
            const Header record = read_record(input);
            if (record.size() != 4) throw std::runtime_error("partition must have four parts");
            Partition parts{};
            Mask covered = 0;
            for (int i = 0; i < 4; ++i) {
                if (record[i] >= edge_index_.size()) throw std::runtime_error("edge outside board");
                const Mask part = static_cast<Mask>(record[i]);
                if (covered & part) throw std::runtime_error("partition parts intersect");
                if (!state.available.test(index(part))) throw std::runtime_error("part unavailable");
                parts[i] = part;
                covered |= part;
            }
            if (covered != partition_union_) throw std::runtime_error("wrong partition union");
            ++partitions;

            // The certificate stores children depth first. Put siblings on the
            // stack in reverse order, discharging contradictory siblings here.
            std::vector<State> children;
            auto prefix = state.required;
            for (Mask part : parts) {
                const auto& [lower, upper] = cones(part);
                if ((prefix & upper).none()) {
                    children.push_back({state.available & ~upper, prefix});
                }
                prefix |= lower;
            }
            for (auto child = children.rbegin(); child != children.rend(); ++child) {
                pending.push_back(std::move(*child));
            }
        }
        std::string extra;
        if (input >> extra) throw std::runtime_error("unexpected trailing certificate data");
        return partitions;
    }

private:
    static Mask every_fourth(int rank) {
        Mask result = 0;
        for (int pos = 4; pos <= 4 * rank; pos += 4) result |= Mask{1} << (pos - 1);
        return result;
    }

    static Header read_record(std::istream& input) {
        std::string line;
        if (!std::getline(input, line)) throw std::runtime_error("missing certificate record");
        std::istringstream fields(line);
        Header record;
        std::string token;
        while (fields >> token) {
            Count value;
            const auto end = token.data() + token.size();
            const auto parsed = std::from_chars(token.data(), end, value);
            if (parsed.ec != std::errc{} || parsed.ptr != end) {
                throw std::runtime_error("non-integer certificate field");
            }
            record.push_back(value);
        }
        return record;
    }

    Count weight(const EdgeSet& edges, const std::array<Count, 6>& weights) const {
        Count total = 0;
        for (std::size_t tail = 0; tail < weights.size(); ++tail) {
            total += weights[tail] * (edges & by_tail_[tail]).count();
        }
        return total;
    }

    std::size_t index(Mask mask) const {
        if (mask >= edge_index_.size() || edge_index_[mask] < 0) {
            throw std::runtime_error("edge outside candidate domain");
        }
        return static_cast<std::size_t>(edge_index_[mask]);
    }

    const OrderCones& cones(Mask mask) {
        index(mask);
        const auto [entry, inserted] = cones_.try_emplace(mask);
        if (inserted) {
            auto& [lower, upper] = entry->second;
            for (std::size_t i = 0; i < labels_.size(); ++i) {
                if (below(labels_[i], mask)) lower.set(i);
                if (below(mask, labels_[i])) upper.set(i);
            }
        }
        return entry->second;
    }

    Mask partition_union_;
    std::vector<int> edge_index_;
    std::vector<Mask> labels_;
    EdgeSet initial_;
    std::array<EdgeSet, 6> by_tail_;
    std::map<Mask, OrderCones> cones_;
};

Count replay(Domain& domain, const std::filesystem::path& path, const Header& header,
             Count budget, const std::vector<Mask>& forced, int extension = -1) {
    std::ifstream stream(path);
    if (!stream) throw std::runtime_error("cannot open " + path.string());
    try {
        return domain.verify(stream, header, budget, forced, extension);
    } catch (const std::exception& error) {
        throw std::runtime_error(path.string() + ": " + error.what());
    }
}

Count cover_edges(int n) {
    return 6 * choose(n - 4, 3) + 4 * choose(n - 4, 2) + choose(n - 4, 1);
}

int main(int argc, char** argv) {
    try {
        const std::filesystem::path root = argc == 2 ? argv[1] : "certificates";
        const auto unit = root / "unit";
        const auto weighted = root / "weighted";
        constexpr Mask avoids_triple = 248;
        constexpr Mask leaves_nineteen = 524303;
        Count unit_records = 0;
        for (int rank = 2; rank <= 5; ++rank) {
            Domain domain(21, rank, false);
            const auto bound = choose(21, rank) - choose(18, rank);
            unit_records += replay(domain, unit / ("rank" + std::to_string(rank) + ".cert"),
                                   {21, static_cast<Count>(rank), 4, bound}, bound, {});
            if (rank == 5) {
                unit_records += replay(domain, unit / "rank5_equality.cert",
                    {21,5,4,11780,avoids_triple},11780,{avoids_triple});
                unit_records += replay(domain, unit / "rank5_noncover.cert",
                    {21,5,4,11628,avoids_triple},11628,{avoids_triple});
                unit_records += replay(domain, unit / "rank5_noncover21_equality.cert",
                    {21,5,4,11627,avoids_triple,leaves_nineteen},11627,
                    {avoids_triple,leaves_nineteen});
            }
        }
        Domain full(20, 5, false);
        Domain cover(20, 5, true);
        const auto strict_cap = 11627 - cover_edges(21);
        const auto strict_cases = replay(cover, weighted / "021_1.cert",
            {21,1,strict_cap,avoids_triple}, strict_cap, {avoids_triple}, 1);
        Count weighted_records = strict_cases;
        for (int n = 22; n <= 139; ++n) {
            const auto target = n == 22 ? 13776 :
                choose(n,5) - choose(n-3,5) - choose(n-8,4) + 1;
            for (int mode = 0; mode < 2; ++mode) {
                const auto bound = target - mode * cover_edges(n);
                std::ostringstream name;
                name << std::setfill('0') << std::setw(3) << n << '_' << mode << ".cert";
                weighted_records += replay(mode == 0 ? full : cover, weighted / name.str(),
                    {static_cast<Count>(n),static_cast<Count>(mode),bound,avoids_triple},
                    bound,{avoids_triple},n-20);
            }
        }
        std::cout << "PARTITION_REPLAY_PASS unit=7 unit_records=" << unit_records
                  << " weighted=237 weighted_records=" << weighted_records
                  << " four_cover_21=" << strict_cases << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
