# Classification of Primitive Strongly Regular Graphs with lambda in {0, 1, 2} Separating Li's Bound from the Lovasz Theta Function

Version 1.0.2 (December 2026)  
Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Previous version: 10.5281/zenodo.25350684 (v1.0.1); earlier version 10.5281/zenodo.25333395 (v1.0.0).

## Contents

- `paper/main.tex`: LaTeX source of the manuscript.
- `paper/main.pdf`: Compiled PDF of the manuscript.
- `verification/verify_srg_li2612_lambda012.py`: Pure Python standard-library exact-rational verifier (`fractions.Fraction`, `math.gcd`, `math.isqrt`; no floating-point arithmetic, no third-party dependencies).
- `lean/SrgLiSpectralClassification.lean`: Pure `Init` Lean 4 formalization source (zero Mathlib imports, zero `sorry`, zero `native_decide`).
- `RUN_RECORD.md`: Execution summary, build record, and verification output.
- `SHA256SUMS`: SHA-256 checksums of all files in this archive.

## Reproduction

Run the exact-rational verifier in both standard and optimized modes with `-W error` from the archive root:

```bash
python3 -I -B -W error verification/verify_srg_li2612_lambda012.py
python3 -I -B -O -W error verification/verify_srg_li2612_lambda012.py
```

Run the intentional negative control (expected exit code `1`):

```bash
python3 -I -B -W error verification/verify_srg_li2612_lambda012.py --negative
```

Verify archive integrity:

```bash
sha256sum -c SHA256SUMS
```

Compile the manuscript (requires a standard TeX Live installation):

```bash
cd paper && pdflatex main.tex && pdflatex main.tex && pdflatex main.tex
```

## Build Record (`paper/main.pdf`)

- Tool: `pdflatex` (3 passes), Creator: `LaTeX with hyperref`, Producer: `pdfTeX-1.40.24`, PDF `1.5`
- CreationDate / ModDate: `2026-12-18 03:41:53 UTC`
- Pages / size: `7 pages`, A4 (`595.276 x 841.89 pts`), `357,331` bytes
- SHA-256: `8dcf709125cbb63b6544feddd60aacfc5e79f60e9cd47d3dd4e36c164fc7edb3`

## Note on Lean 4 Source

`lean/SrgLiSpectralClassification.lean` is included as a self-contained Lean 4 source file. It was not executed by the Lean compiler in this build environment, though an independent audit compiled it cleanly under Lean 4.35.0 (exit code `0`, empty stderr, zero `sorry`/`native_decide`, 13 `#print axioms` statements verified).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25367936
