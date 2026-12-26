"""Check local RSAES-OAEP behavior using a fresh, temporary key."""
from pathlib import Path
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory


def run_ssl(arguments, data=None):
    return run([openssl, *arguments], input=data, capture_output=True, timeout=30)


def checked(result, case):
    if result.returncode:
        raise SystemExit(f"unexpected OpenSSL outcome: {case}")
    return result.stdout


openssl = which("openssl")
if not openssl:
    raise SystemExit("OpenSSL unavailable")

with TemporaryDirectory() as work:
    priv = str(Path(work) / "private.pem")
    pub = str(Path(work) / "public.pem")
    checked(run_ssl(["genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048",
                     "-pkeyopt", "rsa_keygen_pubexp:65537", "-out", priv]), "key generation")
    checked(run_ssl(["pkey", "-in", priv, "-pubout", "-out", pub]), "public key extraction")
    oaep = ["-pkeyopt", "rsa_padding_mode:oaep",
            "-pkeyopt", "rsa_oaep_md:sha256", "-pkeyopt", "rsa_mgf1_md:sha256"]
    label = ["-pkeyopt", "rsa_oaep_label:6175646974"]
    encrypt = ["pkeyutl", "-encrypt", "-pubin", "-inkey", pub, *oaep, *label]
    decrypt = ["pkeyutl", "-decrypt", "-inkey", priv, *oaep, *label]
    wrong_label = ["pkeyutl", "-decrypt", "-inkey", priv, *oaep,
                   "-pkeyopt", "rsa_oaep_label:6f74686572"]

    for plaintext in (b"", b"\1", bytes(range(190))):
        encrypted = checked(run_ssl(encrypt, plaintext), "encrypt at valid length")
        recovered = checked(run_ssl(decrypt, encrypted), "decrypt with the same label")
        if len(encrypted) != 256 or recovered != plaintext:
            raise SystemExit(f"round trip mismatch at length {len(plaintext)}")
        if not run_ssl(wrong_label, encrypted).returncode:
            raise SystemExit("an incorrect label was accepted")
    if not run_ssl(encrypt, bytes(191)).returncode:
        raise SystemExit("oversize input was accepted")

print("RSA_OAEP_CONFORMANCE_PASS round_trips=3/3 wrong_label_rejected=3/3 oversize_rejected=1/1")
