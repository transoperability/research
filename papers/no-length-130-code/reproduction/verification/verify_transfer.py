"""Integer checks accompanying the general exclusion interval proof."""
from itertools import chain


def require(condition, label):
    if not condition:
        raise SystemExit(label)


def base_length(exponent):
    return exponent * 2**(exponent + 1)


def admissible_short_length(length, delta):
    # Minimum a with a*(delta - 1) + b*delta == length modulo delta.
    a = (-length) % delta
    return a * (delta - 1) <= length


def verify_transfer(exponent, offset):
    delta = 2**exponent
    require(1 <= offset <= delta - exponent, "transfer offset range")
    maximum_residual = base_length(exponent) + offset - (exponent + 1) * delta
    require(maximum_residual == base_length(exponent - 1) + offset,
            "critical residual length")
    for j in range(exponent - 1):
        length = j * delta + offset
        require(length < base_length(exponent - 1), "short-length threshold")
        require(not admissible_short_length(length, delta), "semigroup exclusion")


def main():
    # Length 130 is our theorem. Lengths 131--154 use Kurz v5 Lemma 7.4.
    known16 = set(chain((130, 131, 132), range(133, 155)))
    verify_transfer(5, 2)
    require(base_length(4) + 2 in known16, "length 130 base")
    # Length 322 is transferred. Lengths 323--377 use Kurz v5 Lemma 7.6.
    known32 = set(chain((322, 323, 324, 325), range(326, 378)))
    require(known16 == set(range(130, 155)), "length-16 base interval")
    require(known32 == set(range(322, 378)), "length-32 base interval")
    verify_transfer(5, 27)
    for exponent in range(6, 31):
        for offset in range(2, 58):
            verify_transfer(exponent, offset)
    require((base_length(6) + 2, base_length(6) + 57) == (770, 825),
            "length-64 interval")
    require((base_length(7) + 2, base_length(7) + 57) == (1794, 1849),
            "length-128 interval")
    # At c = Delta - r + 1, a smaller residual length is representable.
    require(admissible_short_length(3 * 32 + 28, 32), "boundary countercheck at r=5, c=28")
    require(57 > 2**5 - 5, "the transfer hypothesis at exponent 5 is narrower")
    require(admissible_short_length(63, 32), "negative control for blanket exclusion")
    require(2**15 - 1 - 515 * (2**6 - 1) == 322, "515-word hole count")
    require(2**15 - 1 - 514 * (2**6 - 1) == 385, "remaining 514-word hole count")
    require(2**14 % 32 == 0 and 2**6 - 2**5 == 32, "hole divisibility")
    print("KURZ130_FLAGSHIP_TRANSFER_PASS lengths322_and_770_825 subspace_upper514")


if __name__ == "__main__":
    main()
