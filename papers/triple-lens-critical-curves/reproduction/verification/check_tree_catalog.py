from functools import lru_cache
from pathlib import Path
import re


@lru_cache(maxsize=None)
def forest(is_positive, poles, zeros):
    """Canonical lists of non-root children with exact total budgets."""
    if poles == zeros == 0:
        return {()}
    forests = set()
    for child_poles in range(poles + 1):
        for child_zeros in range(zeros + 1):
            if child_poles + child_zeros == 0:
                continue
            for tag in tree(is_positive, child_poles, child_zeros):
                for tail in forest(is_positive, poles - child_poles, zeros - child_zeros):
                    forests.add(tuple(sorted((tag, *tail))))
    return forests


@lru_cache(maxsize=None)
def tree(is_positive, poles, zeros):
    if is_positive:
        if zeros < 2 * poles + 1:
            return set()
        budgets = ((poles, zeros - direct_zeros) for direct_zeros in range(1, zeros + 1))
        head = "+("
    else:
        if poles < 1 or 2 * poles < zeros + 1:
            return set()
        budgets = ((poles - direct_poles, zeros) for direct_poles in range(1, poles + 1))
        head = "-("
    return {
        head + "".join(children) + ")"
        for child_poles, child_zeros in budgets
        for children in forest(not is_positive, child_poles, child_zeros)
    }


if __name__ == "__main__":
    actual = {
        "+(" + "".join(children) + ")"
        for zeros_in_outer_groups in range(5)
        for children in forest(False, 3, zeros_in_outer_groups)
    }
    lean = Path(__file__).with_name("TripleLensSoundness.lean").read_text()
    body = lean.split("def admissible24Trees", 1)[1].split("theorem", 1)[0]
    expected = set(re.findall(r'"([+-][+()\-]+)"', body))
    if len(expected) != 24 or actual != expected:
        raise SystemExit(f"Catalog mismatch: missing={sorted(actual - expected)}, extra={sorted(expected - actual)}")
    print("TRIPLE_LENS_CATALOG_PASS tags=24 poles=3 finite_zeros=4")
