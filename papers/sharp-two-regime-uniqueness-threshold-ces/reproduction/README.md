# Sharp Two-Regime Uniqueness Threshold for CES Exchange Economies

- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
- Version: 1.0.3 (January 1, 2027; revises public version 1.0.2, doi:10.5281/zenodo.25829815)
- PDF: `ces-gravity-hilbert-1.0.3.pdf` (4 pp. A4)
- Primary source: Zhigang Cao and Sijie Wang, *Hilbert Elasticity*, `arXiv:2612.40982v1` (2026).

## Changelog

- **1.0.3 (from public 1.0.2):**
  - Bumped release version strictly above public 1.0.2 across manuscript header, acknowledgements, `CITATION.cff`, `MANIFEST.json`, `README.md`, and PDF filename.
  - Corrected `aa2025` citation from the non-resolving Annual Review of Economics DOI to T. Allen and C. Arkolakis, *Quantitative regional economics*, NBER Working Paper No. 33436 (2025) and *Handbook of Regional and Urban Economics*, Vol. 6, Ch. 1.
  - Corrected `gw2018` citation to J. Geanakoplos and K. J. Walsh, *Uniqueness and stability of equilibrium in economies with two goods*, *J. Econ. Theory* 174 (2018), 261–272 (`doi:10.1016/j.jet.2017.12.005`).
  - Added verified Crossref DOIs to `ad1954`, `chipman1974`, `dierker1972`, `eisenberg1961`, `gorman1953`, `mckenzie1959`, and `wald1951`.
  - Standardized the `Use of AI tools.` paragraph verbatim (`\paragraph{Use of AI tools.}`).
  - Post-release review fix: replaced the Regime I proof step in Theorem 2 with the exact monotonicity argument ($f'(\tau_B)\ge 0$ on $[0,\tau_B]$) and narrowed the Key idea strict-inequality statement $\sigma^*<\sigma_{\mathrm{CW}}$ to $(0,1)\times[0,1]$.

## Reproducing the exact integer verification

Positive runs (expected exit code `0`, byte-identical stdout, token `ALL_CHECKS_PASS`):
```bash
python3 -I -B verify_ces_gravity_hilbert.py
python3 -I -B -O verify_ces_gravity_hilbert.py
sha256sum -c SHA256SUMS
```

Both positive runs produce byte-identical stdout (SHA-256 `6123f1f903cb71061f158fe34e81f8b5a69e23b9142ce7554deec22c96eb5662`).
Negative-control runs (`--negative 1` through `--negative 4`) each exit with code `1`; `--negative 5` exits with code `2`.
Included `verify_ces_gravity_hilbert.c` and `verify_ces_gravity_hilbert.lean` are archival companion scripts (not compiled in this build environment).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865579

## Final deposited PDF

The deposited file ces-gravity-hilbert-1.0.3.pdf was typeset again with its version DOI on page 1: 133566 bytes, SHA-256 5c6fa7993043ae0e8b9ebb8e6119c74c3bd5a934574e9e385d9ee31e4123622f. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
