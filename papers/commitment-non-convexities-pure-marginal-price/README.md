# Commitment Non-Convexities, Pure-Marginal Price Regressivity, and Make-Whole Equivalence in a Stylized Cost-Based Pool

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25290587](https://doi.org/10.5281/zenodo.25290587) · [All versions: 10.5281/zenodo.25290586](https://doi.org/10.5281/zenodo.25290586) · [Zenodo record](https://zenodo.org/records/25290587)

**Keywords:** Unit commitment, Price regressivity, Make-whole payments, Convex-hull pricing, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior analysis of stylized single-node cost-based pools (doi:10.5281/zenodo.25078997) proved that under zero minimum-output limits (q_(i)^(min) = 0) and zero fixed commitment costs (F_(i) = 0), pure marginal pricing (a_(i) ≡ 0) and order-aligned uplifted pricing are globally monotone in demand, so upward price reversal under demand reduction (price regressivity) requires an uplift-induced mismatch between dispatch and settlement order. We lift both convexity assumptions by introducing positive minimum-output floors q_(i)^(min) ≥ 0 and fixed commitment costs F_(i) ≥ 0 under exact total-cost-minimizing unit commitment (UC). We prove four exact results: (i) even under pure marginal pricing (a_(i) ≡ 0), demand reduction causes strict upward price reversal (p_(pure)(D_(lo)) > p_(pure)(D_(hi))) via two distinct mechanisms—fixed-cost commitment switching (F_(j) − F_(k) > (c_(k) − c_(j))q_(res)(D_(lo))) and minimum-output floor exclusion (D_(lo) < Q_(< j)^(min) + q_(j)^(min)); (ii) replacing uplifted uniform pricing (Regime U, p_(U) = c_(m) + F_(m)/q_(m)) with pure marginal pricing plus targeted make-whole side-payments (Regime M) eliminates excess inframarginal rent transfer equal to Δ E_U-M = (s_B)/(1-s_B) F_m for baseload share s_(B); (iii) convex-hull pricing p_(CH)(D) restores global demand monotonicity for all F_(i) ≥ 0 and q_(i)^(min) ≥ 0, at the exact cost of a duality-gap make-whole payment; and (iv) we establish a tight Global Monotonicity Dichotomy verified by an exact pure-rational, AST 5-ZERO dual-mode Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| commitment-non-convexities-pure-marginal-price-reproduction-1.0.0.zip |  | `3ffec6b9d13753496422788e27509e759ea17718fc075eba641d6927c47ad844` | [Zenodo](https://zenodo.org/records/25290587/files/commitment-non-convexities-pure-marginal-price-reproduction-1.0.0.zip?download=1) |
| Jung_2026_commitment-non-convexities-pure-marginal-price.pdf |  | `f0c4f765036733ed5505cf1146ad4fdabf3ee832f01a6062376c161160849c07` | [Zenodo](https://zenodo.org/records/25290587/files/Jung_2026_commitment-non-convexities-pure-marginal-price.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `SOURCES.md`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SELF_25063508_H1_PASS exA_jump=4/5 exA_exp_jump=31/113 exB_p_hi=50 exB_p_lo=90 exC_delta_um=1550 exD_p_ch=1400/19 exD_ga`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25290587](https://doi.org/10.5281/zenodo.25290587) |

## Cite

```bibtex
@misc{jung25290586,
  author = {Jung, Henry Chan},
  title = {Commitment Non-Convexities, Pure-Marginal Price Regressivity, and Make-Whole Equivalence in a Stylized Cost-Based Pool},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25290587}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
