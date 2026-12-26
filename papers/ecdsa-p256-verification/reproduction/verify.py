"""Verify the public P-256 SHA-256 test vectors from RFC 6979 A.2.5."""
from pathlib import Path
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory

key_der = bytes.fromhex(
    "3059301306072a8648ce3d020106082a8648ce3d03010703420004"
    "60FED4BA255A9D31C961EB74C6356D68C049B8923B61FA6CE669622E60F29FB6"
    "7903FE1008B8BC99A41AE9E95628BC64F2F1B20C2D7E9F5177A3C294D4462299"
)
vectors = [
    (b"sample", "EFD48B2AACB6A8FD1140DD9CD45E81D69D2C877B56AAF991C34D0EA84EAF3716",
     "F7CB1C942D657C41D436C7A1B6E29F65F3E900DBB9AFF4064DC4AB2F843ACDA8"),
    (b"test", "F1ABB023518351CD71D881567B1EA663ED3EFCF6C5132B354F28D3B0B7D38367",
     "019F4113742A2B14BD25926B49C649155F267E60D3814B4C0CC84250E46F0083"),
]


def der_integer(value):
    payload = bytes.fromhex(value).lstrip(b"\0") or b"\0"
    if payload[0] & 0x80:
        payload = b"\0" + payload
    return bytes((2, len(payload))) + payload


def der_signature(r, s):
    pair = der_integer(r) + der_integer(s)
    return bytes((0x30, len(pair))) + pair


openssl = which("openssl")
if not openssl:
    raise SystemExit("OpenSSL unavailable")
with TemporaryDirectory() as work:
    base = Path(work)
    (base / "public.der").write_bytes(key_der)
    sig = base / "signature.der"
    message = base / "message.bin"
    options = [openssl, "dgst", "-sha256", "-keyform", "DER",
               "-verify", str(base / "public.der"), "-signature", str(sig), str(message)]
    for data, r, s in vectors:
        msg_mutation = bytes([data[0] ^ 1]) + data[1:]
        for test, received, signature, expected in (
            ("standard", data, der_signature(r, s), True),
            ("altered message", msg_mutation, der_signature(r, s), False),
            ("zero coordinate", data, der_signature("00", s), False),
        ):
            message.write_bytes(received)
            sig.write_bytes(signature)
            result = run(options, capture_output=True, timeout=20)
            if (result.returncode == 0) != expected:
                raise SystemExit(f"unexpected verification outcome: {data!r}, {test}")

print("ECDSA_RFC6979_PUBLIC_VERIFY_PASS positives=2/2 rejected=4/4")
