# Instance-Dependent Rate Classification and Split-Atom Constants for First-Price Auctions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25820360](https://doi.org/10.5281/zenodo.25820360) · [All versions: 10.5281/zenodo.25820359](https://doi.org/10.5281/zenodo.25820359) · [Zenodo record](https://zenodo.org/records/25820360)

**Keywords:** first-price auctions, correlated equilibrium, revenue loss, split-atom equilibrium, discrete conservation law, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Siddharth Agrawal’s study of approximate correlated equilibria in first-price auctions (arXiv:2612.32572v2), we resolve the asymptotic rate-order dependence on the full valuation profile v₁ ≥ v₂ ≥ … ≥ v_(n) ≥ 0 (v₂ > 0). First, when v₁ > v₂ = … = v_(m) ≥ v_(m + 1), an exact discrete conservation law yields a finite-k bound of order O(1/k) + C_(m)εln⁺(v₂/(C_(m)ε)) + O(ε) with C_m(v_1,v_2)=(1+(v_2)/((m-1)v_1))((v_1)/(v_1-v_2))^1/(m-1) (). Second, a split-atom independent product ε-NE matches this continuum ε-CE leading constant as ε → 0⁺ with kε → ∞, strictly separating from single-atom products (). Third, in the continuum regime, worst-case ε-CE revenue loss obeys the rate-order dichotomy Θ_(v)(εln (1/ε)) for top-value multiplicity t = 1 and Θ_(v)(ε^((t − 1)/t)) for t ≥ 2 (). Fourth, for t ≥ 2, lower-valued bidders with v_j≤(t-1)/(t)v_2 leave the exact leading constant unchanged, while for t = 2 a zero-loss junction at b = v₃ improves the upper bound strictly past v₃/v₂ = 3/5 (). No stronger all-profile rate classification or matching split-atom constant was found in a limited search.

Open question. For strict heterogeneity v₁ > v₂ > v₃ > 0, Theorems (in the paper) and (in the paper) bracket the εln (1/ε) leading constant between C₂(v₁ − v₃, v₂ − v₃) and C₂(v₁, v₂); what is the exact constant?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| instance-dependent-rate-classification-split-atom-reproduction-1.0.0.zip |  | `5728b7b7d89e39894bcdfc3a9341e487dd2eec73d64062001724ae1fc5c69b7a` | [Zenodo](https://zenodo.org/records/25820360/files/instance-dependent-rate-classification-split-atom-reproduction-1.0.0.zip?download=1) |
| Jung_2026_instance-dependent-rate-classification-split-atom.pdf |  | `1e4e250d0cde0a68957ba2a17d4815ab8a7358f999c3a5f8d2b80b48b251ae44` | [Zenodo](https://zenodo.org/records/25820360/files/Jung_2026_instance-dependent-rate-classification-split-atom.pdf?download=1) |

## Machine check before release

- `verify_fpa_instance_rates.py` (-ISB, -ISBO): `VERDICT=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820360](https://doi.org/10.5281/zenodo.25820360) |

## Cite

```bibtex
@misc{jung25820359,
  author = {Jung, Henry Chan},
  title = {Instance-Dependent Rate Classification and Split-Atom Constants for First-Price Auctions},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820360}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
