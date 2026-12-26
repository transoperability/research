"""Rebuild both independent calculations on the included graph-atlas input."""
from hashlib import sha256
from pathlib import Path
from shutil import which
import subprocess
import tempfile

evidence = Path(__file__).resolve().parent
data = evidence / "data"
atlas = data / "atlas_edges.txt"
if sha256(atlas.read_bytes()).hexdigest() != "dc1a116d9b5614a657ce4700f482cf6ebb9c6b9fd41927d20ae60055be54024f":
    raise SystemExit("Atlas input digest mismatch")
compiler = which("c++") or which("clang++")
if not compiler:
    raise SystemExit("A C++17 compiler is required")
outputs = []
with tempfile.TemporaryDirectory(prefix="forcing-atlas-") as tmp:
    for filename in ("fort_atlas.cpp","forcing_atlas.cpp"):
        binary = Path(tmp)/filename.removesuffix(".cpp")
        subprocess.run([compiler,"-O3","-std=c++17",str(data/filename),"-o",str(binary)],check=True,timeout=30)
        result = subprocess.run([str(binary),str(atlas)],check=True,capture_output=True,timeout=40)
        outputs.append(result.stdout)
expected = "cc79437ddf0348698b147e2c2bb31896cd5dcfc450ed3163d28953897e793683"
if outputs[0]!=outputs[1] or sha256(outputs[0]).hexdigest()!=expected:
    raise SystemExit("Independent atlas runs disagree")
print(outputs[0].decode(),end="")
