"""Verify the companion archive in a fresh directory, one module at a time."""
from concurrent import futures
import hashlib
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
archive = ROOT / "certificates/VT320_UPPER_319_FULL.zip"
expected = "5a17463461075bf39483d88571d5bd851201e0abddea0d9101f913c4867d1bcc"
if hashlib.sha256(archive.read_bytes()).hexdigest() != expected:
    raise SystemExit("Unexpected companion archive SHA-256")

with TemporaryDirectory(prefix="sdc12-319-") as td:
    folder = Path(td)
    with ZipFile(archive) as packed:
        packed.extractall(folder)
    for row in (folder / "SHA256SUMS").read_text().splitlines():
        digest, name = row.split()
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
            raise SystemExit("Checksum mismatch: " + name)
    if not __debug__:
        raise SystemExit("Replay requires Python's assertions to be enabled")

    class OneWorker(futures.ThreadPoolExecutor):
        def __init__(self, max_workers=None, **kwargs):
            super().__init__(max_workers=1, **kwargs)

    original = futures.ThreadPoolExecutor
    futures.ThreadPoolExecutor = OneWorker
    try:
        runpy.run_path(str(folder / "verify_full.py"), run_name="__main__")
    finally:
        futures.ThreadPoolExecutor = original
