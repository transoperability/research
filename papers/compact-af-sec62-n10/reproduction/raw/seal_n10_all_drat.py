#!/usr/bin/env python3
"""
Unified DRAT-sealed certificate generator for Baumann sec 6.2 n=10:
Proves UNSAT + drat-trim `s VERIFIED` for ALL 7 exhaustive odd-cycle cases of n=10 adm-compact AFs with stb(F)=empty:
  1-4) C_3 with rev=0, 1, 2, 3 reverse arcs (using ResidualGate.lean: min_missed=3)
  5-7) C_5, C_7, C_9 under C_3-free (using C3FreeResidualGate.lean: min_missed=4)
Plus 2 mandatory POSCTRL checks (SAT rc=10).
Pure stdlib (/usr/bin/python3 -I -B -O), 0 assert, 0 float for exact checks, no hardcoded absolute home paths.
"""
import itertools
import os
import shutil
import subprocess
import tempfile
import time

N = 10


def find_bin(name):
    cand = os.path.join(os.environ.get("HOME", ""), "tools", "bin", name)
    if cand and os.path.isfile(cand) and os.access(cand, os.X_OK):
        return cand
    found = shutil.which(name)
    if found:
        return found
    raise RuntimeError(f"Binary not found: {name}")


class CNFBuilder:
    def __init__(self):
        self.nvars = 0
        self.clauses = []

    def new_var(self):
        self.nvars += 1
        return self.nvars

    def add(self, *lits):
        self.clauses.append(list(lits))

    def add_and_eq(self, out, a, b):
        self.add(-out, a)
        self.add(-out, b)
        self.add(out, -a, -b)

    def add_or_eq(self, out, lits):
        for x in lits:
            self.add(-x, out)
        self.add(*([-out] + list(lits)))

    def add_at_least_k(self, lits, k):
        m = len(lits)
        if k <= 0:
            return
        if k > m:
            self.add()
            return
        dp = [[self.new_var() for _ in range(k + 1)] for _ in range(m + 1)]
        for j in range(1, k + 1):
            self.add(-dp[0][j])
        self.add(dp[0][0])
        for i in range(1, m + 1):
            x = lits[i - 1]
            self.add(dp[i][0])
            for j in range(1, k + 1):
                self.add(-dp[i][j], dp[i - 1][j], dp[i - 1][j - 1])
                self.add(-dp[i][j], dp[i - 1][j], x)
                self.add(-dp[i - 1][j], dp[i][j])
                self.add(-dp[i - 1][j - 1], -x, dp[i][j])
        self.add(dp[m][k])

    def add_lex_le(self, xs, ys):
        prev_eq = None
        for i in range(len(xs)):
            x, y = xs[i], ys[i]
            if prev_eq is None:
                self.add(-x, y)
            else:
                self.add(-prev_eq, -x, y)
            if i + 1 < len(xs):
                eq_i = self.new_var()
                self.add(-eq_i, -x, y)
                self.add(-eq_i, x, -y)
                if prev_eq is None:
                    self.add(eq_i, x, y)
                    self.add(eq_i, -x, -y)
                else:
                    self.add(-eq_i, prev_eq)
                    self.add(eq_i, -prev_eq, x, y)
                    self.add(eq_i, -prev_eq, -x, -y)
                prev_eq = eq_i


