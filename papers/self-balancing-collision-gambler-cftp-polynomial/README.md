# Self-Balancing Collision-Gambler CFTP: Polynomial Exact Probability Powering and Spike-Plus-Dust Obstruction

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25865788](https://doi.org/10.5281/zenodo.25865788) · [All versions: 10.5281/zenodo.25822232](https://doi.org/10.5281/zenodo.25822232) · [Zenodo record](https://zenodo.org/records/25865788)

**Keywords:** exact sampling, CFTP, probability powering, collision scale, Gambler's Ruin, reversibility, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Yan, Liu, Chen, Kawaguchi, and Lee (arXiv:2612.47133v1), who introduced Collision-map CFTP for exact sampling from q_(k)(i) = p_(i)^(k)/∑_(j)p_(j)^(k) on unknown countable supports at collision scale μ_(k)(p) = 𝔼_(p)[J_(k)], we introduce the Self-Balancing Collision-Gambler Map F_(k, L)^(SB) (k ≥ 2, independent length L ≥ 0). Theorem 1 proves exact q_(k)-reversibility for every discrete law p (including zero-mass labels and random L), finite CFTP representation, and off-diagonal dominance over L = 0. Theorem 2 proves uniform O(k²) expected sample cost on every two-label distribution p = (u, 1 − u). Theorem 3 proves uniform O(k³log k) ⋅ μ_(k)(U_(n)) expected sample cost over all uniform supports (n, k) ∈ ℕ_(≥ 1) × ℕ_(≥ 2) with M_(k) = 1536k², and shows a two-phase schedule preserves the exact large-n limit at every fixed k. Theorem 4 establishes a spike-plus-dust obstruction showing that every q_(k)-reversible kernel obeying P(i, 0) ≤ ℙ(0 wins J_(k)) has exponentially small escape probability from state 0 (non-trivial for k ≥ 53), ruling out poly(k) ⋅ μ_(k)(p) cost for block-drawing CFTP samplers in this class. Whether poly(k) ⋅ μ_(k)(p) exact sampling holds for general distributions p remains open.

Open question. Open questions. (1) Does a non-reversible or multi-winner exact sampler achieve poly(k) ⋅ μ_(k)(p) on the spike-plus-dust family of Theorem 4? (2) Can the uniform-support factor O(k³log k) ⋅ μ_(k)(U_(n)) of Theorem 3 be sharpened to O(k²) ⋅ μ_(k)(U_(n)) or O(k) ⋅ μ_(k)(U_(n)) across all (n, k), perhaps via a schedule adapting the duel length L to the observed block counts? (3) What functional of a general discrete distribution p characterizes when poly(k) ⋅ μ_(k)(p) exact probability powering is achievable?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_self-balancing-collision-gambler-cftp-polynomial.pdf](Jung_2026_self-balancing-collision-gambler-cftp-polynomial.pdf) | 129,080 | `e40ff7c8141ebf17b5ab50443da8548cbe8750ed99c9bc3359d7556553e6691f` | [Zenodo](https://zenodo.org/records/25865788/files/Jung_2026_self-balancing-collision-gambler-cftp-polynomial.pdf?download=1) |
| self-balancing-collision-gambler-cftp-polynomial-reproduction-1.0.4.zip | 145,151 | `b8c1245d060a823760b1a9c215dfcfc7d5d224c14830abc3a086cb2e116607de` | [Zenodo](https://zenodo.org/records/25865788/files/self-balancing-collision-gambler-cftp-polynomial-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_polynomial_powering.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_polynomial_powering.py` (-ISB, -ISBO): `ALL_CHECKS_PASS=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25865788](https://doi.org/10.5281/zenodo.25865788) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25849262](https://doi.org/10.5281/zenodo.25849262) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830448](https://doi.org/10.5281/zenodo.25830448) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25822233](https://doi.org/10.5281/zenodo.25822233) |

## Cite

```bibtex
@misc{jung25822232,
  author = {Jung, Henry Chan},
  title = {Self-Balancing Collision-Gambler CFTP: Polynomial Exact Probability Powering and Spike-Plus-Dust Obstruction},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25865788}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
