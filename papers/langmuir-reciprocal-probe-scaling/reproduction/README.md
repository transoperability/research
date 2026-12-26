# All-h Langmuir Hankel-Vandermonde Deconvolution & Mean-Anchored 2-Probe Scaling (v1.0.0)

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326) · B2AGI · TRANSOPERABILITY

- **Manuscript:** `Jung_2026_all-h-langmuir-hankel-vandermonde-deconvolution_1.0.0.tex` / `.pdf`
- **Verifier:** `verification/verify_all_h_langmuir_deconvolution.py`

## Scope
- Establishes universal all-$h$ ($h \ge 2$) Hankel-Vandermonde rational deconvolution, the quartic Vandermonde Jacobian (weight-independent optimal probe positions), joint reciprocal duality ($-2 - (m - 1) + 2h = 0$ leaving $(\prod x_i)^{2m}$), palindromic center-probe stationarity, the exact global finite-difference perturbation identity, and multiplicity-$r$ coalescence collapse.
- Integrates the $h=2$ specialization: closed-form 3-probe D-optimal triple $(1/\rho^*, 1, \rho^*)$ and the 2-probe mean-anchored reciprocal scaling law $\tilde{\Psi}_{2,\mathrm{2pt}}(1/s_2, 1/s_1; \alpha) = \frac{1}{s_1 s_2}\tilde{\Psi}_{2,\mathrm{2pt}}(s_1, s_2; \alpha)$ (verified at non-unit products such as $(1/2, 4)$).
- Strictly distinguishes deterministic rational deconvolution from coalescing Fisher-information E/A-optimal design and bounded-window / shot-noise variance regimes.

## Verification
```bash
python3 -I -B verification/verify_all_h_langmuir_deconvolution.py
python3 -I -B -O verification/verify_all_h_langmuir_deconvolution.py
```
Expected output: `PASS 14 of 14` with zero diff between `-B` and `-B -O`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25161711
