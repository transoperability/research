# Non-Multiplicity Type II Extremizers ($e = 2t - 1$) and Multi-Layer Type I Depth Divergence ($e = t + 2$) on Positive Syzygy Boxes

- **Author:** Henry Chan Jung
- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **ORCID:** 0009-0007-6512-3326
- **Version:** 1.0.1
- **DOI:** `10.5281/zenodo.25481837`
- **Previous version:** `10.5281/zenodo.25467388`
- **License:** CC-BY-4.0

## Contents

- `nonmultextrem_1.0.1.pdf` — Compiled manuscript PDF (8 pages).
- `main.tex` — LaTeX source of the manuscript.
- `fig_nonmultextrem.pdf` — Vector 2-panel figure with embedded TrueType STIX math fonts.
- `make_fig_nonmultextrem.py` — Reproducible matplotlib script generating `fig_nonmultextrem.pdf`.
- `verify_nonmultextrem.py` — Standalone exact integer / `fractions.Fraction` Python 3 verifier (zero floats, zero `assert` statements, zero third-party dependencies).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS.txt` — Cryptographic SHA-256 checksums.

## Summary of Changes from Version 1.0.0

Version 1.0.1 revises `doi:10.5281/zenodo.25467388` by fixing the generator-minimality filter in `enum_semigroups_gF` (updating the $g_F \le 18$ census to 240 Type I pairs, 241 optimal-shift events, 218 pairs / 90.8% exceeding depth $t + 6$, and 0 non-multiplicity Type II pairs with $t \ge 4$), extending the certified census through $g_F \le 21$ to prove that $N_{4,1}$ and $\langle 9, 13, 14, 16, 17, 20, 24 
angle$ at $g_F = 21$ are the least-Frobenius non-multiplicity Type II extremizers with $t \ge 4$, completing the proof of Theorem 2.1(2) (induction interval, both parities of $r_2$, and $(s + 2)$-fold sum in $L$ for residue $q$), adding a self-contained proof of $\Delta_m \ge 2$ in Theorems 2.1(4) and 3.1(4), adding Section 6 (Open Questions), and embedding TrueType STIX math fonts in Figure 1.

## Verification

```bash
python3 -I -S -B verify_nonmultextrem.py
python3 -O -I -S -B verify_nonmultextrem.py
python3 -I -S -B verify_nonmultextrem.py --negative   # expected exit code 2
python3 -I -S -B verify_nonmultextrem.py --full       # exhaustive g_F <= 18 & g_F <= 21 census
```

Verify archive checksums:
```bash
sha256sum -c SHA256SUMS.txt
```

## Build Record

- **Primary PDF:** `nonmultextrem_1.0.1.pdf`
- **Compiler:** `pdflatex` (two passes, zero warnings, zero overfull/underfull boxes)
- **Producer:** `pdfTeX-1.40.24`
- **CreationDate:** `Mon Dec 21 09`
- **Pages:** 8
- **Byte size:** 441069 bytes
- **SHA-256:** `683b1127a858f2202fb99ce4787783db61732a0d03f6d767878be7fa8c919405`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25481837
