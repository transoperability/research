from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod


def distribution(steps, probability):
    model = {(): Q(1)}
    for i, eps in enumerate(steps):
        next_model = defaultdict(Q)
        for history, mass in model.items():
            probability_one = probability(i, history, eps)
            for symbol, weight in ((0, 1 - probability_one), (1, probability_one)):
                if weight:
                    next_model[(*history, symbol)] += mass * weight
        model = next_model
    return model


def distance(left, right):
    return sum(abs(left.get(h, 0) - right.get(h, 0)) for h in left.keys() | right.keys()) / 2


def base(i, history, eps):
    return (1 - eps) * Q((sum(history) + i) % 3, 2)


settings = (Q(0), Q(1, 4), Q(1, 2), Q(1))
sharp = adaptive = 0
for n in range(1, 5):
    for epsilons in product(settings, repeat=n):
        bound = 1 - prod(1 - eps for eps in epsilons)
        constant = {(0,) * n: Q(1)}
        independent = distribution(epsilons, lambda i, h, eps: eps)
        if distance(constant, independent) != bound:
            raise RuntimeError("product sharpness mismatch")
        sharp += 1
        left = distribution(epsilons, base)
        for bias in range(3):
            alternative = distribution(
                epsilons, lambda i, h, eps: base(i, h, eps) + eps * ((sum(h) + bias) % 2))
            if sum(left.values()) != 1 or sum(alternative.values()) != 1:
                raise RuntimeError("invalid probabilities")
            if distance(left, alternative) > bound:
                raise RuntimeError("conditional composition bound failed")
            adaptive += 1
print(f"RESPONSE_CONTRACT_PASS sharp={sharp} adaptive={adaptive}")
