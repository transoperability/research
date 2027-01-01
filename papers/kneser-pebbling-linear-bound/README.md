# Linear Pebbling Upper Bounds for Odd Kneser Graphs K(2t+1,t)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25627205](https://doi.org/10.5281/zenodo.25627205) · [All versions: 10.5281/zenodo.25616428](https://doi.org/10.5281/zenodo.25616428) · [Zenodo record](https://zenodo.org/records/25627205)

**Keywords:** graph pebbling, Kneser graphs, weight function lemma, conic lemma, linear upper bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Akdogan and Yerger (arXiv:2612.37687v1, 2026) obtain weight-function pebbling bounds for Kneser graphs, prove π(K(9, 4)) ≤ 139, and ask in their Future Research section (p. 16) for improved general bounds for all Kneser graphs of the form K(2t + 1, t); they also record a computational conjecture (Conjecture 2, p. 17) that for t ≥ 55, π(K(2t + 1, t)) ≤ 0.045 n^(1.09)(lg n)^(0.545), where n = C(2t + 1, t). Using the canonical lex-pruned tree, group averaging under the root stabilizer S_(t) × S_(t + 1), and the Weight Function and Conic Lemmas, the bound π(K(2t + 1, t)) ≤ 2n (and π(K(2t + 1, t)) ≤ 2n − 1 for odd t) reduces to the exact inequality (t + 1)W_(raw)(t) < 2⌈t/2⌉C(2t + 1, t). This inequality is verified exactly for all 1 ≤ t ≤ 600; the general case for all t ≥ 1 is reduced to Vandermonde pair-majorization identities whose binomial link is checked symbolically and for t ≤ 600 (not yet proved end-to-end inside this note). Leaf-enhanced and self-lifted variants give sharper finite bounds: on K(9, 4) (n = 126), averaging the breadth-first strategy of Adauto et al. (from (16, 8, 8, 7), reproduced in, Sec. 4) with the full-leaf canonical strategy yields (16, 7, 7, 7), improving 141 and Theorem 10’s 139 to 132. For t = 4, 5, 6, 7, 8 we obtain upper bounds 132,500, 2007, 7243, 30472, improving the generalized-tree values 141,610, 2417, 9760, 43558 reported in, Table 2. Independent graph-level verification (check_independent_kneser_pebbling.py) passes 161/161 exact rational checks, the release verifier matches Python and C99 (with __uint128_t) byte-identically (FNV1A_64=4760c39b93baee39), and an archived Lean 4.35 file (not recompiled in the packaging sandbox) states the polynomial identities and finite checks, with the binomial link verified outside Lean symbolically and for t ≤ 600.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| kneser-pebbling-linear-bound-reproduction-1.0.1.zip |  | `efffebff9742f05cf2b78895b87af479ca0a61d5c3360eeb8e3e5c5999a67d37` | [Zenodo](https://zenodo.org/records/25627205/files/kneser-pebbling-linear-bound-reproduction-1.0.1.zip?download=1) |
| Jung_2026_kneser-pebbling-linear-bound.pdf |  | `d77a11fe49a8b8022ee8ff83eb862e5865a2ff639a2b046a9e8b6d59bddfabfb` | [Zenodo](https://zenodo.org/records/25627205/files/Jung_2026_kneser-pebbling-linear-bound.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `KneserLinearPebbling.lean`, `README.md`, `SHA256SUMS`, `check_independent_kneser_pebbling.out`, `check_independent_kneser_pebbling.py`, `kneser-pebbling-linear-bound-1.0.1.tex`, `verify_kneser_linear_pebbling.c`, `verify_kneser_linear_pebbling.out`, `verify_kneser_linear_pebbling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KneserLinearPebbling.lean`: `'AkdoganYergerLinearKneserPebbling.thm12_binomial_vertex_growth_universal' depends on axioms: [propext, Quot.sound]`
- `verify_kneser_linear_pebbling.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_kneser_pebbling.py` (-ISB, -ISBO): `RESULT 161/161 PASS`
- `verify_kneser_linear_pebbling.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25627205](https://doi.org/10.5281/zenodo.25627205) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616429](https://doi.org/10.5281/zenodo.25616429) |

## Cite

```bibtex
@misc{jung25616428,
  author = {Jung, Henry Chan},
  title = {Linear Pebbling Upper Bounds for Odd Kneser Graphs K(2t+1,t)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25627205}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
