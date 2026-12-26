"""Evaluate two-color, depth-two Coleman integrals on eighth roots.

Jarossay's overconvergent Frobenius equation gives Taylor coefficients.
A truncated Laurent expansion bounds the denominator of the rigid function,
allowing Taylor evaluation at a unit using a rational function.
"""

import argparse
from functools import lru_cache
from math import comb


def lift_eighth_root(p, mod):
    z = next(x for x in range(1, p) if (x**4 + 1) % p == 0)
    for _ in range(mod.bit_length().bit_length()):
        z = (z - (z**4 + 1) * pow(4 * z**3, -1, mod)) % mod
    if (z**4 + 1) % mod or pow(z, p, mod) != z:
        raise ValueError("Eighth root lift failed")
    return z


def denominator(pole, degree, modulus):
    """Coefficients of (t-pole)^degree in ascending order."""
    coefficients = [0] * (degree + 1)
    power = 1
    for i in range(degree, -1, -1):
        coefficients[i] = comb(degree, i) * power % modulus
        power = power * (-pole) % modulus
    return coefficients


def convolution(a, b, modulus):
    result = [0] * (len(a) + len(b) - 1)
    for i, first in enumerate(a):
        if first:
            for j, second in enumerate(b):
                result[i + j] += first * second
    return [value % modulus for value in result]


def rational_evaluator(poles, point, p, precision):
    """Evaluate a Taylor series with a verified pole bound modulo p^precision."""
    modulus = p**precision
    power = p * (precision + 9) + 5
    den = [1]
    for pole in poles:
        den = convolution(den, denominator(pole, power, modulus), modulus)
    degree = len(den) - 1
    if degree + 5 >= p * p:
        raise ValueError("The Taylor bound requires denominators with at most one factor of p")
    weights = []
    scale = 1
    total = 0
    for value in den:
        total = (total + value * scale) % modulus
        weights.append(total)
        scale = (scale * point) % modulus
    if total % p == 0:
        raise ValueError("Evaluation point lies in a pole disc")
    inv_den = pow(total, -1, modulus)
    evaluation = [0] * (degree + 1)
    scale = inv_den
    for i in range(degree + 1):
        evaluation[i] = weights[degree - i] * scale % modulus
        scale = scale * point % modulus

    def apply(series):
        # Verify several coefficients past the numerator bound as a negative control.
        for n in range(degree + 1, degree + 5):
            if sum(value * series[n - j] for j, value in enumerate(den)) % modulus:
                raise ValueError("Denominator bound failed in Taylor evaluation")
        return sum(value * coeff for value, coeff in zip(evaluation, series)) % modulus

    return degree + 5, apply


