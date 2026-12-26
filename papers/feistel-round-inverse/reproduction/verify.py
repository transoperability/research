"""Exhaust the round-trip identities on two-bit words."""
from itertools import product

alphabet = tuple(range(4))
words = tuple(product(alphabet, repeat=2))
for f in product(alphabet, repeat=4):
    images = set()
    for left, right in words:
        image = (right, left ^ f[right])
        images.add(image)
        a, b = image
        if (b ^ f[a], a) != (left, right):
            raise SystemExit("forward then inverse did not give the input")
        a, b = right ^ f[left], left
        if (b, a ^ f[b]) != (left, right):
            raise SystemExit("inverse then forward did not give the input")
    if len(images) != len(words):
        raise SystemExit("duplicate image in a round")

print("FEISTEL_INVERSE_PASS functions=256 inputs_per_function=16 identities=8192")
