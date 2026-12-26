"""Recompute the dimension-six all-odd optimum from explicit residue sets."""
from itertools import combinations_with_replacement
from math import comb

size = 6
modulus = 1 << size
count = 0
best = modulus
witness = ()
# Odd dilation maps any one coordinate to 1 and preserves the deficit.
# No individual sign folding and no bitset recurrence are used.
for remaining in combinations_with_replacement(range(1, modulus, 2), size - 1):
    candidate = (1, *remaining)
    reachable = {0, 1}
    for step in remaining:
        reachable |= {(x + step) % modulus for x in reachable}
    missing = modulus - len(reachable)
    count += 1
    if missing < best:
        best, witness = missing, candidate
if count != comb(modulus // 2 + size - 2, size - 1) or best != 6:
    raise SystemExit("Unexpected all-odd size-six optimum")
print(f"all-odd n={size}, count={count}, minimum_deficit={best}, witness={witness}")
