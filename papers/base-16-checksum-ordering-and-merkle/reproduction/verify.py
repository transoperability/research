from hashlib import sha256
from itertools import product


def fixed_digits(value, base, width):
    digits = []
    for _ in range(width):
        value, digit = divmod(value, base)
        digits.append(digit)
    if value:
        raise ValueError("checksum exceeds digit width")
    return tuple(reversed(digits))


def extend(digits, base, width):
    return digits + fixed_digits(len(digits) * (base - 1) - sum(digits), base, width)


def dominates(a, b):
    return all(x >= y for x, y in zip(a, b))


families = 0
for base in range(2, 5):
    for size in range(1, 5):
        points = [extend(x, base, 3) for x in product(range(base), repeat=size)]
        if any(x != y and dominates(x, y) for x in points for y in points):
            raise SystemExit("unexpected dominance in finite family")
        families += 1

digest = sha256(b"checksum reference").hexdigest()
digits = tuple(int(ch, 16) % 15 for ch in digest)
encoded = extend(digits, 16, 3)
for i in range(64):
    larger = digits[:i] + (digits[i] + 1,) + digits[i + 1:]
    if dominates(extend(larger, 16, 3), encoded):
        raise SystemExit(f"incorrect checksum order: {i}")


def leaf(data):
    return sha256(b"\x00" + data).digest()


def parent(left, right):
    return sha256(b"\x01" + left + right).digest()


leaves = [bytes([index]) for index in range(16)]
levels = [[leaf(data) for data in leaves]]
while len(levels[-1]) > 1:
    row = levels[-1]
    levels.append([parent(row[i], row[i + 1]) for i in range(0, len(row), 2)])


def root_from_path(index, data, path):
    if len(path) != 4 or not 0 <= index < 16:
        raise ValueError("path or index outside the tree")
    accum = leaf(data)
    for sibling in path:
        accum = parent(sibling, accum) if index % 2 else parent(accum, sibling)
        index //= 2
    return accum


root = levels[-1][0]
for i, data in enumerate(leaves):
    path = [row[(i >> depth) ^ 1] for depth, row in enumerate(levels[:-1])]
    if root_from_path(i, data, path) != root:
        raise SystemExit(f"valid membership rejected: {i}")
    altered = [bytes([path[0][0] ^ 1]) + path[0][1:], *path[1:]]
    if any(answer == root for answer in (
            root_from_path(i, data + b"\x00", path),
            root_from_path(i, data, altered),
            root_from_path(i ^ 1, data, path))):
        raise SystemExit(f"altered membership accepted: {i}")
print(f"CHECKSUM_AND_MEMBERSHIP_PASS finite_families={families} vector_steps=64 paths=16 rejected=48")

