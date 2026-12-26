"""Replay exact fort minima and exterior class counts without subprocesses or file writes."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from indep_check import fort_opt, graph
import verify_k3_sharpness
import verify_k4_sharpness

CLASSES = {2: 2, 3: 6, 4: 28, 5: 148, 6: 1144, 7: 13128}
DIFF_ROW = re.compile(r"DIFF e=(\d+) Z\(r=4\)=(\d+) \(wit \d+\)  Z\(r=5\)=(\d+) \(wit \d+\)")


def burnside_count(n):
    edges = list(combinations(range(n), 2))
    total = order = 0
    for roots in ((0, 1), (1, 0)):
        for rest in permutations(range(2, n)):
            p = roots + rest
            action = {(i, j): tuple(sorted((p[i], p[j]))) for i, j in edges}
            remaining = set(edges)
            cycles = 0
            while remaining:
                cycles += 1
                edge = next(iter(remaining))
                while edge in remaining:
                    remaining.remove(edge)
                    edge = action[edge]
            total += 2 ** cycles
            order += 1
    count, rem = divmod(total, order)
    if rem:
        sys.exit(f"Nonintegral Burnside result at n={n}")
    return count


def verify_reported_witnesses():
    difference_lines = (ROOT / "raw" / "n7_t3_r4r5.txt").read_text().splitlines()[:-1]
    encodings = set()
    pair_counts = Counter()
    edge_min_encodings = []
    min_edges = 999
    for line in difference_lines:
        match = DIFF_ROW.fullmatch(line)
        if match is None:
            sys.exit(f"Invalid difference row: {line}")
        encoding, short_opt, long_opt = map(int, match.groups())
        if encoding in encodings or short_opt == long_opt:
            sys.exit(f"Invalid distinguishing exterior {encoding}")
        encodings.add(encoding)
        pair_counts[(short_opt, long_opt)] += 1
        ec = bin(encoding).count("1")
        if ec < min_edges:
            min_edges = ec
            edge_min_encodings = [encoding]
        elif ec == min_edges:
            edge_min_encodings.append(encoding)
        minima = tuple(fort_opt(graph(7, encoding, r), 3)[0] for r in (4, 5))
        if minima != (short_opt, long_opt):
            sys.exit(f"Fort minima mismatch at exterior {encoding}")
    if len(encodings) != 42 or 44148 not in encodings:
        sys.exit("Unexpected distinguishing exterior list")
    if dict(pair_counts) != {(8, 9): 34, (9, 10): 8}:
        sys.exit(f"Unexpected (Z4, Z5) distribution: {dict(pair_counts)}")
    if min_edges != 8 or edge_min_encodings != [44148]:
        sys.exit(f"Unexpected edge-minimal exterior: {min_edges}, {edge_min_encodings}")
    return difference_lines


def main():
    for r in (4, 5):
        opt, _ = fort_opt(graph(7, 44148, r), 3)
        expected = 8 if r == 4 else 9
        if opt != expected:
            sys.exit(f"Witness 44148 mismatch at r={r}: {opt}")
    verify_k3_sharpness.main()
    verify_k4_sharpness.main()
    for n, expected in CLASSES.items():
        count = burnside_count(n)
        if count != expected:
            sys.exit(f"Wrong exterior class count at n={n}: {count}")
    print("Burnside class counts: 2,6,28,148,1144,13128")
    verify_reported_witnesses()
    print("Minimal-fort checks for all 42 distinguishing exteriors (34x(8,9), 8x(9,10); unique 8-edge e=44148): PASS")
    print("FZF_WITNESS_REPLAY_PASS")


if __name__ == "__main__":
    main()
