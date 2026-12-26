# Certifying the Robinson Gap Requires All binom(n, 2) Entries Even Under Known Latent Order (Version 1.0.4)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com/, https://www.transoperability.org/, ORCID 0009-0007-6512-3326)
Date: December 25, 2026
Zenodo Concept DOI: https://doi.org/10.5281/zenodo.25064343 (previous v1.0.2: https://doi.org/10.5281/zenodo.25621070, v1.0.3: https://doi.org/10.5281/zenodo.25626296)

## Bundle Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript covering Proposition 1 (adjacent-difference identity), Theorem 1 (full $\binom{n}{2}$ perturbation atlas and coupled-seed adaptive query lower bound), Corollary 1 (interior gap $g_{\mathrm{print}}$ lower bound), Proposition 2 ($\tilde{\Delta}$-separated maximal-vs-maximum separation ratio $(n-1)/2$, with Remark on the $\Delta$-maximal ratio $(n-1)/3$), Theorem 2 (all-$n \ge 5$ supplied-trace margin obstruction $R^{(n,\varepsilon)}$), and Proposition 3 (telescoping anytime budget and $2u$-soundness gate).
- `verify.py`, `replay.txt`: Pure-Python exact-rational (`fractions.Fraction`) verification suite aligned with Propositions 1–3 and Theorems 1–2 (`7/7` positive controls, `3/3` negative controls, `248` perturbations).
- `differences.py`, `differences.txt`: Independent finite check of the vertical differences of $R^{(n,\varepsilon)}$ across `4,560` columns ($n = 6, \dots, 100$, $j \ge 5$), confirming the fifth difference ($i=5$) equals `20` for all $j \ge 6$. These finite checks complement, and do not replace, the analytic coupled-seed proof in Theorem 1(3).
- `CITATION.cff`: Machine-readable citation metadata matching PDF and printed Keywords verbatim.
- `CHANGELOG.md`: Version history covering v1.0.2 through v1.0.4.
- `SHA256SUMS`: Cryptographic integrity manifest for all bundle files.

## Verification Commands
Run from the bundle root:
```sh
sha256sum -c SHA256SUMS
python3 -I -B verify.py
python3 -I -B -O verify.py
python3 -I -B differences.py
python3 -I -B -O differences.py
```

Concept record: https://doi.org/10.5281/zenodo.25064343
Previous release (1.0.3): https://doi.org/10.5281/zenodo.25626296

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638530
