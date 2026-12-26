"""Check the minimum-seed construction on small binary fields."""
from collections import Counter


def multiply(x, y, polynomial):
    result = 0
    modulus_bit = 1 << (polynomial.bit_length() - 1)
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & modulus_bit:
            x ^= polynomial
    return result


def dot(x, y):
    return bin(x & y).count('1') % 2


def check(k, m, poly):
    q, width = 1 << m, 1 << k
    seed_count = max(q, width)
    source_size = width * q
    if any(len({multiply(u, s, poly) for s in range(seed_count)}) != seed_count
           for u in range(1, width)):
        raise ValueError('invalid field polynomial')
    kernels = []
    for s in range(seed_count):
        kernel = {((multiply(s, u, poly) & (q - 1)) << k) | u for u in range(width)}
        kernels.append(kernel)
    degrees = Counter(sum(x in kernel for kernel in kernels) for x in range(1, source_size))
    if degrees != {0:q-1, seed_count // q:source_size-q}:
        raise ValueError('incorrect collision spectrum')
    intersection_size = 1 << max(k-m, 0)
    if any(len(a & b) != intersection_size for i, a in enumerate(kernels) for b in kernels[i+1:]):
        raise ValueError('unexpected intersection')
    if k >= m:
        duals = [{z for z in range(source_size) if all(dot(z, x) == 0 for x in kernel)}
                 for kernel in kernels]
        unhit = {0} | {x for x in range(1, source_size) if all(x not in kernel for kernel in kernels)}
        seen = {0}
        for dual in duals:
            if seen.intersection(dual) != {0}:
                raise ValueError('orthogonal kernels overlap')
            seen.update(dual)
        dual_hole = (set(range(source_size)) - seen) | {0}
        if dual_hole != {z for z in range(source_size) if all(dot(z, x) == 0 for x in unhit)}:
            raise ValueError('complement does not match annihilator')
    print(f'n={k+m} m={m} functions={seed_count} nonzero direction counts={sorted(degrees.items())} PASS')



if __name__ == '__main__':
    check(1, 2, 0b111)
    check(2, 2, 0b111)
    check(3, 2, 0b1011)
    check(2, 3, 0b1011)
    check(4, 2, 0b10011)
    check(4, 3, 0b10011)
    print("PASS six dimensions, including both sides of n=2m")
