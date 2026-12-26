from fractions import Fraction as Q
from itertools import product


def convolution(left, right):
    size = len(left)
    return [sum(left[j] * right[(i - j) % size] for j in range(size)) for i in range(size)]


def main():
    cases = 0
    for size in range(2, 8):
        uniform = [Q(1, size)] * size
        for numerator, offset in product(range(5), range(size)):
            alpha = Q(numerator, 4)
            residual = [Q(0)] * size
            residual[0] += Q(2, 3)
            residual[offset] += Q(1, 3)
            law = [alpha * u + (1 - alpha) * r for u, r in zip(uniform, residual)]
            power = rem = [Q(1)] + [Q(0)] * (size - 1)
            for exponent in range(1, 9):
                power = convolution(power, law)
                rem = convolution(rem, residual)
                factor = (1 - alpha) ** exponent
                if any(x != (1 - factor) * u + factor * y for x, u, y in zip(power, uniform, rem)):
                    raise ValueError((size, alpha, offset, exponent))
                cases += 1
    print(f"CYCLIC_CONVOLUTION_PASS cases={cases}")


if __name__ == "__main__":
    main()
