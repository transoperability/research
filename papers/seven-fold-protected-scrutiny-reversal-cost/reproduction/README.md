# A Seven-Fold Protected-Scrutiny Reversal and Cost-Sustainability Thresholds in Consensus Bandwagons

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.2 | DOI: `10.5281/zenodo.25487897` | Previous version: `doi:10.5281/zenodo.25338420`
Date: 21 December 2026
License: CC-BY-4.0

## Contents

- `scrutiny_reversal_1.0.2.pdf` — Compiled A4 manuscript (10 pages, 495168 bytes, SHA-256 `728443167c1f37687ae389785eb01af017f492c1474af29b066204a55750e765`).
- `main.tex` — Complete LaTeX source.
- `CITATION.cff` — Machine-readable citation metadata (CFF 1.2.0).
- `verification/verify_protected_scrutiny_reversal.py` — Pure Python 3.9+ stdlib exact-rational verifier for Theorems 3, 5, 6, 7 and Corollary 4 (unchanged from v1.0.1).
- `verification/verify_critical_crossing_index.py` — Exact-rational re-analysis certifying `M(lambda*) = 16`, uniform persistence `M = 16` on `[1.086132, 1.087417]`, and crossing brackets `lambda_15^x`, `lambda_14^x` (unchanged from v1.0.1).
- `verification/verify_crossing_staircase.py` — Exact-rational probe scan `lambda* + delta` and downward staircase `16 -> 15 -> 14 -> 11 -> 3` (unchanged from v1.0.1).
- `RUN_RECORD.md` — Deterministic dual-mode replay log and v1.0.2 revision summary.
- `SHA256SUMS.txt` — Cryptographic checksums for all package files.

## Verification Replay

Run each script under both `python3 -I -S -B` and `python3 -O -I -S -B` from the package root and confirm exit code `0`, empty `stderr`, and byte-identical `stdout` (`DIFF=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25487897
