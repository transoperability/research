# Ancilla-Free Midpoint-Conjugation Compilation of Hypercube Movem Transversals in the Adjacent Young Basis A Technical Note on Open Question 2 of our earlier hypercube routing note

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25735815](https://doi.org/10.5281/zenodo.25735815) · [All versions: 10.5281/zenodo.25405599](https://doi.org/10.5281/zenodo.25405599) · [Zenodo record](https://zenodo.org/records/25735815)

**Keywords:** quantum Fourier transform, Move-m transversal, hypercube routing, adjacent transpositions, midpoint conjugation, controlled depth, Young orthogonal basis, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttMove$_m$ transversal

## Abstract

In the adjacent-transposition (Young-basis) model of the symmetric-group and wreath-product quantum Fourier transforms, compiling a non-adjacent bit-flip edge (u, u ⊕ 2^(ℓ)) of a hypercube Move_(m) transversal via naive sequential conjugation inflates total parallel depth to 2^(d + 1) − 2 − d with d = ⌈log₂m⌉ (equal to 2(m − 1) − d when m = 2^(d))—nearly twice the direct path depth m − 1 at powers of two. We show that symmetric midpoint conjugation eliminates both the sequential depth overhead and the need for any ancilla register. First, every single transposition (a, b) of span L = b − a ≥ 1 compiles into adjacent transpositions with exact Coxeter-minimal gate count 2L − 1, parallel depth 2⌊L/2⌋ + 1, and binary-controlled depth 1 (only the central swap is controlled; the uncontrolled flanking ladders cancel identically when the control is off). Second, for every integer m ≥ 2 with d = ⌈log₂m⌉, the closed index intervals [u, v] of all edges within each layer L_(t) of the trimmed MSB-to-LSB hypercube spanning tree are strictly pairwise disjoint. Compiling every layer in parallel therefore requires zero ancillas and achieves controlled-swap depth D_(ctrl)^(bin) = d (saturating the doubling lower bound inside the local adjacent basis), exact controlled-SWAP count m − 1, total parallel depth D_(total)^(mid)(m) = 2^(d) + d − 2 for every m ≥ 2 under the layer-sequential schedule (not claimed minimal; equal to m + d − 2 when m = 2^(d), while an explicit depth-3 circuit achieves optimality at m = 4), and exact total adjacent-swap count G_adj^mid(m) = ∑_=0^d-1 e_ (2^+1 - 1) (equal to (d − 1)m + 1 when m = 2^(d)). Pure integer Python verification (sys only; zero floats, divisions, or asserts) confirms all formulas and target routes across m = 2, …, 64 (453/453 checks, 2,079/2,079 target routes, dual-mode zero diff, negative control exit status 1, and unknown-flag exit status 2), and checks the optimal depth-3 circuit at m = 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ancilla-free-midpoint-conjugation-compilation-hypercube-reproduction-1.0.3.zip |  | `e6c15e42955fe3ced630b112a951feccc0b1a1c3ac8419a99fbe876e020db1f5` | [Zenodo](https://zenodo.org/records/25735815/files/ancilla-free-midpoint-conjugation-compilation-hypercube-reproduction-1.0.3.zip?download=1) |
| Jung_2026_ancilla-free-midpoint-conjugation-compilation-hypercube.pdf |  | `2bb103aa76210c25a8f126f9fa0f87d18367d2a94a594e81cbc1262ca119a63f` | [Zenodo](https://zenodo.org/records/25735815/files/Jung_2026_ancilla-free-midpoint-conjugation-compilation-hypercube.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_midpoint_hypercube.py` (-ISB, -ISBO): `SUMMARY passed=453 failed=0 routes=2079`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25735815](https://doi.org/10.5281/zenodo.25735815) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25679736](https://doi.org/10.5281/zenodo.25679736) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25669694](https://doi.org/10.5281/zenodo.25669694) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405600](https://doi.org/10.5281/zenodo.25405600) |

## Cite

```bibtex
@misc{jung25405599,
  author = {Jung, Henry Chan},
  title = {Ancilla-Free Midpoint-Conjugation Compilation of Hypercube Movem Transversals in the Adjacent Young Basis A Technical Note on Open Question 2 of our earlier hypercube routing note},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25735815}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
