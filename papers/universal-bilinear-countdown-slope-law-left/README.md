# The Certified Bilinear Countdown Slope Law σ(k,pL) = 2(k-2)pL + 2 (k ≤ 6) on the Left-Only Boundary wR = 0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25755361](https://doi.org/10.5281/zenodo.25755361) · [All versions: 10.5281/zenodo.25469702](https://doi.org/10.5281/zenodo.25469702) · [Zenodo record](https://zenodo.org/records/25755361)

**Keywords:** numerical semigroups, anti-canonical ideal, trace ideal, canonical ideal, bilinear slope, sawtooth countdown, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In earlier work on the left-only boundary w_(R) = 0 of almost-interval numerical semigroups S = ⟨e, x − w_(L), …, x⟩ (d = 2 + w_(L)m, x = p_(L)d + 2, e = x − d), we found that the anti-canonical-gap cardinality Δ_(I)(S) = |tr (K(S)) I(S)|—where I(S) = (S: K(S)) is distinguished explicitly from the conductor ideal D(S) = (S: ℕ) = F(S) + 1 + ℕ—vanishes at periodically spaced certified values (inverse-canonical-gap zeros, tr (K(S)) = I(S)) for w_(L) ∈ {1, 2}, preceded by countdown slopes −2 before the k = 2 zero and −(2p_(L) + 2) before the k = 3 zero. Here we certify, by exact computation, the countdown slope σ(k, p_(L)) = 2(k − 2)p_(L) + 2 for 2 ≤ k ≤ 6 and p_(L) ∈ {6, 7, 8, 9} (w_(L) ∈ {1, 2}) and extend it to w_(L) ∈ {3, 4} (one value of k each, p_(L) ∈ {6, 7, 8, 9}); a proof for general k is open. Across k ∈ {2, 3, 4, 5, 6} and p_(L) ∈ {6, 7, 8, 9}, both w_(L) = 1 (zeros at m_(k) = k(p_(L) + 1) − 1) and w_(L) = 2 (zeros at m_(k) = kp_(L)) obey the exact, w_(L)-independent bilinear countdown law Δ_(I)(S_(m_(k) − j)) = j ⋅ σ(k, p_(L)) for j ∈ {0, 1, 2, 3}, where σ(k, p_(L)) = 2(k − 2)p_(L) + 2. Remarkably, the same formula captures higher left-only widths: w_(L) = 3 vanishes at m₄ = 4p_(L) − 1 with terminal slope σ(4, p_(L)) = 4p_(L) + 2, and w_(L) = 4 vanishes at m₃ = 3p_(L) − 1 with terminal slope σ(3, p_(L)) = 2p_(L) + 2 (p_(L) ∈ {6, 7, 8, 9}, j ∈ {0, 1, 2}; at j = 3 both are linear for p_(L) ∈ {7, 8, 9} and overshoot by +6 at p_(L) = 6). Because Δ_(I)(S) = 0 does not by itself imply the standard nearly Gorenstein condition S {0} ⊆ tr (K(S)), Gorenstein and nearly Gorenstein status must be certified separately; within our certified range, all 48/48 zeros satisfy type 1 and canonical residue 0, hence are Gorenstein. A pure-integer, division-free verifier (sys only, need = -inf) certifies 240/240 gate checks; its shifted control (--negative) yields 0/240 passing checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-bilinear-countdown-slope-law-left.pdf |  | `4eaaa9eeca480b8b8ddb2900f57db5ad15e8561150ee413b9161059ea6bf47b9` | [Zenodo](https://zenodo.org/records/25755361/files/Jung_2026_universal-bilinear-countdown-slope-law-left.pdf?download=1) |
| universal-bilinear-countdown-slope-law-left-reproduction-1.0.6.zip |  | `c3637169d5de6e2050b5792aee48f083fe0213d8ab4011cf00acebbe2b806a49` | [Zenodo](https://zenodo.org/records/25755361/files/universal-bilinear-countdown-slope-law-left-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq98.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25755361](https://doi.org/10.5281/zenodo.25755361) |
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25632570](https://doi.org/10.5281/zenodo.25632570) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25616941](https://doi.org/10.5281/zenodo.25616941) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25604811](https://doi.org/10.5281/zenodo.25604811) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553913](https://doi.org/10.5281/zenodo.25553913) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25516893](https://doi.org/10.5281/zenodo.25516893) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469703](https://doi.org/10.5281/zenodo.25469703) |

## Cite

```bibtex
@misc{jung25469702,
  author = {Jung, Henry Chan},
  title = {The Certified Bilinear Countdown Slope Law σ(k,pL) = 2(k-2)pL + 2 (k ≤ 6) on the Left-Only Boundary wR = 0},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25755361}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
