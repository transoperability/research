"""Pin doubled-cover triples in the four surviving zero-shell coordinate orbits."""

from itertools import permutations, product
from pathlib import Path
import sys

from build_shell import PAIRS, QUARTICS, SOURCE, TRIPLES, WORD_PAIRS, local_rows, row, save, terms, zero_pair_graphs
from check_shell import decompositions


def image(triples, mapping):
    return tuple(sorted(tuple(sorted(mapping[v] for v in triple)) for triple in triples))


def cycle_automorphisms(lengths):
    chunks = []
    start = 1
    for length in lengths:
        chunks.append(tuple(range(start, start + length)))
        start += length
    for dest in permutations(range(len(chunks))):
        if any(lengths[i] != lengths[j] for i, j in enumerate(dest)):
            continue
        moves = [list(product(range(length), (-1, 1))) for length in lengths]
        for transforms in product(*moves):
            mapping = {0: 0}
            for i, (shift, direction) in enumerate(transforms):
                src, target = chunks[i], chunks[dest[i]]
                for x, v in enumerate(src):
                    mapping[v] = target[(shift + direction * x) % len(src)]
            yield mapping


def low_seven_automorphisms():
    for p in permutations(range(3, 10)):
        yield dict(enumerate((0, 1, 2, *p)))


def apply(out):
    _, *lines = SOURCE.read_text().splitlines()
    for k, (lengths, graph) in enumerate(zero_pair_graphs(), 1):
        sols = decompositions(set(PAIRS) - graph)
        if not sols:
            assert k == 3
            print(f"zero shape{k}: impossible by triangle decomposition")
            continue
        autos = cycle_automorphisms(lengths) if lengths else low_seven_automorphisms()
        images = {image(sols[0], mapping) for mapping in autos}
        assert images == set(sols)
        added = local_rows(0, force_triple=False)
        for edge, bits in zip(PAIRS, WORD_PAIRS):
            count = 2 if edge in graph else 1
            added.append(row(terms([x for x in TRIPLES if x & bits == bits]), "=", count))
        marked = {sum(1 << x for x in t) for t in sols[0]}
        for t in TRIPLES:
            ball = [t] + [x for x in QUARTICS if x & t == t]
            added.append(row(terms(ball), "=", 2 if t in marked else 1))
        save(out / f"shell0_refined{k}.opb", lines, added, 3082)
        print(f"zero shape{k}: the {len(sols)} decompositions form one orbit; 120 weight-3 multiplicities fixed")


if __name__ == "__main__":
    apply(Path(sys.argv[1]))
