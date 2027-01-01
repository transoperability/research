# Asymptotically halved clustering bound and quadratic block-omission lower bound for chordal-partition Hadwiger colouring

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25856460](https://doi.org/10.5281/zenodo.25856460) · [All versions: 10.5281/zenodo.25827979](https://doi.org/10.5281/zenodo.25827979) · [Zenodo record](https://zenodo.org/records/25856460)

**Keywords:** Hadwiger conjecture, chordal partitions, clustered colouring, fractional colouring, Latin square, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Sergey Norin’s proof (arXiv:2612.26943) that χ(G) ≤ 3h(G) − 2, David R. Wood (arXiv:2612.31855v1) introduced chordal partitions to obtain fractional (3)/(2)h(G)-colourability with clustering at most 6. For r ≥ 3 partitions, let c_(block)^(*)(r) denote the worst-case optimal clustering over all mark-respecting 1-of-r block-omission schemes on cutvertex-forced t-marked blocks (2 ≤ t ≤ r), strictly distinct from the unconstrained fractional clustered Hadwiger optimum c_(frac)^(*)(r). In this paper, the quadratic lower bound applies solely to c_(block)^(*)(r) and does not lower-bound c_(frac)^(*)(r). We prove: (1) a block-level balanced-core oriented-bridge upper bound c_(bal)(r) = r² + 4r − 11 − ⌊(3r − 6)/r⌋ (9 at r = 3, 20 at r = 4, 33 at r = 5, and r² + 4r − 13 for all r ≥ 6), which asymptotically halves the un-cited working baseline 2r² − r − 4 (and, conditionally on a chordal r-partition reduction to such blocks, bounds c_(frac)^(*)(r) as well); (2) a universal quadratic lower bound for block-omission schemes on the subdivided star S_(r)(r − 1) of (1)/(2)r^2-r+2 (even r ≥ 4), (1)/(2)r^2-r+(3)/(2) (odd r ≥ 5), and 4 (r = 3), refuting c_(block)^(*)(r) = O(r); (3) exact tightness on S_(r)(r − 1) for all r ≥ 4 via an explicit closed-form two-row modified cyclic Latin square; and (4) a subdivided binary tree on four marked leaves admits clustering 4 < 5 = S₄(4) (explicit witnesses in the verifier); the corresponding value for five leaves is not certified here.

Open question. Does the exact leading constant of c_(block)^(*)(r) in [1/2, 1] equal 1/2, or do multi-hub cores force a constant strictly greater than 1/2?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| halved-clustering-bound-quadratic-lower-bound-reproduction-1.0.3.zip | 141,590 | `9029452671625aaa3e85270d34c9106f0dcb8c8d9e5ed39ae7c60e3ff858013e` | [Zenodo](https://zenodo.org/records/25856460/files/halved-clustering-bound-quadratic-lower-bound-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_halved-clustering-bound-quadratic-lower-bound.pdf](Jung_2026_halved-clustering-bound-quadratic-lower-bound.pdf) | 123,144 | `a7a9f1185a35bfec1487ab19e2ae6f99d66c5198f0664ba5fc9deec3f43f56e4` | [Zenodo](https://zenodo.org/records/25856460/files/Jung_2026_halved-clustering-bound-quadratic-lower-bound.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verify_fractional_hadwiger_clustering.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fractional_hadwiger_clustering.py` (-ISB, -ISBO): `T4_E2E_R6=3,3,4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25856460](https://doi.org/10.5281/zenodo.25856460) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25849871](https://doi.org/10.5281/zenodo.25849871) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25838962](https://doi.org/10.5281/zenodo.25838962) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25827980](https://doi.org/10.5281/zenodo.25827980) |

## Cite

```bibtex
@misc{jung25827979,
  author = {Jung, Henry Chan},
  title = {Asymptotically halved clustering bound and quadratic block-omission lower bound for chordal-partition Hadwiger colouring},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25856460}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
