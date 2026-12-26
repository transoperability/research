"""Exact ternary length-nine deletion-ball maxima for unconstrained and d=2 cases."""

from itertools import combinations, product

ALPHABET = range(3)
WORDS = tuple(product(ALPHABET, repeat=9))
popcount = getattr(int, "bit_count", lambda mask: bin(mask).count("1"))

CASES = (
    (1, 3, 4, 61, ("012012012", "012012021", "012012102")),
    (1, 4, 4, 57, ("012012012", "012012021", "102012012", "102012021")),
    (2, 3, 3, 15, ("001202021", "010202012", "010220021")),
    (2, 3, 5, 55, ("012012012", "012021021", "021021012")),
)


def make_subseq_fn(t):
    retain = tuple(combinations(range(9), 9 - t))

    def subseq(word):
        mask = 0
        for idxs in retain:
            index = 0
            for pos in idxs:
                index = index * 3 + word[pos]
            mask |= 1 << index
        return mask

    return subseq


def one_deletion(word):
    return {word[:i] + word[i + 1 :] for i in range(len(word))}


def alphabet_normalized(word):
    return tuple(dict.fromkeys(word)) == tuple(range(len(set(word))))


def check_case(d, ell, t, exact_val, witness_strs):
    subseq = make_subseq_fn(t)
    witness = tuple(tuple(map(int, w)) for w in witness_strs)
    if len(witness) != ell or len(set(witness)) != ell:
        raise RuntimeError(f"Invalid witness multiplicity for d={d}, ell={ell}, t={t}")
    masks = [subseq(w) for w in witness]
    common = masks[0]
    for m in masks[1:]:
        common &= m
    if popcount(common) != exact_val:
        raise RuntimeError(
            f"Witness count mismatch for N_3(9,{d},{ell},{t}): "
            f"expected {exact_val}, got {popcount(common)}"
        )
    if d == 2:
        ones = [one_deletion(w) for w in witness]
        for a, b in combinations(ones, 2):
            if not a.isdisjoint(b):
                raise RuntimeError(f"Witness fails d>=2 for N_3(9,{d},{ell},{t})")

    eligible = []
    for word in WORDS:
        mask = subseq(word)
        if popcount(mask) > exact_val:
            one = one_deletion(word) if d == 2 else None
            eligible.append((word, mask, one))

    if ell == 3:
        checked = 0
        for i, (w1, m1, o1) in enumerate(eligible):
            if not alphabet_normalized(w1):
                continue
            neighbors = []
            for j in range(i + 1, len(eligible)):
                w2, m2, o2 = eligible[j]
                pair = m1 & m2
                if popcount(pair) > exact_val:
                    if d == 2 and not o1.isdisjoint(o2):
                        continue
                    neighbors.append((w2, pair, o2))
            for (w2, a, oa), (w3, b, ob) in combinations(neighbors, 2):
                if d == 2 and not oa.isdisjoint(ob):
                    continue
                checked += 1
                if popcount(a & b) > exact_val:
                    raise RuntimeError(
                        f"Unexpected improvement for N_3(9,{d},{ell},{t}): {(w1, w2, w3)}"
                    )
        return len(eligible), checked

    if ell == 4:
        checked = 0
        for i, (w1, m1, _) in enumerate(eligible):
            if not alphabet_normalized(w1):
                continue
            neighbors = []
            for j in range(i + 1, len(eligible)):
                w2, m2, _ = eligible[j]
                pair = m1 & m2
                if popcount(pair) > exact_val:
                    neighbors.append((w2, pair))
            n_len = len(neighbors)
            for a_idx in range(n_len):
                w2, m12 = neighbors[a_idx]
                for b_idx in range(a_idx + 1, n_len):
                    w3, m13 = neighbors[b_idx]
                    m123 = m12 & m13
                    if popcount(m123) <= exact_val:
                        continue
                    for c_idx in range(b_idx + 1, n_len):
                        w4, m14 = neighbors[c_idx]
                        checked += 1
                        if popcount(m123 & m14) > exact_val:
                            raise RuntimeError(
                                f"Unexpected improvement for N_3(9,{d},{ell},{t}): {(w1, w2, w3, w4)}"
                            )
        return len(eligible), checked

    raise RuntimeError(f"Unsupported ell={ell}")


def main():
    for d, ell, t, exact_val, witness in CASES:
        elig, checked = check_case(d, ell, t, exact_val, witness)
        print(
            f"EXACT N_3(9,{d},{ell},{t}) = {exact_val} "
            f"(eligible={elig}, checked={checked})"
        )
    print("ALL 4 N=9 EXACT CHECKS PASS (0 FAIL)")


if __name__ == "__main__":
    main()
