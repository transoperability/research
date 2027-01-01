# Dichromatic Decycling Ceilings, the Half-Rate Linear Corridor, and Exact Linear Collapse of Tournaments for Asymmetric-Kernel Non-Contingency

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25313715](https://doi.org/10.5281/zenodo.25313715) · [All versions: 10.5281/zenodo.25313714](https://doi.org/10.5281/zenodo.25313714) · [Zenodo record](https://zenodo.org/records/25313715)

**Keywords:** non-contingency logic, oriented graphs, dichromatic number, feedback vertex set, tournaments, fixed-point capacity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a finite oriented graph (W, A) on n = |W| vertices, the modal non-contingency operator 𝒟_(A)(S) = {w ∈ W: A(w) ⊆ S or A(w) ⊆ W S} has fixed-point family Fix (A) = {S ⊆ W: 𝒟_(A)(S) = S}. Prior feedback-vertex-set analysis established the universal decycling ceiling |Fix (A)| ≤ 2^(τ(A)) and the elementary sub-unitary bound |Fix(A)| ≤ 2^ (2Δ - 1)/(2Δ + 1) n for maximum out-degree Δ, leaving open whether the linear (Δ ≤ 2) capacity corridor [3/7, 3/5] can be sharpened to 1/2 and whether dense high-out-degree kernels can approach rate 1. We resolve both questions in two complementary regimes. First, we prove that every finite oriented graph (W, A) with maximum out-degree Δ⁺(A) ≤ Δ (Δ ≥ 2) has dichromatic number χ⃗(A) ≤ Δ: any minimal (Δ + 1)-dicritical counterexample must be Δ-regular (d⁺(v) = d⁻(v) = Δ for all v), and asymmetry forbids the bidirected obstructions of the Directed Brooks' Theorem. Consequently, α_(acyc)(A) ≥ ⌈n/Δ⌉, (A) ≤ (Δ - 1)/(Δ) n, and |Fix(A)| ≤ 2^ (Δ - 1)/(Δ) n, strictly improving the prior ceiling by (1)/(Δ(2Δ+1)) for every Δ ≥ 2 and tightening the linear fixed-point capacity corridor to 3/7 ≤ R_(Fix)^(lin) ≤ 1/2. Second, in the dense maximum-out-degree regime of tournaments, we prove an exact linear collapse: every finite tournament T on n ≥ 1 vertices satisfies |Fix (T)| ≤ ⌊(n + 2)/3⌋, and this bound is sharply attained for every n ≥ 1. Thus tournaments exhibit an exponential separation between the decycling ceiling 2^(τ(T)) = 2^(n − O(log n)) and actual fixed-point capacity Θ(n) (rate 0). All finite claims, exhaustive checks across all 33, 867 labeled tournaments on 1 ≤ n ≤ 6, sharpness constructions for 1 ≤ n ≤ 15, all 220 oriented 2-out-regular circulants on 5 ≤ n ≤ 13, and three negative controls are verified by an AST-audited zero-float exact-integer Python script.
Open question. Open Question 4.1 (Remaining Gaps). Two sharp questions remain open: 1. Within the sharpened linear corridor $3/7 \le R^{linFix} \le 1/2$, is the true linear fixed-point capacity rate equal to $3/7$ (attained by disjoint copies of $F_7$), or does a 2-out-regular oriented graph achieve $\dim_{\mathbb{F}_2} \ker(H_A) > \frac{3}{7}n$? 2. For intermediate out-degrees $\Delta = \omega(1)$ with $\Delta = o(n)$ (between bounded-degree and complete tournaments), what is the unrestricted asymptotic fixed-point capacity rate $R^{Fix} = \limsup_{n\to\infty} \max_{|W|=n} \log_2 |\mathrm{Fix}(A)|/n$? First challenge: 2-out-regular oriented graph with dim_F2 ker(H_A) > (3/7)n outside disjoint F_7 copies Start from: verify_dichromatic_tournaments.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_asymmetric-kernel-dichromatic-tournaments.pdf](Jung_2026_asymmetric-kernel-dichromatic-tournaments.pdf) | 119,096 | `md5:d61824d65a966581e7190b48f47785f9` | [Zenodo](https://zenodo.org/records/25313715/files/Jung_2026_asymmetric-kernel-dichromatic-tournaments.pdf?download=1) |
| asymmetric-kernel-dichromatic-tournaments-reproduction-1.0.0.zip | 132,499 | `md5:0d40d75fc5be0c80418bff36edf6c9b9` | [Zenodo](https://zenodo.org/records/25313715/files/asymmetric-kernel-dichromatic-tournaments-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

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

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
