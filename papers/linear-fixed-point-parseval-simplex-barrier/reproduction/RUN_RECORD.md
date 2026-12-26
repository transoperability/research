# Deterministic Build & Verification Record (Version 1.0.3)

- **Manuscript**: *The Parseval--Simplex Barrier: A Quadratic Redundancy Lower Bound, Analytic Exclusion of High-Rate $[n,k,\ge 3]$ Codes from $\mathcal{L}_3$, and Complete Classification for Redundancy $r \le 4$*
- **Version**: 1.0.3 (December 2026) | Concept DOI: `10.5281/zenodo.25310846` | Version DOI: `10.5281/zenodo.25585470` (pending release assignment)
- **Date (UTC)**: 2026-12-24
- **Python**: 3.11.2 (pure integer arithmetic; zero floating-point literals, zero `float()`, zero `assert`, stdlib-only imports `itertools`, `sys`)

## 1. Manuscript Compilation (`paper/main.tex` -> `paper/main.pdf`)
- **Compiler**: `pdflatex -interaction=nonstopmode -halt-on-error` (3 passes)
- **Result**: Exit code `0`, 0 errors, 0 warnings, 0 overfull/underfull hboxes
- **Output**: `paper/main.pdf` — 9 pages, A4 (`595.276 x 841.89 pts`), `484088` bytes
- **Visual Inspection**: Rendered all 9 pages to 140 DPI PNGs and inspected Title/Abstract (p. 1), Figure 1 & Proposition 2.4/Remark 2.5 (p. 5), Table 1 & Section 3 (p. 6), and References/Ethics (p. 9) — zero clipping, overlaps, or margin collisions.
- **`paper/main.tex` SHA-256**: `086dd4430f64393b01acef0f09f46676af6f6f8f9c10fab22a4fe1cfaae72a4c`
- **`paper/main.pdf` SHA-256**: `7a97d59ec748442ebf87de0c42c0c7a60551b9a43c7bbe4d1f387d39ec887fbc`

## 2. Exact Verifier Replay (`verification/verify_parseval_simplex.py`)
- **Script SHA-256**: `ef9f56d3e1b715512ef1119ed372c27b4b6a68ba17edfa68c9eaf47b7dd5ffc2` (byte-identical to Version 1.0.2; all exact integer bounds, $r \le 4$ RREF enumerations, crossover $r=9$ check, and Fano $[7,3,4]$ uniqueness remain valid)
- **Normal mode**: `python3 -I -S -B -W error verification/verify_parseval_simplex.py` -> exit `0`, empty stderr, ends in `ALL_CHECKS_PASSED`
- **Optimized mode**: `python3 -O -I -S -B -W error verification/verify_parseval_simplex.py` -> exit `0`, empty stderr, byte-identical stdout
- **Dual-mode stdout SHA-256**: `9fbb45716d06a5e818b8be056dba92266281703c9100631e464502ab949de7c9`
- **Negative falsification probe**: `python3 -I -S -B -W error verification/verify_parseval_simplex.py --negative` -> exit `2` (`VERIFICATION_FAILED: Negative probe triggered as expected: Fano [7,3,4] has dim=3 > floor(7/2)-1=2`)

## 3. Packaging & Integrity
- Manifest filename unified strictly to `SHA256SUMS.txt` (covering all 7 packaged files, excluding itself).
- Deterministic archive `linear-fixed-point-parseval-simplex-barrier-reproduction-1.0.3.zip` verified via `zipfile.testzip() is None`, clean-room extraction, `sha256sum -c SHA256SUMS.txt`, and dual-mode replay.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25585470
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