def build_cnf(cycle_len, rev_c3=None, c3_free=False, min_missed=3):
    cnf = CNFBuilder()
    atk = [[0] * N for _ in range(N)]
    for u in range(N):
        for w in range(N):
            if u != w:
                atk[u][w] = cnf.new_var()

    for i in range(cycle_len):
        cnf.add(atk[i][(i + 1) % cycle_len])

    if cycle_len == 3 and rev_c3 is not None:
        rev_pairs = ((1, 0), (2, 1), (0, 2))
        for idx, (u, w) in enumerate(rev_pairs):
            if idx < rev_c3:
                cnf.add(atk[u][w])
            else:
                cnf.add(-atk[u][w])

    if c3_free:
        for a, b, c in itertools.combinations(range(N), 3):
            cnf.add(-atk[a][b], -atk[b][c], -atk[c][a])
            cnf.add(-atk[a][c], -atk[c][b], -atk[b][a])

    if cycle_len < N - 1:
        sigs = {}
        for v in range(cycle_len, N):
            sigs[v] = [atk[v][c] for c in range(cycle_len)] + [atk[c][v] for c in range(cycle_len)]
        for v in range(cycle_len, N - 1):
            cnf.add_lex_le(sigs[v], sigs[v + 1])

    for v in range(N):
        inA = [cnf.new_var() for _ in range(N)]
        cnf.add(inA[v])

        for u in range(N):
            for w in range(N):
                if u != w:
                    cnf.add(-inA[u], -inA[w], -atk[u][w])

        def_var = [0] * N
        for x in range(N):
            hits = []
            for y in range(N):
                if y != x:
                    h = cnf.new_var()
                    cnf.add_and_eq(h, inA[y], atk[y][x])
                    hits.append(h)
            d = cnf.new_var()
            cnf.add_or_eq(d, hits)
            def_var[x] = d

        for u in range(N):
            for x in range(N):
                if x != u:
                    cnf.add(-inA[u], -atk[x][u], def_var[x])

        if min_missed > 0:
            unrng = []
            for z in range(N):
                uz = cnf.new_var()
                cnf.add(-uz, -inA[z])
                cnf.add(-uz, -def_var[z])
                unrng.append(uz)
            cnf.add_at_least_k(unrng, min_missed)

    return cnf, atk


def extract_atk_out(pos_lits, atk):
    atk_out = [0] * N
    for u in range(N):
        for w in range(N):
            if u != w and atk[u][w] in pos_lits:
                atk_out[u] |= (1 << w)
    return atk_out


def find_stable_extensions(atk_out):
    all_mask = (1 << N) - 1
    stbs = []
    for mask in range(1 << N):
        rng = mask
        cf = True
        for u in range(N):
            if (mask >> u) & 1:
                if atk_out[u] & mask:
                    cf = False
                    break
                rng |= atk_out[u]
        if cf and rng == all_mask:
            stbs.append(mask)
    return stbs


def block_stable_set(cnf, atk, stb_mask):
    s_nodes = [u for u in range(N) if (stb_mask >> u) & 1]
    out_nodes = [z for z in range(N) if not ((stb_mask >> z) & 1)]
    disj = []
    for u in s_nodes:
        for w in s_nodes:
            if u != w:
                disj.append(atk[u][w])
    for z in out_nodes:
        uz = cnf.new_var()
        disj.append(uz)
        for y in s_nodes:
            cnf.add(-uz, -atk[y][z])
    cnf.add(*disj)


def run_kissat_and_drat(kissat_bin, drat_bin, cnf, expect_unsat=True, verify_drat=True, to=300):
    lines = [f"p cnf {cnf.nvars} {len(cnf.clauses)}"]
    for cl in cnf.clauses:
        lines.append(" ".join(str(x) for x in cl) + " 0")
    dimacs = "\n".join(lines) + "\n"

    with tempfile.TemporaryDirectory() as td:
        cnf_path = os.path.join(td, "f.cnf")
        drat_path = os.path.join(td, "f.drat")
        with open(cnf_path, "w", encoding="utf-8") as f:
            f.write(dimacs)
        cmd = [kissat_bin, "--plain", "-q", cnf_path, drat_path] if (expect_unsat and verify_drat) else [kissat_bin, "-q", cnf_path]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=to)
        if not expect_unsat:
            if proc.returncode != 10:
                raise RuntimeError(f"Expected SAT(10), got rc={proc.returncode}")
            return 10, set()
        if proc.returncode == 10:
            pos_lits = set()
            for line in proc.stdout.splitlines():
                if line.startswith("v "):
                    for tok in line[2:].split():
                        val = int(tok)
                        if val > 0:
                            pos_lits.add(val)
            return 10, pos_lits
        if proc.returncode != 20:
            raise RuntimeError(f"Expected UNSAT(20) or SAT(10), got rc={proc.returncode}: {proc.stderr.strip()}")
        if verify_drat:
            dproc = subprocess.run([drat_bin, cnf_path, drat_path], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=to)
            if "s VERIFIED" not in dproc.stdout:
                raise RuntimeError(f"drat-trim failed: {dproc.stdout} {dproc.stderr}")
        return 20, set()


