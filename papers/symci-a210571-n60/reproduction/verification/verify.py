"""Recompute the 60 exact counts and compare against two independent sources."""
from pathlib import Path
import subprocess
import sys
import tempfile


def read_counts(path):
    return {int(n): int(value) for n, value, *_ in (line.split() for line in Path(path).read_text().splitlines())}


def main():
    with tempfile.TemporaryDirectory() as tmp:
        executable = Path(tmp) / 'symci'
        subprocess.run(['clang', '-O3', '-o', executable, 'verification/symci.c'], check=True)
        output = subprocess.run([executable, '1', '60'], capture_output=True, text=True, check=True).stdout
    got = {int(n): int(value) for n, value, *_ in (line.split() for line in output.splitlines())}
    recorded = read_counts('raw/c_1_60.txt')
    oeis = read_counts('raw/bfile_3_33.txt')
    known_matches = sum(got.get(n) == value for n, value in oeis.items())
    same_table = set(got) == set(range(1, 61)) and got == recorded
    trivial = {n for n, count in got.items() if count == 2 ** (n // 2 + 1)}
    expected_trivial = {1, 2, 4, 10, 28, 40, 52, 58}
    ok = same_table and set(oeis) == set(range(3, 34)) and known_matches == 31 and trivial == expected_trivial
    print(f'C a(1..60) matches record: {same_table}; OEIS n=3..33 match: {known_matches}/31')
    print(f'Coincidence indices: {sorted(trivial)}')
    result = subprocess.run([sys.executable, '-I', 'verification/indep.py', 'raw/c_1_60.txt', '40'],
                            capture_output=True, text=True)
    if result.stdout:
        print(f'Independent Python n<=40: {result.stdout.strip().splitlines()[-1]}')
    ok = ok and result.returncode == 0
    print('SYMMETRIC_CI_REPLAY_PASS' if ok else 'SYMMETRIC_CI_REPLAY_FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
