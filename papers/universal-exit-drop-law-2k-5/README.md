# Exit-Drop Law (2k - 5)pL + 2, Post-Drop Recovery σ(k - 2, pL), and Zero-Lattice Scaling for T = ⟨ S, e ⟩ Across wL ∈ {6, 7, 8}

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25816308](https://doi.org/10.5281/zenodo.25816308) · [All versions: 10.5281/zenodo.25472923](https://doi.org/10.5281/zenodo.25472923) · [Zenodo record](https://zenodo.org/records/25816308)

**Keywords:** numerical semigroups, Apéry set, canonical trace ideal, nearly Gorenstein, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

We revise Version 1.0.0 (prior DOI 10.5281/zenodo.25472924; concept DOI 10.5281/zenodo.25472923) to separate the interval-generated numerical semigroup S_(w_(L), m, p_(L)) = ⟨a, …, a + w_(L)⟩ (a = x − w_(L), d = 2 + w_(L)m, x = p_(L)d + 2) from the enlarged semigroup T_(w_(L), m, p_(L)) = ⟨e, a, …, a + w_(L)⟩ = S_(w_(L), m, p_(L)) + eℕ, where e = x − d < a is the multiplicity of T but not an element of S. For S, we prove the exact type formula δ = a − 1 − w_(L)⌊(a − 2)/w_(L)⌋, note that every S is nearly Gorenstein with residue 0 when w_(L) ∣ 2p_(L) and 1 otherwise, and separate three quantities side by side: Δ(T), S’s C–tr deficit reduced modulo e, and S’s C–tr deficit modulo its true multiplicity a. For T, we drop the uncertified width w_(L) = 5 and the false equivalence between Δ = 0 and near Gorensteinness, and certify the exit-drop and recovery law across all 28 triples with w_(L) ∈ {6, 7, 8} for j = 0, …, p_(L) + 2, including all 37 interior Phase 1 and Phase 2 steps (252 + 37 = 289/289 passing checks; 0/289 under --negative).

Open question. Can the three-phase law for Δ(T) be proved for all p_(L) ≥ 6 directly from the block-sum structure of Ap(T, e), and does the lattice k(r) = tr + 1 persist for all even w_(L) = 2t ≥ 6?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-exit-drop-law-2k-5.pdf |  | `0b966fbd101d0edc78ab21682c8a50952ade6fa6d196b084704381214a7d3faf` | [Zenodo](https://zenodo.org/records/25816308/files/Jung_2026_universal-exit-drop-law-2k-5.pdf?download=1) |
| universal-exit-drop-law-2k-5-reproduction-1.0.1.zip |  | `1f09afac3719e814db16a4a7b4af08df6780be1249a3a5c2b5285c430803e82a` | [Zenodo](https://zenodo.org/records/25816308/files/universal-exit-drop-law-2k-5-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exit_drop.py` (-ISB, -ISBO): `WITNESS wL=8 pL=8 m=36 delta=1 Delta(T)=50 S_mod_e=0 S_mod_a=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25816308](https://doi.org/10.5281/zenodo.25816308) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472924](https://doi.org/10.5281/zenodo.25472924) |

## Cite

```bibtex
@misc{jung25472923,
  author = {Jung, Henry Chan},
  title = {Exit-Drop Law (2k - 5)pL + 2, Post-Drop Recovery σ(k - 2, pL), and Zero-Lattice Scaling for T = ⟨ S, e ⟩ Across wL ∈ {6, 7, 8}},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25816308}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
