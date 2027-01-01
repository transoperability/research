# An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-28 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25711879](https://doi.org/10.5281/zenodo.25711879) · [All versions: 10.5281/zenodo.25577843](https://doi.org/10.5281/zenodo.25577843) · [Zenodo record](https://zenodo.org/records/25711879)

**Keywords:** necklace splitting, fair bisection, flip graph, Borsuk-Ulam theorem, EF1, Johnson graph, antipodal walk, combinatorics, B2AGI, Transoperability, Theory of Transoperability, ToT, Borsuk--Ulam theorem, envy-free up to one item (EF1)

## Abstract

Let N = x₁x₂⋯x_(n) be an open necklace whose beads are coloured with k ≥ 1 colours, each colour occurring a positive even number of times. For an integer r ≥ 0, the flip graph 𝒢_(r)(N) has as vertices all fair bisections (A, B) of N using at most r cuts, with two bisections adjacent when they differ by swapping one bead of A with one bead of B of the same colour. Alon, Grabarz, Grytczuk, and Więcławska (arXiv:2612.09956, Section 4.7, Conjecture 4.13) conjectured that for every such necklace N, the flip graph 𝒢_(k + 1)(N) contains a walk from some fair bisection to its complement. We prove this conjecture for all k ≥ 1 and all open necklaces N (). The proof proceeds in three steps on the continuous configuration sphere S^(k + 1): (1) the Borsuk–Ulam theorem, compact Hausdorff quasi-component separation, and Tietze’s extension theorem produce a connected antipodally symmetric component C = −C of the zero-set Z = F⁻¹(0) of the colour-imbalance map F: S^(k + 1) → ℝ^(k); (2) every admissible discrete rounding of any z ∈ Z has at most k + 1 cuts; and (3) the admissible rounding fiber ℛ(z) is a nonempty Cartesian product of Johnson graphs that is locally monotone along Z, forcing its connected component in 𝒢_(k + 1)(N) to be constant on C. Combined with the walk-to-EF1 proposition of Alon et al. (, Section 4.7, Proposition 4.12), yields a single valuation-independent walk in 𝒢_(k + 1)(N) containing an envy-free up to one bead (EF1) fair bisection for every additive valuation simultaneously (Corollary). Because a shortest antipodal walk visits at most one vertex from each interior complementary pair, its length satisfies n/2 ≤ L(N) ≤ |V(G_k+1(N))|/2 ≤ ∑_i=0^kC(n-1,i), so every fixed-k shortest antipodal walk has length polynomial in n and is computable by breadth-first search (Proposition). The cut budget cannot be lowered uniformly to k (Proposition): for the 2-colour example N₀ = a⁶b²a², 𝒢₂(N₀) has no antipodal walk, while 𝒢₃(N₀) has one (length 6 in, Section 4.7; length 7); the 4-colour concatenation N₁ = a⁶b²a²c⁶d²c² admits an explicit length-14 walk in 𝒢₅(N₁). Standalone pure-integer Python and C99 scripts independently confirm the explicit walks, exhaustively check all 5,454 canonical 2-colour necklaces (n ≤ 14) and all 2,430 canonical 3-colour necklaces (n ≤ 10), and replay all Section 6 breadth-first search excess and saturation values; the general theorem rests on the topological proof in Sections 2–3, and no formal proof assistant verification of the full theorem is claimed.

Open question. Open: For k = 2 the companion paper [cited in the paper] reports L(n, 2) = Θ(n²), matching the upper bound O(n^(k)); so linearity fails and the excess e(N):= L(N) − n/2 grows quadratically in the worst case. For fixed k ≥ 3, is L(n, k) = Θ(n^(k))? And when k grows with n, is L(n, k) bounded by a polynomial in n? Start here: Exact breadth-first search over all canonical necklaces (counted under colour relabelling by fixing colour a at bead 1 and ordering subsequent colours by first appearance; independently replayed by) shows that for k = 2, max_(N)e(N) = 0 …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_antipodal-walk-flip-graph-fair-necklace.pdf |  | `48d471494f54805b4eeeb1485afdf55681c3cd83a80beea174afc8030f08e23f` | [Zenodo](https://zenodo.org/records/25711879/files/Jung_2026_antipodal-walk-flip-graph-fair-necklace.pdf?download=1) |
| antipodal-walk-flip-graph-fair-necklace-reproduction-1.0.7.zip |  | `dd5b18e510c85af22e1d62e7583b2806181323013ce16bf8679ba8784122427c` | [Zenodo](https://zenodo.org/records/25711879/files/antipodal-walk-flip-graph-fair-necklace-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_necklace_flip_walk.c` (-O0, -O3): `OVERALL: PASS`
- `verify_bfs_excess.py` (-ISB, -ISBO): `OVERALL: PASS (14/14 exact integer BFS excess and saturation checks)`
- `verify_necklace_flip_walk.py` (-ISB, -ISBO): `OVERALL: PASS (4/4 exact integer checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25711879](https://doi.org/10.5281/zenodo.25711879) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25705980](https://doi.org/10.5281/zenodo.25705980) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25700678](https://doi.org/10.5281/zenodo.25700678) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25699416](https://doi.org/10.5281/zenodo.25699416) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25679576](https://doi.org/10.5281/zenodo.25679576) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673011](https://doi.org/10.5281/zenodo.25673011) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651005](https://doi.org/10.5281/zenodo.25651005) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25577844](https://doi.org/10.5281/zenodo.25577844) |

## Cite

```bibtex
@misc{jung25577843,
  author = {Jung, Henry Chan},
  title = {An Antipodal Walk in the Flip Graph of Fair Necklace Bisections with k+1 Cuts},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25711879}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
