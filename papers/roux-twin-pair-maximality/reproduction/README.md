# Roux Twin-Pair Decomposition and Exact Column-Maximality for Twenty-Nine- and Thirty-Row Strength-Three Covering Arrays

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com/`, `https://www.transoperability.org/`)
- **Version**: `1.0.3` (24 December 2026)
- **Concept DOI**: `10.5281/zenodo.25301317`
- **Previous version**: `10.5281/zenodo.25548022` (v1.0.2; prior v1.0.1 `10.5281/zenodo.25322630`, v1.0.0 `10.5281/zenodo.25301318`)
- **Extends baseline**: Concept DOI `10.5281/zenodo.24729153`, baseline v1.0.1 `10.5281/zenodo.24980947`
- **Manuscript**: `paper/main.pdf` (4 pages, built via 2-pass `pdflatex`)

## Verification

Run from the archive root in either standard or optimized Python mode (Python 3.9+ compatible):

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify.py
python3 -I -S -B -O -W error verification/verify.py
```

Both modes produce identical output (`ROUX_TWIN_PASS m2_exts=6 pairs=3 n29_ext_sols=0 broken_65=15 broken_66=1 sym_66_ca3=True n22_sym_ext_pairs=1 neg_ctrl=2 ast=0/0/0/0/0/0/0`).

Concept DOI: https://doi.org/10.5281/zenodo.25301317

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25601892
