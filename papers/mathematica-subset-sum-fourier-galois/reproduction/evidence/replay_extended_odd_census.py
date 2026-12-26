"""Reproduce the exact all-odd minima for lengths seven and eight."""
import os
from pathlib import Path
import subprocess
import tempfile

data = Path(__file__).resolve().parent / "data"
compiler = os.environ.get("CXX", "c++")
with tempfile.TemporaryDirectory(prefix="odd-support-census-") as tmp:
    executables = []
    for stem in ("odd_support_pruned", "odd_support_full"):
        executable = Path(tmp) / stem
        subprocess.run([compiler,"-O3","-std=c++17",str(data/(stem+".cpp")),"-o",str(executable)],
                       check=True,timeout=15)
        executables.append(executable)
    pruned, full = executables
    output = b"".join(subprocess.run(args,check=True,capture_output=True,timeout=38).stdout
                      for args in ([str(pruned),"7"],[str(pruned),"8"],[str(full)]))
if output != (data/"odd_support_expected.txt").read_bytes():
    raise SystemExit("Extended all-odd census does not reproduce the certified table")
print(output.decode(),end="")
