# Strict Refutation of 1/d Attainability in Minimal-Ancilla Linear-Optical Qudit Fusion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25830410](https://doi.org/10.5281/zenodo.25830410) · [All versions: 10.5281/zenodo.25821314](https://doi.org/10.5281/zenodo.25821314) · [Zenodo record](https://zenodo.org/records/25830410)

**Keywords:** linear-optical qudit fusion, minimal ancillas, Cauchy-Binet inequality, spectral-trace cancellation, Fock ancilla, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We strictly refute the attainability of the P_(succ) ≤ P_(fusion + EDC) ≤ 1/d upper bound of Gözde Üstün and Michael J. Gullans (arXiv:2612.43102v1 [quant-ph], 27 December 2026) within their exact passive linear-optical, (d − 2)-photon ancilla, photon-number-resolving detection, and local extra-dimensional correction (EDC) model (End Matter Eq. 1208 of, excluding adaptive feedforward or additional ancillas). First, separating both input photons A and B from the (d − 2)-photon ancilla yields the symmetric zero-diagonal factorization C_(S) = X_(S)^(T)M_(S)Y_(S) and a Cauchy–Binet–Hölder master bound ∑_(|S| = d)σ_(min)(C_(S))² ≤ (∑_(|S| = d)|det (M_(S))|^(2/(d − 2)))^((d − 2)/d). Second, for d = 3 and any 1-photon ancilla on m modes (physically m ≥ 7), Maclaurin’s inequality gives P_fusion+EDC≤ (1)/(3)(2(m-1)(m-2)/(3m^2))^1/3 < 2^1/3/3^4/3 ≈ 0.291193 < 1/3. Third, for d = 4 and any (possibly entangled) 2-photon ancilla (algebraically m ≥ 4; m = 9 for single-mode ancillas, m ≥ 10 for 2-mode ancillas), a complex spectral-gap identity coupled to the quartic Hermitian trace Tr ((ÃÃ^(†))²) yields P_fusion+EDC≤ (1)/(4)√(5/6 - 5/(3m)) < (1)/(4)√(5/6) ≈ 0.228218 < 1/4. Fourth, for every d ≥ 3 and any single-mode Fock ancilla |(d − 2)₀⟩, we obtain a strict closed-form upper bound B_(Fock)(d)/d < 1/d (the m → ∞ supremum; finite m is strictly smaller) with asymptotic ratio B_(Fock)(d) → 1/e² as d → ∞ in the regime m ≫ d² (e² ≈ 7.389× sharpening of the coefficient). No prior refutation of 1/d attainability in this (d − 2)-photon model was found in a limited search of Hexagon and Zenodo.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| strict-refutation-1-d-attainability-minimal-reproduction-1.0.1.zip |  | `a974fa03cd5adc36dafb1296c5c8bda84d21aafe54acb6b0cf5b091a946ffaba` | [Zenodo](https://zenodo.org/records/25830410/files/strict-refutation-1-d-attainability-minimal-reproduction-1.0.1.zip?download=1) |
| Jung_2026_strict-refutation-1-d-attainability-minimal.pdf |  | `6d03a13febd4ee52263386cb757b943eda408abc360fce5956ef075a9919a1b2` | [Zenodo](https://zenodo.org/records/25830410/files/Jung_2026_strict-refutation-1-d-attainability-minimal.pdf?download=1) |

## Machine check before release

- `verify_qudit_fusion_sharp_limits.py` (-ISB, -ISBO): `QUDIT_FUSION_SHARP_LIMITS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830410](https://doi.org/10.5281/zenodo.25830410) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821315](https://doi.org/10.5281/zenodo.25821315) |

## Cite

```bibtex
@misc{jung25821314,
  author = {Jung, Henry Chan},
  title = {Strict Refutation of 1/d Attainability in Minimal-Ancilla Linear-Optical Qudit Fusion},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830410}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