def seal_case(kissat_bin, drat_bin, tag, cycle_len, rev_c3, c3_free, min_missed):
    t0 = time.monotonic_ns()
    cnf, atk = build_cnf(cycle_len, rev_c3=rev_c3, c3_free=c3_free, min_missed=min_missed)
    iters = 0
    stb_blocks = 0
    while True:
        iters += 1
        rc, pos_lits = run_kissat_and_drat(kissat_bin, drat_bin, cnf, expect_unsat=True, verify_drat=False, to=300)
        if rc == 20:
            break
        atk_out = extract_atk_out(pos_lits, atk)
        stbs = find_stable_extensions(atk_out)
        if not stbs:
            raise RuntimeError(f"{tag}: found stb=0 AF unexpectedly!")
        for sm in stbs:
            block_stable_set(cnf, atk, sm)
            stb_blocks += 1

    # Final single-shot kissat --plain + drat-trim s VERIFIED seal on the accumulated static CNF
    t_seal = time.monotonic_ns()
    rc, _ = run_kissat_and_drat(kissat_bin, drat_bin, cnf, expect_unsat=True, verify_drat=True, to=300)
    if rc != 20:
        raise RuntimeError(f"{tag}: final DRAT seal expected UNSAT(20), got rc={rc}")
    ms_all = (time.monotonic_ns() - t0) // 1_000_000
    ms_seal = (time.monotonic_ns() - t_seal) // 1_000_000
    print(f"[DRAT s VERIFIED] {tag}: UNSAT rc=20 (iters={iters}, stb_blocks={stb_blocks}, nvars={cnf.nvars}, ncls={len(cnf.clauses)}, seal={ms_seal} ms, total={ms_all} ms)", flush=True)


def main():
    kissat_bin = find_bin("kissat")
    drat_bin = find_bin("drat-trim")
    print(f"SOLVERS: kissat={kissat_bin} | drat-trim={drat_bin}", flush=True)

    # 2 POSCTRLs
    t0 = time.monotonic_ns()
    cnf_p1, _ = build_cnf(3, rev_c3=1, c3_free=False, min_missed=0)
    run_kissat_and_drat(kissat_bin, drat_bin, cnf_p1, expect_unsat=False, verify_drat=False)
    print(f"[POSCTRL #1] C_3 rev=1 (no ResidualGate): SAT rc=10 ({(time.monotonic_ns() - t0)//1_000_000} ms)", flush=True)

    t1 = time.monotonic_ns()
    cnf_p2, _ = build_cnf(5, rev_c3=None, c3_free=True, min_missed=0)
    run_kissat_and_drat(kissat_bin, drat_bin, cnf_p2, expect_unsat=False, verify_drat=False)
    print(f"[POSCTRL #2] C_5 + C_3-free (no ResidualGate): SAT rc=10 ({(time.monotonic_ns() - t1)//1_000_000} ms)", flush=True)

    # 7 Exhaustive DRAT seals for n=10
    for rev in (0, 1, 2, 3):
        seal_case(kissat_bin, drat_bin, f"C_3 rev={rev} (ResidualGate min_missed=3)", 3, rev, False, 3)
    for k in (5, 7, 9):
        seal_case(kissat_bin, drat_bin, f"C_{k} C_3-free (C3FreeResidualGate min_missed=4)", k, None, True, 4)

    print("ALL 7/7 DRAT s VERIFIED + 2/2 POSCTRL SAT COMPLETE!", flush=True)


if __name__ == "__main__":
    main()
