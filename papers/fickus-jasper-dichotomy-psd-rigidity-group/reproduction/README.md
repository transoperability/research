# Fickus-Jasper Dichotomy and PSD Rigidity for Group Divisible ETFs

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, www.transoperability.com)
- Version: 1.0.2 (revised following post-release review)
- PDF: `tk-gdd-etf-rigidity-1.0.2.pdf` (3 pp. A4)
- Primary source: Yiwen Zhang and Haitao Cao, *Complex equiangular tight frames from group divisible $T_k$-designs*, arXiv:2612.40311v1 (2026).

## Reproducing the exact integer verification

```
python3 -I -B verify_zhang_cao_2612_40311.py
python3 -I -B -O verify_zhang_cao_2612_40311.py
```

Both commands produce byte-identical stdout (SHA-256 `b8b91d591d35e8d92ce365a7a88bd0cb9eb5d3ce33eda79020d651e9a8d2a71a`), exiting 0 with `PASS_ALL`, and negative controls 1--4 exit 1.
The checks cover finite ranges (e.g., `CHECK2` $\alpha\le 5$, `CHECK3` $\bmod k$ residues only, `CHECK4` all $k\le 100$ without $q=10$, `CHECK6` $t,k\le 50$).
Included C99 and Lean files are archival companion scripts (Lean file not compiled in this build environment).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25867816

## Final deposited PDF

The deposited file tk-gdd-etf-rigidity-1.0.2.pdf was typeset again with its version DOI on page 1: 112266 bytes, SHA-256 222a9bd0237eb1f475682051697c7015faabb048450173d60bdf6d999b1fa7d1. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
