# Dichromatic Decycling Ceilings, the Half-Rate Linear Corridor, and Exact Linear Collapse of Tournaments for Asymmetric-Kernel Non-Contingency

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25313715](https://doi.org/10.5281/zenodo.25313715) · [All versions: 10.5281/zenodo.25313714](https://doi.org/10.5281/zenodo.25313714) · [Zenodo record](https://zenodo.org/records/25313715)

**Keywords:** non-contingency logic, oriented graphs, dichromatic number, feedback vertex set, tournaments, fixed-point capacity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a finite oriented graph (W, A) on n = |W| vertices, the modal non-contingency operator 𝒟_(A)(S) = {w ∈ W: A(w) ⊆ S or A(w) ⊆ W S} has fixed-point family Fix (A) = {S ⊆ W: 𝒟_(A)(S) = S}. Prior feedback-vertex-set analysis established the universal decycling ceiling |Fix (A)| ≤ 2^(τ(A)) and the elementary sub-unitary bound |Fix(A)| ≤ 2^ (2Δ - 1)/(2Δ + 1) n for maximum out-degree Δ, leaving open whether the linear (Δ ≤ 2) capacity corridor [3/7, 3/5] can be sharpened to 1/2 and whether dense high-out-degree kernels can approach rate 1. We resolve both questions in two complementary regimes. First, we prove that every finite oriented graph (W, A) with maximum out-degree Δ⁺(A) ≤ Δ (Δ ≥ 2) has dichromatic number χ⃗(A) ≤ Δ: any minimal (Δ + 1)-dicritical counterexample must be Δ-regular (d⁺(v) = d⁻(v) = Δ for all v), and asymmetry forbids the bidirected obstructions of the Directed Brooks’ Theorem. Consequently, α_(acyc)(A) ≥ ⌈n/Δ⌉, (A) ≤ (Δ - 1)/(Δ) n, and |Fix(A)| ≤ 2^ (Δ - 1)/(Δ) n, strictly improving the prior ceiling by (1)/(Δ(2Δ+1)) for every Δ ≥ 2 and tightening the linear fixed-point capacity corridor to 3/7 ≤ R_(Fix)^(lin) ≤ 1/2. Second, in the dense maximum-out-degree regime of tournaments, we prove an exact linear collapse: every finite tournament T on n ≥ 1 vertices satisfies |Fix (T)| ≤ ⌊(n + 2)/3⌋, and this bound is sharply attained for every n ≥ 1. Thus tournaments exhibit an exponential separation between the decycling ceiling 2^(τ(T)) = 2^(n − O(log n)) and actual fixed-point capacity Θ(n) (rate 0). All finite claims, exhaustive checks across all 33, 867 labeled tournaments on 1 ≤ n ≤ 6, sharpness constructions for 1 ≤ n ≤ 15, all 220 oriented 2-out-regular circulants on 5 ≤ n ≤ 13, and three negative controls are verified by an AST-audited zero-float exact-integer Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_asymmetric-kernel-dichromatic-tournaments.pdf](Jung_2026_asymmetric-kernel-dichromatic-tournaments.pdf) | 119,096 | `5a4cf0a4b8a0847fea179292b2e2d09a73ea4daafd93698970cd5c580058ae23` | [Zenodo](https://zenodo.org/records/25313715/files/Jung_2026_asymmetric-kernel-dichromatic-tournaments.pdf?download=1) |
| asymmetric-kernel-dichromatic-tournaments-reproduction-1.0.0.zip | 132,499 | `fdacfc8a182b5fc19b170538066a5ea4315c145f470f9b069a0a8f1cdb9ec877` | [Zenodo](https://zenodo.org/records/25313715/files/asymmetric-kernel-dichromatic-tournaments-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_dichromatic_tournaments.py` (-ISB, -ISBO): `DICHROMATIC_TOURNAMENT_PASS tournaments_n1_6=33867 max_n1_6=[1, 1, 1, 2, 2, 2] sharp_n1_15=OK case2_n8_sizes=[2, 4, 8] c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25313715](https://doi.org/10.5281/zenodo.25313715) |

## Cite

```bibtex
@misc{jung25313714,
  author = {Jung, Henry Chan},
  title = {Dichromatic Decycling Ceilings, the Half-Rate Linear Corridor, and Exact Linear Collapse of Tournaments for Asymmetric-Kernel Non-Contingency},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25313715}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
