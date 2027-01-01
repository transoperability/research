from fractions import Fraction
from itertools import combinations_with_replacement


def rdiv(numerator, denominator):
    num = Fraction(numerator)
    den = Fraction(denominator)
    if den == 0:
        raise ZeroDivisionError("division by zero in rdiv")
    return num * Fraction(den.denominator, den.numerator)


def radius_squared(weights):
    weights = tuple(w for w in weights if w)
    if not weights:
        return Fraction(0)
    total = sum(weights)
    limit = divmod(total, 2)[0]
    coefficients = [1] + [0] * limit
    for w in weights:
        for s in range(limit, w - 1, -1):
            coefficients[s] = coefficients[s] + coefficients[s - w]

    radii = []
    for w in weights:
        missing = [0] * (limit + 1)
        nearest = 0
        for s in range(limit + 1):
            missing[s] = coefficients[s] - (missing[s - w] if s >= w else 0)
            if missing[s]:
                nearest = s
        gap = Fraction(total, 2) - nearest
        if 0 <= gap <= w:
            penalty = rdiv(gap * (w - gap), w)
            radii.append(rdiv(Fraction(total, 2) - penalty, 4))
    return max(radii)


def check_sharp_nondom():
    nondom_checked = 0
    eq_cases = 0
    strict_cases = 0
    for n in range(2, 6):
        for w in combinations_with_replacement(range(1, 7), n):
            W = sum(w)
            if max(w) * 2 <= W:
                r2 = radius_squared(w)
                bound = rdiv(5 * W, 48)
                if r2 < bound:
                    raise SystemExit(f"bound violated for {w}: {r2} < {bound}")
                is_eq = (n == 3 and w[0] == w[1] == w[2])
                if is_eq:
                    if r2 != bound:
                        raise SystemExit(f"equality expected for {w}")
                    eq_cases = eq_cases + 1
                else:
                    if r2 <= bound:
                        raise SystemExit(f"strict inequality expected for {w}")
                    strict_cases = strict_cases + 1
                nondom_checked = nondom_checked + 1

    boundary_tuples = [
        (1, 1, 2, 2), (1, 2, 3, 3), (2, 2, 4, 4), (1, 1, 1, 3, 3),
        (2, 3, 3), (3, 3, 4), (3, 4, 4), (1, 1, 2, 2, 3),
        (2, 2, 3), (1, 2, 2), (2, 3, 4), (1, 2, 3, 5),
        (1, 1, 2), (1, 2, 3), (2, 2, 4),
    ]
    for w in boundary_tuples:
        W = sum(w)
        if max(w) * 2 > W:
            raise SystemExit(f"boundary tuple {w} is dominant")
        r2 = radius_squared(w)
        bound = rdiv(5 * W, 48)
        if r2 <= bound:
            raise SystemExit(f"strict > 5W/48 failed for {w}")

    neg_controls = [(1, 1, 5), (1, 1, 8)]
    for w in neg_controls:
        W = sum(w)
        if max(w) * 2 <= W:
            raise SystemExit(f"neg control {w} not dominant")
        r2 = radius_squared(w)
        bound = rdiv(5 * W, 48)
        if r2 >= bound:
            raise SystemExit(f"neg control {w} did not fall below 5W/48")

    print(
        f"SHARP_NONDOM_PASS nondom={nondom_checked} eq_3={eq_cases} "
        f"strict={strict_cases} boundary={len(boundary_tuples)} neg_controls={len(neg_controls)}"
    )


if __name__ == "__main__":
    check_sharp_nondom()
