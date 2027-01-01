#!/usr/bin/env python3
"""Check the archived TEF1 formulas against the manuscript's prefix recurrence."""

import argparse
from collections import Counter
from itertools import permutations
from pathlib import Path
import platform

import z3


def pattern(expr):
    """Canonicalize only associativity and commutativity used by the exporter."""
    if not expr.num_args():
        return ("leaf", expr.sort().sexpr(), expr.sexpr())
    op = expr.decl().name()
    parts = [pattern(child) for child in expr.children()]
    if op in ("and", "or", "+"):
        flattened = []
        for part in parts:
            flattened.extend(part[1] if part[0] == op else [part])
        return op, tuple(sorted(flattened))
    if op == "=":
        parts.sort()
    return op, tuple(parts)


def expected_assertions(size):
    agents = range(3)
    cost = [[z3.Real(f"c_{i}_{t}") for t in range(size)] for i in agents]
    yield from (entry >= 1 for row in cost for entry in row)
    yield cost[0][0] <= cost[1][0]
    yield cost[1][0] <= cost[2][0]

    def flag(prefix):
        return z3.Bool(f"rf_{len(prefix)}_{''.join(map(str, prefix))}")

    parents = list(permutations(agents))
    for length in range(4, size + 1):
        children = []
        for parent in parents:
            for recipient in agents:
                prefix = parent + (recipient,)
                children.append(prefix)
                row = cost[recipient]
                items = [[row[t] for t, owner in enumerate(prefix) if owner == i] for i in agents]
                own = items[recipient]
                failures = []
                for rival in agents:
                    if rival != recipient:
                        other_total = z3.Sum(items[rival])
                        failures.append(z3.And([
                            z3.Sum(own[:drop] + own[drop + 1:]) > other_total
                            for drop in range(len(own))
                        ]))
                inherited_failure = z3.BoolVal(False) if length == 4 else flag(parent)
                yield flag(prefix) == z3.Or(inherited_failure, *failures)
        parents = children
    yield from map(flag, parents)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-only", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    print(f"Python {platform.python_version()}; {z3.get_full_version()}", flush=True)
    for size in range(4, 9):
        source = root / "certificates" / f"tef1_n3_m{size}_qflra.smt2"
        constraints = z3.parse_smt2_file(str(source))
        actual = Counter(map(pattern, constraints))
        expected = Counter(map(pattern, expected_assertions(size)))
        if actual != expected:
            missing = expected - actual
            extra = actual - expected
            raise SystemExit(
                f"m={size}: recurrence mismatch, {missing.total()} missing and {extra.total()} extra\n"
                f"first missing: {next(iter(missing), None)}\nfirst extra: {next(iter(extra), None)}"
            )
        print(f"m={size}: {len(constraints)} exact assertions and {6 * 3 ** (size - 3)} leaves", flush=True)
        if not args.structure_only:
            solver = z3.SolverFor("QF_LRA")
            solver.add(*constraints)
            verdict = solver.check()
            if verdict != z3.unsat:
                raise SystemExit(f"m={size}: expected unsat, received {verdict}")
            print(f"m={size}: Z3 QF_LRA unsat", flush=True)


if __name__ == "__main__":
    main()
