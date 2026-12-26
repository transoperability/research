# Run Record (26 December 2026)

## Bundled Verifiers

1. **Python verifier (`src/verify_binomid_degree4_reflected.py`)**
   - Command: `python3 -I -B src/verify_binomid_degree4_reflected.py`
   - Exit code: `0`
   - Summary: `D4_SUMMARY total=1134 fail_lp=1043 fail_sp=67 certified=24 pos=16 sgn=8 decomp=15 indec=9 dzero_indec=4 max_states=226 pot_edges=46410`
   - Reflected counts: degrees 2–7 = `1, 1, 1, 1, 2, 3`
   - Digest: `FNV1A_64=7f861498c2f6e57a`
   - Note: Checks rely on `assert` statements; running with `-O` disables assertions and is not an independent check.

2. **C99 verifier (`src/verify_binomid_degree4_reflected_c99.c`)**
   - Build: `cc -O2 -Wall -Wextra -std=c99 src/verify_binomid_degree4_reflected_c99.c -o /tmp/lm139_c99`
   - Exit code: `0`
   - Byte-for-byte diff vs. Python output: `0` lines (`DIFF_LINES=0`)
   - Digest: `FNV1A_64=7f861498c2f6e57a`

3. **Negative controls (modes 1–4)**
   - Python: modes 1–4 all exit `1`
   - C99: modes 1–4 all exit `1`

4. **Open-question starter scan (`x^m(x+c)` and `x^m(x+1)(x+c)`)**
   - `x^m(x+c)` ($1 \le c \le 15$, $1 \le m \le 8$): only `(c=1, m=1)` (every prime power passes)
   - `x^m(x+1)(x+c)` ($2 \le c \le 15$, $1 \le m \le 8$): `(c=2, m=1)` (every prime power passes), `(c=3, m=3)` (compensated at $M=4$)

5. **Lean 4 formalization (`src/binomid_degree4_reflected.lean`)**
   - Not re-run in this sandbox (Lean 4 CLI unavailable here); verified in prior run on Lean 4.35.0 (`-DwarningAsError=true`, exit `0`).
   - Scope: `T01`–`T11` only (`T06` uses `Classical.choice`). No general binomid definition, no carry graph for any listed polynomial, and no formalization of Voloshyn's Theorem 1.1 or Theorems 1–3.

6. **PDF Build**
   - Command: `pdflatex -interaction=nonstopmode main.tex` (3 passes)
   - Output: `paper/binomid-degree4-reflected_1.0.0.pdf` (`332,927 B`, 7 pages, A4)
   - Errors/Warnings/Overfull boxes: `0`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25651168
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
