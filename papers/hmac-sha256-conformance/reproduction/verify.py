"""Replay the seven public RFC 4231 HMAC-SHA-256 test vectors."""

import hashlib
import hmac


def explicit_hmac(key, message):
    block_size = hashlib.sha256().block_size
    if len(key) > block_size:
        key = hashlib.sha256(key).digest()
    key = key.ljust(block_size, b"\0")
    inner_pad = bytes(byte ^ 0x36 for byte in key)
    outer_pad = bytes(byte ^ 0x5C for byte in key)
    inner = hashlib.sha256(inner_pad + message).digest()
    return hashlib.sha256(outer_pad + inner).digest()


def equal_tag(computed, supplied, required_length):
    return len(supplied) == required_length and hmac.compare_digest(computed[:required_length], supplied)


vectors = [
    (b"\x0b" * 20, b"Hi There",
     "b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7"),
    (b"Jefe", b"what do ya want for nothing?",
     "5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843"),
    (b"\xaa" * 20, b"\xdd" * 50,
     "773ea91e36800e46854db8ebd09181a72959098b3ef8c122d9635514ced565fe"),
    (bytes(range(1, 26)), b"\xcd" * 50,
     "82558a389a443c0ea4cc819899f2083a85f0faa3e578f8077a2e3ff46729665b"),
    (b"\x0c" * 20, b"Test With Truncation", "a3b6167473100ee06e0c796c2955552b"),
    (b"\xaa" * 131, b"Test Using Larger Than Block-Size Key - Hash Key First",
     "60e431591ee0b67f0d8a26aacbf5b77f8e0bc6213728c5140546040f0ee37f54"),
    (b"\xaa" * 131,
     bytes.fromhex("54686973206973206120746573742075"
                   "73696e672061206c6172676572207468"
                   "616e20626c6f636b2d73697a65206b65"
                   "7920616e642061206c61726765722074"
                   "68616e20626c6f636b2d73697a652064"
                   "6174612e20546865206b6579206e6565"
                   "647320746f2062652068617368656420"
                   "6265666f7265206265696e6720757365"
                   "642062792074686520484d414320616c"
                   "676f726974686d2e"),
     "9b09ffa71b942fcb27635fbcd5b0e944bfdc63644f0713938a7f51535c3a35e2"),
]

for index, (key, message, reference) in enumerate(vectors, start=1):
    expected = bytes.fromhex(reference)
    length = 16 if index == 5 else 32
    full_tag = hmac.digest(key, message, "sha256")
    if full_tag != explicit_hmac(key, message) or not equal_tag(full_tag, expected, length):
        raise SystemExit(f"reference mismatch at RFC 4231 case {index}")
    mutated = bytes([expected[0] ^ 1]) + expected[1:]
    if equal_tag(full_tag, mutated, length) or equal_tag(full_tag, expected[:-1], length):
        raise SystemExit(f"invalid tag accepted at RFC 4231 case {index}")
    print(f"case={index} key_bytes={len(key)} data_bytes={len(message)} tag_bytes={length} PASS")

print("HMAC_RFC4231_PASS 7/7 altered_tags_rejected=7/7 short_tags_rejected=7/7")
