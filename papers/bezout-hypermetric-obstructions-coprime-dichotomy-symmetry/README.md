# Bezout Hypermetric Obstructions and the Coprime Dichotomy for Symmetry Breaking in Diagonally Scaled Cut Cones

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25404583](https://doi.org/10.5281/zenodo.25404583) · [All versions: 10.5281/zenodo.25404582](https://doi.org/10.5281/zenodo.25404582) · [Zenodo record](https://zenodo.org/records/25404583)

**Keywords:** Lorentzian matrices, cut cone, diagonal congruence, symmetry breaking, Bezout identity, hypermetric inequalities, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let M_(p, q)(a, b) (p ≥ q ≥ 2, a, b > 0) be the S_(p) × S_(q)-invariant zero-diagonal symmetric matrix with intra-block entries a (on p vertices) and b (on q vertices) and unit cross-block entries. Membership in the Lorentzian cone Lor_(p + q)⁺ is characterized by ab ≤ u_Lor(p,q):= (pq)/((p-1)(q-1)). When restricting positive diagonal congruences M_(p, q)(a, b) = DCD (C ∈ CUT_(p + q)) to S_(p) × S_(q)-symmetric matrices D = diag(1, …, 1, t, …, t), we prove an exact arithmetic dichotomy: the symmetry-preserving threshold u_(sym)(p, q) equals u_(Lor)(p, q) if and only if gcd (p, q) > 1. Whenever gcd (p, q) = 1, a strict symmetry-breaking gap occurs, and we determine its exact closed form from the unique minimal positive Bézout pair pk₁ − qk₂ = 1: u_sym(p,q) = u_Lor(p,q)(1 - 1D_p,q^2), D_p,q:= k_1(p - k_2) + k_2(q - k_1).Necessity is proved in three lines without calculus by combining the two minimal Bézout hypermetric inequalities with exact positive weights and applying AM–GM; sufficiency is attained by a two-type symmetric cut decomposition using T_((k₂, k₁)) and the bipartite cut δ(A). Specializing recovers the odd-p parity gap for q = 2, yieldsu_{sym}(q+1,q) = {4q(q+1)}{(2q-1)^2}for consecutive coprime blocks, and gives the Fibonacci identity D_(F_(n + 1), F_(n)) = 2F_(n − 1)² − (−1)^(n) with exponentially decaying relative gaps Θ(ϕ^(−4n)). Finally, on the Lorentzian boundaryab = {q+1}{q-1} of the consecutive coprime family M_(q + 1, q)(a, b), breaking the symmetry of a single vertex in the smaller block yields an explicit single-orbit (q² − 1)-cut realization in CUT_(2q + 1). All identities and decompositions are independently certified in pure rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bezout-hypermetric-obstructions-coprime-dichotomy-symmetry-reproduction-1.0.0.zip | 119,338 | `9fe9449f46319c5130875dbfe591a07ba44602d918d2ce82218cf7f1942f8a86` | [Zenodo](https://zenodo.org/records/25404583/files/bezout-hypermetric-obstructions-coprime-dichotomy-symmetry-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_bezout-hypermetric-obstructions-coprime-dichotomy-symmetry.pdf](Jung_2026_bezout-hypermetric-obstructions-coprime-dichotomy-symmetry.pdf) | 109,458 | `056e9c4ab0c88dcf79c9c392a7243dfabfc020926b7205ec9835baa29c00023a` | [Zenodo](https://zenodo.org/records/25404583/files/Jung_2026_bezout-hypermetric-obstructions-coprime-dichotomy-symmetry.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `coprime-lorentzian-dcut.tex`, `verify_coprime_dcut.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_coprime_dcut.py` (-ISB, -ISBO): `VERIFICATION_SHA256=d32f1a7171c8ef4a46c61997403943036964101dcaf7863f1b5c3ea1ff854c98`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404583](https://doi.org/10.5281/zenodo.25404583) |

## Cite

```bibtex
@misc{jung25404582,
  author = {Jung, Henry Chan},
  title = {Bezout Hypermetric Obstructions and the Coprime Dichotomy for Symmetry Breaking in Diagonally Scaled Cut Cones},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404583}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
