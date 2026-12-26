from collections import Counter
from itertools import product


def add(u, v, p):
    return tuple((a + b) % p for a, b in zip(u, v))


def apply(a, x, p):
    return tuple(sum(c * z for c, z in zip(row, x)) % p for row in a)


tests = feasible = 0
for p in (3, 5):
    vectors = list(product(range(p), repeat=2))
    for a0, a1, a2, a3 in product(range(2), repeat=4):
        a = ((a0, a1), (a2, a3))
        for b in vectors:
            groups = {}
            for x in vectors:
                condition = apply((b,), x, p)[0]
                groups.setdefault(condition, []).append(apply(a, x, p))
            image_kernel = set(groups[0])
            for outputs in groups.values():
                histogram = Counter(outputs)
                if len(set(histogram.values())) != 1:
                    raise RuntimeError("nonuniform affine image")
                feasible += 1
                for shift in vectors:
                    shifted = Counter(add(y, shift, p) for y in outputs)
                    equal = shifted == histogram
                    if equal != (shift in image_kernel):
                        raise RuntimeError("mask inclusion mismatch")
                    if not equal and histogram.keys() & shifted.keys():
                        raise RuntimeError("different shifts must have disjoint cosets")
                    tests += 1
print(f"CONDITIONAL_MASK_PASS summary_fibers={feasible} shifts={tests}")
