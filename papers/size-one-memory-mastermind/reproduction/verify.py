"""Run the bundled checks from any directory."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent

def manifest():
    for row in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = row.split("  ", 1)
        with (ROOT / name).open("rb") as source:
            if hashlib.file_digest(source, "sha256").hexdigest() != digest:
                raise ValueError(f"Hash mismatch: {name}")
    print("PASS: SHA-256 manifest", flush=True)

def run_python(name, *args):
    subprocess.run([sys.executable, "-B", str(ROOT / name), *args], check=True)

def lean_replay():
    with tempfile.TemporaryDirectory(prefix="mastermind-lean-") as work:
        tmp = Path(work)
        for name in ("Model.lean", "Tables.lean", "lean-toolchain"):
            shutil.copy2(ROOT / "lean" / name, tmp)
        subprocess.run(["lean", "-o", "Model.olean", "Model.lean"],
                       cwd=tmp, check=True)
        subprocess.run(["lean", "Tables.lean"], cwd=tmp, check=True,
                       env={**os.environ, "LEAN_PATH": "."})

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("hash", "quick", "full", "lean"))
    mode = parser.parse_args().mode
    manifest()
    if mode in ("quick", "full"):
        run_python("eight/verify.py")
        run_python("weighted/check.py")
        run_python("weighted/check_clock.py")
    if mode == "full":
        run_python("weighted/audit_v01.py")
        run_python("weighted/all_ratios_v01.py")
        run_python("all_colours/verify.py", "--replay")
        run_python("all_colours/check_induction.py")
        run_python("published_tables/verify/verify_all.py")
    if mode == "lean":
        lean_replay()

if __name__ == "__main__":
    main()
