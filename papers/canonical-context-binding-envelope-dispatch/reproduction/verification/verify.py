from itertools import product


def encode(fields):
    return b"".join(len(f).to_bytes(2, "big") + f for f in fields)


def decode(blob):
    offset = 0
    fields = []
    for _ in range(3):
        if offset + 2 > len(blob):
            return None
        length = int.from_bytes(blob[offset:offset + 2], "big")
        offset += 2
        if offset + length > len(blob):
            return None
        fields.append(blob[offset:offset + length])
        offset += length
    return tuple(fields) if offset == len(blob) else None


contexts = list(product((b"", b"a", b"aa", b"b", b"ab"), repeat=3))
codes = {}
invalid = checks = 0
for context in contexts:
    c = encode(context)
    if c in codes or decode(c) != context:
        raise RuntimeError("encoding failed to bind the context")
    codes[c] = context
    bad = [c[:i] for i in range(len(c))] + [c + b"\x00"]
    for prefix in bad:
        if decode(prefix) is not None:
            raise RuntimeError("accepted incomplete or extra data")
        invalid += 1
for issued in contexts:
    issued_envelope = encode(issued), b"versioned body"
    authorized = {"ticket": issued_envelope}
    for expected in contexts:
        result = authorized.get("ticket")
        parse = result is not None and result[0] == encode(expected)
        if parse != (expected == issued):
            raise RuntimeError("application parsing crossed context")
        checks += 1
print(f"AUTHENTICATED_CONTEXT_PASS contexts={len(codes)} invalid={invalid} dispatch={checks}")
