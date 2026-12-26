#!/usr/bin/env python3
"""Standalone DIMACS CNF encoder and model decoder for size-one memory Mastermind.

Implements the Jäger–Peczarski (2015) size-one memory model from first principles:
- A deterministic strategy consists of a fixed first query q_0 and a next-query
  lookup table g(q, a) -> q' for each code q and reachable non-winning answer a.
- Each secret s starts at round 1 with query q_1(s) = q_0.
- While q_t(s) != s, the game continues to round t+1 with q_{t+1}(s) = g(q_t(s), fb(q_t(s), s)).
- Every secret s must satisfy q_t(s) == s at some round t <= k (winning guess counted).

Zero external dependencies (Python standard library only).
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


def all_codes(p: int, c: int) -> List[Tuple[int, ...]]:
    """Return all c^p codes in lexicographic order."""
    return list(itertools.product(range(c), repeat=p))


def feedback(q: Tuple[int, ...], s: Tuple[int, ...], c: int, kind: str) -> int:
    """Compute canonical answer index matching check_table.py schema."""
    p = len(q)
    b = sum(1 for qi, si in zip(q, s) if qi == si)
    if kind == "b":
        return b
    if kind == "bw":
        cnt_q = [0] * c
        cnt_s = [0] * c
        for qi, si in zip(q, s):
            cnt_q[qi] += 1
            cnt_s[si] += 1
        total_match = sum(min(cnt_q[col], cnt_s[col]) for col in range(c))
        w = total_match - b
        return b * (p + 1) + w
    raise ValueError(f"Unsupported kind: {kind!r}")


def winning_answer(p: int, kind: str) -> int:
    """Canonical answer index for an exact match (b == p, w == 0)."""
    return p if kind == "b" else p * (p + 1)


def parse_code(text: str, p: int, c: int) -> Tuple[int, ...]:
    """Parse digit string such as '0123' into a code tuple."""
    if len(text) != p or any(not ch.isdigit() for ch in text):
        raise ValueError(f"Invalid code {text!r} for p={p}")
    tup = tuple(int(ch) for ch in text)
    if any(v >= c for v in tup):
        raise ValueError(f"Colour out of range for c={c} in {text!r}")
    return tup


def code_to_str(code: Tuple[int, ...]) -> str:
    return "".join(str(v) for v in code)


class MastermindCNF:
    """Deterministic variable layout and CNF builder for size-one Mastermind."""

    def __init__(self, p: int, c: int, kind: str, k: int, first_str: str) -> None:
        if k < 1:
            raise ValueError("k must be >= 1")
        if c > 10:
            raise ValueError("Digit-string JSON schema requires c <= 10")
        self.p = p
        self.c = c
        self.kind = kind
        self.k = k
        self.codes = all_codes(p, c)
        self.n_codes = len(self.codes)
        self.first_code = parse_code(first_str, p, c)
        self.first_idx = self.codes.index(self.first_code)
        self.win_ans = winning_answer(p, kind)

        # Precompute feedback table and reachable non-winning answers per query q.
        self.fb_mat: List[List[int]] = [
            [feedback(self.codes[qi], self.codes[si], c, kind) for si in range(self.n_codes)]
            for qi in range(self.n_codes)
        ]
        self.qa_pairs: List[Tuple[int, int]] = []
        self.qa_to_id: Dict[Tuple[int, int], int] = {}
        for qi in range(self.n_codes):
            answers = sorted(
                {self.fb_mat[qi][si] for si in range(self.n_codes) if si != qi}
            )
            for ans in answers:
                idx = len(self.qa_pairs)
                self.qa_pairs.append((qi, ans))
                self.qa_to_id[(qi, ans)] = idx

        self.surv_secrets = [si for si in range(self.n_codes) if si != self.first_idx]
        self.sec_to_pos = {si: idx for idx, si in enumerate(self.surv_secrets)}

        # Allocate variable blocks deterministically (1-indexed DIMACS variables):
        # Block 1: g[qa_id, peg, col]
        # Block 2 (if k >= 2): x[s_pos, t-2, peg, col] for s != q_0, t in 2..k
        # Block 3 (if k >= 2): win[s_pos, t-2] for s != q_0, t in 2..k
        # Block 4 (if k >= 2): surv[s_pos, t-2] for s != q_0, t in 2..k
        next_var = 1
        self.g_base = next_var
        self.g_stride_qa = p * c
        next_var += len(self.qa_pairs) * self.g_stride_qa

        self.x_base = next_var
        n_surv = len(self.surv_secrets)
        n_rounds = max(0, k - 1)  # rounds t = 2..k
        self.x_stride_s = n_rounds * p * c
        self.x_stride_t = p * c
        next_var += n_surv * self.x_stride_s

        self.win_base = next_var
        next_var += n_surv * n_rounds

        self.surv_base = next_var
        next_var += n_surv * n_rounds

        self.n_vars = next_var - 1

    def var_g(self, qa_id: int, peg: int, col: int) -> int:
        return self.g_base + qa_id * self.g_stride_qa + peg * self.c + col

    def var_x(self, s_pos: int, t: int, peg: int, col: int) -> int:
        assert 2 <= t <= self.k
        return self.x_base + s_pos * self.x_stride_s + (t - 2) * self.x_stride_t + peg * self.c + col

    def var_win(self, s_pos: int, t: int) -> int:
        assert 2 <= t <= self.k
        return self.win_base + s_pos * (self.k - 1) + (t - 2)

    def var_surv(self, s_pos: int, t: int) -> int:
        assert 2 <= t <= self.k
        return self.surv_base + s_pos * (self.k - 1) + (t - 2)

    def _exactly_one_clauses(self, lits: Sequence[int]) -> List[List[int]]:
        clauses: List[List[int]] = [list(lits)]
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)):
                clauses.append([-lits[i], -lits[j]])
        return clauses

    def write_dimacs(self, cnf_path: Path) -> Tuple[int, int]:
        """Generate and stream all CNF clauses directly to cnf_path."""
        clauses: List[List[int]] = []

        # 1. Policy well-formedness: for each reachable (q, a) and peg, exactly one colour.
        for qa_id in range(len(self.qa_pairs)):
            for peg in range(self.p):
                peg_vars = [self.var_g(qa_id, peg, col) for col in range(self.c)]
                clauses.extend(self._exactly_one_clauses(peg_vars))

        if self.k == 1:
            # With k=1, any secret s != q_0 cannot win on round 1 -> immediate UNSAT.
            for s_pos in range(len(self.surv_secrets)):
                clauses.append([])
            self._dump_dimacs(cnf_path, clauses)
            return self.n_vars, len(clauses)

        # 2. Trace well-formedness, win, and survival for every secret s != q_0.
        for s_pos, si in enumerate(self.surv_secrets):
            s_code = self.codes[si]

            # Round 2 survival is forced (s != q_0), and q_2(s) = g(q_0, fb(q_0, s)).
            clauses.append([self.var_surv(s_pos, 2)])
            ans1 = self.fb_mat[self.first_idx][si]
            qa1 = self.qa_to_id[(self.first_idx, ans1)]
            for peg in range(self.p):
                for col in range(self.c):
                    clauses.append([-self.var_g(qa1, peg, col), self.var_x(s_pos, 2, peg, col)])

            # For every round t in 2..k:
            for t in range(2, self.k + 1):
                for peg in range(self.p):
                    peg_vars = [self.var_x(s_pos, t, peg, col) for col in range(self.c)]
                    clauses.extend(self._exactly_one_clauses(peg_vars))

                # win[s, t] -> q_t(s) == s (soundness: can only claim win if query equals s).
                wt = self.var_win(s_pos, t)
                for peg in range(self.p):
                    clauses.append([-wt, self.var_x(s_pos, t, peg, s_code[peg])])

                # Survival recurrence:
                # If t < k: surv[s, t] & ~win[s, t] -> surv[s, t+1]
                # If t == k: surv[s, k] -> win[s, k] (must win by round k).
                st = self.var_surv(s_pos, t)
                if t < self.k:
                    clauses.append([-st, wt, self.var_surv(s_pos, t + 1)])
                else:
                    clauses.append([-st, wt])

            # 3. Deterministic size-one transitions for rounds t = 2 .. k-1.
            for t in range(2, self.k):
                st = self.var_surv(s_pos, t)
                for qi in range(self.n_codes):
                    if qi == si:
                        # If q_t(s) == s, secret s wins at round t; no round t+1 transition needed.
                        continue
                    q_code = self.codes[qi]
                    ans = self.fb_mat[qi][si]
                    qa_id = self.qa_to_id[(qi, ans)]
                    prefix = [-st] + [-self.var_x(s_pos, t, peg, q_code[peg]) for peg in range(self.p)]
                    if t + 1 == self.k:
                        # Slight simplification still logically equivalent? Keep uniform full equality:
                        # Actually, using full g[qa, peg, col] -> x[s, t+1, peg, col] keeps clauses 100% uniform across all t!
                        pass
                    for peg in range(self.p):
                        for col in range(self.c):
                            clauses.append(
                                prefix + [-self.var_g(qa_id, peg, col), self.var_x(s_pos, t + 1, peg, col)]
                            )

        self._dump_dimacs(cnf_path, clauses)
        return self.n_vars, len(clauses)

    def _dump_dimacs(self, cnf_path: Path, clauses: List[List[int]]) -> None:
        with cnf_path.open("w", encoding="utf-8") as f:
            f.write(
                f"c Size-one memory Mastermind: p={self.p} c={self.c} kind={self.kind} "
                f"k={self.k} first={code_to_str(self.first_code)}\n"
            )
            f.write(f"p cnf {self.n_vars} {len(clauses)}\n")
            for cl in clauses:
                if cl:
                    f.write(" ".join(str(x) for x in cl) + " 0\n")
                else:
                    f.write("0\n")

    def decode_solver_output(self, solver_log_path: Path) -> Dict[str, object]:
        """Parse CaDiCaL/SAT solver 'v ...' model lines and construct check_table.py JSON."""
        true_vars = set()
        saw_sat = False
        saw_unsat = False
        with solver_log_path.open("r", encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if s.startswith("s SATISFIABLE"):
                    saw_sat = True
                elif s.startswith("s UNSATISFIABLE"):
                    saw_unsat = True
                elif s.startswith("v ") or s == "v":
                    for tok in s[1:].split():
                        val = int(tok)
                        if val > 0:
                            true_vars.add(val)

        if saw_unsat or not saw_sat:
            raise RuntimeError("Solver log is not SATISFIABLE; cannot decode strategy table.")

        table: Dict[str, int] = {}
        for qa_id, (qi, ans) in enumerate(self.qa_pairs):
            next_pegs: List[int] = []
            for peg in range(self.p):
                chosen = [col for col in range(self.c) if self.var_g(qa_id, peg, col) in true_vars]
                if len(chosen) != 1:
                    raise RuntimeError(
                        f"Expected exactly 1 colour for qa=({qi},{ans}), peg={peg}, got {chosen}"
                    )
                next_pegs.append(chosen[0])
            next_qi = self.codes.index(tuple(next_pegs))
            table[f"{qi}|{ans}"] = next_qi

        return {
            "p": self.p,
            "c": self.c,
            "kind": self.kind,
            "k": self.k,
            "first": code_to_str(self.first_code),
            "table": table,
        }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Standalone CNF encoder/decoder for size-one Mastermind.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    enc = sub.add_parser("encode", help="Generate DIMACS CNF")
    enc.add_argument("--p", type=int, required=True)
    enc.add_argument("--c", type=int, required=True)
    enc.add_argument("--kind", choices=["b", "bw"], required=True)
    enc.add_argument("--k", type=int, required=True)
    enc.add_argument("--first", required=True)
    enc.add_argument("--cnf", type=Path, required=True)

    dec = sub.add_parser("decode", help="Decode SAT solver output log to check_table.py JSON")
    dec.add_argument("--p", type=int, required=True)
    dec.add_argument("--c", type=int, required=True)
    dec.add_argument("--kind", choices=["b", "bw"], required=True)
    dec.add_argument("--k", type=int, required=True)
    dec.add_argument("--first", required=True)
    dec.add_argument("--solver-out", type=Path, required=True)
    dec.add_argument("--json-out", type=Path, required=True)

    args = parser.parse_args(argv)
    builder = MastermindCNF(args.p, args.c, args.kind, args.k, args.first)

    if args.cmd == "encode":
        args.cnf.parent.mkdir(parents=True, exist_ok=True)
        n_vars, n_clauses = builder.write_dimacs(args.cnf)
        print(
            f"Encoded p={args.p} c={args.c} kind={args.kind} k={args.k} first={args.first}: "
            f"vars={n_vars} clauses={n_clauses} -> {args.cnf}"
        )
        return 0

    if args.cmd == "decode":
        data = builder.decode_solver_output(args.solver_out)
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        with args.json_out.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, sort_keys=False)
            f.write("\n")
        print(f"Decoded {len(data['table'])} transitions -> {args.json_out}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
