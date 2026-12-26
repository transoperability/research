# Strategic Randomized Voting with Three Candidates: Exact Equilibrium Ratios for Small n and Where Equilibria Fail

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · https://www.b2agi.com · https://www.transoperability.com · https://www.transoperability.org · ORCID 0009-0007-6512-3326)
- **Status:** Preprint (Version 1.0.1)
- **Date:** December 25, 2026
- **Concept DOI:** https://doi.org/10.5281/zenodo.25618164
- **Previous version (v1.0.0):** https://doi.org/10.5281/zenodo.25618165
- **Primary references:**
  - X. Chen, S. Gong, Q. Fang, and Q. Nong, *Inefficiency of Voting Mechanisms in a Metric Space*, arXiv:2612.38211v1 (2026), https://arxiv.org/abs/2612.38211
  - M. Feldman, A. Fiat, and I. Golomb, *On Voting and Facility Location*, EC 2016, arXiv:1512.05868, https://arxiv.org/abs/1512.05868
  - E. Anshelevich and J. Postl, *Randomized Social Choice Functions Under Metric Preferences*, JAIR 58 (2017), 797–827, https://www.jair.org/index.php/jair/article/view/11057/26234
  - D. Kempe, *An Analysis Framework for Metric Voting Based on LP Duality*, AAAI 2020, arXiv:1911.08129, https://arxiv.org/abs/1911.08129

## Contents
- `paper/main.tex` — LaTeX source manuscript
- `paper/main.pdf` — compiled A4 PDF (also shipped at release root as `strategic-randomized-voting-three-candidates-exact-1.0.1.pdf`)
- `verification/check_independent_metricpoa.py` — primary exact-rational verifier (`47/47 ALL_PASS`, `7/7` mutations fail, exact half-plane/cross-product ray ordering with zero float angle sorting, accelerated Hall's-theorem check for `n=4` and `n=5` PNE existence)
- `verification/check_independent_metricpoa.out` — recorded verifier output
- `verification/check_independent_metricpoa_mutations.out` — regenerated mutation test output
- `verification/chen_2612_38211_metric_voting_poa.lean`, `verification/verify_chen_2612_38211.py`, `verification/verify_chen_2612_38211.c` — retained auxiliary source scripts (see Section 5 of the paper for exact scope)
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/check_independent_metricpoa.py
python3 -I -B verification/check_independent_metricpoa.py --mutate 1
sha256sum -c SHA256SUMS
```
Runtime is approximately 80 seconds (including full `n=5` enumeration of 749,398 voter-type multisets). Unsupported CLI flags exit with status 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626316
