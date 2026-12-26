import math

def isqrt_ceil(x):
    r = math.isqrt(x)
    return r if r * r == x else r + 1

def can_cover_paths(paths, radii):
    paths = tuple(sorted([p for p in paths if p > 0], reverse=True))
    if not paths:
        return True
    if not radii:
        return False
    if sum(2 * r + 1 for r in radii) < sum(paths):
        return False
    r = radii[0]
    cov = 2 * r + 1
    rem_r = radii[1:]
    seen = set()
    for i, p in enumerate(paths):
        if p in seen:
            continue
        seen.add(p)
        new_p = list(paths)
        if p <= cov:
            new_p.pop(i)
        else:
            new_p[i] = p - cov
        if can_cover_paths(new_p, rem_r):
            return True
    return False

def can_burn_spider_uniform(legs, W, R):
    radii = [divmod(R - t, W)[0] for t in range(1, R + 1)]
    rc = radii[0]
    rem_legs = sorted([l - rc for l in legs if l > rc], reverse=True)
    return can_cover_paths(rem_legs, radii[1:])

def main():
    total_spiders = 0
    fails = 0
    cap_checks = 0
    cap_pass = 0
    # 1. Verify the exact capacity identity and the capacity lower bound.
    for W in range(1, 10):
        for n in range(4, 100):
            R = isqrt_ceil(n * W)
            q, s = divmod(R, W)
            cap = sum(2 * divmod(R - t, W)[0] + 1 for t in range(1, R + 1))
            cap_checks += 1
            if cap == W * q * q + 2 * s * q + s and cap >= n:
                cap_pass += 1

    # 2. Exhaustive spider check for W in 2..6, n in 4..24
    for W in range(2, 7):
        for n in range(4, 25):
            R = isqrt_ceil(n * W)
            def gen_parts(rem, max_p, cur):
                if rem == 0:
                    if len(cur) >= 3:
                        yield cur
                    return
                for p in range(min(rem, max_p), 0, -1):
                    yield from gen_parts(rem - p, p, cur + [p])
            for legs in gen_parts(n - 1, n - 1, []):
                total_spiders += 1
                if not can_burn_spider_uniform(legs, W, R):
                    fails += 1

    # 3. Negative controls: the 18-vertex instance and the printed 32-vertex obstruction.
    neg_ok = not can_burn_spider_uniform([15, 1, 1], 2, 5)
    round_radii = [divmod(8 - t, 2)[0] for t in range(1, 9)]
    remaining = 29 - round_radii[0]
    capacity = sum(2 * r + 1 for r in round_radii[1:])
    obstruction = (remaining, capacity) == (26, 25) and remaining > capacity
    print(f"HEAD_FIRST_32: remaining={remaining} capacity={capacity} " + ("PASS" if obstruction else "FAIL"))

    success = (
        (total_spiders, fails) == (28035, 0)
        and cap_pass == cap_checks == 864
        and neg_ok
        and obstruction
    )
    status = "PASS" if success else "FAIL"
    print(f"SUMMARY: spiders={total_spiders} fails={fails} cap_checks={cap_pass}/{cap_checks} neg_ok={neg_ok} {status}")

    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
