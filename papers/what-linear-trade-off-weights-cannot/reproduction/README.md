# What Linear Trade-Off Weights Cannot Select: Exact Separations for Plural Preferences (1.0.3)

**Author:** Henry Chan Jung (`0009-0007-6512-3326`)
**Affiliation:** B2AGI · TRANSOPERABILITY
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
**Version:** 1.0.3
**Concept DOI:** `doi:10.5281/zenodo.25526271`
**Previous version (v1.0.1):** `doi:10.5281/zenodo.25547218`
**License:** CC-BY-4.0

## Contents
- `main.pdf` — Complete manuscript (A4, v1.0.3)
- `main.tex` — LaTeX source
- `fig1_plural.png` — Figure 1 (Pareto non-convexity contour and TV non-dominance)
- `verify_plural_separations.py` — Standalone pure-stdlib exact rational verifier (`fractions.Fraction`, `itertools`, `sys`; 0 `assert`, 0 `float`, `--negative` self-check, read and print only)
- `CITATION.cff` — Citation metadata (`type: article`, version `1.0.3`, previous version v1.0.2 `10.5281/zenodo.25615598`)
- `CHANGELOG.md` — Summary of v1.0.3 revisions
- `SHA256SUMS` — SHA-256 manifest

## Reproduction
```bash
python3 -I -B verify_plural_separations.py
python3 -I -B -O verify_plural_separations.py
```

Expected output (byte-identical in both modes, stdout SHA-256 `d23b43eff337346866dc849a968a7a985a9e3dd8051b216cb689ee5e09cb2a85`):
`PLURAL_SEPARATIONS_PASS checks=4/4 preorders=13 hist=3:9:1 min_viol=1/3 lin_gap>=1/10_at_w1+w2=1 harm_margin=11/50 maxmin_margin=3/10 tv_bal_adv=31/60 tv_skw_disadv=4/15 eta_star=1/2`

Built-in negative control (mutates `y2` from `(2/5, 2/5)` to `(1/2, 1/2)` and exits with status `1`):
```bash
python3 -I -B verify_plural_separations.py --negative
```

Expected output: `PLURAL_SEPARATIONS_FAIL: NEGATIVE_CONTROL_CAUGHT (26 failures; first=lin_gap_0)` (exit `1`). Unsupported flags print usage to stderr and exit with status `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25526271
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25547218

Previous version (v1.0.2) archive: https://doi.org/10.5281/zenodo.25615598

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25621851
