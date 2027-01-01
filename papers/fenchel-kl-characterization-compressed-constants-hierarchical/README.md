# Fenchel-KL Characterization and Compressed Constants for Hierarchical Congestion Approximation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25832879](https://doi.org/10.5281/zenodo.25832879) · [All versions: 10.5281/zenodo.25832878](https://doi.org/10.5281/zenodo.25832878) · [Zenodo record](https://zenodo.org/records/25832879)

**Keywords:** hierarchical congestion approximation, tree cut sparsifier, Fenchel-KL duality, Tsallis potential, B2AGI, Transoperability, Theory of Transoperability, ToT, Fenchel--KL duality

## Abstract

We establish five structural, algebraic, and algorithmic results sharpening the potential-driven hierarchical congestion approximation analysis of Henzinger, Münk, Räcke, and Zheng (arXiv:2612.46973v1). Throughout, q:= 1000q̄ denotes the scaled sparsest-cut oracle parameter from their Theorem 2. First, we prove that the binary drop of P(x, η) = ηln (1 + x/η) equals η d_(KL)(η₁/η ∥ (η₁ + x₁)/(η + x)), whose Fenchel–Legendre dual yields the exact Pareto frontier A ≤ 1 − e^(−B) (improving (1/2, 1) to (1 − e⁻¹, 1) and (1/2, ln 2)), and we prove that any 1-homogeneous concave potential supporting the drop inequality satisfies f(t) ≥ cln (1 + t). Second, the homogeneous Tsallis family _γ(x,)=(1)/(γ)(^1-γ(+x)^γ-) yields completely logarithm-free proofs of O(qlog₂n) quality at γ = 1/2 (357.37 qlog₂n) and γ = 1/3 (325.34 qlog₂n). Third, concave-tangent feedback decoupling removes the feedback denominator, halves the threshold κ_(r) from 24 to 12, restores an omitted factor of 1/2 in Property A1, and compresses the explicit constant from 8736/17 ≈ 513.88 qlog₂n to 241.33 qlog₂n (exact rational certificate 8032/31 ≈ 259.10 qlog₂n). Fourth, we document a notation typo in Claim 1, identify a conditional empty-set specification guard in SPLITCLUSTER, and sharpen the boundary shrinkage factor from 1 − τ/2 to 1 − (1 − 2/κ_(r))τ. Fifth, we prove tightness of the generalized θ-rule, extend the border-routability bound to general congestion c_(br), and prove under the dominating-cut definition that unweighted simple cycles C_(n) have exact optimal quality 1 (n = 3) and 2 (n ≥ 4).

Open question. Closing the gap to almost-linear O(log n). Computing a single tree cut sparsifier of quality O(log n) in deterministic polynomial or almost-linear Õ(m) time remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_fenchel-kl-characterization-compressed-constants-hierarchical.pdf |  | `c5b2132535dd4e9be23befe94b0fdd30d644ac55c73b3824bf197a9f8821b476` | [Zenodo](https://zenodo.org/records/25832879/files/Jung_2026_fenchel-kl-characterization-compressed-constants-hierarchical.pdf?download=1) |
| fenchel-kl-characterization-compressed-constants-hierarchical-reproduction-1.0.0.zip |  | `62c040119f6dcd2ea71f7ed3c1a5b3e0102d6c6f9a667b0f7d721d6509764402` | [Zenodo](https://zenodo.org/records/25832879/files/fenchel-kl-characterization-compressed-constants-hierarchical-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_hierarchical_congestion.py` (-ISB, -ISBO): `PASS_ALL=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25832879](https://doi.org/10.5281/zenodo.25832879) |

## Cite

```bibtex
@misc{jung25832878,
  author = {Jung, Henry Chan},
  title = {Fenchel-KL Characterization and Compressed Constants for Hierarchical Congestion Approximation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25832879}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
