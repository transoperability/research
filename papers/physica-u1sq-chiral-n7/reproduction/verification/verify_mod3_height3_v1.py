"""Exact integer verifier for the mod-3 height-3 obstruction under strict non-degeneracy."""

from itertools import combinations, product


def main():
    rays = (
        ((-2, 0), (-1, 0), (1, 0), (2, 0)),
        ((0, -2), (0, -1), (0, 1), (0, 2)),
        ((-2, -2), (-1, -1), (1, 1), (2, 2)),
        ((-2, 2), (-1, 1), (1, -1), (2, -2)),
        ((-1, -2), (1, 2)),
        ((-1, 2), (1, -2)),
        ((-2, -1), (2, 1)),
        ((-2, 1), (2, -1)),
    )

    strict_count = 0
    x_coord_ok_count = 0
    mod3_obstructed_count = 0
    surviving_h2 = 0

    for chosen_rays in combinations(rays, 7):
        for cols in product(*chosen_rays):
            strict_count += 1
            for i in range(7):
                xi, yi = cols[i]
                for j in range(i + 1, 7):
                    xj, yj = cols[j]
                    if xi * yj - xj * yi == 0:
                        raise SystemExit(f"Zero determinant in ray selection: {cols[i]}, {cols[j]}")

            sum_x = sum(x for x, _ in cols)
            sum_x3 = sum(x * x * x for x, _ in cols)
            if sum_x == 0 and sum_x3 == 0:
                x_coord_ok_count += 1
                c_pos2 = sum(1 for x, _ in cols if x == 2)
                c_neg2 = sum(1 for x, _ in cols if x == -2)
                c_pos1 = sum(1 for x, _ in cols if x == 1)
                c_neg1 = sum(1 for x, _ in cols if x == -1)
                x0_cols = [(x, y) for x, y in cols if x == 0]
                if c_pos2 != c_neg2 or c_pos1 != c_neg1 or len(x0_cols) != 1:
                    raise SystemExit(f"Unexpected x-count structure: {cols}")

                y0 = x0_cols[0][1]
                sum_y = sum(y for _, y in cols)
                sum_x2y = sum(x * x * y for x, y in cols)
                diff_mod3 = (sum_y - sum_x2y) % 3
                if diff_mod3 != (y0 % 3) or diff_mod3 == 0:
                    raise SystemExit(f"Mod-3 obstruction failed on {cols}")
                mod3_obstructed_count += 1
                if sum_y == 0 and sum_x2y == 0:
                    surviving_h2 += 1

    if strict_count != 12288:
        raise SystemExit(f"Expected 12288 strict sets, got {strict_count}")
    if x_coord_ok_count != 1056:
        raise SystemExit(f"Expected 1056 x-balanced sets, got {x_coord_ok_count}")
    if mod3_obstructed_count != 1056 or surviving_h2 != 0:
        raise SystemExit(f"Obstruction mismatch: {mod3_obstructed_count}, {surviving_h2}")

    q_star = ((-3, -3), (-2, -1), (-1, 1), (0, -2), (1, 0), (2, 3), (3, 2))
    sums = (
        sum(x for x, _ in q_star),
        sum(y for _, y in q_star),
        sum(x * x * x for x, _ in q_star),
        sum(x * x * y for x, y in q_star),
        sum(x * y * y for x, y in q_star),
        sum(y * y * y for _, y in q_star),
    )
    if any(s != 0 for s in sums):
        raise SystemExit(f"Witness Q_* fails anomaly sums: {sums}")
    minors_nonzero = all(
        q_star[i][0] * q_star[j][1] - q_star[j][0] * q_star[i][1] != 0
        for i in range(7)
        for j in range(i + 1, 7)
    )
    if not minors_nonzero:
        raise SystemExit("Witness Q_* has a zero 2x2 minor")

    print(
        f"strict_h2_sets={strict_count} x_balanced={x_coord_ok_count} "
        f"mod3_obstructed={mod3_obstructed_count} surviving_h2={surviving_h2} "
        "witness_h3_valid=True"
    )


if __name__ == "__main__":
    main()
