# Explicit Crossover Thresholds and Rational Continued-Fraction Brackets for Log-Rice Bias in X-ray Grating Interferometry

Version: 1.0.1 (post-release review of v1.0.0; Concept DOI `10.5281/zenodo.25583624`, previous v1.0.0 `10.5281/zenodo.25583625`)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.pdf` and `paper/main.tex` — full manuscript built strictly inside Men et al.'s (`arXiv:2612.37197v1`) high-SNR-reference log-Rice model (Eq. 9).
- `scripts/verify_logrice_thresholds_a.py` — pure-`Fraction` verifier A (16/16 gates, strict AST self-audit, `--negative` and `--mutate 1..4`).
- `scripts/verify_logrice_thresholds_b.py` — independent pure-`Fraction` verifier B (8/8 checks, updated `GUARD` scope line, `--negative` and `--mutate 1..4`).
- `scripts/check_independent_logrice.py` — independent route-separated checker using classical continued-fraction partial numerators and the power series of $E_1(x)$ (13/13 checks: A1–A3 and B1–B10 plus 2 INFO lines, `--mutate 1..3`).
- `lean/LogRiceGrating.lean` — integer polynomial identities and endpoint inequalities only (not analytic $\ln$ bounds, monotonicity of $F$, or $C_6 < F < C_5$; not re-compiled in this environment because Lean is unavailable).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing Verification
```bash
python3 -I -B scripts/verify_logrice_thresholds_a.py
python3 -I -B -O scripts/verify_logrice_thresholds_a.py
python3 -I -B scripts/verify_logrice_thresholds_b.py
python3 -I -B -O scripts/verify_logrice_thresholds_b.py
python3 -I -B scripts/check_independent_logrice.py
python3 -I -B -O scripts/check_independent_logrice.py
```

## Scope Note
- No novelty is claimed for $\frac{1}{2}\Gamma(0,x)$ (Men et al. Eq. C6 / Salvador 2005 / Tristán-Vega 2012), for the thresholds `1.177`, `3.035`, `6.64` (Men et al. pp. 1, 8, 13), or for dark-field estimation bias (Ji et al. 2017; Wang et al. 2025).
- Our contribution is strictly: (a) the explicit dual-criterion crossover condition and critical fringe visibility; (b) explicit $k \le 6$ two-sided rational continued-fraction brackets replacing the $O(e^{-x}/x)$ estimate; and (c) certified rational digit windows plus the unimodal peak of $xE_1(x)$.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25610829
