#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { MAX_VERTICES = 8 };
typedef uint32_t Graph;

static unsigned order;
static unsigned edge_count;
static Graph edge[MAX_VERTICES][MAX_VERTICES];
static uint8_t byte_neighbors[MAX_VERTICES][4][256];
static Graph toggle[256];

static void setup(unsigned n) {
    order = n;
    edge_count = 0;
    for (unsigned i = 0; i < n; ++i) {
        for (unsigned j = i + 1; j < n; ++j) {
            edge[i][j] = edge[j][i] = UINT32_C(1) << edge_count++;
        }
    }
    for (unsigned v = 0; v < n; ++v) {
        for (unsigned byte = 0; byte < 4; ++byte) {
            for (unsigned x = 0; x < 256; ++x) {
                Graph block = (Graph)x << (8 * byte);
                unsigned neighbors = 0;
                for (unsigned j = 0; j < n; ++j) {
                    if (j != v && (block & edge[v][j])) {
                        neighbors |= 1U << j;
                    }
                }
                byte_neighbors[v][byte][x] = (uint8_t)neighbors;
            }
        }
    }
    for (unsigned mask = 0; mask < (1U << n); ++mask) {
        Graph value = 0;
        for (unsigned i = 0; i < n; ++i) {
            for (unsigned j = i + 1; j < n; ++j) {
                if ((mask & (1U << i)) && (mask & (1U << j))) {
                    value |= edge[i][j];
                }
            }
        }
        toggle[mask] = value;
    }
}

static void decode(Graph graph, uint8_t adjacency[MAX_VERTICES]) {
    unsigned a = graph & 255;
    unsigned b = (graph >> 8) & 255;
    unsigned c = (graph >> 16) & 255;
    unsigned d = graph >> 24;
    for (unsigned v = 0; v < order; ++v) {
        adjacency[v] = byte_neighbors[v][0][a] | byte_neighbors[v][1][b] |
                       byte_neighbors[v][2][c] | byte_neighbors[v][3][d];
    }
}

static unsigned eccentricity(const uint8_t adjacency[MAX_VERTICES]) {
    const unsigned all = (1U << order) - 1;
    unsigned reached = 1;
    unsigned frontier = 1;
    for (unsigned depth = 1; frontier; ++depth) {
        unsigned adjacent = 0;
        while (frontier) {
            unsigned v = (unsigned)__builtin_ctz(frontier);
            adjacent |= adjacency[v];
            frontier &= frontier - 1;
        }
        frontier = adjacent & ~reached;
        reached |= frontier;
        if (reached == all) {
            return depth;
        }
    }
    return 0;
}

static unsigned code_distance(const uint8_t adjacency[MAX_VERTICES]) {
    unsigned distance = order;
    for (unsigned x = 1; x < (1U << order); ++x) {
        if (!(x & 1U) && !(__builtin_popcount(x & adjacency[0]) & 1)) {
            continue;
        }
        unsigned weight = 0;
        for (unsigned v = 1; v < order; ++v) {
            weight += ((x >> v) & 1U) || (__builtin_popcount(x & adjacency[v]) & 1);
        }
        if (weight < distance) {
            distance = weight;
        }
    }
    return distance;
}

static int seen(const uint64_t *visited, Graph g) {
    return (visited[g >> 6] >> (g & 63)) & 1U;
}

static void mark(uint64_t *visited, Graph g) {
    visited[g >> 6] |= UINT64_C(1) << (g & 63);
}

static int census(unsigned n) {
    setup(n);
    const Graph total = UINT32_C(1) << edge_count;
    uint64_t *visited = calloc((total + 63) / 64, sizeof(*visited));
    size_t capacity = 128;
    Graph *queue = malloc(capacity * sizeof(*queue));
    if (!visited || !queue) {
        free(visited);
        free(queue);
        return 1;
    }
    uint64_t disconnected = 0, connected = 0, rounds[MAX_VERTICES] = {0};
    uint64_t two_round_distances[MAX_VERTICES + 1] = {0};
    for (Graph seed = 0; seed < total; ++seed) {
        if (seen(visited, seed)) {
            continue;
        }
        uint8_t seed_adjacency[MAX_VERTICES];
        decode(seed, seed_adjacency);
        unsigned best = eccentricity(seed_adjacency);
        if (!best) {
            ++disconnected;
            continue;
        }
        mark(visited, seed);
        queue[0] = seed;
        size_t end = 1;
        for (size_t head = 0; head < end; ++head) {
            Graph graph = queue[head];
            uint8_t adjacency[MAX_VERTICES];
            decode(graph, adjacency);
            if (best > 1) {
                unsigned ecc = eccentricity(adjacency);
                if (!ecc) {
                    fprintf(stderr, "Local complementation broke connectivity\n");
                    free(visited);
                    free(queue);
                    return 1;
                }
                if (ecc < best) {
                    best = ecc;
                }
            }
            for (unsigned v = 0; v < n; ++v) {
                Graph next = graph ^ toggle[adjacency[v]];
                if (seen(visited, next)) {
                    continue;
                }
                if (end == capacity) {
                    capacity *= 2;
                    Graph *larger = realloc(queue, capacity * sizeof(*queue));
                    if (!larger) {
                        free(visited);
                        free(queue);
                        return 1;
                    }
                    queue = larger;
                }
                mark(visited, next);
                queue[end++] = next;
            }
        }
        connected += end;
        ++rounds[best];
        if (best == 2) {
            ++two_round_distances[code_distance(seed_adjacency)];
        }
    }
    free(visited);
    free(queue);
    if (connected + disconnected != total || two_round_distances[0] ||
            two_round_distances[order]) {
        fprintf(stderr, "Invalid graph coverage or code distance\n");
        return 1;
    }
    uint64_t higher = 0, higher_distance = 0;
    for (unsigned i = 3; i < MAX_VERTICES; ++i) {
        higher += rounds[i];
        if (i > 3) {
            higher_distance += two_round_distances[i];
        }
    }
    printf("LC_CENSUS physical=%u graphs=%" PRIu32 " connected=%" PRIu64
           " r1=%" PRIu64 " r2=%" PRIu64 " r3plus=%" PRIu64
           " r2_d1=%" PRIu64 " r2_d2=%" PRIu64 " r2_d3=%" PRIu64
           " r2_d4plus=%" PRIu64 "\n",
           order - 1, total, connected, rounds[1], rounds[2], higher,
           two_round_distances[1], two_round_distances[2],
           two_round_distances[3], higher_distance);
    fflush(stdout);
    return 0;
}

int main(void) {
    for (unsigned n = 2; n <= MAX_VERTICES; ++n) {
        if (census(n)) {
            return EXIT_FAILURE;
        }
    }
    return EXIT_SUCCESS;
}