def engine(p, precision, a, b, target):
    """Scaled ordinary Coleman coefficients for words with each color at most once."""
    # The input Taylor differential equation uses five guard digits.
    mod = p**precision
    work = p**(precision + 5)
    max_n, evaluate = rational_evaluator((a, b), target, p, precision)
    p_powers = [p**k for k in range(6)]
    inv_units = [0] + [pow(n if n % p else n // p, -1, work) for n in range(1, max_n)]
    poles = {1: a, 2: b}
    powers_inverse = {
        color: pow(pole, -1, work) for color, pole in poles.items()
    }

    @lru_cache(None)
    def depth_one_frobenius(center, word):
        (other,) = (color for color in word if color)
        # The projection to one color is regular at 'center'. In that
        # projection, the Frobenius comparison is the p-depleted polylog.
        size, at_center = rational_evaluator((poles[other],), poles[center], p, precision + 5)
        inv_color = powers_inverse[other]
        coeffs = [0] * size
        factor = 1
        for n in range(1, size):
            factor = factor * inv_color % work
            if n % p:
                coeffs[n] = -factor * pow(pow(n, -1, work), len(word), work) % work
        trailing = len(word) - word.index(other) - 1
        return (-1)**trailing * comb(len(word) - 1, trailing) * at_center(coeffs) % work

    def adjoint(color, suffix):
        """Coefficient in Phi_color^{-1} e_color Phi_color."""
        if len(suffix) == 1:
            return int(suffix[0] == color)
        if sum(bool(letter) for letter in suffix) != 2:
            return 0
        if suffix[0] == color:
            return depth_one_frobenius(color, suffix[1:])
        if suffix[-1] == color:
            return -depth_one_frobenius(color, suffix[:-1])
        return 0

    @lru_cache(None)
    def taylor(word):
        """Taylor coefficients of p^len(word) times the normalized G-dagger."""
        if not word:
            return [1] + [0] * (max_n - 1)
        weight = len(word)
        result = [0] * max_n
        if not any(word):
            return result

        # Each entry describes a kernel z/(z-c) or z^p/(z^p-c),
        # the prefix it multiplies, and its scaling with one p factored out.
        terms = []
        zero_terms = []
        if word[0]:
            terms.append((1, word[0], taylor(word[1:]), 1))
        else:
            zero_terms.append((taylor(word[1:]), 1))
        if word[-1]:
            terms.append((p, word[-1], taylor(word[:-1]), -1))
        else:
            zero_terms.append((taylor(word[:-1]), -1))

        if sum(bool(c) for c in word) == 2:
            for length in range(2, weight + 1):
                suffix = word[-length:]
                for color in poles:
                    coefficient = adjoint(color, suffix)
                    if coefficient:
                        terms.append((p, color, taylor(word[:-length]), -coefficient * p_powers[length - 1] % work))

        kernels = [[0] * max_n for _ in terms]
        for n in range(1, max_n):
            value = sum(coefficients[n] * sign for coefficients, sign in zero_terms)
            for i, (step, color, series, coefficient) in enumerate(terms):
                if n >= step:
                    kernels[i][n] = powers_inverse[color] * (kernels[i][n - step] - series[n - step]) % work
                    value += coefficient * kernels[i][n]
            value *= inv_units[n]
            if n % p:
                value *= p
            result[n] = value % work
        return result

    @lru_cache(None)
    def dagger_value(word):
        scale = p_powers[len(word)]
        coefficients = taylor(word)
        if any(value % scale for value in coefficients):
            raise ValueError("Unscaled overconvergent Taylor series loses integrality")
        return evaluate([value // scale for value in coefficients])

    @lru_cache(None)
    def ordinary(word):
        """Recover G0 word divided by p^len(word) at a Teichmüller point."""
        if not word:
            return 1
        weight = len(word)
        if sum(bool(c) for c in word) == 2:
            corrections = []
            for start in range(weight):
                for end in range(start + 2, weight + 1):
                    segment = word[start:end]
                    for color in poles:
                        coeff = adjoint(color, segment) % mod
                        if coeff:
                            corrections.append((word[:start] + (color,) + word[end:], coeff))
            change = sum(ordinary(reduced) * coeff for reduced, coeff in corrections)
        else:
            change = 0
        # G-dagger * Theta(S) = tau_p(S), with S the weight-scaled Coleman
        # series. Every argument of transformed_value here is shorter.
        product = sum(dagger_value(word[:j]) * transformed_value(word[j:])
                      for j in range(1, weight + 1))
        return (change + product) * pow(p_powers[weight] - 1, -1, mod) % mod

    @lru_cache(None)
    def transformed_value(word):
        if not word:
            return 1
        value = p_powers[len(word)] * ordinary(word)
        for j in range(1, len(word) + 1):
            value -= dagger_value(word[:j]) * transformed_value(word[j:])
        return value % mod

    return ordinary


def shuffles(a, b):
    if not a:
        yield b
    elif not b:
        yield a
    else:
        for tail in shuffles(a[1:], b):
            yield (a[0],) + tail
        for tail in shuffles(a, b[1:]):
            yield (b[0],) + tail


def calculate(p, precision):
    mod = p**precision
    work = p**(precision + 5)
    zeta = lift_eighth_root(p, work)
    values = []
    for place in (1, 7, 5, 3):
        a = pow(zeta, place, work)
        b = pow(zeta, 6 * place, work)
        period = engine(p, precision, a, b, 1)
        u = (0, 0, 1)
        v = (0, 2)
        mixed = sum(period(w) for w in shuffles(u, v)) % mod
        if mixed != period(u) * period(v) % mod:
            raise ValueError("Depth-five shuffle control failed")
        values.append((period((0, 0, 2, 0, 1)) + period((0, 2, 0, 0, 1))) % mod)
    projection = (values[0] - values[1] - values[2] + values[3]) * pow(4, -1, mod) % mod
    print(f"p={p} digits={precision} W11_W12={values} projected={projection}", flush=True)
    return projection


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("p", nargs="?", default=73, type=int, choices=(73, 97, 193))
    parser.add_argument("--precision", type=int, default=1, choices=(1, 2, 3))
    args = parser.parse_args()
    result = calculate(args.p, args.precision)
    p = args.p
    a2, b, f, d, a1, rf, r1, first_digit, cancellation, expected_r2 = {
        73: (28, 31, 4, 50, 57, 19, 8, 22, 62, 1),
        97: (25, 48, 89, 43, 67, 77, 34, 54, 16, 64),
        193: (152, 150, 120, 191, 88, 41, 152, 22, 168, 168),
    }[p]
    if result % p != first_digit:
        raise SystemExit("Selected mixed-period first digit differs from its fixture")
    scale = 399 * pow(128, -1, p) % p
    x2 = (a2 * b - (result - 3 * f + 3 * a2 * b) * pow(scale, -1, p)) * pow(2, -1, p) % p
    r2 = (x2 * pow(a2 * b, -1, p) - pow(2, -1, p)) % p
    c1 = a1 * d * b * (r1 - rf) % p
    c2 = a2 * d * b * (r2 - rf) % p
    if r2 != expected_r2 or result % p == cancellation or not c1 or not c2:
        raise SystemExit("The two oriented residues did not separate")
    print(f"p={p} expected_zero={cancellation} R2={r2} C1/p^7={c1} C2/p^7={c2}")
    print("MB01_MIXED_COLEMAN_PASS")


if __name__ == "__main__":
    main()
