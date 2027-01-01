# Exact Periodicity and Resonant Singleton Spikes on the Left-Only Boundary wR = 0: Closed-Form Laws for wL = 1 and wL = 2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25768263](https://doi.org/10.5281/zenodo.25768263) · [All versions: 10.5281/zenodo.25522186](https://doi.org/10.5281/zenodo.25522186) · [Zenodo record](https://zenodo.org/records/25768263)

**Keywords:** numerical semigroups, trace ideal, anti-canonical ideal, conductor, Apéry set, left-only boundary, periodicity, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

Earlier work on the right-active half-quadrant mirror-shell law (10.5281/zenodo.25469537) showed that along d = 2 − w_(R) + (w_(L) + w_(R))m, x = p_(L)d + 2, e = x − d, the Apéry-representative anti-canonical-gap slice 𝒢_(I)(S) = {r ∈ {0, …, e − 1}: t_(r) ≤ a_(r) < i_(r)} of S = ⟨e, x − w_(L), …, x + w_(R)⟩ collapses on the left-only boundary w_(R) = 0 at m = 2p_(L) (yielding |𝒢_(I)| = 0 for w_(L) ∈ {1, 2}), while leaving larger m open after observing an isolated nonzero point (w_(L), p_(L), m) = (1, 6, 14) with |𝒢_(I)| = 8. Here we certify the w_(L) = 1 and w_(L) = 2 slices along w_(R) = 0 on the tested grid and document a parity contrast: for w_(L) = 2, |𝒢_(I)(S)| = max (0, 2p_(L) − 4 − 4((m − 1) mod p_(L))) is strictly periodic of period p_(L); for w_(L) = 1, writing m = k(p_(L) + 1) + r (k ≥ 1, 0 ≤ r ≤ p_(L)), the slice is quasi-periodic of period p_(L) + 1: off resonance (1 ≤ r ≤ p_(L)) it equals max (0, 2p_(L) − 2 − 4r) independently of k, whereas at the resonant points r = 0 (m = k(p_(L) + 1)) every active shell is a singleton (max_(q)|𝒢_(I, q)| = 1) and the cardinality grows linearly as k(p_(L) − 1) − 2. In particular, the previously anomalous value |𝒢_(I)| = 8 at (w_(L), p_(L), m) = (1, 6, 14) is the k = 2 resonant spike 2(6 − 1) − 2 = 8. A standalone pure-integer, division-free verifier (sys only) certifies 655/655 gate checks (including w_(L) ∈ {4, 6} exact periodicity T = j(p_(L) − 1) + 1 and the three w_(L) = 3, p_(L) = 6 singleton spikes) with shifted control (--negative) yielding 0/655.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-periodicity-resonant-singleton-spikes-left-reproduction-1.0.6.zip |  | `70bf6907563f45ffc82441ac997f1a4060455b03d268e5f5f3062532bb3159fb` | [Zenodo](https://zenodo.org/records/25768263/files/exact-periodicity-resonant-singleton-spikes-left-reproduction-1.0.6.zip?download=1) |
| Jung_2026_exact-periodicity-resonant-singleton-spikes-left.pdf |  | `209aeff6ed40d9faa95f4bbf049d73e25b3ca9fd1aeada2b2d6fec3aa5757cbf` | [Zenodo](https://zenodo.org/records/25768263/files/Jung_2026_exact-periodicity-resonant-singleton-spikes-left.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_25469537_wr0.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25768263](https://doi.org/10.5281/zenodo.25768263) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25638046](https://doi.org/10.5281/zenodo.25638046) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25623700](https://doi.org/10.5281/zenodo.25623700) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25547331](https://doi.org/10.5281/zenodo.25547331) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25522189](https://doi.org/10.5281/zenodo.25522189) |

## Cite

```bibtex
@misc{jung25522186,
  author = {Jung, Henry Chan},
  title = {Exact Periodicity and Resonant Singleton Spikes on the Left-Only Boundary wR = 0: Closed-Form Laws for wL = 1 and wL = 2},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25768263}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
