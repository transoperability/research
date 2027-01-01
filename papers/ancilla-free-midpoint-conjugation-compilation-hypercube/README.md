# Ancilla-Free Midpoint-Conjugation Compilation of Hypercube Move_m Transversals in the Adjacent Young Basis

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25405600](https://doi.org/10.5281/zenodo.25405600) · [All versions: 10.5281/zenodo.25405599](https://doi.org/10.5281/zenodo.25405599) · [Zenodo record](https://zenodo.org/records/25405600)

**Keywords:** quantum Fourier transform, Move\_m transversal, hypercube routing, adjacent transpositions, midpoint conjugation, controlled depth, Young orthogonal basis, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

In the adjacent-transposition (Young-basis) model of the symmetric-group and wreath-product quantum Fourier transforms, compiling a non-adjacent bit-flip edge (u, u ⊕ 2^(ℓ)) of a hypercube Move_(m) transversal via naive sequential conjugation inflates total parallel depth to 2(m − 1) − ⌈log₂m⌉—nearly twice the direct path depth m − 1. We show that symmetric midpoint conjugation eliminates both the sequential depth overhead and the need for any ancilla register. First, every single transposition (a, b) of span L = b − a ≥ 1 compiles into adjacent transpositions with exact Coxeter-minimal gate count 2L − 1, parallel depth 2⌊L/2⌋ + 1, and binary-controlled depth 1 (only the central swap is controlled; the uncontrolled flanking ladders cancel identically when the control is off). Second, for every integer m ≥ 2 with d = ⌈log₂m⌉, the closed index intervals [u, v] of all edges within each layer L_(t) of the trimmed MSB-to-LSB hypercube spanning tree are strictly pairwise disjoint. Compiling every layer in parallel therefore requires zero ancillas and achieves controlled-swap depth D_(ctrl)^(bin) = ⌈log₂m⌉ (saturating the universal doubling lower bound inside the local adjacent basis) and exact controlled-SWAP count m − 1, while for m = 2^(d) achieving total parallel depth m + d − 2 (only d − 1 uncontrolled layers above the direct path bound m − 1) and total adjacent-swap count (d − 1)m + 1. Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all formulas and target routes across m = 2, …, 64 (327/327 checks, 2,079/2,079 target routes, dual-mode zero diff, and negative control exit status 1).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ancilla-free-midpoint-conjugation-compilation-hypercube-reproduction-1.0.0.zip | 96,885 | `8224b5db7779625a5eb7b2dc5cc06b7a500c054ee4f980e4e2c213802462fd15` | [Zenodo](https://zenodo.org/records/25405600/files/ancilla-free-midpoint-conjugation-compilation-hypercube-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_ancilla-free-midpoint-conjugation-compilation-hypercube.pdf](Jung_2026_ancilla-free-midpoint-conjugation-compilation-hypercube.pdf) | 88,057 | `5eff2bb8fe174ef01b45902064ffefa4603f47e0f20393bba1c08092a72c5420` | [Zenodo](https://zenodo.org/records/25405600/files/Jung_2026_ancilla-free-midpoint-conjugation-compilation-hypercube.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq2.py` (-ISB, -ISBO): `SUMMARY passed=327 failed=0 routes=2079`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405600](https://doi.org/10.5281/zenodo.25405600) |

## Cite

```bibtex
@misc{jung25405599,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Midpoint-Conjugation Compilation of Hypercube Move_m Transversals in the Adjacent Young Basis},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405600}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
