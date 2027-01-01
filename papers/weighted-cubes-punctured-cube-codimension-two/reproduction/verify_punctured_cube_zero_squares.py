r"""Finite support, determinant, signed-coefficient, and five-label orbit checks for Case IV (no active squares)."""
from itertools import combinations, permutations, product
import sys


def parse_args(argv):
    if len(argv) == 1:
        return False
    if len(argv) == 2 and argv[1] in ("--control-failure", "--negative"):
        return True
    sys.stderr.write("Usage: verify_punctured_cube_zero_squares.py [--control-failure|--negative]\n")
    sys.exit(2)


def check(x):
    if not x:
        raise ArithmeticError


def det(a, b, c):
    return sum(a[i] * (b[(i + 1) % 3] * c[(i + 2) % 3] - b[(i + 2) % 3] * c[(i + 1) % 3]) for i in range(3))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(k, a):
    return tuple(k * x for x in a)


def hamming(a, b):
    return sum(abs(x - y) for x, y in zip(a, b))


def main():
    neg = parse_args(sys.argv)
    H = [(0, -1, -1), (-1, 0, -1), (-1, -1, 0)]
    E = (1, 1, 1)
    L = 'oabcdef'
    F = ['obcd', 'oace', 'oabf', 'aef', 'bdf', 'cde', 'def']
    faces = F[3:] + list(L) + [a + b for a, b in combinations(L, 2) if sum(a in g and b in g for g in F) >= 2]
    check(len(faces) == 23)
    check(all(len(set(g) & set('abc')) <= 1 for g in faces))
    check(all(not ('o' in g and set(g) & set('def')) for g in faces))

    sets = [set(j) for i in (2, 3) for j in combinations(range(3), i)]
    partner_pairs = 0
    for I, J in product(sets, repeat=2):
        check(I & J and (len(I & J) > 1 or len(I) == 2))
        partner_pairs += 1

    if neg:
        # Negative control: test degenerate factor 2*a*b instead of 4*a*b (must fail)
        if det((1, 1, 1), add((1, 1, 1), mul(2, H[0])), add((1, 1, 1), mul(2, H[1]))) != 2 * det((1, 1, 1), H[0], H[1]):
            sys.exit(2)
        raise ArithmeticError

    det_tests = 0
    for i, j in combinations(range(3), 2):
        check(abs(det(E, H[i], H[j])) == 1)
        for w in product(range(-2, 3), repeat=3):
            for a, b in product(range(1, 5), repeat=2):
                check(det(w, add(w, mul(2 * a, H[i])), add(w, mul(2 * b, H[j]))) == 4 * a * b * det(w, H[i], H[j]))
                det_tests += 1

    signed_tests = 0
    for h in H:
        for a, b in product([i for i in range(-8, 9) if i], repeat=2):
            rhs = add(mul(2 * b, E), mul(b * abs(a) - a * abs(b), h))
            check(any(rhs))
            if a + b:
                lhs = add(mul(b, add(mul(2 * (a + b), E), mul(-1, rhs))), mul(b * abs(a) * (a + b), h))
                check(lhs == mul(a, add(rhs, mul(abs(b) * (a + b), h))))
            signed_tests += 1

    # Verify the 6-orbit S_3 and 3-orbit B_3 classifications of the 21 five-label principal submatrices of D_7
    verts = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    v111 = (1, 1, 1)
    s3_counts = {}
    b3_isos = list(product(permutations(range(3)), product((0, 1), repeat=3)))
    check(len(b3_isos) == 48)
    b3_counts = {}
    b3_dists = {}
    pair_count = 0
    for u, v in combinations(verts, 2):
        pair_count += 1
        wt_pair = tuple(sorted((sum(u), sum(v))))
        dist = hamming(u, v)
        s3_key = (wt_pair, dist)
        s3_counts[s3_key] = s3_counts.get(s3_key, 0) + 1

        triple = (v111, u, v)
        canon = min(
            tuple(sorted(tuple(pt[perm[k]] ^ flip[k] for k in range(3)) for pt in triple))
            for perm, flip in b3_isos
        )
        dists = tuple(sorted(hamming(x, y) for x, y in combinations(triple, 2)))
        b3_counts[canon] = b3_counts.get(canon, 0) + 1
        if canon in b3_dists:
            check(b3_dists[canon] == dists)
        else:
            b3_dists[canon] = dists

    expected_s3 = {
        ((0, 1), 1): 3,
        ((0, 2), 2): 3,
        ((1, 1), 2): 3,
        ((1, 2), 1): 6,
        ((1, 2), 3): 3,
        ((2, 2), 2): 3,
    }
    check(s3_counts == expected_s3 and sum(s3_counts.values()) == pair_count == 21)
    b3_by_dists = {b3_dists[c]: cnt for c, cnt in b3_counts.items()}
    expected_b3 = {(1, 1, 2): 9, (1, 2, 3): 9, (2, 2, 2): 3}
    check(len(b3_counts) == 3 and b3_by_dists == expected_b3 and sum(b3_counts.values()) == pair_count)

    print(
        f'{len(faces)} supports, {partner_pairs} partner pairs, {det_tests} determinant tests, '
        f'{signed_tests} signed coefficient tests, {len(s3_counts)} S3 orbits / {len(b3_counts)} B3 orbits '
        f'({pair_count} pairs) passed'
    )


if __name__ == "__main__":
    main()
