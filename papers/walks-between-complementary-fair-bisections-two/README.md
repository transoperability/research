# Walks between complementary fair bisections of two-coloured necklaces

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25607359](https://doi.org/10.5281/zenodo.25607359) · [All versions: 10.5281/zenodo.25581668](https://doi.org/10.5281/zenodo.25581668) · [Zenodo record](https://zenodo.org/records/25607359)

**Keywords:** necklace splitting, fair division, EF1, flip graph, discrete parity, quadratic lower bound, Burnside lemma, two-coloured necklaces, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Alon, Grabarz, Grytczuk, and Więcławska (arXiv:2612.09956v1) studied fair and envy-free-up-to-one-good (EF1) bisections of k-coloured necklaces with valued beads. They proved that every such necklace admits a fair EF1 bisection with at most k + 1 cuts using the Hobby–Rice theorem (Theorem 2.1), showed that any walk in the (k + 1)-cut flip graph G_(k + 1)(N) from a fair bisection to its complement yields an EF1 bisection for every valuation (Proposition 4.12), and conjectured that such a walk always exists (Conjecture 4.13). We give an elementary, self-contained proof of Conjecture 4.13 for all two-coloured necklaces (k = 2, arbitrary even colour multiplicities 2a + 2b = 2m). A prior public record claiming a proof for all k was posted by the trureturing project on 8 December 2026 (51 supporting audits pending at the time of writing), and prior internal records (Zenodo 25547557, 25577844) also claimed general proofs; the contribution here is the discrete k = 2 construction, its O(m²) algorithm, and the quadratic lower bound below. Our proof avoids fixed-point theorems: it embeds the 3-cut bisections into the triangulated square [0, m]², extracts boundary-to-boundary bichromatic dual chords, contracts contiguous zero-runs into super-vertices carrying the complement involution σ, and shows in all three boundary parity cases that the odd-degree set X satisfies |X| ≡ 2 (mod 4), forcing a self-dual connected component of length O(m²) computable in deterministic O(m²) time. We note that the idea of finding a self-symmetric component on an antipodally identified one-dimensional complex mirrors the continuous rounding discussion in Section 6.4 of Alon et al.; our contribution is the elementary discrete construction, complete parity proof, and polynomial algorithm for k = 2. We further show that the shortest antipodal walk in G₃(N) can be genuinely quadratic: for every m ≥ 46, we construct an explicit balanced necklace N_(m) of length 2m whose every antipodal walk has length at least 24K² + 52K + 35 + (2K + 2)p for even m = 24K + 22 + p and at least 24K² + 60K + 37 + (2K + 3)(p − 1) for odd m = 24K + 22 + p (0 ≤ p ≤ 23). Both lower bounds exceed m²/24; together with the universal upper bound m² − m + 1, this gives worst-case shortest-walk order L₂(m) = Θ(m²). Exhaustive breadth-first search confirms equality with the true shortest-walk distance for all 46 ≤ m ≤ 93 (48 graphs, 65,752 vertices, gap 0/48). We also supply the Burnside derivation of the canonical D₂-orbit census for m = 4, 5, 6, 7 (39,135,543, 2079 orbits, agreeing with Table 3 of Alon et al.; worst-case walk lengths 4, 6, 8, 12, unaffected by monochromatic necklaces). All algorithmic checks are verified by independent exact-integer Python and ISO C99 programs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| walks-between-complementary-fair-bisections-two-reproduction-1.0.1.zip |  | `4d048ff424a7f9b7c908a926823c20fb83d90fd7a962512bdd2837cb67945ba2` | [Zenodo](https://zenodo.org/records/25607359/files/walks-between-complementary-fair-bisections-two-reproduction-1.0.1.zip?download=1) |
| Jung_2026_walks-between-complementary-fair-bisections-two.pdf |  | `319ad96f8d3723a05cc8c523d2656b39fc8b3dcd35afd93f0fc6051fdafd5455` | [Zenodo](https://zenodo.org/records/25607359/files/Jung_2026_walks-between-complementary-fair-bisections-two.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k2_flip_walk.c` (-O0, -O3): `ALL_PASS`
- `verify_k2_lower_bound.c` (-O0, -O3): `ALL PASS`
- `K2FlipWalk.lean`: `'Alon261209956K2FlipWalk.alon_N0_explicit_walk_cert' depends on axioms: [propext]`
- `K2QuadraticLowerBound.lean`: `'K2QuadraticLowerBound.burnside_counts_exact' does not depend on any axioms`
- `verify_k2_flip_walk.py` (-ISB, -ISBO): `ALL_PASS`
- `verify_k2_lower_bound.py` (-ISB, -ISBO): `ALL PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607359](https://doi.org/10.5281/zenodo.25607359) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25581669](https://doi.org/10.5281/zenodo.25581669) |

## Cite

```bibtex
@misc{jung25581668,
  author = {Jung, Henry Chan},
  title = {Walks between complementary fair bisections of two-coloured necklaces},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25607359}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
