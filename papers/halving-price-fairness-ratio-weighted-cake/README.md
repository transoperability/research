# Halving the Price-of-Fairness Ratio in Weighted Cake Cutting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25850281](https://doi.org/10.5281/zenodo.25850281) · [All versions: 10.5281/zenodo.25832800](https://doi.org/10.5281/zenodo.25832800) · [Zenodo record](https://zenodo.org/records/25850281)

**Keywords:** cake cutting, price of fairness, entitlements, algorithmic game theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Celine, Koh, Suksompong, and Voudouris (arXiv:2612.44728v1 [cs.GT], to appear in AAMAS 2027), we prove five self-contained theorems that sharpen the price-of-fairness bounds, equality criteria, and computational complexity of weighted cake cutting with arbitrary positive entitlements 0 < w₁ ≤ w₂ ≤ … ≤ w_(n). First, we halve Corollary 4.4 from 3 to 3/2: PoWEF(w) ≤ (3)/(2) PoWPROP(w) for every n ≥ 2 and every w ∈ ℝ_(> 0)^(n). As L → ∞ with R/L → ρ, the Karamata-relaxation ratio approaches (1 + ρ)²/(1 + ρ + ρ²) ≤ 4/3, and at n = 90 the two-level vector w = (1⁶, M⁸⁴) (M → ∞) achieves PoWEF(w)/PoWPROP(w) → 33/26. Second, we show via a telescoping sequence that Lemma B.2 (B/3 < PoWPROP(w) ≤ PoWEF(w) < B) is asymptotically sharp on both sides, so no proof factored through B can improve 3. Third, we prove an exact necessary and sufficient condition for PoWEF(w) = PoWPROP(w): for n ≥ 3, equality holds if and only if m₁ ≥ 2 and max_(2 ≤ k ≤ m₁)L_(k) ≥ max_(k > m₁)U_(k). Fourth, while five of the six exact formulas are prefix maxima computable in O(n) real-RAM arithmetic operations, the decision problem for weighted equitability (WPoWEQ) is NP-hard via a polynomial-time reduction from PARTITION, admits strict non-prefix optima already at n = 3, and admits an O(nW)-arithmetic-operation dynamic program and an O(n²/ϵ) FPTAS. Fifth, we establish non-asymptotic bounds with sharp asymptotic constants for PoWEQ, WPoWPROP = WPoWEF, and WPoWEQ. All core algebraic identities and witnesses are checked by standalone pure-integer Python 3 and ISO C99 verifiers (with a companion Lean 4 file).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| halving-price-fairness-ratio-weighted-cake-reproduction-1.0.2.zip | 198,349 | `2e82fb5ce44ea4cb27e96385071db4319a64bae4397b87ed0bb32540f24cb1a8` | [Zenodo](https://zenodo.org/records/25850281/files/halving-price-fairness-ratio-weighted-cake-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_halving-price-fairness-ratio-weighted-cake.pdf](Jung_2026_halving-price-fairness-ratio-weighted-cake.pdf) | 169,866 | `ea1892f7acf451518c740200d2a54108430326a28435cfdf3acca6cff2bdd5ee` | [Zenodo](https://zenodo.org/records/25850281/files/Jung_2026_halving-price-fairness-ratio-weighted-cake.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `WeightedCakePof.lean`, `paper.tex`, `verify_weighted_cake_pof.c`, `verify_weighted_cake_pof.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `WeightedCakePof.lean`: `'WeightedCakePof.thm5_weqw_balanced_lower' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_weighted_cake_pof.c` (-O0, -O3): `WEIGHTED_CAKE_POF_ALL_PASS`
- `verify_weighted_cake_pof.py` (-ISB, -ISBO): `WEIGHTED_CAKE_POF_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25850281](https://doi.org/10.5281/zenodo.25850281) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25839034](https://doi.org/10.5281/zenodo.25839034) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25832801](https://doi.org/10.5281/zenodo.25832801) |

## Cite

```bibtex
@misc{jung25832800,
  author = {Jung, Henry Chan},
  title = {Halving the Price-of-Fairness Ratio in Weighted Cake Cutting},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25850281}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
