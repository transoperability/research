# Run Record — Version 1.0.1

Date: 2027-01-01

## Document Build

- Engine: `pdflatex` (3 passes) on `paper/main.tex`
- Result: 6 pages (A4, 379,855 bytes), 0 errors, 0 warnings, 0 overfull `\hbox`, 0 undefined references
- Scope of revision: post-release review fixes covering exact source theorem numbering, complete Theorem 1 formulas and proof, right-angle ReLU lower bound `L >= 352`, wedge/capsule definitions, and Theorem 3 symmetry quantification and proof.

## Verifier Checks

1. Pure Python dual-mode check (no arguments, run from package root):
   - `python3 -I -S -B -W error verification/verify_huang_2612_49038_lipschitz_depth.py` -> exit `0`
   - `python3 -I -S -B -O -W error verification/verify_huang_2612_49038_lipschitz_depth.py` -> exit `0`
   - Byte diff between `-W error` and `-O -W error` stdout: `0` bytes
   - Stdout SHA-256: `0e5e1cdfd499088cacc5e7b4f0663aed6b7e6315d24b6bb5917536c7c3e1950f`

2. ISO C99 parity check:
   - `gcc -std=c99 -Wall -Wextra -Werror -pedantic -O3 verification/verify_huang_2612_49038_lipschitz_depth.c` -> exit `0`
   - Byte diff against Python stdout: `0` bytes

3. Scope of Lean formalization (`verification/huang_2612_49038_lipschitz_depth_formal.lean`):
   - Pure `Init` Lean 4.35.0, 22 theorems covering the exact layer multiplier algebra, Phase-I Cauchy--Schwarz equality, switch saturation, kink nonemptiness (`L >= 2m+3`), `L=1,2,3` junctions, antipodal `T_L` recovery, orthogonal reflection isometry, and deficit bounds.
   - Lean compiler was not installed in this local build container; the Lean source is included verbatim alongside the live-executed Python and C99 verifiers.

## Key Verified Outputs

- `PRIMAL_DUAL_POINTS_VERIFIED=72 MAX_GAP_LT_5E8=1`
- `KINK_NONEMPTINESS_CHECKS=90`
- `WEDGE_FOLD theta45_right L=5 err_e9=301181` (vs revised three-point ReLU depth lower bound `>= 352`)
- `CAPSULE_DEPTH`: `d=2 -> 8`, `d=4 -> 14`, `d=8 -> 20`, `d=16 -> 30`, `d=64 -> 44`
- `BOUNDED_SYM`: `L=1 -> 2.7247x`, `L=2 -> 3.1547x`, `L=10 -> 3.6372x`, `L=20 -> 3.7896x`
- `JUNCTION_L3_A1_10=3/5 JUNCTION_L3_A1_22=6/11`
- `JUNCTION_L4_A1_5=18/25 JUNCTION_L4_A1_9=2/3`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25868360
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 112622 bytes, SHA-256 a57708a0a5834b73d79d1a7223120670ccedb27da6f073b279ced0bb8fd32985. SHA256SUMS lists the deposited bytes.
