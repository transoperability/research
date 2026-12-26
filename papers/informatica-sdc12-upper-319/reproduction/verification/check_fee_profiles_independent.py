"""Enumerate the two low-weight layers of a binary single-deletion code."""
from collections import Counter
from itertools import combinations


def words_of_weight(k):
    return [sum(1 << i for i in group) for group in combinations(range(12), k)]


def shadow(word):
    outputs = set()
    for i in range(12):
        lo = (1 << i) - 1
        outputs.add((word & lo) | ((word >> (i + 1)) << i))
    return outputs


def mask(indices):
    return sum(1 << i for i in indices)


def bits(items):
    while items:
        bit = items & -items
        yield bit.bit_length() - 1
        items ^= bit


prices = {}
for i, j in combinations(range(11), 2):
    prices[(1 << i) | (1 << j)] = 2 if j == i + 1 else 1
for i in range(0, 9, 2):
    prices[7 << i] = 1

priced_outputs = sorted(prices)
price_index = {word: i for i, word in enumerate(priced_outputs)}
weights = tuple(prices[word] for word in priced_outputs)
if len(weights) != 60 or sum(weights) != 70:
    raise ValueError("wrong output tariff")

pairs, triples = words_of_weight(2), words_of_weight(3)
pair_shadow, triple_shadow = [list(map(shadow, layer)) for layer in (pairs, triples)]
pair_price = [sum(prices.get(y, 0) for y in d) for d in pair_shadow]
triple_price = [sum(prices.get(y, 0) for y in d) for d in triple_shadow]
if min(triple_price) != 3:
    raise ValueError("wrong minimum triple price")

pair_follow = [
    mask(j for j in range(i + 1, len(pairs)) if d.isdisjoint(pair_shadow[j]))
    for i, d in enumerate(pair_shadow)
]
triple_follow = [
    mask(j for j, other in enumerate(triple_shadow) if d.isdisjoint(other))
    for d in triple_shadow
]
pair_triples = [
    mask(j for j, other in enumerate(triple_shadow) if d.isdisjoint(other))
    for d in pair_shadow
]
pair_cover, triple_cover = [
    [mask(price_index[y] for y in d if y in prices) for d in layer]
    for layer in (pair_shadow, triple_shadow)
]
parents = [
    mask(j for j, c in enumerate(triple_cover) if c & (1 << i))
    for i in range(len(weights))
]
affordable = [
    mask(j for j, price in enumerate(triple_price) if price - 3 <= budget)
    for budget in range(6)
]


def extension_count(pool, uncovered, slots, budget):
    if not slots:
        return 1
    pool &= affordable[budget]
    if pool.bit_count() < slots:
        return 0
    # The uncovered price is exactly 3*slots+budget. A positive-price
    # output therefore exists until all remaining slots have been filled.
    pivot = min(bits(uncovered), key=lambda i: (pool & parents[i]).bit_count() + (weights[i] <= budget))
    subtotal = 0
    for j in bits(pool & parents[pivot]):
        subtotal += extension_count(pool & triple_follow[j],
                                    uncovered & ~triple_cover[j],
                                    slots - 1, budget - (triple_price[j] - 3))
    if weights[pivot] <= budget:
        subtotal += extension_count(pool & ~parents[pivot], uncovered ^ (1 << pivot),
                                    slots, budget - weights[pivot])
    return subtotal


def pair_packs(pool, slots, available_triples, covered, fee):
    if not slots:
        yield fee, available_triples, covered
        return
    while pool.bit_count() >= slots:
        bit = pool & -pool
        pool ^= bit
        j = bit.bit_length() - 1
        yield from pair_packs(pool & pair_follow[j], slots - 1,
                              available_triples & pair_triples[j],
                              covered | pair_cover[j], fee + pair_price[j])


def packs(size):
    return pair_packs((1 << len(pairs)) - 1, size, (1 << len(triples)) - 1, 0, 0)


def verify_weight_caps():
    all_prices = (1 << len(weights)) - 1
    counts, minimum = [], []
    for size in range(10):
        num = 0
        best_fee = sum(weights) + 1
        for fee, pool, used in packs(size):
            num += 1
            best_fee = min(best_fee, fee)
            if size == 8:
                budget = 28 - fee
                if budget >= 0 and extension_count(pool, all_prices ^ used, 14, budget):
                    raise ValueError("eight weight-two words extend to fourteen weight-three words")
        counts.append(num)
        if num:
            minimum.append(best_fee)
    if counts != [1, 66, 1494, 14577, 63669, 118314, 81256, 15186, 324, 0]:
        raise ValueError(f"unexpected compatible-pair counts: {counts}")
    if minimum != [0, 1, 4, 7, 10, 13, 16, 20, 25]:
        raise ValueError(f"unexpected minimum fees: {minimum}")
    caps = [(70-fee)//3 for fee in minimum[:-1]]+[13]
    if caps != [23, 23, 22, 21, 20, 19, 18, 16, 13]:
        raise ValueError(f"unexpected weight-three caps: {caps}")
    return caps


def verify_fee_families():
    outer = Counter()
    inner = Counter()
    all_prices = (1 << len(weights)) - 1
    for fee, pool, used in packs(7):
        outer[fee] += 1
        if 20 <= fee <= 25:
            inner[fee] += extension_count(pool, all_prices ^ used, 15, 25-fee)
    if sorted(outer.items()) != list(enumerate((190, 2430, 6150, 4547, 1569, 282, 18), 20)):
        raise ValueError(f"unexpected weight-two histogram: {outer}")
    counts = [inner[f] for f in range(20, 26)]
    if counts != [144384, 43186, 782, 0, 0, 0]:
        raise ValueError(f"unexpected extension histogram: {inner}")
    return counts


if __name__ == "__main__":
    caps = ",".join(map(str,verify_weight_caps()))
    families = ",".join(map(str,verify_fee_families()))
    print(f"INDEPENDENT_VT319_LOCAL_PASS caps={caps} profiles={families}")
