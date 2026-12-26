from collections import Counter


def gf_mul(x, y):
    out = 0
    for i in range(4):
        if y & (1 << i):
            out ^= x << i
    for i in range(6, 3, -1):
        if out & (1 << i):
            out ^= 0b10011 << (i-4)
    return out


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL " + label)


def main():
    # In characteristic two, (z+a)(z+a+1) equals g(a) modulo g(z).
    columns = []
    for a in range(16):
        value = gf_mul(a,a) ^ a ^ 8
        inverses = [i for i in range(16) if gf_mul(value,i) == 1]
        require(len(inverses) == 1, "support is disjoint from roots")
        b = inverses[0]
        columns.append(gf_mul(a ^ 1,b) | (b << 4))

    syndromes = [0]
    for column in columns:
        syndromes += [s ^ column for s in syndromes]
    def weight(word):
        return bin(word).count("1")
    counts = Counter(weight(word) for word,s in enumerate(syndromes) if s == 0)
    bounded = [s for word,s in enumerate(syndromes) if weight(word) <= 2]
    require(counts == {0:1,5:24,6:44,7:40,8:45,9:40,10:28,11:24,12:10}, "distance enumerator")
    require(len(set(syndromes)) == 256 and len(bounded) == len(set(bounded)) == 137, "rank or radius")
    region = 137 * sum(counts.values())
    require(region == 35072 < len(syndromes), "disjoint radius-two balls")
    print("GOPPA_CODEBOOK_PASS words=65536 syndromes=256 codewords=256 d=5 A5=24 radius2=137 covered=35072")


if __name__ == "__main__":
    main()
