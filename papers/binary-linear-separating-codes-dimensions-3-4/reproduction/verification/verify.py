from itertools import combinations


def dot(a, b):
    return weight(a & b) % 2


def weight(word):
    return bin(word).count("1")


def separating_flats(k):
    points = range(1, 1 << k)
    return {tuple(x for x in points if dot(a, x) and dot(b, x))
            for a, b in combinations(points, 2)}


def mask(points):
    return sum(1 << point for point in points)


def separating_weight(k, columns):
    words = [mask(i for i, column in enumerate(columns) if dot(x, column))
             for x in range(1 << k)]
    if len(set(words)) != len(words):
        raise ValueError("generator fails the rank condition")
    return min(weight((words[a] ^ words[b]) & (words[a] ^ words[c]))
               for triple in combinations(range(len(words)), 3)
               for a, b, c in (triple, (triple[1], triple[0], triple[2]),
                               (triple[2], triple[0], triple[1])))


def check_rank_four_residues(flats):
    points = tuple(range(1, 16))
    if (len(flats) != 105
            or any(sum(p in flat for flat in flats) != 28 for p in points)
            or any(sum(p in flat and q in flat for flat in flats) != 6
                   for p, q in combinations(points, 2))):
        raise ValueError("flat design parameters diverged")
    flat_masks = tuple(mask(flat) for flat in flats)
    counts = []
    for residual, size in ((1, 6), (2, 3), (3, 1)):
        count = 0
        for omitted in combinations(points, size):
            excluded = mask(omitted)
            valid = all(weight(excluded & flat) <= 4 - residual
                        for flat in flat_masks)
            if residual == 1:
                structure = len({p ^ q for p, q in combinations(omitted, 2)}) == 15
            elif residual == 2:
                structure = omitted[0] ^ omitted[1] ^ omitted[2] == 0
            else:
                structure = True
            if valid != structure:
                raise ValueError(f"residual {residual} disagreed on {omitted}")
            count += valid
        counts.append(count)
    if counts != [280, 35, 15]:
        raise ValueError(f"unexpected residual counts {counts}")
    return counts


def main():
    pairs = separating_flats(3)
    if pairs != set(combinations(range(1, 8), 2)):
        raise ValueError("dimension-three constraints are not all pairs")
    counts = check_rank_four_residues(separating_flats(4))
    omit = ((), (1, 2, 3, 7, 11, 12), (1, 2, 3), (1,))
    for t in range(1, 17):
        q, r = divmod(t, 2)
        columns = tuple(range(1, 8)) * q + (tuple(range(2, 8)) if r else ())
        if len(columns) != 7 * q + 6 * r or separating_weight(3, columns) != t:
            raise ValueError(f"dimension three failed for t={t}")
        q, r = divmod(t, 4)
        columns = tuple(range(1, 16)) * q
        if r:
            columns += tuple(p for p in range(1, 16) if p not in omit[r])
        if len(columns) != 15 * q + (0, 9, 12, 14)[r] or separating_weight(4, columns) != t:
            raise ValueError(f"dimension four failed for t={t}")
    print("rank-4 flat design: 105 flats, 28 through each point, 6 through each pair")
    print("rank-4 residual omission sets:", counts)
    print("direct separating-weight checks passed for t=1..16 in ranks 3 and 4")


if __name__ == "__main__":
    main()
