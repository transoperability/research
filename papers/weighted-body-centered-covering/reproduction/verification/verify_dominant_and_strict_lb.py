import itertools
from fractions import Fraction


def exact_covering_radius_and_holes(w):
    """Exact edge-enumeration squared covering radius and folded deep holes."""
    n = len(w)
    W = sum(w)
    half_W = Fraction(W, 2)
    best_r2 = Fraction(-1, 1)
    best_holes = set()
    for i in range(n):
        others = [j for j in range(n) if j != i]
        wi = w[i]
        for mask in range(1 << (n - 1)):
            s = 0
            pt = [Fraction(0, 1)] * n
            for bit, j in enumerate(others):
                if (mask >> bit) & 1:
                    s += w[j]
                    pt[j] = Fraction(1, 1)
            d = half_W - Fraction(s, 1)
            if Fraction(0, 1) <= d <= Fraction(wi, 1):
                ti = d * Fraction(1, wi)
                pt[i] = ti
                penalty = d * (Fraction(wi, 1) - d) * Fraction(1, 4 * wi)
                r2 = Fraction(W, 8) - penalty
                if r2 > best_r2:
                    best_r2 = r2
                    best_holes = {tuple(pt)}
                elif r2 == best_r2:
                    best_holes.add(tuple(pt))
    return best_r2, best_holes


def main():
    fails = 0
    strict_lb_checked = 0
    dominant_checked = 0
    dominant_strict_unique = 0

    # 1. Check all nondecreasing tuples of length 2..5 with entries in 1..6
    for n in range(2, 6):
        for w in itertools.combinations_with_replacement(range(1, 7), n):
            W = sum(w)
            wmax = max(w)
            r2, holes = exact_covering_radius_and_holes(w)
            lb = Fraction(W, 8) - Fraction(wmax, 16)
            w16 = Fraction(W, 16)
            if not (r2 >= lb and r2 > w16):
                fails += 1
            strict_lb_checked += 1

            if 2 * w[-1] >= W:
                expected = Fraction(W * W, 16 * w[-1])
                if r2 != expected:
                    fails += 1
                dominant_checked += 1
                if 2 * w[-1] > W:
                    wn = w[-1]
                    h1 = tuple([Fraction(1, 1)] * (n - 1) + [Fraction(1, 1) - Fraction(W, 2 * wn)])
                    h2 = tuple([Fraction(0, 1)] * (n - 1) + [Fraction(W, 2 * wn)])
                    if holes != {h1, h2}:
                        fails += 1
                    dominant_strict_unique += 1

    # 2. Dedicated dominant-weight family checks (n = 2..6, both w_n > W/2 and w_n = W/2)
    extra_cases = [
        (1, 1, 100),
        (2, 3, 5),
        (2, 3, 6),
        (1, 2, 4, 7),
        (1, 2, 4, 9),
        (1, 2, 3, 5, 11),
        (1, 2, 3, 5, 13),
        (1, 1, 2, 3, 5, 15),
    ]
    for w in extra_cases:
        n = len(w)
        W = sum(w)
        wn = w[-1]
        r2, holes = exact_covering_radius_and_holes(w)
        expected = Fraction(W * W, 16 * wn)
        if r2 != expected or r2 <= Fraction(W, 16):
            fails += 1
        dominant_checked += 1
        if 2 * wn > W:
            h1 = tuple([Fraction(1, 1)] * (n - 1) + [Fraction(1, 1) - Fraction(W, 2 * wn)])
            h2 = tuple([Fraction(0, 1)] * (n - 1) + [Fraction(W, 2 * wn)])
            if holes != {h1, h2}:
                fails += 1
            dominant_strict_unique += 1

    # 3. Asymptotic regime w = (1, 1, 1, M) for M in {10, 100, 1000}
    asymptotic_checked = 0
    for M in (10, 100, 1000):
        w = (1, 1, 1, M)
        W = 3 + M
        r2, _ = exact_covering_radius_and_holes(w)
        ratio = r2 * Fraction(16, W)
        if r2 != Fraction(W * W, 16 * M) or ratio != Fraction(W, M):
            fails += 1
        asymptotic_checked += 1

    print(
        f"DOMINANT_AND_STRICT_LB_PASS fails={fails} "
        f"strict_lb_checked={strict_lb_checked} "
        f"dominant_checked={dominant_checked} "
        f"dominant_strict_unique={dominant_strict_unique} "
        f"asymptotic_checked={asymptotic_checked}"
    )
    if fails != 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
