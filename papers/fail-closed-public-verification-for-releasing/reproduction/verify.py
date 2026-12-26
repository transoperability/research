from pathlib import Path
from shutil import which
from subprocess import DEVNULL, TimeoutExpired, run
from tempfile import TemporaryDirectory

OPENSSL = which("openssl")
OPTIONS = (
    "-sigopt", "rsa_padding_mode:pss",
    "-sigopt", "rsa_mgf1_md:sha256",
    "-sigopt", "rsa_pss_saltlen:32",
)


def openssl(*arguments):
    if OPENSSL is None:
        raise FileNotFoundError("OpenSSL is required")
    return run((OPENSSL, *arguments), stdin=DEVNULL, stdout=DEVNULL, stderr=DEVNULL,
               timeout=20, check=False).returncode


def release(public_key, message, candidate, directory):
    if not candidate:
        return None
    with TemporaryDirectory(dir=directory) as trial:
        msg = Path(trial) / "message"
        signature = Path(trial) / "candidate"
        try:
            msg.write_bytes(message)
            signature.write_bytes(candidate)
            result = openssl("dgst", "-sha256", "-verify", public_key,
                             "-signature", signature, *OPTIONS, msg)
        except (OSError, TimeoutExpired):
            return None
        if result == 0:
            return candidate
    return None


def require(condition, label):
    if not condition:
        raise SystemExit(label)


with TemporaryDirectory() as trial:
    directory = Path(trial)
    private, public = directory / "key.pem", directory / "pub.pem"
    msg, sig = directory / "message", directory / "signature"
    require(openssl("genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048",
                    "-out", private) == 0, "temporary key generation failed")
    require(openssl("pkey", "-in", private, "-pubout", "-out", public) == 0,
            "public-key derivation failed")
    for message in (b"", b"verify before release", bytes(range(256))):
        msg.write_bytes(message)
        require(openssl("dgst", "-sha256", "-sign", private, "-out", sig, *OPTIONS, msg) == 0,
                "reference signing failed")
        candidate = sig.read_bytes()
        require(release(public, message, candidate, directory) == candidate, "valid candidate rejected")
        require(release(public, message + b"\x01", candidate, directory) is None,
                "different message crossed the release boundary")
    require(release(public, b"", b"", directory) is None, "empty candidate crossed the boundary")
    require(release(directory / "unavailable", message, candidate, directory) is None,
            "unavailable key crossed the boundary")
print("RSA_PSS_RELEASE_PASS accepted=3 rejected=5")
