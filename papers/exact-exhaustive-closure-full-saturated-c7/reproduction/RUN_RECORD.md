# Run Record

- **Version:** 1.0.1 (2026-12-17), previous version `10.5281/zenodo.25327980`
- **Build:** 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- **Verifier:** `verify_flag13_c7_fullsat.py` (pure Python standard library; AST-pure: zero floats, complex literals, divisions, or asserts)
- **Dual-Mode Check:** `python3 -I -B` vs `python3 -I -B -O` -> `RC1=0 RC2=0 DIFF=0`
- **Output SHA-256:** `e3140f9e40f619f46c7e52bf728a17213ef3b061590253da938203e612fa34a4`
- **Key Checks:**
  - `T3_ORBIT_TOTALS`: exact per-row tuple & SHA-256 pin (`671e539b252a9d5c`); rejects compensating `+1`/`-1` row shift.
  - `SING12_WITNESSES`: 12/12 singleton K-table witnesses valid against C7 no-`(-5)` row templates and mod-16 Hadamard columns.
  - `PG32_MIN_COVERS`: `M120` antichain verified (`acc4513d6a29774e`); exact hitting-set exhaustion over 44,552 subsets (size <= 17 -> exact 12 covers, all `(U & marked) == {19}`) and 31,180 pure non-marked subsets (size <= 18 -> exact 8 covers, lex min `F12 | {1,5,7,20,21,24}`).
  - External mutation tests: `ta=[0,11,13]` (`rc=1`, `FAIL`) and orbit shift `+1`/`-1` (`rc=1`, `FAIL`).
- **Scope Note:** Does not regenerate the upstream 30-orbit enumeration or independently replay the 8-dimensional exclusion.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25342989
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
