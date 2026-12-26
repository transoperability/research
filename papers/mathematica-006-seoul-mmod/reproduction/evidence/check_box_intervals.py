"""Check sharp two-period differences for bounded integer example boxes."""
from itertools import product

first_unknown_caps=(4,2)
second_unknown_caps=(3,5)
observed_difference=-2
totals_a={sum(point) for point in product(*(range(cap+1) for cap in first_unknown_caps))}
totals_b={sum(point) for point in product(*(range(cap+1) for cap in second_unknown_caps))}
diff={observed_difference+b-a for a in totals_a for b in totals_b}
expected=set(range(observed_difference-sum(first_unknown_caps),
                   observed_difference+sum(second_unknown_caps)+1))
if diff!=expected:
    raise ValueError("unattainable value or incorrect interval")
fixed={observed_difference+b-2 for b in totals_b}
if fixed!=set(range(-4,5)):
    raise ValueError("incorrect fixed-baseline interval")
print(f"Two unknown periods: [{min(diff)},{max(diff)}]; fixed baseline: [{min(fixed)},{max(fixed)}]")
