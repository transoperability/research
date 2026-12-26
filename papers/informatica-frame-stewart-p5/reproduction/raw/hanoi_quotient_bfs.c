#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

static inline uint64_t mix64(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

// 3 bits per disk, up to n <= 16 (48 bits). Top 8 bits (bits 56..63) store (dist + 1).
#define KEY_MASK 0x0000FFFFFFFFFFFFULL

static inline uint64_t canonicalize(uint64_t s, int n, int p) {
    int8_t perm[8] = {-1,-1,-1,-1,-1,-1,-1,-1};
    perm[0] = 0;
    perm[p - 1] = (int8_t)(p - 1);
    int next_id = 1;
    uint64_t out = 0;
    // Scan from smallest disk 0 to n-1 (deterministic canonical representative of S_{p-2}-orbit)
    for (int d = 0; d < n; d++) {
        int pg = (int)((s >> (3 * d)) & 7ULL);
        int cp = perm[pg];
        if (cp < 0) {
            cp = next_id++;
            perm[pg] = (int8_t)cp;
        }
        out |= ((uint64_t)cp) << (3 * d);
    }
    return out;
}

typedef struct {
    uint64_t *tab;
    size_t cap; // power of 2
    size_t sz;
    size_t max_cap;
} HashTable;

static void ht_init(HashTable *ht, size_t init_cap, size_t max_cap) {
    ht->cap = init_cap;
    ht->sz = 0;
    ht->max_cap = max_cap;
    ht->tab = (uint64_t *)calloc(init_cap, sizeof(uint64_t));
    if (!ht->tab) { fprintf(stderr, "OOM ht_init\n"); exit(2); }
}

static void ht_free(HashTable *ht) {
    free(ht->tab);
    ht->tab = NULL;
}

static int ht_rehash(HashTable *ht) {
    if (ht->cap >= ht->max_cap) return 0;
    size_t ncap = ht->cap * 2;
    uint64_t *ntab = (uint64_t *)calloc(ncap, sizeof(uint64_t));
    if (!ntab) return 0;
    size_t mask = ncap - 1;
    for (size_t i = 0; i < ht->cap; i++) {
        uint64_t v = ht->tab[i];
        if (v) {
            uint64_t key = v & KEY_MASK;
            size_t idx = (size_t)(mix64(key) & mask);
            while (ntab[idx]) idx = (idx + 1) & mask;
            ntab[idx] = v;
        }
    }
    free(ht->tab);
    ht->tab = ntab;
    ht->cap = ncap;
    return 1;
}

static inline int ht_get(const HashTable *ht, uint64_t key) {
    size_t mask = ht->cap - 1;
    size_t idx = (size_t)(mix64(key) & mask);
    while (1) {
        uint64_t v = ht->tab[idx];
        if (!v) return -1;
        if ((v & KEY_MASK) == key) return (int)(v >> 56) - 1;
        idx = (idx + 1) & mask;
    }
}

// Returns 1 if inserted (new), 0 if already present, -1 if table full
static inline int ht_insert(HashTable *ht, uint64_t key, int dist) {
    if ((ht->sz + 1) * 10 >= ht->cap * 7) {
        if (!ht_rehash(ht)) return -1;
    }
    size_t mask = ht->cap - 1;
    size_t idx = (size_t)(mix64(key) & mask);
    while (1) {
        uint64_t v = ht->tab[idx];
        if (!v) {
            ht->tab[idx] = key | ((uint64_t)(dist + 1) << 56);
            ht->sz++;
            return 1;
        }
        if ((v & KEY_MASK) == key) return 0;
        idx = (idx + 1) & mask;
    }
}

static int solve(int p, int n, int max_sec, size_t max_ht_cap, int dump_witness, FILE *jf, int *first_entry) {
    clock_t t0 = clock();
    HashTable htf, htb;
    size_t init_cap = (n <= 9) ? (1ULL << 14) : (1ULL << 18);
    if (init_cap > max_ht_cap) init_cap = max_ht_cap;
    ht_init(&htf, init_cap, max_ht_cap);
    ht_init(&htb, init_cap, max_ht_cap);

    uint64_t start = 0;
    uint64_t goal = 0;
    for (int d = 0; d < n; d++) goal |= ((uint64_t)(p - 1)) << (3 * d);

    size_t qcap_f = (1ULL << 14), qcap_b = (1ULL << 14), nqcap = (1ULL << 20);
    uint64_t *qf = (uint64_t *)malloc(qcap_f * sizeof(uint64_t));
    uint64_t *qb = (uint64_t *)malloc(qcap_b * sizeof(uint64_t));
    uint64_t *nq = (uint64_t *)malloc(nqcap * sizeof(uint64_t));
    size_t nqf = 1, nqb = 1;
    qf[0] = start; qb[0] = goal;
    ht_insert(&htf, start, 0);
    ht_insert(&htb, goal, 0);

    int d_f = 0, d_b = 0, best_dist = 999999;
    uint64_t meet_canon = 0;
    uint64_t fhash_final = 0;
    int aborted = 0;

    while (nqf > 0 && nqb > 0 && d_f + d_b < best_dist) {
        double elapsed = (double)(clock() - t0) / CLOCKS_PER_SEC;
        if (elapsed > max_sec) { aborted = 1; break; }

        int expand_f = (nqf <= nqb);
        uint64_t *cur_q = expand_f ? qf : qb;
        size_t cur_n = expand_f ? nqf : nqb;
        HashTable *self_ht = expand_f ? &htf : &htb;
        HashTable *other_ht = expand_f ? &htb : &htf;
        int cur_d = expand_f ? d_f : d_b;
        size_t next_n = 0;
        uint64_t fhash = 0;

        for (size_t qi = 0; qi < cur_n; qi++) {
            uint64_t s = cur_q[qi];
            fhash ^= mix64(s + ((uint64_t)cur_d << 52));
            int top[8] = {99,99,99,99,99,99,99,99};
            for (int d = 0; d < n; d++) {
                int pg = (int)((s >> (3 * d)) & 7ULL);
                if (top[pg] == 99) top[pg] = d;
            }
            for (int p1 = 0; p1 < p; p1++) {
                int disk = top[p1];
                if (disk == 99) continue;
                uint64_t mask = ~(7ULL << (3 * disk));
                uint64_t base = s & mask;
                for (int p2 = 0; p2 < p; p2++) {
                    if (p2 == p1 || top[p2] <= disk) continue;
                    uint64_t ns = base | (((uint64_t)p2) << (3 * disk));
                    uint64_t cns = canonicalize(ns, n, p);
                    int ins = ht_insert(self_ht, cns, cur_d + 1);
                    if (ins < 0) { aborted = 2; break; }
                    if (ins == 1) {
                        if (next_n >= nqcap) {
                            nqcap *= 2;
                            nq = (uint64_t *)realloc(nq, nqcap * sizeof(uint64_t));
                            if (!nq) { aborted = 2; break; }
                        }
                        nq[next_n++] = cns;
                        int od = ht_get(other_ht, cns);
                        if (od >= 0) {
                            int tot = (cur_d + 1) + od;
                            if (tot < best_dist) {
                                best_dist = tot;
                                meet_canon = cns;
                            }
                        }
                    }
                }
                if (aborted) break;
            }
            if (aborted) break;
        }
        if (aborted) break;
        fhash_final ^= mix64(fhash ^ ((uint64_t)expand_f << 63));
        if (expand_f) {
            d_f++;
            if (next_n > qcap_f) { qcap_f = next_n * 2; qf = (uint64_t *)realloc(qf, qcap_f * sizeof(uint64_t)); }
            memcpy(qf, nq, next_n * sizeof(uint64_t));
            nqf = next_n;
        } else {
            d_b++;
            if (next_n > qcap_b) { qcap_b = next_n * 2; qb = (uint64_t *)realloc(qb, qcap_b * sizeof(uint64_t)); }
            memcpy(qb, nq, next_n * sizeof(uint64_t));
            nqb = next_n;
        }
    }

    double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
    if (aborted) {
        printf("ABORTED p=%d n=%d reason=%d d_f=%d d_b=%d ht=(%zu,%zu) time=%.3fs\n",
               p, n, aborted, d_f, d_b, htf.sz, htb.sz, dt);
        ht_free(&htf); ht_free(&htb); free(qf); free(qb); free(nq);
        return -1;
    }

    printf("SOLVED p=%d n=%2d: D=%2d (d_f=%2d, d_b=%2d) orbits=(%zu,%zu) hash=%016llx time=%.3fs\n",
           p, n, best_dist, d_f, d_b, htf.sz, htb.sz, (unsigned long long)fhash_final, dt);
    fflush(stdout);

    // Reconstruct unquotiented exact shortest move list (disk, from_peg, to_peg) if requested
    int *mv_d = NULL, *mv_from = NULL, *mv_to = NULL;
    int plen = 0;
    if (dump_witness && best_dist < 999999) {
        mv_d = (int *)malloc(sizeof(int) * (best_dist + 2));
        mv_from = (int *)malloc(sizeof(int) * (best_dist + 2));
        mv_to = (int *)malloc(sizeof(int) * (best_dist + 2));
        int df_meet = ht_get(&htf, meet_canon);
        int db_meet = ht_get(&htb, meet_canon);
        // Walk backwards from meet_canon -> start, recording reverse edges (so we flip disk/peg when walking forward)
        int rd[256], rfrom[256], rto[256];
        int rlen = 0;
        uint64_t cur = meet_canon;
        for (int cd = df_meet; cd > 0; cd--) {
            int top[8] = {99,99,99,99,99,99,99,99};
            for (int d = 0; d < n; d++) {
                int pg = (int)((cur >> (3 * d)) & 7ULL);
                if (top[pg] == 99) top[pg] = d;
            }
            int found = 0;
            for (int p1 = 0; p1 < p && !found; p1++) {
                int disk = top[p1]; if (disk == 99) continue;
                uint64_t base = cur & ~(7ULL << (3 * disk));
                for (int p2 = 0; p2 < p && !found; p2++) {
                    if (p2 == p1 || top[p2] <= disk) continue;
                    uint64_t prev = base | (((uint64_t)p2) << (3 * disk));
                    if (ht_get(&htf, canonicalize(prev, n, p)) == cd - 1) {
                        // In forward order: move disk from p2 -> p1!
                        rd[rlen] = disk; rfrom[rlen] = p2; rto[rlen] = p1; rlen++;
                        cur = prev; found = 1;
                    }
                }
            }
            if (!found) { fprintf(stderr, "RECON FWD FAIL p=%d n=%d cd=%d\n", p, n, cd); exit(3); }
        }
        // Notice `cur` reached `start` (`0..0`). Now replay rlen moves forward to get exact uncanonicalized `meet_state`!
        //Wait: since cur reached start, reverse of `rd/rfrom/rto` IS valid from `start` ONLY IF `cur` was `start`!
        // `start` has orbit size 1, so prev == start IS unique! Thus flipping order takes `start` -> exact `meet_canon`!
        for (int i = rlen - 1; i >= 0; i--) {
            mv_d[plen] = rd[i]; mv_from[plen] = rfrom[i]; mv_to[plen] = rto[i]; plen++;
        }
        // Walk forward from exact `meet_canon` -> `goal` using htb!
        cur = meet_canon;
        for (int cd = db_meet; cd > 0; cd--) {
            int top[8] = {99,99,99,99,99,99,99,99};
            for (int d = 0; d < n; d++) {
                int pg = (int)((cur >> (3 * d)) & 7ULL);
                if (top[pg] == 99) top[pg] = d;
            }
            int found = 0;
            for (int p1 = 0; p1 < p && !found; p1++) {
                int disk = top[p1]; if (disk == 99) continue;
                uint64_t base = cur & ~(7ULL << (3 * disk));
                for (int p2 = 0; p2 < p && !found; p2++) {
                    if (p2 == p1 || top[p2] <= disk) continue;
                    uint64_t nxt = base | (((uint64_t)p2) << (3 * disk));
                    if (ht_get(&htb, canonicalize(nxt, n, p)) == cd - 1) {
                        mv_d[plen] = disk; mv_from[plen] = p1; mv_to[plen] = p2; plen++;
                        cur = nxt; found = 1;
                    }
                }
            }
            if (!found) { fprintf(stderr, "RECON BWD FAIL p=%d n=%d cd=%d\n", p, n, cd); exit(3); }
        }
    }

    if (jf) {
        if (!*first_entry) fprintf(jf, ",\n");
        *first_entry = 0;
        fprintf(jf, "  {\"p\": %d, \"n\": %d, \"D\": %d, \"d_f\": %d, \"d_b\": %d, \"orbits_f\": %zu, \"orbits_b\": %zu, \"hash\": \"%016llx\", \"time_s\": %.4f",
                p, n, best_dist, d_f, d_b, htf.sz, htb.sz, (unsigned long long)fhash_final, dt);
        if (dump_witness) {
            fprintf(jf, ", \"moves\": [");
            for (int i = 0; i < plen; i++) {
                fprintf(jf, "%s[%d,%d,%d]", (i ? "," : ""), mv_d[i], mv_from[i], mv_to[i]);
            }
            fprintf(jf, "]");
        }
        fprintf(jf, "}");
    }

    free(mv_d); free(mv_from); free(mv_to);
    ht_free(&htf); ht_free(&htb); free(qf); free(qb); free(nq);
    return best_dist;
}

int main(int argc, char **argv) {
    const char *out_json = (argc > 1) ? argv[1] : "witnesses/hanoi_quotient_certs.json";
    FILE *jf = fopen(out_json, "w");
    fprintf(jf, "[\n");
    int first = 1;
    size_t max_cap = (1ULL << 25); // 32M entries * 8B = 256MB per side (<= 512MB)
    // p = 5, n = 1..14
    for (int n = 1; n <= 14; n++) {
        int rc = solve(5, n, 15, max_cap, (n <= 14), jf, &first);
        if (rc < 0) break;
    }
    // p = 6, n = 1..12
    for (int n = 1; n <= 14; n++) {
        int rc = solve(6, n, 15, max_cap, (n <= 14), jf, &first);
        if (rc < 0) break;
    }
    fprintf(jf, "\n]\n");
    fclose(jf);
    return 0;
}
