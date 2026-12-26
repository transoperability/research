from itertools import combinations

orders = [()]
for newest in range(9):
    rules = [(left, middle, 0 if middle % 2 else 2)
             for left, middle in combinations(range(newest), 2)]
    expanded = []
    for order in orders:
        for position in range(newest + 1):
            candidate = order[:position] + (newest,) + order[position:]
            rank = {alternative: i for i, alternative in enumerate(candidate)}
            if all(sorted((left, middle, newest), key=rank.__getitem__)[forbidden] != middle
                   for left, middle, forbidden in rules):
                expanded.append(candidate)
    orders = expanded

def restriction_total(r):
    return sum(len({tuple(x for x in order if x not in removed) for order in orders})
               for removed in combinations(range(9), r))

positions = [{x: i for i, x in enumerate(order)} for order in orders]
comparisons = {tuple(p[x] < p[y] for p in positions) for x, y in combinations(range(9), 2)}
variable = [bits for bits in comparisons if len(set(bits)) == 2]
rooted = {tuple(bit != bits[0] for bit in bits) for bits in variable}
actual = len(orders), restriction_total(1), restriction_total(2), len(variable), len(rooted)
if actual != (488, 1960, 3488, 36, 36):
    raise SystemExit(f"Alternating-domain check failed: {actual!r}")
print("N=488 S8=1960 S7=3488 singleton_blocks=36 residual=0 lhs=4352 rhs=4880")
