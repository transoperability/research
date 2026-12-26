# Projective Collapse, Asymptotic Rate-1/2 Barriers in Hall Dual Weight-3 Packing, and Digon-Cycle Obstructions for Linear Boolean Fixed-Point Codes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID:** `0009-0007-6512-3326`
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.2` (`doi:10.5281/zenodo.25648331`; Concept DOI: `doi:10.5281/zenodo.25301409`; Previous version: `doi:10.5281/zenodo.25547844`)
- **License:** CC-BY-4.0

## Summary of Version 1.0.2
Following independent post-release audit of Version 1.0.1 (`doi:10.5281/zenodo.25547844`), this revision removes the unproved minimality claim for the rate-5/12 separation witness `M_12`, adds explicit companion-paper citations (`doi:10.5281/zenodo.25314321`, `doi:10.5281/zenodo.25313004`, `doi:10.5281/zenodo.25313032`) and a self-contained Section 1 proof of `d_min >= 3`, `1 not in C`, and `C in L_3`, expands four compressed proof steps (Theorems 2.1, 3.2(2)–(3), 4.2(2)–(3), and Proposition 4.3), defines `Double(C_0, c^(1..3))` explicitly and verifies `D_13^{\oplus t}`, structures Section 6 into Settled / Open / Decisive step / Start here, and harmonizes `SHA256SUMS.txt` across the archive.

## Archive Contents
- `hall_rate_barrier_1.0.2.pdf` — Compiled PDF (3-pass `pdflatex`, 0 warnings, 0 overfull boxes).
- `main.tex` — LaTeX source.
- `verify_hall_rate_barrier.py` — Pure-integer, read-only standard-library verification script.
- `CITATION.cff` — Citation metadata (`cff-version: 1.2.0`).
- `CHANGELOG.md` — Summary of changes from Version 1.0.1.
- `RUN_RECORD.txt` — Exact verification and build log.
- `SHA256SUMS.txt` — SHA-256 checksums for all files in this archive (excluding itself).

## Reproducing Verification
```bash
python3 -I -S -B -W error verify_hall_rate_barrier.py
python3 -O -I -S -B -W error verify_hall_rate_barrier.py
python3 -I -S -B -W error verify_hall_rate_barrier.py --negative
```
The first two commands produce byte-identical stdout ending in `ALL_CHECKS_PASSED` (exit code 0, empty stderr); `--negative` triggers all three failure-injection traps and exits with code 2.

Concept DOI: https://doi.org/10.5281/zenodo.25301409

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648331
