from fractions import Fraction
from itertools import product
from math import comb


def advance(distribution, dimension, level, choice):
    step = {}
    for vertex, probability in distribution.items():
        for axis in range(dimension):
            target = vertex[:axis] + (vertex[axis] + 1,) + vertex[axis + 1:]
            step[target] = step.get(target, Fraction()) + probability * choice(vertex, axis, level)
    return step


def polya(vertex, axis, level):
    return Fraction(vertex[axis] + 1, level + len(vertex))


checks = 0
for dimension in range(2, 7):
    alive = {(0,) * dimension: Fraction(1)}
    for level in range(8):
        alive = advance(alive, dimension, level, polya)
        expected_count = comb(level + dimension, dimension - 1)
        if (len(alive) != expected_count
                or set(alive.values()) != {Fraction(1, expected_count)}
                or any(sum(vertex) != level + 1 for vertex in alive)):
            raise SystemExit(f"incorrect layer: {dimension=} {level=}")
        checks += 1

initial = {(0, 0): Fraction(1)}
uniform_axis = lambda vertex, axis, level: Fraction(1, len(vertex))
first = advance(initial, 2, 0, uniform_axis)
second = advance(first, 2, 1, uniform_axis)
if sorted(second.values()) != [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]:
    raise SystemExit("negative control did not reproduce the biased layer")
print(f"ORBIT_LAYERS_PASS dimensions=2..6 layers_per_dimension=8 comparisons={checks} controls=1/1")

