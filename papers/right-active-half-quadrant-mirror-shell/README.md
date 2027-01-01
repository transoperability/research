# The Right-Active Half-Quadrant Mirror-Shell Law: Certified Decoupling on a Finite Grid with wL ≥ 0, wR ≥ 1 and Collapse at wR = 0, m = 2pL

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25604683](https://doi.org/10.5281/zenodo.25604683) · [All versions: 10.5281/zenodo.25469536](https://doi.org/10.5281/zenodo.25469536) · [Zenodo record](https://zenodo.org/records/25604683)

**Keywords:** numerical semigroups, trace ideal, anti-canonical ideal, conductor, Apery set, asymmetric window, phase boundary, trace residue, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, trace residue. \textbfMSC 2020: 20M14, 13H10, 13D02

## Abstract

In earlier work on asymmetric interval-plus-multiplicity semigroups S = ⟨e, x − w_(L), …, x + w_(R)⟩ with w_(L) > w_(R) ≥ 1, along d = 2 − w_(R) + Wm, x = p_(L)d + 2, e = x − d (W = w_(L) + w_(R)), we certified that the Apéry-representative anti-canonical-gap slice 𝒢_(I)(S) = {r ∈ {0, …, e − 1}: t_(r) ≤ a_(r) < i_(r)} (comparing the trace tr (K(S)) = K(S) + I(S) against the anti-canonical ideal I(S) = (S: K(S)), distinct from the conductor D(S) = (S: ℕ) = F(S) + 1 + ℕ) decouples cleanly into separate roles for w_(L), w_(R), and W. Here we certify that the exact same decoupling law holds without modification on a finite grid of 12 generator pairs in the right-active half-quadrant w_(L) ≥ 0, w_(R) ≥ 1 (p_(L) ∈ {6, 7, 8}, m ∈ {2p_(L), 2p_(L) + 1, 2p_(L) + 2}; extension to the whole half-quadrant is conjectured and a uniform proof remains open), including the degenerate right-only slice w_(L) = 0 (where ceiling and steady-state slope lock to the constant C = 2 independent of both w_(R) and p_(L) on the tested grid), the opposite-asymmetry regime w_(L) < w_(R), and the symmetric diagonal w_(L) = w_(R). Conversely, at w_(R) = 0 (left-only intervals plus e, ⟨e, x − w_(L), …, x⟩) and m = 2p_(L), p_(L) ∈ {6, 7, 8}, the law fails: 𝒢_(I)(S) is empty for w_(L) ∈ {1, 2}, consists of singletons of total size 2p_(L) − 4 for w_(L) = 3, and has maximum shell count 2 confined below q = p_(L) for w_(L) = 4; for other m the slice at w_(R) = 0 is not governed by these values (e.g., w_(L) = 1, p_(L) = 6, m = 14 gives |𝒢_(I)| = 8), and its general description is left open. A pure-integer, division-free verifier (sys only) certifies 410/410 gate checks across 12 active pairs (w_(L) = 0, w_(L) < w_(R), and w_(L) = w_(R)), 4 collapsed boundary families (w_(R) = 0), and the 2 conductor-versus-anti-canonical examples in Remark; its shifted control (--negative) yields 0/410 passing checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| right-active-half-quadrant-mirror-shell-reproduction-1.0.3.zip |  | `c5ebbf8e2711b330a0517f7a00490ba9f58491b15a47fd6f64d5ea55a21a1d88` | [Zenodo](https://zenodo.org/records/25604683/files/right-active-half-quadrant-mirror-shell-reproduction-1.0.3.zip?download=1) |
| Jung_2026_right-active-half-quadrant-mirror-shell.pdf |  | `26587395506af7799f4507a16ec2cbf9d7ec84f61ffe184584c4ad474c24bb03` | [Zenodo](https://zenodo.org/records/25604683/files/Jung_2026_right-active-half-quadrant-mirror-shell.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_right_active.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25604683](https://doi.org/10.5281/zenodo.25604683) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553789](https://doi.org/10.5281/zenodo.25553789) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509200](https://doi.org/10.5281/zenodo.25509200) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469537](https://doi.org/10.5281/zenodo.25469537) |

## Cite

```bibtex
@misc{jung25469536,
  author = {Jung, Henry Chan},
  title = {The Right-Active Half-Quadrant Mirror-Shell Law: Certified Decoupling on a Finite Grid with wL ≥ 0, wR ≥ 1 and Collapse at wR = 0, m = 2pL},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25604683}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
