"""Replay exact algebra and the count table; optionally recompute counts from scratch."""
import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile

EXPECTED = {
    61: 2415931394, 62: 6442545152, 63: 7247781388, 64: 8589934592,
    65: 8589934594, 66: 17179877376, 67: 17179885570, 68: 34359754752,
}
COUNTS = re.compile(r"n=(\d+).*?a\(n\)=(\d+)")


def read_counts(text):
    return {int(n): int(count) for n, count in COUNTS.findall(text)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--full", action="store_true")
    mode.add_argument("--only-64", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    for script in ("verify_symci_extinction_exact.py", "indep_theorems.py"):
        subprocess.run([sys.executable, "-I", "-B", root / "verification" / script], check=True)
    recorded = read_counts((root / "raw" / "mitm_61_68.log").read_text())
    earlier = {int(n): int(a) for n, a, *_ in
               (line.split() for line in (root / "raw" / "known_60.txt").read_text().splitlines())}
    all_counts = earlier | recorded
    if (recorded != EXPECTED or set(earlier) != set(range(1, 61)) or
            [n for n in sorted(all_counts) if all_counts[n] == 2 ** (n // 2 + 1)]
            != [1, 2, 4, 10, 28, 40, 52, 58, 64]):
        sys.exit("Count table mismatch")
    for t in range(1, 11):
        if earlier[6 * t] < 2 ** (3 * t + 1) + 2 ** (t + 1):
            sys.exit(f"Excess calibration failed at t={t}")
    if args.full or args.only_64:
        with tempfile.TemporaryDirectory() as tmp:
            counter = Path(tmp) / "int128-counter"
            subprocess.run(["clang", "-O3", root / "verification" / "mitm_int128.c",
                            "-o", counter], check=True)
            for n in EXPECTED if args.full else (64,):
                report = subprocess.check_output([counter, str(n)], text=True)
                if read_counts(report) != {n: EXPECTED[n]}:
                    sys.exit(f"Recomputed value mismatch at n={n}")
                print(report.strip(), flush=True)
    print("SYMCI_RESIDUE_REPLAY_PASS")


if __name__ == "__main__":
    main()
