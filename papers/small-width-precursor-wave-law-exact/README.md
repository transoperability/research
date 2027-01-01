# The Small-Width Precursor Wave Law: Exact Mirror-Shell Classification at w = 1 and w = 2

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25481478](https://doi.org/10.5281/zenodo.25481478) · [All versions: 10.5281/zenodo.25469325](https://doi.org/10.5281/zenodo.25469325) · [Zenodo record](https://zenodo.org/records/25481478)

**Keywords:** numerical semigroups, canonical trace ideal, dual of the canonical ideal, precursor wave, sum parity, mirror shell, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study the small-width regime left open by OQ91 for the family S(w, m, p_(L)) = ⟨x − d, x − w, x − w + 1, …, x + w⟩ with d = 2 − w + 2wm, x = p_(L)d + 2, and multiplicity (shell modulus) e = x − d = (p_(L) − 1)d + 2, and determine by exact computation the residue-shell decomposition of tr (K(S)) C(S) at the widths w = 1 and w = 2 on the grid w = 2, 7 ≤ p_(L) ≤ 12 and w = 1, 9 ≤ p_(L) ≤ 13, with m₀ − 1 ≤ m ≤ p_(L) + 4. While the empty mirror shell q = p_(L), the single-interval contiguity of every active shell, the right endpoints, and the shared ceiling/step increment C(w, p_(L)) = (p_(L) − 1)w + 2 all persist verbatim down to w = 1, two striking new phenomena appear: (i) the onset threshold shifts earlier to m₀(w, p_(L)) = p_(L) − (4 − w) (one step early at w = 2 and two steps early at w = 1, before stabilizing at m₀ = p_(L) − 1 for all w ≥ 3), and (ii) the governing parity switches from p_(L) mod 2 alone to the sum parity σ = (w + p_(L)) mod 2 ∈ {0, 1}. On this grid, from m₀ onward the total gap obeys the unified linear law |G| = C(w, p_(L))(m − m₀) + (p_(L) + 2 − w − σ); a general proof is open. A standalone pure-integer verifier importing only sys certifies all 339/339 checks with zero floating-point operations, zero division or modulo operators, and a strict --negative control (0/339).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| small-width-precursor-wave-law-exact-reproduction-1.0.1.zip | 547,987 | `cb6faca7d28a5cd155ae05bcdfdd25d260651d577794aec09816ce5d5a4e2533` | [Zenodo](https://zenodo.org/records/25481478/files/small-width-precursor-wave-law-exact-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_small-width-precursor-wave-law-exact.pdf](Jung_2026_small-width-precursor-wave-law-exact.pdf) | 322,984 | `4ede1bcaf88552a3f5ac1a7e0c628de260b98d540d2042e0531a145009c98285` | [Zenodo](https://zenodo.org/records/25481478/files/Jung_2026_small-width-precursor-wave-law-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq92.py` (-ISB, -ISBO): `STATUS: PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25481478](https://doi.org/10.5281/zenodo.25481478) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469326](https://doi.org/10.5281/zenodo.25469326) |

## Cite

```bibtex
@misc{jung25469325,
  author = {Jung, Henry Chan},
  title = {The Small-Width Precursor Wave Law: Exact Mirror-Shell Classification at w = 1 and w = 2},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25481478}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
