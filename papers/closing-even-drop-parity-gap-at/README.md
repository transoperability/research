# Sharp Even Symmetry Drops for Numerical Semigroups at Apéry Height Five

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-28 · Preprint · 20 pages

[Version DOI: 10.5281/zenodo.25711814](https://doi.org/10.5281/zenodo.25711814) · [All versions: 10.5281/zenodo.25621307](https://doi.org/10.5281/zenodo.25621307) · [Zenodo record](https://zenodo.org/records/25711814)

**Keywords:** numerical semigroups, Apéry set, Kunz height vector, Cohen-Macaulay type, embedding dimension, symmetry drop, Sidon sets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When the Apéry modulus m of a numerical semigroup S is a minimal generator strictly larger than its multiplicity μ(S), the ratio μ(S)/m can be made arbitrarily small while preserving the universal symmetry-drop ceiling T^(*)(d) on the type–dimension excess t(S) − e(S). A recent height-5 block-lifting construction at modulus m = kμ + 2 and center C^(*) = 6m realized T^(*)(d) with zero gap for every odd drop d ≥ 5, but left a persistent gap-1 residual t(S) − e(S) = T^(*)(d) − 1 for every even drop d ≥ 6 due to the doubling obstruction 2(m/2) = m ≡ 0 (mod m) at the fixed point of r ↦ m − r. It remained open whether this −1 residual reflects an intrinsic parity obstruction for μ(S) < m/2, and whether the low drops d ∈ {2, 3, 4} also admit zero-gap realizations at arbitrarily small multiplicity ratios. We resolve the even-drop parity question for every even d ≥ 6 and settle both low drops d = 3 and d = 2 by elementary four-generator constructions, leaving d = 4 as the sole remaining case. First, we identify a Kunz barrier at the center C^(*) = 6m − 1: if w₀ + w_(m − 1) = C^(*) (that is, H(m − 1) = 5), then no two residues x, v with x + v = m − 1 can both have height 1. Shifting the modulus to m = kμ + 3 (odd k ≥ 1, odd μ, hence even m) at center C^(*) = 6m − 1 with boundary-zero height H(m − 1) = 0 simultaneously clears this barrier, eliminates all fixed points of r ↦ m − 1 − r, and produces an explicit height-5 family 𝒵₅^(even)(k, B_(q), K) achieving d = 2q + 2 ≥ 6, exact zero-gap excess t(S) − e(S) = T^(*)(d) = 2q² − 1, μ(S)/m < 1/k, exact k-block invariance of (e(S), t(S)) for all odd k ≥ 3, and infinite K-lifting. Second, we prove in closed form that the four-generator height-2 family S₃(k) = ⟨9, 12, 9k − 2, 9k + 1⟩ (k ≥ 2) at m = 9k + 1 ∈ MinGen (S₃(k)) achieves d = 3, e(S) = 4, t(S) = 5, t(S) − e(S) = 1 = T^(*)(3), and μ(S)/m = 9/(9k + 1) < 1/k, while the four-generator height-1 family S₂(k) = ⟨7, 11 + 14k, 13 + 21k, 30 + 56k⟩ (k ≥ 0) at m = 30 + 56k ∈ MinGen (S₂(k)) achieves d = 2, e(S) = t(S) = 4, t(S) − e(S) = 0 = T^(*)(2), and μ(S)/m = 7/(30 + 56k) → 0. Together with earlier odd-drop and d ∈ {0, 1} families, this establishes the exact identity T_(max)^(mingen, ≤ α)(d) = T^(*)(d) at uniform Apéry height at most 5 for every d ∈ ℕ {4} and every α ∈ (0, 1), leaving d = 4 as the sole remaining case.

Open question. The sole remaining drop d = 4 under μ(S)/m ≤ α. Corollary (in the paper) settles T_(max)^(mingen, ≤ α)(d) = T^(*)(d) for every d ∈ ℕ {4}, leaving only d = 4 (T^(*)(4) = 2). At q = 1, the quadratic formula 2q² − 1 = 1 equals T^(*)(4) − 1, so the boundary-zero height-5 mechanism does not reach T^(*)(4) = 2. Does a zero-gap family with m ∈ MinGen (S) and μ(S)/m ≤ α exist at d = 4 (analogous to S₂(k) and S₃(k)), or is there a genuine small-ratio obstruction at d = 4?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_closing-even-drop-parity-gap-at.pdf |  | `b9233421a80176b165952abe4410ec193823001a12c564380f176341dd673665` | [Zenodo](https://zenodo.org/records/25711814/files/Jung_2026_closing-even-drop-parity-gap-at.pdf?download=1) |
| closing-even-drop-parity-gap-at-reproduction-1.0.3.zip |  | `6e8355fbee7c45080bd956b45b14c66d227a85ddaf14c5b932347e203699f3ff` | [Zenodo](https://zenodo.org/records/25711814/files/closing-even-drop-parity-gap-at-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `evenzero_1.0.0.tex`, `make_fig_evenzero.py`, `verify_evenzero.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_evenzero.py` (-ISB, -ISBO): `SMOKE SUMMARY: 10 checks, OVERALL: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25711814](https://doi.org/10.5281/zenodo.25711814) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25705512](https://doi.org/10.5281/zenodo.25705512) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25655204](https://doi.org/10.5281/zenodo.25655204) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621308](https://doi.org/10.5281/zenodo.25621308) |

## Cite

```bibtex
@misc{jung25621307,
  author = {Jung, Henry Chan},
  title = {Sharp Even Symmetry Drops for Numerical Semigroups at Apéry Height Five},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25711814}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
