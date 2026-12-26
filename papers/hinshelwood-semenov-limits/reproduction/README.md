# Exact-Arithmetic Verification Package: Hinshelwood-Semenov Branched-Chain Bounds

This package provides deterministic, exact-rational (`fractions.Fraction`, zero floating-point operations) verification for the four theorems in `paper/main.pdf`:

1. **Gate 1 (Theorem 1):** Subcritical geometric radical amplification ($n_{\mathrm{ss}}/n_{\mathrm{unbranched}} = 1/(1-\alpha)$) and supercritical pole inversion.
2. **Gates 2–3 (Theorem 2):** Quadratic explosion peninsula criterion ($H = k_b^2/(k_t k_w) > 1$), Vieta invariants, dual naive-limit bias ($P_2^{\mathrm{approx}}-P_2 = P_1$, $P_1-P_1^{\mathrm{approx}} = P_1^2/(P_1+P_2)$), tangent tip ($H=1$), and sub-tip regime ($H<1$).
3. **Gates 4–5 (Theorem 3):** Diffusion-controlled cubic peninsula tip threshold ($H_{\mathrm{diff}} = 32k_b^3/(27k_t^2 k_w) > 1$), tangent factorization at $H_{\mathrm{diff}}=1$, and preserved upper-limit bias.
4. **Gates 6–8 (Theorem 4 & Consistency):** Riccati-Semenov quadratic-termination finite ceiling ($\max(n_0, n_r) < n_{\mathrm{eq}} < n_0 + n_r$) and degenerate-branching QSSA overestimation ($\lambda_{\mathrm{QSSA}} - \lambda_+ = \lambda_+(\lambda_+ + k_m)/g > 0$).

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_bounds.py | diff -u expected.txt -
python3 -I -B -O verify_bounds.py | diff -u expected.txt -
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141067
