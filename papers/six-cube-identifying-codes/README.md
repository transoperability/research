# Local identifying codes and locating-dominating codes in the six-dimensional hypercube

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25769560](https://doi.org/10.5281/zenodo.25769560) · [All versions: 10.5281/zenodo.24564408](https://doi.org/10.5281/zenodo.24564408) · [Zenodo record](https://zenodo.org/records/25769560)

**Keywords:** locating-domination, hypercube, identifying codes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the binary six-cube Q₆, the minimum size is 14 for local 1-identifying codes and 16 for locating-dominating codes. The value M^(L)(6) = 14 was established earlier in an 11 October 2026 manuscript by the GPT-6 Astra research project via 3-path normalization, a 61,970-step RUP/LRAT refutation, and a Lean 4 formalization, and independently on 12 December 2026 by Scheidl after our first release (27 November 2026). The present note gives an independent proof of M^(L)(6) = 14 by summing codeword shares over connected components with finite checks in Q₆, together with a single-unit DRAT refutation independent of the case analysis, and shows that one of Kéri’s optimal 12-word covers extends to an optimal 14-word local identifying code by adding two codewords. For locating-dominating codes, a 16-word construction meets the published lower bound of Honkala, Laihonen and Ranto, closing the 16 ≤ M^(LD)(6) ≤ 18 gap, and a companion DRAT refutation gives an independent lower bound. Counting opposite corners of squares shows that every optimal locating-dominating code has eight even and eight odd words. Every minimum local identifying code of Q₆ has no isolated codeword, and every minimum locating-dominating code of Q₆ is an independent set; these two statements rest on DRAT certificates, and together with the parity balance they imply that no 14-word local identifying code extends to a 16-word locating-dominating code and no 16-word locating-dominating code is local identifying (having at least 10 unseparated edges). Explicit codes, Lean checks of the constructions, and the certificates accompany the results; one large certificate is a separate companion file.

Open question. (1) Is the noncodeword degree profile (n₁, n₂, n₃) = (8, 8, 8) in each parity forced for every 16-word locating-dominating code of Q₆? All five archived 16-word witnesses realize (8, 8, 8) in both parities, but the counting inequalities of Section (in the paper) alone also permit (n₁, n₂, n₃, n₄) = (10, 6, 6, 2). (2) Does every 14-word local identifying code of Q₆ satisfy e = o = 7? All five archived 14-word witnesses satisfy e = o = 7, with m = 12 (three witnesses, component orders 6, 4, 4) or … Start here. Run python3 -I -B check_witnesses.py to reproduce all archived witness profiles, then inspect the degree histograms of codes/ld16_witness_*.txt.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_six-cube-identifying-codes.pdf |  | `c99de2601fd2893028a1957892a6db0c1b442bc30b8b92b99eb635014e373fb9` | [Zenodo](https://zenodo.org/records/25769560/files/Jung_2026_six-cube-identifying-codes.pdf?download=1) |
| six-cube-identifying-codes-reproduction-1.0.6.zip |  | `cfc06c6b70b15207d90d75aea3ed00fb4e8b76c7d69c88a56729619891d149b4` | [Zenodo](https://zenodo.org/records/25769560/files/six-cube-identifying-codes-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `CLAIM_STATUS.md`, `LICENSE`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TRUST_BASE.md`, `check_witnesses.py`, `codes`, `lean` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CoverExtension.lean`: `'CoverExtension.extension_counts' depends on axioms: [propext]`
- `LocalIdentifying.lean`: `'code_separates' depends on axioms: [propext]`
- `LocatingDominating.lean`: `'code_locating' depends on axioms: [propext]`
- `check_witnesses.py` (-ISB, -ISBO): `Structural profiles: D_12 internal_edges=4, all LID14 m>=10, all LD16 e=o=8 m=0 n1>=10`
- `replay.py` (-ISB, -ISBO): `PASS: all possible component profiles of a 13-word local identifying code excluded.`
- `audit_encodings.py` (-ISB, -ISBO): `q6_lid_k13_branchB_edge01.opb: 257 base rows and 6 symmetry rows match`
- `verify_12.py` (-ISB, -ISBO): `PASS: first-path-normalized exact tilings = 0. Gap counts: {7: 12, 13: 3, 14: 2, 20: 2, 21: 1, 24: 1, 25: 1, 36: 1}`
- `verify_13.py` (-ISB, -ISBO): `PASS: all possible component profiles of a 13-word local identifying code excluded.`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25769560](https://doi.org/10.5281/zenodo.25769560) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25637464](https://doi.org/10.5281/zenodo.25637464) |

## Cite

```bibtex
@misc{jung24564408,
  author = {Jung, Henry Chan},
  title = {Local identifying codes and locating-dominating codes in the six-dimensional hypercube},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25769560}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
