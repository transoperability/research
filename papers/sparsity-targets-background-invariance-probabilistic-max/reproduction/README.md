# Sparsity Targets and Background Invariance in Probabilistic Max-Pooling (1.0.2)

**Author:** Henry Chan Jung (`0009-0007-6512-3326`)  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Concept DOI:** `doi:10.5281/zenodo.25526163`  
**Previous version (v1.0.1):** `doi:10.5281/zenodo.25550573`  

## Contents
- `main.pdf` — Complete 6-page A4 manuscript
- `main.tex` — LaTeX source
- `fig1_maxpool.png` — Figure 1 (detection probability crossover and feasibility boundary)
- `verify_maxpool_invariance.py` — Standalone pure-stdlib exact rational verifier (`fractions.Fraction`, `itertools`, `sys`; 0 `assert`, 0 `float`, read and print only; upgraded with general $w_0$, explicit $\beta=2$ weights, general integer $\beta\in\{2,3,4\}$ crossover checks, and deterministic negative controls)
- `CITATION.cff` — Citation metadata (`type: article`, placeholder DOI `10.5281/zenodo.25577807`)
- `CHANGELOG.md` — Version history
- `SHA256SUMS` — SHA-256 manifest

## Reproduction
```bash
python3 -I -B verify_maxpool_invariance.py
python3 -I -B -O verify_maxpool_invariance.py
python3 -I -B verify_maxpool_invariance.py --negative
```

Expected output (byte-identical in `-I -B` and `-I -B -O`, stdout SHA-256 `fb6cd3a4d97c8be24447da406b0635c3ecc7c21f8e0d0bab5db0a9487b9337de`):
`MAXPOOL_INVARIANCE_PASS checks=6/6 enum_m4=5/16_Z18_Zind576 enum_m9=10/512_Z47/2 det_m9_w0=1_Ppool=9/10 det_m16_denom=-3/5 det_m25_denom=-3/2 loss_m25_W10_unit=48/413 loss_m25_W10_zero=48/77 loss_m9_gen=432/4465 odds_ratio=2/5 b2_unit_m25_W10=100/149 b2_zero_m25_W10=4/5 b2_cross_m25=49/25 neg_ctrl=2/2`

Expected negative-control output (`--negative`, exit code 1):
`MAXPOOL_NEGATIVE_CONTROL_DETECTED z_enum=18 z_bad=21/4`

Verifier SHA-256: `22ed8516a7385cb5b98a522e7ad424a51143a06092a2838a0113b5dfce841953`

Post-release review update (1.0.2): scoped the sparsity boundary to common/block-average detector targets (adding Lee et al. context), restricted $\beta$-background invariance to $w_0=1$ with trade-offs, generalised Theorem 3(2) to arbitrary $\beta>1$, unified Theorem 2 for all $w_0\ge 0$, added deterministic negative controls in `verify_maxpool_invariance.py`, and aligned Page 1 URLs.

Paper and reproduction archive (placeholder until minting): https://doi.org/10.5281/zenodo.25577807

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25577807
