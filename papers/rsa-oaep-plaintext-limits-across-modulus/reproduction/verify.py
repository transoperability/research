from hashlib import new
from pathlib import Path
from shutil import which
from subprocess import DEVNULL, run
from tempfile import TemporaryDirectory

openssl = which("openssl")
if openssl is None:
    raise SystemExit("OpenSSL 3.x required")


def execute(*arguments):
    return run((openssl, *arguments), stdin=DEVNULL, stdout=DEVNULL,
               stderr=DEVNULL, timeout=30, check=False).returncode


capacity = {(2048, "sha256"): 190, (2048, "sha512"): 126,
            (3072, "sha256"): 318, (3072, "sha512"): 254}

with TemporaryDirectory() as path:
    base = Path(path)
    key, pub = base / "key.pem", base / "public.pem"
    plain, cipher, recovered = base / "plain", base / "cipher", base / "recovered"
    for bits in (2048, 3072):
        if execute("genpkey", "-algorithm", "RSA", "-pkeyopt", f"rsa_keygen_bits:{bits}", "-out", key):
            raise SystemExit("key generation failed")
        if execute("pkey", "-in", key, "-pubout", "-out", pub):
            raise SystemExit("public key derivation failed")
        for digest in ("sha256", "sha512"):
            limit = (bits + 7) // 8 - 2 * new(digest).digest_size - 2
            if limit != capacity[bits, digest]:
                raise SystemExit("wrong length formula")
            message = bytes((i * 17 + 3) % 256 for i in range(limit))
            options = ("-pkeyopt", "rsa_padding_mode:oaep", "-pkeyopt",
                       f"rsa_oaep_md:{digest}", "-pkeyopt", f"rsa_mgf1_md:{digest}")
            enc = ("pkeyutl", "-encrypt", "-pubin", "-inkey", pub, "-in", plain, "-out", cipher, *options)
            plain.write_bytes(message)
            if execute(*enc) or cipher.stat().st_size != bits // 8:
                raise SystemExit(f"boundary rejected: {bits}, {digest}")
            if execute("pkeyutl","-decrypt","-inkey",key,"-in",cipher,"-out",recovered,*options):
                raise SystemExit("decryption error")
            if recovered.read_bytes() != message:
                raise SystemExit("round-trip mismatch")
            plain.write_bytes(message + b"\x00")
            if execute(*enc) == 0:
                raise SystemExit(f"overlength input accepted: {bits}, {digest}")
print("OAEP_LENGTH_MATRIX_PASS profiles=4 roundtrips=4 rejected=4")

