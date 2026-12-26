"""Recompute the direct bounds of the distributed rc9 Lean source."""

import ast
import re
import sys
from pathlib import Path


root = Path(sys.argv[1])
source = (root / "lean/Warp/K10/MipAll/MipCerts.lean").read_text()
records = re.findall(
    r"-- (\w+) #(\d+)\s*\n\s*⟨(\[[^\n]*?\]), (\[[^\n]*?\]), (\d+), (-?\d+)⟩",
    source,
)
assert len(records) == len({(row[0], row[1]) for row in records}) == 231

fixed_half = {value for value in range(512) if value.bit_count() % 2 == 0}
free_centres = set(range(1024)) - fixed_half
assert (len(fixed_half), len(free_centres)) == (256, 768)
print("label\tindex\tD\tstored_N\tcomputed_N\tfixed_term\tweighted_rows\tfree_slack")
for label, index, section_text, weights_text, denominator, numerator in records:
    section_list = ast.literal_eval(section_text)
    weights = ast.literal_eval(weights_text)
    section = set(section_list)
    assert section <= fixed_half and len(section) == len(section_list)
    assert len({point for point, _ in weights}) == len(weights)
    denominator, numerator = int(denominator), int(numerator)
    assert denominator > 0
    incident_weight = [0] * 1024
    row_term = 0
    for point, weight in weights:
        assert 0 <= point < 1024 and weight >= 0
        ball = [point, *(point ^ (1 << bit) for bit in range(10))]
        row_term += weight * (1 - len(section.intersection(ball)))
        for centre in ball:
            incident_weight[centre] += weight
    fixed_term = denominator * len(section)
    free_term = sum(min(0, denominator - incident_weight[centre]) for centre in free_centres)
    bound = fixed_term + row_term + free_term
    assert bound == numerator and bound > 107 * denominator, (label, index, bound, numerator)
    print(label, index, denominator, numerator, bound, fixed_term, row_term, free_term, sep="\t")
