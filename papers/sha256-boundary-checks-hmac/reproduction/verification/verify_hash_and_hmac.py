import hashlib
import hmac

key = bytes.fromhex("0b"*20)
expected = bytes.fromhex("b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7")
if not hmac.compare_digest(hmac.new(key,b"Hi There",hashlib.sha256).digest(), expected):
    raise SystemExit("RFC 4231 test case 1 failed")

for size in range(201):
    message = bytes(j % 256 for j in range(size))
    split = min(size,64)
    streamed = hashlib.sha256(message[:split])
    streamed.update(message[split:])
    if streamed.digest() != hashlib.sha256(message).digest():
        raise SystemExit(f"SHA-256 incremental mismatch at length {size}")
    padding_zeros = (56 - (size+1) % 64) % 64
    if (size+1+padding_zeros+8) % 64:
        raise SystemExit(f"Padded length mismatch at length {size}")
    tag = hmac.new(key,message,hashlib.sha256).digest()
    modified = hmac.new(key,message+b"\x01",hashlib.sha256).digest()
    if hmac.compare_digest(tag,modified):
        raise SystemExit(f"Unexpected acceptance of a changed test message at {size}")
print("HASH_HMAC_DEFENSIVE_PASS lengths=201 rfc4231=1")
