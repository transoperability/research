# A Sharp Lower Bound on Excess Kurtosis in the Linear GLKM (1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Date: December 25, 2026

## Scope

This short research note establishes the exact algebraic identity
`s_2 (3 kappa_4 kappa_2 - 4 kappa_3^2 - 36 eps^2 kappa_1^2 kappa_2^2) = 144 [A h + eps B^2]`
and resulting sharpened excess-kurtosis bound `gamma_2 >= (4/3) gamma_1^2 + 12 eps^2 N`
strictly for impulse injections in the linear generalized lumped kinetic model (GLKM) of
chromatography (Sanchez, arXiv:2612.27746v1, 2026; PDF Eqs. 2--5, eps > 0), together with
the diluted Gaussian-injection bound `gamma_2' >= (4/3) gamma_1'^2 + 12 eps^2 N' (kappa_2/(kappa_2+I))^2`
in Theorem 1(c).

## Version 1.0.1 Changes

- Repaired Theorem 1(c), title, and abstract to state the diluted Gaussian bound and document the `I = 100` counterexample to the undiluted bound.
- Included `s_2 = 0` dummy mechanisms in Proposition 2 and gave the explicit `eps -> 0+` infimum sequence in Corollary 3.
- Proved `2 kappa_1 kappa_3 - 3 kappa_2^2 >= 0` directly via exact algebraic identity and downgraded higher-order Hankel positivity for all `n` to a conjecture.
- Reconciled PDF vs. arXiv HTML equation numbering in Appendix A and clarified Table 1's polynomial-gap column header.
- Updated `check_independent_glkm.py` check `C8` to label the diluted Gaussian bound and verify the `I = 100` undiluted counterexample.

## Reproducing Checks

```bash
python3 -I -B check_independent_glkm.py
python3 -I -B verify_glkm_identities.py
python3 -I -B verify_glkm_identities.py --negative   # expected exit code 1
```

Concept DOI: https://doi.org/10.5281/zenodo.25615482
Prior published archive (v1.0.0): https://doi.org/10.5281/zenodo.25615483
Websites: https://b2agi.com/ · https://www.transoperability.com/ · https://www.transoperability.org/

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622637
