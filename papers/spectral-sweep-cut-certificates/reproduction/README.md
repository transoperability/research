# Exact Small-Graph Certificates for All-Eigenvector Spectral Sweep-Cut Suboptimality on Simple Unweighted Graphs

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version:** 1.0.0 (`doi:10.5281/zenodo.25578929`, December 2026)

## Contents

- `main.pdf` — Typeset manuscript (7 pages).
- `main.tex` — LaTeX source for `main.pdf`.
- `verify_sweep_cut_certificates.py` — Standalone Python 3 standard-library exact rational verifier (zero floating-point arithmetic, zero `assert` statements; builds the actual multigraphs $G(n)$ for $n \in \{15, 17, 21, 31, 51\}$).
- `README.md` — Package overview and reproduction commands.
- `RUN_RECORD.md` — Recorded dual-mode verification transcript, negative-test exit code, and SHA-256 checksums.

## Reproduction

Run the exact rational verifier in standard and optimized isolated modes, and check the negative-control exit code:

```bash
python3 -I -S -B -W error verify_sweep_cut_certificates.py
python3 -O -I -S -B -W error verify_sweep_cut_certificates.py
python3 -I -S -B -W error verify_sweep_cut_certificates.py --negative
```

Expected normal-mode digest: `TOTAL_FNV1A_64=e40dd00ef43639c9` with `STATUS=PASS_ALL`. Expected `--negative` exit status: `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25578929
