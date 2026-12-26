# Exact Mod-243 Closed Form, Universal Middle-Term Vanishing, and Exact Excess-4 Valuation Law in the Odd-Cycle Luce-Mixture Laurent Tower

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
- **Web:** `transoperability.com` · `transoperability.org`
- **Version:** `1.0.0` (19 December 2026)
- **Prior Literature:** Elchin Suleymanov (2026), *Generic identifiability of mixtures of Luce models on odd cycles*, `arXiv:2612.24954v1` (`https://arxiv.org/abs/2612.24954v1`).

## Summary

Lifting the odd-cycle Luce-mixture Laurent tower to modulus `243` via `S_5 = 7595/16`:

- **Theorem 1:** `y(sigma)^2 == 1 + sigma/2 + 54*sigma^2 + 108*sigma^3 + 108*sigma^4 + 81*sigma^5 (mod 243)` and `delta_tilde(sigma) == (sigma^2 + 2*sigma^3 + 2*sigma^4 + 6*sigma^5) * gamma(sigma)^(-1) (mod 9)` with `a_k = (-1)^k * 8^(-k) * binom(2k, k) == binom(2k, k) (mod 9)` for all `k >= 0`.
- **Theorem 2:** `delta_tilde_{3m+1} == 3*(2m - 1)*b_{m-1} (mod 9)` for every `m >= 1`, vanishing identically whenever `m != 1 (mod 3)`, so `y_{3m+1} == gamma_{3m+1} (mod 243)`.
- **Corollary 3:** For every excess-4 block `m = 243*q' + 41` (`q' in {0,1}_3^*`), `(v_3(y_{3m}), v_3(y_{3m+1}), v_3(y_{3m+2})) = (3, 4, 3)` *exactly*, with `y_{3m+1} == 81*b_{m-1} (mod 243)`; for every `t >= 5` block, `(3, >=5, 3)`.

## Reproduction

```bash
python3 verification/verify_mod243_exc4.py
```

Expected: `rc=0`, `stderr=0B`, `CHECKS_PASSED: 166/166`, stdout SHA-256 `ca6b9b78e10e864823c910ed286b4542069f61aa3aef0da79dc041aff982edca`.

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25405837
