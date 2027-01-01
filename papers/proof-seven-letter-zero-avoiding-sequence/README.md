# A proof of the seven-letter zero-avoiding sequence of Shallit and Shallit

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25618606](https://doi.org/10.5281/zenodo.25618606) · [All versions: 10.5281/zenodo.25618605](https://doi.org/10.5281/zenodo.25618605) · [Zenodo record](https://zenodo.org/records/25618606)

**Keywords:** Hankel determinants, zero-avoiding sequence, paperfolding sequence, Chinese remainder theorem, quadratic forms, finite alphabet, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A sequence (a_(i))_(i ≥ 0) over ℤ is called zero-avoiding if every shifted Hankel determinant h_(s)(n) = det (a_(s + i + j))_(0 ≤ i, j < n) is nonzero for all s ≥ 0 and n ≥ 1. In arXiv:2612.10148v3, Cora Shallit and Jeffrey Shallit proved that an explicit 8-letter paperfolding sequence is zero-avoiding, and in Section 6 (Postscript) presented a 7-letter sequence A₇ over {23, 32,117,169,271,323,326} stated to be zero-avoiding, noting that the proof details would appear in a future paper. With no written proof found as of 23 December 2026, we give a complete proof of their Postscript claim. Using an anisotropic period-4 perturbation lemma over primes p ≡ 3 (mod 4), we show that for every s ≥ 0 and n ≥ 1, odd-shift determinants satisfy 9 ∤ h_(2k + 1)^(A₇)(n) (zero perturbation error mod 9) and even-shift determinants satisfy 121 ∤ h_(2k)^(A₇)(n) (via the anisotropic binary quadratic forms A² − 2B² and 2A² − B² over 𝔽₁₁, where −1 and 2 are quadratic non-residues). We also show that inside the (d_(1, 0) = d_(2, 0) = 0) 4-block Chinese remainder theorem (CRT) lifting family, 7 is the minimum achievable alphabet size; smaller alphabets outside this family are not ruled out.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| proof-seven-letter-zero-avoiding-sequence-reproduction-1.0.0.zip |  | `b5d2e16c4f659c56d7d6802ff6189ee2119ce1f2b0c0746e8e4d3d49bec046eb` | [Zenodo](https://zenodo.org/records/25618606/files/proof-seven-letter-zero-avoiding-sequence-reproduction-1.0.0.zip?download=1) |
| Jung_2026_proof-seven-letter-zero-avoiding-sequence.pdf |  | `740d2756541507a47ad10cc6fa485d9b74eedada6c445d348817087b40e71416` | [Zenodo](https://zenodo.org/records/25618606/files/Jung_2026_proof-seven-letter-zero-avoiding-sequence.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Shallit261210148SevenIntegerPostscript.lean`: `'ShallitSevenLetter.crt_aniso_lower_bound_seven' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_shallit_2612_10148_postscript.c` (-O0, -O3): `STATUS: PASS`
- `hk.py` (-ISB, -ISBO): `lambda check (A034947 starts 1,1,-1,1,1,-1,-1,1): [1, -1, 1, 1, -1, -1, 1, 1]`
- `verify_shallit_2612_10148_postscript.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618606](https://doi.org/10.5281/zenodo.25618606) |

## Cite

```bibtex
@misc{jung25618605,
  author = {Jung, Henry Chan},
  title = {A proof of the seven-letter zero-avoiding sequence of Shallit and Shallit},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618606}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
