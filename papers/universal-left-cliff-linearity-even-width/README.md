# Universal Left-Cliff Linearity and the Even-Width Inter-Zero Collision Law m^((wL, 3)) → m^((wL, 2)) for wL ∈ {6, 8, 10, 12}

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25476461](https://doi.org/10.5281/zenodo.25476461) · [All versions: 10.5281/zenodo.25476460](https://doi.org/10.5281/zenodo.25476460) · [Zenodo record](https://zenodo.org/records/25476461)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, universal left-cliff linearity, even-width inter-zero collision law, wl ∈

## Abstract

Earlier work on the interval-generated numerical semigroup S_(w_(L), m, p_(L)) = ⟨x − w_(L), …, x⟩ (d = 2 + w_(L)m, x = p_(L)d + 2, e = x − d) proved that the right cliff immediately above every lattice zero m_(k) = m^((w_(L), r))(p_(L)) satisfies the quadratic law Δ(S_(w_(L), m_(k) + 1, p_(L))) = w_(L)(p_(L) − 1)(kp_(L) + 1) − p_(L), and mapped the w_(L) = 8 fourth-cycle collision from m₃ to m₂. Here we resolve both corresponding open questions with an exact, pure-integer dual-mode verifier (184/184 checks passing; 0/184 under --negative). First, the left cliff immediately below every lattice zero m_(k) (w_(L) ∈ {5, …, 12}, r ∈ {1, 2}, p_(L) ∈ {6, …, 9}) obeys the purely linear identity Δ(S_(w_(L), m_(k) − 1, p_(L))) = σ(k, p_(L)) = 2(k − 2)p_(L) + 2, with zero explicit w_(L)-dependence and zero parity split. Second, across all even widths w_(L) ∈ {6, 8, 10, 12} and p_(L) ∈ {6, …, 9}, the entire inter-zero collision m^((w_(L), 3)) → m^((w_(L), 2)) (gap g = m₃ − m₂) collapses into a single law parameterized by k_(ex) = w_(L)/2 + 4: an exit at j_(ex) = g − (p_(L) − 1) with value σ(k_(ex), p_(L)), a plateau of length L₂ = ⌊p_(L)/2⌋ − 1 at σ(k_(ex) − 1, p_(L)), a complementary parity offset σ(k_(ex) − 1, p_(L)) + (3 − 2(p_(L) mod 2))p_(L), a parity-shortened second plateau of length r₂ = L₂ − (1 − (p_(L) mod 2)) at σ(k_(ex) + 1, p_(L)), and an exact collision drop −Δ(S_(w_(L), m₂ + 1, p_(L))) at j = g.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-left-cliff-linearity-even-width-reproduction-1.0.0.zip | 229,921 | `3e5e93f07215ccbcf85d5518af5d9738476914ef78cf20b6411ecbd871755de8` | [Zenodo](https://zenodo.org/records/25476461/files/universal-left-cliff-linearity-even-width-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_universal-left-cliff-linearity-even-width.pdf](Jung_2026_universal-left-cliff-linearity-even-width.pdf) | 165,449 | `2b41ea9bc5cf9533f54a4c71abe14d81e390cdbbc3fb2a99747543bccc2d6107` | [Zenodo](https://zenodo.org/records/25476461/files/Jung_2026_universal-left-cliff-linearity-even-width.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq107.py` (-ISB, -ISBO): `TOTAL: 184/184 passing checks`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25476461](https://doi.org/10.5281/zenodo.25476461) |

## Cite

```bibtex
@misc{jung25476460,
  author = {Jung, Henry Chan},
  title = {Universal Left-Cliff Linearity and the Even-Width Inter-Zero Collision Law m^((wL, 3)) → m^((wL, 2)) for wL ∈ {6, 8, 10, 12}},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25476461}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
