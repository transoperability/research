"""Replay the two public full-round HIGHT known-answer tests in display order."""

MASK = 255
VECTORS = (
    ("00112233445566778899aabbccddeeff", "0000000000000000", "00f418aed94f03f2"),
    ("ffeeddccbbaa99887766554433221100", "0011223344556677", "23ce9f72e543e6d8"),
)


def mix(byte, offsets):
    value = 0
    for offset in offsets:
        value ^= ((byte << offset) | (byte >> (8 - offset))) & MASK
    return value


def setup(key):
    if len(key) != 16:
        raise ValueError("HIGHT requires a 16-byte key")
    key = key[::-1]
    bits = [0, 1, 0, 1, 1, 0, 1]
    for index in range(127):
        bits.append(bits[index] ^ bits[index + 3])
    delta = [sum(bits[index + j] << j for j in range(7)) for index in range(128)]
    schedule = [
        (key[8 * half + (lane - group) % 8] + delta[16 * group + 8 * half + lane]) & MASK
        for group in range(8)
        for half in range(2)
        for lane in range(8)
    ]
    return key[12:16] + key[:4], schedule


def whiten(state, quartet, direction):
    state[0] = (state[0] + direction * quartet[0]) & MASK
    state[2] ^= quartet[1]
    state[4] = (state[4] + direction * quartet[2]) & MASK
    state[6] ^= quartet[3]


def update(state, quartet, direction):
    state[1] = (state[1] + direction * (mix(state[0], (3, 4, 6)) ^ quartet[0])) & MASK
    state[3] ^= (mix(state[2], (1, 2, 7)) + quartet[1]) & MASK
    state[5] = (state[5] + direction * (mix(state[4], (3, 4, 6)) ^ quartet[2])) & MASK
    state[7] ^= (mix(state[6], (1, 2, 7)) + quartet[3]) & MASK


def encrypt(key, block):
    whitening, schedule = setup(key)
    if len(block) != 8:
        raise ValueError("HIGHT requires an 8-byte block")
    state = list(block[::-1])
    whiten(state, whitening[:4], 1)
    for index in range(32):
        update(state, schedule[4 * index:4 * index + 4], 1)
        if index < 31:
            state = state[-1:] + state[:-1]
    whiten(state, whitening[4:], 1)
    return bytes(state[::-1])


def decrypt(key, block):
    whitening, schedule = setup(key)
    if len(block) != 8:
        raise ValueError("HIGHT requires an 8-byte block")
    state = list(block[::-1])
    whiten(state, whitening[4:], -1)
    for index in range(31, -1, -1):
        if index < 31:
            state = state[1:] + state[:1]
        update(state, schedule[4 * index:4 * index + 4], -1)
    whiten(state, whitening[:4], -1)
    return bytes(state[::-1])


def check(condition, detail):
    if not condition:
        raise SystemExit(detail)


def main():
    for number, vector in enumerate(VECTORS, 1):
        key, plain, cipher = map(bytes.fromhex, vector)
        check(encrypt(key, plain) == cipher, f"vector {number}: encryption mismatch")
        check(decrypt(key, cipher) == plain, f"vector {number}: decryption mismatch")
        corrupt = bytes([cipher[0] ^ 1]) + cipher[1:]
        check(decrypt(key, corrupt) != plain, f"vector {number}: corrupted output accepted")
        print(f"VECTOR {number} {cipher.hex()}")
    for seed in range(256):
        key = bytes((seed + 17 * index) & MASK for index in range(16))
        block = bytes((seed + 31 * index) & MASK for index in range(8))
        check(decrypt(key, encrypt(key, block)) == block, f"round trip {seed} failed")
    print("HIGHT_CONFORMANCE_PASS published=2/2 decrypt=2/2 round_trip=256/256 controls=2/2")


if __name__ == "__main__":
    main()
