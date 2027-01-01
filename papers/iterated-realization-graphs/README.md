# Iterated Realization Graphs: Depth-3 Termination Dichotomy and Exponential Divergence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25864922](https://doi.org/10.5281/zenodo.25864922) · [All versions: 10.5281/zenodo.25864921](https://doi.org/10.5281/zenodo.25864921) · [Zenodo record](https://zenodo.org/records/25864922)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, realization graphs, $2$-switches, degree sequences, Tyshkevich decomposition, iterated graph operators

## Abstract

Victor N. Schvöllner (arXiv:2612.50819v1) recently characterized induced 4-cycles and planarity in realization graphs 𝒢(d) of graphic degree sequences and asked how the iterated realization operator G₀ = X, G_(k + 1) = 𝒢(G_(k)) behaves in general. Building on Tyshkevich’s canonical decomposition, Barrus’s Cartesian-product theorem, Barrus and Haronian’s classification of complete realization graphs, and Schvöllner’s structural theorems, we establish a dynamical dichotomy for every finite graph X. Either the orbit terminates at K₁ in at most 3 steps—with Depth 3 occurring if and only if 𝒢(X) ∈ {C₄, K_(1, 2, 2)}—or the orbit diverges strictly and exponentially, satisfying |V(G₁)| ≥ 6, |V(G_(k + 1))| ≥ |V(G_(k))|+1 for every k ≥ 1, and |V(G_(3 + t))| ≥ 2^(t) + 7 for every t ≥ 0. In particular, no finite graph terminates at depth k ≥ 4 and no finite graph X ≠ K₁ admits a periodic orbit 𝒢^(p)(X) ≅ X (p ≥ 1). The proof rests on two standalone structural results: an induced-C₄ realization jump showing |𝒢(H)| ∈ {3} ∪ [6, ∞) for every finite graph H containing an induced C₄, and a six-family pairwise-disjoint 2-switch lower bound proving deg_(𝒢)(H) ≥ N for every connected non-complete graph H on N ≥ 6 vertices satisfying Schvöllner’s axioms (and deg_(𝒢)(H) ≥ 2N − 8 for all N ≥ 8). Separately, for Schvöllner’s perfection question on Tyshkevich-prime degree sequences, we extend the finite computational check at n = 9 to the 133 prime sequences with |𝒢(d)| ≤ 90 among the 947 Tyshkevich-prime sequences with ∑d_(i) ≤ 36 (finding no C₅-free counterexample) and verify Schvöllner’s non-prime C₅-free, C₇-containing witness P₄ ∘ P₄ ∘ C₄ in pure-integer arithmetic.

Open question. Super-exponential growth of non-terminating orbits. Theorem (in the paper) establishes the universal exponential envelope |V(G_(3 + t))| ≥ 2^(t) + 7, whereas concrete non-terminating orbits such as K_(2, 2, 2) (6 → 15 → …) and K₂▫K₃ (6 → 70 → …) appear to grow super-exponentially. Does every non-terminating orbit satisfy |V(G_(k + 1))| ≥ 2^(Ω(|V(G_(k))|)) for all sufficiently large k, and is the K_(2, 2, 2) orbit the unique slowest-growing divergent realization-graph orbit?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_iterated-realization-graphs.pdf](Jung_2026_iterated-realization-graphs.pdf) | 122,398 | `1c09bf3896440220cc5352050bf0bd5aa758419aca1bdbec9f418351efc77012` | [Zenodo](https://zenodo.org/records/25864922/files/Jung_2026_iterated-realization-graphs.pdf?download=1) |
| iterated-realization-graphs-reproduction-1.0.0.zip | 151,093 | `5e46b8feafbc420bc07f685389b6e2378b4539e4b6605b48ff76797c1e796a67` | [Zenodo](https://zenodo.org/records/25864922/files/iterated-realization-graphs-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_iterated_realization.c`, `verify_iterated_realization.lean`, `verify_iterated_realization.py`, `verify_n9_scan.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_iterated_realization.c` (-O0, -O3): `ALL_5_CHECKS_PASS_ITERATED_REALIZATION_GRAPHS`
- `verify_iterated_realization.lean`: `'IteratedRealizationGraphs.thm_24_local_increment_floors' does not depend on any axioms`
- `verify_iterated_realization.py` (-ISB, -ISBO): `ALL_5_CHECKS_PASS_ITERATED_REALIZATION_GRAPHS`
- `verify_n9_scan.py` (-ISB, -ISBO): `(7, 2, 1, 1, 1, 1, 1, 1, 1) 7 0 0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25864922](https://doi.org/10.5281/zenodo.25864922) |

## Cite

```bibtex
@misc{jung25864921,
  author = {Jung, Henry Chan},
  title = {Iterated Realization Graphs: Depth-3 Termination Dichotomy and Exponential Divergence},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25864922}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
