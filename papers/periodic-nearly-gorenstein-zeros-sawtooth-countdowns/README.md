# Periodic Inverse-Canonical-Gap Zeros and Sawtooth Countdowns on the Left-Only Boundary wR = 0

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25604747](https://doi.org/10.5281/zenodo.25604747) · [All versions: 10.5281/zenodo.25469576](https://doi.org/10.5281/zenodo.25469576) · [Zenodo record](https://zenodo.org/records/25604747)

**Keywords:** numerical semigroups, anti-canonical ideal, trace ideal, canonical ideal, Apéry set, sawtooth countdown, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In earlier work on almost-interval numerical semigroups S = ⟨e, x − w_(L), …, x + w_(R)⟩ along d = 2 − w_(R) + Wm, x = p_(L)d + 2, e = x − d (W = w_(L) + w_(R)), the mirror-shell decoupling law holds across the tested right-active half-quadrant w_(L) ≥ 0, w_(R) ≥ 1 and collapses abruptly on the left-only boundary w_(R) = 0. Here we investigate the structure inside that boundary for w_(L) ∈ {1, 2} (d = 2 + w_(L)m) using the anti-canonical ideal I(S) = (S: K(S))—distinguished explicitly from the conductor ideal D(S) = (S: ℕ) = F(S) + 1 + ℕ—and the canonical trace ideal tr (K(S)) = K(S) + I(S). We track both the Apéry-slice count |𝒢_(Ap)(S)| = |{r: t_(r) ≤ a_(r) < i_(r)}| and the full anti-canonical-gap cardinality Δ_(I)(S) = |tr (K(S)) I(S)| = ∑_(r)⌊(i_(r) − t_(r))/e⌋. Across p_(L) ∈ {6, 7, 8, 9}, Δ_(I)(S) vanishes periodically—yielding exact equality tr (K(S)) = I(S) (inverse-canonical-gap zeros)—at m_(k) = k(p_(L) + 1) − 1 for w_(L) = 1 and m_(k) = kp_(L) for w_(L) = 2 (k = 1, 2, 3, 4). The zeros with k = 2 and k = 3 are each preceded by a linear sawtooth countdown independent of w_(L): Δ_(I)(S_(m₂ − j)) = 2j ([6, 4, 2, 0]) and Δ_(I)(S_(m₃ − j)) = j(2p_(L) + 2) (j = 0, 1, 2, 3). Immediately past k = 2 (m = m₂ + 1), both families jump to the identical Apéry-slice spike |𝒢_(Ap)(S)| = 2p_(L) − 4, with quadratic peaks Δ_(I)(S) = 2p_(L)(p_(L) − 2) (w_(L) = 1) and Δ_(I)(S) = 4p_(L)² − 4p_(L) − 2 (w_(L) = 2). Because Δ_(I)(S) = 0 does not imply the standard nearly Gorenstein condition S {0} ⊆ tr (K(S)), symmetry and near-Gorenstein status must be certified separately. A pure-integer, division-free verifier (sys only, need = -inf) certifies 104/104 gate checks; its shifted control (--negative) yields 0/104 passing checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_periodic-nearly-gorenstein-zeros-sawtooth-countdowns.pdf |  | `611aef7065cb82b34a129c94abdf92ba20d6f543baa389c06d2362aa81609c2f` | [Zenodo](https://zenodo.org/records/25604747/files/Jung_2026_periodic-nearly-gorenstein-zeros-sawtooth-countdowns.pdf?download=1) |
| periodic-nearly-gorenstein-zeros-sawtooth-countdowns-reproduction-1.0.3.zip |  | `cc34ab34d9b6930edf0e1d148574f59e71001221d76453338edb3594ff6b9f78` | [Zenodo](https://zenodo.org/records/25604747/files/periodic-nearly-gorenstein-zeros-sawtooth-countdowns-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq97.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25604747](https://doi.org/10.5281/zenodo.25604747) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553833](https://doi.org/10.5281/zenodo.25553833) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25516696](https://doi.org/10.5281/zenodo.25516696) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469577](https://doi.org/10.5281/zenodo.25469577) |

## Cite

```bibtex
@misc{jung25469576,
  author = {Jung, Henry Chan},
  title = {Periodic Inverse-Canonical-Gap Zeros and Sawtooth Countdowns on the Left-Only Boundary wR = 0},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25604747}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
