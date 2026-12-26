"""Check the finite orbit-label calculations, including negative iterates."""


def one_step_defects(markers):
    previous_markers = {time - 1 for time in markers}
    if not markers or markers & previous_markers:
        raise ValueError("markers must be nonempty and disjoint from their one-step pullback")
    return markers | previous_markers


def main():
    comparisons = 0
    for dimension in range(2, 41):
        sizes = set()
        for orbit in range(1, dimension + 1):
            markers = set(range(0, 3 * orbit, 3))
            defects = one_step_defects(markers)
            if len(defects) != 2 * orbit or len(defects) in sizes:
                raise SystemExit(f"orbit label collision: {dimension=}, {orbit=}")
            sizes.add(len(defects))

            for iterate in range(-128, 129):
                pulled_back = {time - iterate for time in markers}
                if bool(markers ^ pulled_back) != bool(iterate):
                    raise SystemExit(f"symmetric difference mismatch: {orbit=}, {iterate=}")
                comparisons += 1

    controls = 0
    for invalid in (set(), {0, 1}, {-3, -2}):
        try:
            one_step_defects(invalid)
        except ValueError:
            controls += 1
        else:
            raise SystemExit(f"invalid marker set accepted: {invalid}")

    print(f"Marked-orbit cardinality and signed symmetric differences: {comparisons:,} checks PASS")
    print(f"Negative controls: {controls}/3 PASS")


if __name__ == "__main__":
    main()
