# An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25651005](https://doi.org/10.5281/zenodo.25651005) · [All versions: 10.5281/zenodo.25577843](https://doi.org/10.5281/zenodo.25577843) · [Zenodo record](https://zenodo.org/records/25651005)

**Keywords:** necklace splitting, fair bisection, flip graph, Borsuk-Ulam theorem, EF1, Johnson graph, antipodal walk, combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT, Borsuk--Ulam theorem, envy-free up to one item (EF1)

## Abstract

Let N = x₁x₂⋯x_(n) be an open necklace whose beads are coloured with k ≥ 1 colours, each colour occurring a positive even number of times. For an integer r ≥ 0, the flip graph 𝒢_(r)(N) has as vertices all fair bisections (A, B) of N using at most r cuts, with two bisections adjacent when they differ by swapping one bead of A with one bead of B of the same colour. Alon, Grabarz, Grytczuk, and Wiȩcławska (arXiv:2612.09956, Section 4.7, Conjecture 4.13) conjectured that for every such necklace N, the flip graph 𝒢_(k + 1)(N) contains a walk from some fair bisection to its complement. We prove this conjecture for all k ≥ 1 and all open necklaces N (). The proof proceeds in three self-contained steps on the continuous configuration sphere S^(k + 1): (1) the Borsuk–Ulam theorem, compact Hausdorff quasi-component separation, and Tietze’s extension theorem produce a connected antipodally symmetric component C = −C of the zero-set Z = F⁻¹(0) of the colour-imbalance map F: S^(k + 1) → ℝ^(k); (2) every admissible discrete rounding of any z ∈ Z has at most k + 1 cuts; and (3) the admissible rounding fiber ℛ(z) is a nonempty Cartesian product of Johnson graphs that is locally monotone along Z, forcing its connected component in 𝒢_(k + 1)(N) to be constant on C. Combined with the walk-to-EF1 proposition of Alon et al. (, Section 4.7, Proposition 4.12), yields a single valuation-independent walk in 𝒢_(k + 1)(N) containing an envy-free up to one bead (EF1) fair bisection for every additive valuation simultaneously (Corollary). The bound cannot be lowered uniformly to k (Proposition): for the 2-colour example N₀ = a⁶b²a², 𝒢₂(N₀) has no antipodal walk, while 𝒢₃(N₀) has one (length 6 in, Section 4.7; length 7); the 4-colour concatenation N₁ = a⁶b²a²c⁶d²c² admits an explicit length-14 walk in 𝒢₅(N₁). Standalone pure-integer Python and C99 scripts independently confirm the explicit walks and exhaustively check all 5,454 canonical 2-colour necklaces (n ≤ 14) and all 2,430 canonical 3-colour necklaces (n ≤ 10); the general theorem rests on the topological proof in Sections 2–3, and no formal proof assistant verification of the full theorem is claimed.

Open question. Open: What is the minimum guaranteed length L(n, k) of an antipodal walk in 𝒢_(k + 1)(N) as a function of n and k—in particular, does every n-bead k-colour open necklace admit an antipodal walk in 𝒢_(k + 1)(N) of length polynomial in n (or linear in n for fixed k)? Start here: Start with k = 2 and k = 3 on the smallest open lengths beyond Table (in the paper) (n = 16 for k = 2 and n = 12 for k = 3), reusing the exact bitmask BFS engine in inside the reproduction archive to record the shortest antipodal walk …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_antipodal-walk-flip-graph-fair-necklace.pdf](Jung_2026_antipodal-walk-flip-graph-fair-necklace.pdf) | 120,160 | `1933927ba166e63490149cc78f6db3fd753342a921d1079c1149cbbfb3d4a76a` | [Zenodo](https://zenodo.org/records/25651005/files/Jung_2026_antipodal-walk-flip-graph-fair-necklace.pdf?download=1) |
| antipodal-walk-flip-graph-fair-necklace-reproduction-1.0.1.zip | 141,275 | `8cbdbba66742c5fc1b5f01b38ab874818d5877c139d7f5a3746f9f43b2a748fd` | [Zenodo](https://zenodo.org/records/25651005/files/antipodal-walk-flip-graph-fair-necklace-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_necklace_flip_walk.c` (-O0, -O3): `OVERALL: PASS`
- `verify_necklace_flip_walk.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact integer checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651005](https://doi.org/10.5281/zenodo.25651005) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25577844](https://doi.org/10.5281/zenodo.25577844) |

## Cite

```bibtex
@misc{jung25577843,
  author = {Jung, Henry Chan},
  title = {An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25651005}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
