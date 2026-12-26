/* Independent direct representative and distance census at n=21, d=10. */
#include <stdint.h>
#include <stdio.h>

enum { N = 21, ALL = (1u << N) - 1u, MAX_ORBITS = 3000 };
struct orbit { uint32_t word; unsigned length; };

static uint32_t rotate(uint32_t x) {
    return ((x >> 1) | (x << (N - 1))) & ALL;
}

static unsigned weight(uint32_t x) {
    return (unsigned)__builtin_popcount(x);
}

static int compatible(uint32_t left, uint32_t right) {
    uint32_t current = right;
    do {
        if (weight(left ^ current) < 10) {
            return 0;
        }
        current = rotate(current);
    } while (current != right);
    return 1;
}

int main(void) {
    struct orbit list[MAX_ORBITS];
    unsigned counts[N + 1] = {0}, edges[N + 1][N + 1] = {{0}};
    unsigned size = 0;
    for (uint32_t word = 0; word <= ALL; ++word) {
        unsigned length = 1;
        uint32_t current = rotate(word);
        while (current != word && current > word && weight(current ^ word) >= 10) {
            ++length;
            current = rotate(current);
        }
        if (current == word) {
            if (size >= MAX_ORBITS) {
                return 1;
            }
            list[size++] = (struct orbit){word, length};
            ++counts[length];
        }
    }
    for (unsigned i = 0; i < size; ++i) {
        for (unsigned j = i + 1; j < size; ++j) {
            const unsigned a = list[i].length, b = list[j].length;
            if (compatible(list[i].word, list[j].word)) {
                ++edges[a < b ? a : b][a < b ? b : a];
            }
        }
    }
    for (unsigned a = 1; a <= N; ++a) {
        if (counts[a]) {
            printf("orbits[%u]=%u\n", a, counts[a]);
        }
        for (unsigned b = a; b <= N; ++b) {
            if (edges[a][b]) {
                printf("edges[%u,%u]=%u\n", a, b, edges[a][b]);
            }
        }
    }
    return 0;
}
