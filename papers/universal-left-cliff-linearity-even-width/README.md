# Left-Cliff Linearity and the Even-Width Inter-Zero Collision Law on T = S + eN (Certified Range)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25822686](https://doi.org/10.5281/zenodo.25822686) · [All versions: 10.5281/zenodo.25476460](https://doi.org/10.5281/zenodo.25476460) · [Zenodo record](https://zenodo.org/records/25822686)

**Keywords:** numerical semigroups, Apery set, left-cliff linearity, even-width inter-zero collision law, canonical defect, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier work on the interval block S_(w_(L), m, p_(L)) = ⟨x − w_(L), …, x⟩ (d = 2 + w_(L)m, x = p_(L)d + 2, e = x − d) and the enlarged numerical semigroup T_(w_(L), m, p_(L)) = S_(w_(L), m, p_(L)) + eℕ = ⟨e, x − w_(L), …, x⟩ found that the right cliff immediately above every lattice zero m_(k) = m^((w_(L), r))(p_(L)) satisfies the quadratic law Δ(T_(w_(L), m_(k) + 1, p_(L))) = w_(L)(p_(L) − 1)(kp_(L) + 1) − p_(L), and mapped the w_(L) = 8 fourth-cycle collision from m₃ to m₂. Here we certify both corresponding patterns on the finite ranges stated below with an exact, pure-integer dual-mode verifier (184/184 checks passing; 0/184 under --negative). First, the left cliff immediately below every lattice zero m_(k) (w_(L) ∈ {5, …, 12}, r ∈ {1, 2}, p_(L) ∈ {6, …, 9}) obeys the purely linear identity Δ(T_(w_(L), m_(k) − 1, p_(L))) = σ(k, p_(L)) = 2(k − 2)p_(L) + 2, with zero explicit w_(L)-dependence and zero parity split. Second, across all even widths w_(L) ∈ {6, 8, 10, 12} and p_(L) ∈ {6, …, 9}, the final p_(L) − 1 backward-difference steps of the inter-zero descent m^((w_(L), 3)) → m^((w_(L), 2)) (gap g = m₃ − m₂) follow a single law parameterized by k_(ex) = w_(L)/2 + 4: an exit at j_(ex) = g − (p_(L) − 1) with value σ(k_(ex), p_(L)), a plateau of length L₂ = ⌊p_(L)/2⌋ − 1 at σ(k_(ex) − 1, p_(L)), a complementary parity offset σ(k_(ex) − 1, p_(L)) + (3 − 2(p_(L) mod 2))p_(L), a parity-shortened second plateau of length r₂ = L₂ − (1 − (p_(L) mod 2)) at σ(k_(ex) + 1, p_(L)), and an exact collision drop −Δ(T_(w_(L), m₂ + 1, p_(L))) at j = g. This revision (v1.0.1) re-anchors all Apéry, Frobenius, pseudo-Frobenius, and canonical-defect definitions explicitly on T = S + eℕ rather than S.

Open question. Odd-width inter-zero collisions: Independent spot checks (odd w_(L) ∈ {5, 7, 9}, p_(L) ∈ {6, …, 9}, and w_(L) ∈ {11, 13}, p_(L) ∈ {6, 9}) indicate the same exit timing j_(ex) = g − (p_(L) − 1), plateau lengths L₂ and r₂, and complementary offset π̄(p_(L)) as in Theorem (in the paper), with plateau base replaced by B = (3w_(L) + 2)p_(L) + 2 and profile [B + 2p_(L), B^(L₂), B + π̄p_(L), (B + 4p_(L))^(r₂), −Δ(T_(w_(L), m₂ + 1, p_(L)))]; no additional intermediate cycle appears. Prove this odd-width law symbolically.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-left-cliff-linearity-even-width-reproduction-1.0.1.zip |  | `502812ad2f79303171953539322537514656a8fd085573a961d8fbed992dd04e` | [Zenodo](https://zenodo.org/records/25822686/files/universal-left-cliff-linearity-even-width-reproduction-1.0.1.zip?download=1) |
| Jung_2026_universal-left-cliff-linearity-even-width.pdf |  | `6ab712f12d4c68aad37e22f67dc25ca086854f1d4b88b96bcbf3e4f6f22b16af` | [Zenodo](https://zenodo.org/records/25822686/files/Jung_2026_universal-left-cliff-linearity-even-width.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq107.py` (-ISB, -ISBO): `TOTAL: 184/184 passing checks`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25822686](https://doi.org/10.5281/zenodo.25822686) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25476461](https://doi.org/10.5281/zenodo.25476461) |

## Cite

```bibtex
@misc{jung25476460,
  author = {Jung, Henry Chan},
  title = {Left-Cliff Linearity and the Even-Width Inter-Zero Collision Law on T = S + eN (Certified Range)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25822686}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
