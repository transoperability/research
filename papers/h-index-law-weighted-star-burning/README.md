# The h-Index Law for Weighted Star Burning and Exact Hub-Bridge Thresholds on Weighted Double Stars

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25653994](https://doi.org/10.5281/zenodo.25653994) · [All versions: 10.5281/zenodo.25653993](https://doi.org/10.5281/zenodo.25653993) · [Zenodo record](https://zenodo.org/records/25653994)

**Keywords:** weighted graph burning, star graphs, double stars, Hirsch h-index, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact weighted burning number b_(w)(G) for weighted stars and weighted double stars with arbitrary positive integer edge weights. First, for a weighted star K_(1, k)(w₁, …, w_(k)) with edge weights w₁ ≥ … ≥ w_(k) ≥ 1, we prove that b_(w) equals 1 + h(w), where h(w) = max {j ∈ {1, …, k}: w_(j) ≥ j} is the Hirsch h-index of the edge-weight sequence. Thus, adding heavy leaves increases the burning number only up to the self-referential threshold where the j-th heaviest edge has weight at least j. Second, for a weighted double star D(W₀; A, B) formed by two hubs u, v joined by a bridge of weight W₀ ≥ 1 with leaf-weight multisets A at u and B at v, we prove that b_(w)(D) is the least integer L ≥ 2 satisfying one of four hub-schedule inequalities governed by the tail-count functions c_(A)(r) = |{a ∈ A: a > r}| and c_(B)(r) = |{b ∈ B: b > r}|. Pure-integer dual-solver verification confirms all identities on the tested grid (2,394 exact checks).

Open question. For weighted caterpillars with a spine of r ≥ 3 hubs and arbitrary positive integer edge weights, does the optimal burning number always admit a hub-first reduction comparable to Theorem (in the paper)? Continuing Abdoli Masinan et al. [cited in the paper] and Jung [cited in the paper], what is the exact burning number for r = 3 hubs? Start here. Run python3 -I -B verification/verify.py to reproduce all 2,394 checks, then extend double_star_formula to a 3-hub path spine.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_h-index-law-weighted-star-burning.pdf |  | `86f6bbdb2713ea5a8dbcea810b56175013c7e595e3d3d451856fd879d62bc850` | [Zenodo](https://zenodo.org/records/25653994/files/Jung_2026_h-index-law-weighted-star-burning.pdf?download=1) |
| h-index-law-weighted-star-burning-reproduction-1.0.0.zip |  | `143b2a96fe1cfa31eaa482a7538ea97d979a8a33df8f93f18c4e1aa767da9471` | [Zenodo](https://zenodo.org/records/25653994/files/h-index-law-weighted-star-burning-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `CHECKS=2394 FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25653994](https://doi.org/10.5281/zenodo.25653994) |

## Cite

```bibtex
@misc{jung25653993,
  author = {Jung, Henry Chan},
  title = {The h-Index Law for Weighted Star Burning and Exact Hub-Bridge Thresholds on Weighted Double Stars},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25653994}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
