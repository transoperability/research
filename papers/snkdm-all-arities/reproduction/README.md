# Strong NP-Completeness of Symmetric Numerical k-Dimensional Matching for All Fixed Arities k >= 3

Companion reproduction archive for Version 1.0.1 (`Jung_2026_snkdm-all-arities-1.0.1.pdf`).

## Contents

- `Jung_2026_snkdm-all-arities-1.0.1.pdf` — Typeset manuscript (11 pp., A4).
- `snkdm-all-arities-1.0.1.tex` — Complete LaTeX source.
- `verify_snkdm_all_arities.py` — Read-and-print-only pure-integer verifier (stdlib `sys` only; zero float, assert, try, `/`, `//`, or file writes).
- `CITATION.cff` — Citation metadata (`type: article`, version `1.0.1`, concept DOI `10.5281/zenodo.25560902`, prior v1.0.0 DOI `10.5281/zenodo.25560903`).
- `CHANGELOG.md` — Release history.
- `RUN_RECORD.md` — Verification commands, exit codes, and SHA-256 digests.
- `SHA256SUMS` — SHA-256 checksums of all other archive files.

## Reproduction

```bash
python3 -I -S -B -W error verify_snkdm_all_arities.py
python3 -I -S -B -O -W error verify_snkdm_all_arities.py
python3 -I -S -B -W error verify_snkdm_all_arities.py --negative 1
python3 -I -S -B -W error verify_snkdm_all_arities.py --negative 2
python3 -I -S -B -W error verify_snkdm_all_arities.py --negative 3
```

The first two commands produce byte-identical stdout with exit code `0` and empty stderr. All three `--negative` controls exit with code `1`.

## Scope of Automated Checks

- Suite A checks dimension identities, degree-$d$ lock, Kirchhoff boundary balance $\sigma$, and nonzero private group coefficients $h$ (with $\delta_i = |h(s_{c_i,i})| + |h(s_{c_i,i+r})| + 1$) for $d \in \{3, 4, \dots, 11\}$ (9 arities, 1,053 distinct fillers).
- Suite B computes the $\mathbb{F}_p$ nullspace of $M_{\mathrm{all}}$ ($p = 10^9 + 7$) by RREF and checks that no non-filler $3$-multiset has fingerprint hash $0$ over that nullspace for $d \in \{3, 4, 5, 7\}$ only. It does not explicitly assert the rank of $M_{\mathrm{priv}}$. The value `985975` is the sum of the multiset count formula $\sum_{d \in \{3,4,5,7\}} \binom{|V_d|+2}{3}$.
- Suite C constructs the 2-group cross-group $\sigma$-coordinate catalogue at $d = 5$ ($c_0 = \sigma$ alone; 370 items, forced target $B = 24923$) and verifies all 370 resulting $5$-tuples sum to $B$ with every item used exactly 5 times. Locality and nullspace coordinates are not packed in Suite C.

Auxiliary arithmetic lemmas are not bundled in this archive and do not constitute a mechanized formal proof of the hypergraph theorem or polynomial-time reduction.

## Checksum Verification

```bash
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25560902 (Previous version v1.0.0: https://doi.org/10.5281/zenodo.25560903)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617419
