# Damping detuning, shifted PPT–positivity balance, and hybrid dominance in generalized amplitude-damping capacity bounds

**Version:** 1.0.0 (15 December 2026)  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))  
**Parent Concept DOI:** [10.5281/zenodo.24736977](https://doi.org/10.5281/zenodo.24736977) (v1.0.1: [10.5281/zenodo.24980961](https://doi.org/10.5281/zenodo.24980961))

## Overview

This package contains the manuscript and deterministic pure-Python exact rational interval-arithmetic verifier for three structural results on two-way assisted capacity upper bounds of qubit generalized amplitude-damping (GAD) channels $\mathcal{G}_{\gamma,q}$:

1. **Theorem 1 (Universal Damping-Detuning Advantage):** Across the entire nontrivial high-damping regime $\gamma \in (\gamma_c, 1)$, $0 < q < r_c(\gamma)$, detuning $\gamma_1 < \gamma$ in the Pauli-free family ($w_P = 0$) strictly beats Pirandola's fixed-damping bound $U_{\mathrm{mix}}(\gamma,q)$.
2. **Theorem 2 (Generalized Shifted Balance-Line Dilution):** For arbitrary $w_1 \ge 0$, bit-flip dilution along $p - t \ge 1 - \gamma - w_1(1-\gamma_1)$ keeps $c_* = \sqrt{a_r d_r}$ constant while strictly decreasing $U_{\mathrm{cvx}}$.
3. **Proposition 1 (Hybrid Dominance Above $\gamma_{\mathcal{P}}(q)$):** Strictly above the pure-Pauli feasibility threshold $\gamma_{\mathcal{P}}(q)$, hybrid $(w_1 > 0, w_P > 0)$ mixtures on the shifted balance line strictly beat every $w_1 = 0$ mixture (certified by an adaptive 2D rational box cover) and all three published benchmarks $U_\star(\gamma,q)$.

## Verification Replay

```bash
sha256sum -c SHA256SUMS
/usr/bin/python3 -I -B evidence/verify.py
/usr/bin/python3 -I -B -O evidence/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25311842
