# Global Pentagonal Projection Bounds: Exact-Two Rigidity for Flat Bodies and the Golden-Ratio Barrier for Three-Dimensional Bodies

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** 0009-0007-6512-3326  
**Version:** 1.0.2  
**DOI:** https://doi.org/10.5281/zenodo.25546515  
**Previous version:** https://doi.org/10.5281/zenodo.25510289

## Summary of Version 1.0.2

Following post-release review of Version 1.0.1, Version 1.0.2 corrects five mathematical and proof-detail items, adds two clarifications, and extends the pure-rational verifier:

- **Open Question 3 & Verifier (`CHECK_5_DIM5_EXCEEDS_PHI`):** Replaced the false suggestion that 5-dimensional parallelotopes satisfy the golden-ratio ceiling with the explicit counterexample $Z = B^{-1}[-1,1]^5$ attaining $\min_i T_i(Z) = 277732122/152381371 > 1.822 > \varphi$, certified in pure `Fraction` arithmetic.
- **Introduction & Theorem 2.2:** Corrected the $\dim K = 3$ equality characterization so that coordinate rescalings of the regular-pentagon 2-plane $V^\perp$ allow nonzero real factors of either sign.
- **Proof of Theorem 4.2(2):** Corrected the 5-cycle diagonal cut-sum formula to $w_{i+2} + w_{i+3}$ (circulant offsets $\pm 2 \pmod 5$, eigenvalues $2\cos\frac{4\pi r}{5} \ne 0$) and corrected the vertex-count $r$-value case list across $(1/4, 2/3)$ ($r=3$), $(3/2, 4)$ ($r=1$), and $(2/3, 3/2)$ ($r=2$).
- **Proof of Theorem 5.1(2):** Normalized the Blaschke summands to $L = (3/23)^{1/3} K_0$ and $L' = (3/46)^{1/3} K_0'$ so that $P(L) = C_5(2)$ and $P(L') = C_5(1/2)$ before forming $(1-\lambda)S_{L'} + \lambda S_L$.
- **Clarifications:** Clarified that $\varphi^2$ is the Lorentzian-cone ceiling along the cyclic ray $C_5(T)$ (not a dimension tier of $K$), that the $\dim K = 3$ surface area measure has total mass $2\operatorname{vol}_3(K)$ ($\operatorname{vol}_3(K)$ at each unit normal), and that the interior of $\mathcal{L}_5^{++}$ is relative to the hollow symmetric slice.

## Contents

- `main.pdf` — Compiled manuscript (US Letter, 14 pages).
- `main.tex` — Complete LaTeX source.
- `scripts/verify_pentagonal_global_bounds.py` — Pure-rational (`fractions.Fraction`) verifier (Python 3.9+ / 3.12+, standard library only).
- `RUN_RECORD.txt` — Reproducible dual-mode verification and PDF metadata log.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS.txt` — SHA-256 checksums for all bundle files.

## Reproducing the Exact Verification

```bash
python3 -I -S -B -W error scripts/verify_pentagonal_global_bounds.py
python3 -I -S -B -O -W error scripts/verify_pentagonal_global_bounds.py
python3 -I -S -B -W error scripts/verify_pentagonal_global_bounds.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25546515
