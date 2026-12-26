import json
from itertools import product
from pathlib import Path


def is_efx0(V, B):
    n = len(V)
    for i in range(n):
        vi = sum(V[i][g] for g in B[i])
        for j in range(n):
            if i == j or not B[j]:
                continue
            min_g = min(V[i][g] for g in B[j])
            vj = sum(V[i][g] for g in B[j]) - min_g
            if vi < vj:
                return False
    return True


def is_efx_positive(V, B):
    n = len(V)
    for i in range(n):
        vi = sum(V[i][g] for g in B[i])
        for j in range(n):
            if i == j or not B[j]:
                continue
            vj = sum(V[i][g] for g in B[j])
            for g in B[j]:
                if V[i][g] > 0 and vi < vj - V[i][g]:
                    return False
    return True


def main():
    root = Path(__file__).resolve().parent.parent
    wpath = root.joinpath("witnesses", "witnesses_efx4_m10.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    h12 = data["diag_m6_cegis_hitting_set"]["allocations"]
    a5 = [[0], [3, 4, 5], [1], [2]]
    a8 = [[0], [2, 5], [3, 4], [1]]
    a11 = [[0], [2, 5], [1], [3, 4]]
    a12 = [[3, 4], [2, 5], [1], [0]]
    h4 = [a5, a8, a11, a12]

    for b in h4:
        if b not in h12:
            raise RuntimeError("H4 member missing from H12")

    # 1. Exhaustive 7^4 = 2,401 binary nonincreasing 4x6 profiles
    bin_rows = [[1] * k + [0] * (6 - k) for k in range(7)]
    bin_checked = 0
    for V in product(bin_rows, repeat=4):
        bin_checked += 1
        if not any(is_efx0(V, b) for b in h4):
            raise RuntimeError(f"H4 failed on binary nonincreasing profile {V}")

    # 2. Deterministic LCG 2,000 nonincreasing integer 4x6 profiles (including ties)
    state = 20261214
    lcg_checked = 0
    for _ in range(2000):
        V = []
        for _ag in range(4):
            row = []
            for _g in range(6):
                state = (1103515245 * state + 12345) % 2147483648
                row.append((state >> 16) % 201)
            row.sort(reverse=True)
            V.append(row)
        lcg_checked += 1
        if not any(is_efx0(V, b) for b in h4):
            raise RuntimeError(f"H4 failed on integer nonincreasing profile {V}")

    # 3. Four inclusion-minimality witnesses in D_6
    min_witnesses = [
        ((1, 1, 1, 0, 0, 0), (1, 0, 0, 0, 0, 0), (1, 1, 1, 0, 0, 0), (1, 1, 1, 0, 0, 0)),
        ((1, 1, 1, 0, 0, 0), (1, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 0), (1, 1, 1, 0, 0, 0)),
        ((1, 1, 1, 0, 0, 0), (1, 0, 0, 0, 0, 0), (1, 1, 1, 0, 0, 0), (1, 1, 1, 1, 1, 0)),
        ((1, 1, 1, 1, 1, 0), (1, 0, 0, 0, 0, 0), (1, 1, 1, 0, 0, 0), (1, 1, 1, 0, 0, 0)),
    ]
    for idx, W in enumerate(min_witnesses):
        for j in range(4):
            got = is_efx0(W, h4[j])
            exp = (idx == j)
            if got != exp:
                raise RuntimeError(f"Minimality witness {idx} mismatch at {j}")

    # 4. Positive-value EFX vs EFX0 on M and M_strict (all 4,096 favorite-pinned)
    M = [
        [2, 2, 2, 2, 0, 2, 1, 0, 0, 1],
        [1, 1, 1, 1, 0, 0, 1, 0, 0, 1],
        [2, 2, 2, 2, 0, 0, 2, 1, 0, 2],
        [2, 2, 2, 2, 0, 2, 1, 0, 0, 1],
    ]
    M_strict = [[2 * M[i][g] + (1 if g == i else 0) for g in range(10)] for i in range(4)]

    expected_shapes = {
        (1, 2, 2, 5): 48,
        (1, 2, 3, 4): 288,
        (2, 2, 2, 4): 192,
        (1, 3, 3, 3): 96,
        (2, 2, 3, 3): 528,
    }
    for label, V in (("M", M), ("M_strict", M_strict)):
        total = 0
        shapes = {}
        for assign in product(range(4), repeat=6):
            B = [[i] for i in range(4)]
            for idx, ag in enumerate(assign):
                B[ag].append(idx + 4)
            if is_efx_positive(V, B):
                total += 1
                sh = tuple(sorted(len(b) for b in B))
                shapes[sh] = shapes.get(sh, 0) + 1
        if total != 1152 or shapes != expected_shapes:
            raise RuntimeError(f"Positive-EFX count mismatch on {label}: {total} {shapes}")

    witness_2233 = [[0, 4, 5], [1, 6, 7], [2, 9], [3, 8]]
    expected_pos_efx = {
        "M": ((4, 2, 4, 2), (2, 1, 4, 2)),
        "M_strict": ((9, 5, 9, 5), (4, 2, 8, 4)),
    }
    for label, V in (("M", M), ("M_strict", M_strict)):
        if not is_efx_positive(V, witness_2233):
            raise RuntimeError(f"Witness (2,2,3,3) failed positive-EFX on {label}")
        own_vals = tuple(sum(V[i][g] for g in witness_2233[i]) for i in range(4))
        max_other = tuple(
            max(
                sum(V[i][x] for x in witness_2233[j] if x != g)
                for j in range(4) if j != i
                for g in witness_2233[j] if V[i][g] > 0
            )
            for i in range(4)
        )
        if (own_vals, max_other) != expected_pos_efx[label]:
            raise RuntimeError(f"Witness (2,2,3,3) vector mismatch on {label}: {(own_vals, max_other)}")
        if is_efx0(V, witness_2233):
            raise RuntimeError(f"Negative control failed: witness (2,2,3,3) passed EFX0 on {label}")

    # Negative control: non-monotone 4x6 profile missed by H4 (and H12)
    non_monotone = (
        (0, 0, 0, 0, 0, 1),
        (0, 0, 0, 0, 0, 1),
        (0, 0, 0, 0, 0, 1),
        (0, 0, 0, 0, 0, 1),
    )
    if any(is_efx0(non_monotone, b) for b in h12):
        raise RuntimeError("Negative control failed: non-monotone profile covered by H12")

    print(
        "M6_COVER_AND_EFX_SWITCH_PASS "
        f"bin_noninc={bin_checked} lcg_noninc={lcg_checked} "
        f"min_witnesses=4/4 pos_efx_pinned=1152 pos_efx_2233=528 "
        f"negative_controls=3/3"
    )


if __name__ == "__main__":
    main()
