// Direct 3-separation check for five questions on the 3 x 3 x 4 x 5 board.
#include <array>
#include <iostream>

using Word = std::array<int, 4>;
constexpr int secret_count = 180;
constexpr int pattern_count = 1 << 15;

int main() {
    // At least four columns must be represented. Two unused column colours
    // give a collision on secrets that differ in that coordinate alone.
    // Relabel columns to 0,1,2,3,4 or 0,0,1,2,3 in question order.
    // In the second case start with either question in the repeated column.
    // Relabel the other axes to make the first question 0000. The other four
    // questions independently use one of 36 first-three-coordinate words.
    constexpr int choices = 36;
    constexpr int candidates = choices * choices * choices * choices;
    std::array<Word, secret_count> words{};
    for (int i = 0; i < secret_count; ++i) {
        words[i] = {i / 60, i / 20 % 3, i / 5 % 4, i % 5};
    }
    std::array<std::array<int, secret_count>, secret_count> score{};
    std::array<std::array<bool, secret_count>, secret_count> close{};
    for (int i = 0; i < secret_count; ++i) {
        for (int j = 0; j < secret_count; ++j) {
            for (int axis = 0; axis < 4; ++axis) {
                score[i][j] += words[i][axis] == words[j][axis];
            }
            close[i][j] = score[i][j] != 0;
        }
    }
    std::array<int, pattern_count> stamp{};
    std::array<int, pattern_count> head{};
    const std::array<std::array<int, 5>, 2> orders{{
        {{0, 1, 2, 3, 4}},
        {{0, 0, 1, 2, 3}},
    }};
    int total_separations = 0;
    int total_checked = 0;
    for (const auto& columns : orders) {
        int checked = 0;
        int separations = 0;
        for (int index = 0; index < candidates; ++index) {
            std::array<int, 5> questions{};
            int encoded = index;
            for (int q = 1; q < 5; ++q) {
                questions[q] = 5 * (encoded % choices) + columns[q];
                encoded /= choices;
            }
            if (questions[1] == questions[0]) {
                continue;
            }
            ++checked;
            ++total_checked;
            std::array<int, secret_count> next{};
            bool separated = true;
            for (int s = 0; s < secret_count && separated; ++s) {
                int pattern = 0;
                for (int q : questions) {
                    pattern = (pattern << 3) | score[q][s];
                }
                if (stamp[pattern] != total_checked) {
                    stamp[pattern] = total_checked;
                    head[pattern] = -1;
                }
                for (int t = head[pattern]; t != -1; t = next[t]) {
                    if (close[s][t]) {
                        separated = false;
                        break;
                    }
                }
                next[s] = head[pattern];
                head[pattern] = s;
            }
            separations += separated;
        }
        std::cout << (columns[1] == 0 ? 4 : 5) << " occupied columns: "
                  << checked << " lists; 3-separating=" << separations << '\n';
        total_separations += separations;
    }
    return !(total_checked == 3312576 && total_separations == 0);
}
