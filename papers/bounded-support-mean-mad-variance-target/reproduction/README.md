# Bounded-Support Mean–MAD–Variance Target Shortfall Envelopes

**Exact Abstract Summary (v1.0.5)**: For Y in [0,1] with fixed mean mu in (0,1), MAD d > 0, and variance v, this paper proves the sharp upper envelope of LPM_1(Y; mu - delta) in the linear MAD regime (where p_- + p_+ <= 1 and x_+^* <= R follow unconditionally from feasibility, with a repaired d > L Cauchy-Schwarz proof) and in the variance-tightened regime under the explicit dual-validity condition 0 < delta <= (x_-^* + x_+^*)/2 (and unconditionally when x_+^* = R). The downside semivariance cap U_SV is proved self-containedly in Section 1 via s_- s_+ >= v d^2 / 4. Under mu-unimodality via Khintchine's representation (with support justification X in [-L, R] citing Dharmadhikari and Joag-Dev 1988, Theorem 1.1, p. 5), sup_uni LPM_1 <= (L - delta)^2 d / (2 L^2), yielding exact separations of `5x at (1/2, 1/5, 1/16), delta = 2/5` and `3/2x vs. Unif[0,1] at (1/2, 1/4, 1/12), delta = 1/6`.

Note on external Zenodo metadata: the live Zenodo record description field for `doi:10.5281/zenodo.25560677` is outside this offline verification package and should be checked directly to confirm plain-text `3/2x` (no legacy `32x` string).

- **Manuscript PDF**: `SELF-24961794-H39_v1.0.5.pdf` (3 pp. A4)
- **LaTeX Source**: `paper.tex`
- **Exact Rational Verifier**: `verify_mmv_target_shortfall_envelopes.py` (standard library `fractions` and `sys` only; zero floating-point arithmetic, zero assertions; exact algebraic dominance check on [0, delta], 399-point region-equivalence grid check, linear-regime feasibility identity check, Bernoulli d > L check, semivariance asymmetry check, unimodal separation counterexample, and x_+^* = R boundary exception)

## Verification Commands
```bash
python3 -I -B verify_mmv_target_shortfall_envelopes.py
python3 -O -I -B verify_mmv_target_shortfall_envelopes.py
python3 -I -B verify_mmv_target_shortfall_envelopes.py --negative   # exits with status 1
sha256sum -c SHA256SUMS
```

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY
Websites: https://b2agi.com · https://www.transoperability.com · https://www.transoperability.org
ORCID: https://orcid.org/0009-0007-6512-3326

Concept DOI: https://doi.org/10.5281/zenodo.25452954
Previous public version DOI: https://doi.org/10.5281/zenodo.25560677

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619836
