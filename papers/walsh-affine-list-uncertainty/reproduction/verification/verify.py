from collections import defaultdict
from random import Random


def dot(a, b):
    return bin(a & b).count("1") % 2


def orthogonal(a, space):
    return all(dot(a, b) == 0 for b in space)


def complement(whole, subspace):
    complement_space = {0}
    spanned = set(subspace)
    for x in sorted(whole):
        if x not in spanned:
            complement_space |= {x ^ y for y in complement_space}
            spanned |= {x ^ y for y in spanned}
    return complement_space


def representatives(points, space):
    todo = set(points)
    while todo:
        rep = min(todo)
        yield rep
        todo -= {rep ^ offset for offset in space}


def group_reps(points, space, remove_pairing, pair_basis, radical):
    groups = defaultdict(list)
    for rep in representatives(points, space):
        shifted = [rep ^ u for u in remove_pairing if orthogonal(rep ^ u, pair_basis)]
        if len(shifted) != 1:
            raise ValueError("normalization should have a unique shift")
        key = tuple(dot(shifted[0], x) for x in sorted(radical))
        groups[key].append(shifted[0])
    return groups


def signs(a, b):
    return [[(-1) ** dot(x, y) for y in b] for x in a]


def trace_moments(matrix, count):
    gram = [[sum(x * y for x, y in zip(row, other))
             for other in matrix] for row in matrix]
    dimension = len(gram)
    transpose = list(zip(*gram))
    current = gram
    for k in range(count):
        yield sum(current[i][i] for i in range(dimension))
        if k + 1 < count:
            current = [[sum(a * b for a, b in zip(row, column))
                        for column in transpose] for row in current]


def reduced_moments(a, b, u, v):
    k = {x for x in u if orthogonal(x, v)}
    ell = {y for y in v if orthogonal(y, u)}
    uc, vc = complement(u, k), complement(v, ell)
    if len(uc) != len(vc):
        raise ValueError("inconsistent pairing ranks")
    rows = group_reps(a, u, uc, vc, ell)
    columns = group_reps(b, v, vc, uc, k)
    count = min(len(a), len(b))
    moments = [0] * count
    multiplier = len(k) * len(ell) * len(uc)
    for x in rows.values():
        for y in columns.values():
            for power, moment in enumerate(trace_moments(signs(x, y), count), start=1):
                moments[power - 1] += moment * multiplier ** power * len(uc)
    return moments, len(rows) * len(columns)


def sample_subspace(order, rng):
    chosen = {0}
    for _ in range(rng.randrange(order.bit_length())):
        if len(chosen) < order:
            x = rng.choice(sorted(set(range(order)) - chosen))
            chosen |= {x ^ y for y in chosen}
    return chosen


def sample_list(order, space, rng):
    all_reps = tuple(representatives(range(order), space))
    reps = rng.sample(all_reps, rng.randint(1, min(4, len(all_reps))))
    return sorted({a ^ x for a in reps for x in space})


def check_spectra():
    rng = Random(20261206)
    multi = 0
    for n in range(1, 6):
        for _ in range(36):
            order = 1 << n
            u, v = sample_subspace(order, rng), sample_subspace(order, rng)
            a, b = sample_list(order, u, rng), sample_list(order, v, rng)
            direct = list(trace_moments(signs(a, b), min(len(a), len(b))))
            reduced, blocks = reduced_moments(a, b, u, v)
            if direct != reduced:
                raise ValueError(f"spectrum mismatch in dimension {n}: {a}, {b}")
            multi += blocks > 1
    if not multi:
        raise ValueError("no multi-block case was exercised")
    print(f"180 exact spectral moment replays passed, including {multi} multi-block cases")


def check_examples():
    a = (0, 2, 4)
    cases = (((0, 2, 4), [9, 33, 129]),
             ((0, 2, 8), [9, 49, 297]),
             ((0, 8, 16), [9, 81, 729]))
    for b, expected in cases:
        if list(trace_moments(signs(a, b), 3)) != expected:
            raise ValueError(f"equal-size example disagreed: {b}")
    print("three six-outcome examples: exact Gram spectra passed")


if __name__ == "__main__":
    check_spectra()
    check_examples()
