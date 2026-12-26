"""Replay the exact projection-volume calculations."""
from pathlib import Path
import subprocess
import sys

for name in ("polytope.py", "parallelotope.py", "mixed_volume.py"):
    subprocess.run([sys.executable, "-I", "-B", "-O", str(Path(__file__).with_name(name))], check=True)
print("CYCLIC_PROJECTIONS_PASS")
