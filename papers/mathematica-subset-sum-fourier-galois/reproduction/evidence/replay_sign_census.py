
"""Run the portable sign-class census with an available C++17 compiler."""
import os
from pathlib import Path
import subprocess
import tempfile

source = Path(__file__).resolve().parent / "data"
with tempfile.TemporaryDirectory(prefix="subset-sum-census-") as tmp:
    binary = Path(tmp) / "census"
    subprocess.run([
        os.environ.get("CXX", "c++"), "-O3", "-std=c++17",
        str(source / "sign_census.cpp"), "-o", str(binary),
    ], check=True)
    output = subprocess.run([str(binary)], check=True, capture_output=True).stdout
expected = (source / "sign_census_expected.txt").read_bytes()
if output != expected:
    raise SystemExit("Sign-class census differs from the recorded exact counts")
print(output.decode(), end="")
