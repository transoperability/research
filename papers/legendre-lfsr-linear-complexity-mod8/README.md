# Linear Complexity of Binary Legendre Sequences: An Exact Four-Way Mod-8 Dichotomy, Checked on Every Odd Prime Below One Thousand

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.24984090](https://doi.org/10.5281/zenodo.24984090) · [All versions: 10.5281/zenodo.24869014](https://doi.org/10.5281/zenodo.24869014) · [Zenodo record](https://zenodo.org/records/24984090) · [한국어](README_KO.md)

**Keywords:** Legendre sequences, linear complexity, finite fields, Berlekamp-Massey, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an odd prime p and an initial bit s_0, let s be the periodic binary Legendre sequence s_0,0/1,… of period p, where the i-th bit records whether i is a quadratic nonresidue modulo p. Its linear complexity over F_2 equals L(s)=p-deg gcd(x^p+1,S(x)), with S the generating polynomial of one period. The residue class p mod 8 and the bit s_0 select an exact formula in p. The two choices of s_0 differ by exactly one in every residue class: the half-period collapse L∈{(p-1)/2,(p+1)/2} occurs for p≡1,7 (mod 8), the near-full regime L∈{p-1,p} for p≡3,5 (mod 8), and the shift is +1 or -1 according to the parity of (p-1)/2. We reproduce the classical formulas of Ding, Helleseth and Shan (1998), write out the two initial-bit cases, and check their exact values independently. We check this on all 167 odd primes below 1000 and both initial bits (334 sequences) by exact polynomial gcd in F_2[x], cross-check by an independent Berlekamp–Massey implementation on all 45 odd primes up to 200, and confirm that no sequence violates the unit-shift law. Three controls compare the formulas with Mersenne-period m-sequences, a specified one-bit flip at p=17, and a composite modulus. The bundled Lean file checks the arithmetic of the tabulated function of p and s_0, including the unit shift.Version note. The title-page author block now uses the standard affiliation line (B2AGI · TRANSOPERABILITY) and a linked ORCID, as in our other records. The text, proofs and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_legendre-lfsr-linear-complexity-mod8.pdf](Jung_2026_legendre-lfsr-linear-complexity-mod8.pdf) | 68,492 | `md5:7cc3642f819448f7d9be0d6ec2a9496e` | [Zenodo](https://zenodo.org/records/24984090/files/Jung_2026_legendre-lfsr-linear-complexity-mod8.pdf?download=1) |
| legendre-lfsr-linear-complexity-mod8-1.0.1.zip | 81,607 | `md5:e4c034902fe3c55179950363478ce327` | [Zenodo](https://zenodo.org/records/24984090/files/legendre-lfsr-linear-complexity-mod8-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984090](https://doi.org/10.5281/zenodo.24984090) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24869016](https://doi.org/10.5281/zenodo.24869016) |

## Cite

```bibtex
@misc{jung24869014,
  author = {Jung, Henry Chan},
  title = {Linear Complexity of Binary Legendre Sequences: An Exact Four-Way Mod-8 Dichotomy, Checked on Every Odd Prime Below One Thousand},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24984090}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
