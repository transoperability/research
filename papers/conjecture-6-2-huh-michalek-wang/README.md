# Coefficientwise basis-cover inequalities for all matroids of rank four

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.12 · 2026-12-30 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25772984](https://doi.org/10.5281/zenodo.25772984) · [All versions: 10.5281/zenodo.25550407](https://doi.org/10.5281/zenodo.25550407) · [Zenodo record](https://zenodo.org/records/25772984)

**Keywords:** matroids, basis polynomials, correlation inequalities, symmetric exchange, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For every finite matroid of rank four, we prove a coefficientwise version of the basis-cover inequality conjectured by Huh, Michałek, Wang and Xiao. Their probability inequality holds for matroids representable over a field. Our proof in rank four allows arbitrary matroids and arbitrary nonnegative weights for which the basis distribution is defined. For the partition into four singletons, the coefficient comparison splits into terms indexed by partitions of twelve positions into two sets of six. A term may have a deficit of up to 24. We distribute it among eight neighboring partitions and count the inverse exchanges at each neighbor. A cover decomposition leaves five nontrivial types. Finite exact-arithmetic programs check the local bounds, Table [budget], the cover reductions, and the 𝔽₁₆ deficit witness; the exchange, completeness, and counting arguments appear in the text. The conjecture in unrestricted rank remains open.

Open question. Open: (1) Rank-five singleton charging: For finite matroids of rank five and the five-singleton cover, does inverse-exchange charging still absorb every negative partition, or does a counterexample exist? (2) Equality characterization: Beyond x_(B)^(m − r), which monomials attain equality in (in the paper) for rank-four matroids? (3) Formalization: Can the finite label-placement completeness rules in Section (in the paper) be formalized in a proof assistant? (A literature check through December … Start here: From the extracted archive, run python3 -I -B witness/witness.py and python3 -I -B margins.py to reproduce the rank-four deficit −24, neighbor surpluses [486,457,471,511,457,414,435,473], and minimum balance 8; the first rank-five test …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_conjecture-6-2-huh-michalek-wang.pdf |  | `f32dd46d258a6fd778b72618f490856ccb936a238285511b5190be6a73087e6c` | [Zenodo](https://zenodo.org/records/25772984/files/Jung_2026_conjecture-6-2-huh-michalek-wang.pdf?download=1) |
| conjecture-6-2-huh-michalek-wang-reproduction-1.0.12.zip |  | `eb8937650095bb6900c09da281a0e08d95009a530a574fe0cbca02fef3985445` | [Zenodo](https://zenodo.org/records/25772984/files/conjecture-6-2-huh-michalek-wang-reproduction-1.0.12.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `Huh2610Rank3MatroidCorrelation.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c_out.txt`, `paper.tex`, `py_out.txt`, `verify_huh_2610_rank3_correlation.c`, `verify_huh_2610_rank3_correlation_6zero.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.cpp` (-O0, -O3): `6 off H, D 8365427 J 8365427 positive ties 0 0`
- `check_mixed.py` (-ISB, -ISBO): `[(4, 24), (6, 56), (8, 128), (10, 72), (12, 48), (14, 32), (16, 40), (18, 48), (20, 128), (21, 32), (22, 144), (23, 32),`
- `check_prices.py` (-ISB, -ISBO): `32 exceptional rows {'tables': 71, 'supply': 87360, 'demand': 6711} PASS`
- `check_realizable_sample.py` (-ISB, -ISBO): `RANDOM_REALIZABLE_PASS: matroids=60 monomials=875232 violations=0 min_diff=0`
- `halves.py` (-ISB, -ISBO): `no coloop ratio 176/169 neighbor surplus 24 PASS`
- `margins.py` (-ISB, -ISBO): `All seven types checked.`
- `replay.py` (-ISB, -ISBO): `Completed the four Python checks. Compile and run verify.cpp (command above) for the fifth.`
- `short_cover.py` (-ISB, -ISBO): `{'atoms': 42, 'covers': 27, 'vectors': 3062, 'nontrivial': 204, 'direct': 190, 'joint': 11, 'F': 1, 'J': 1, 'D': 1} PASS`
- `verify_files.py` (-ISB, -ISBO): `25 files verified.`
- `determinant.py` (-ISB, -ISBO): `squarefree coefficients LHS RHS difference 20640 129642 109002`
- `witness.py` (-ISB, -ISBO): `m,complement, nT,nU,K,NL,S [6, 6, 9, 8, 13, 13] [13, 13, 12, 10, 10, 10] 12 13 131 7 473`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.12 | 2026-12-30 | [10.5281/zenodo.25772984](https://doi.org/10.5281/zenodo.25772984) |
| 1.0.11 | 2026-12-30 | [10.5281/zenodo.25764223](https://doi.org/10.5281/zenodo.25764223) |
| 1.0.9 | 2026-12-29 | [10.5281/zenodo.25753043](https://doi.org/10.5281/zenodo.25753043) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25746408](https://doi.org/10.5281/zenodo.25746408) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25741104](https://doi.org/10.5281/zenodo.25741104) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25737149](https://doi.org/10.5281/zenodo.25737149) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25735436](https://doi.org/10.5281/zenodo.25735436) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617198](https://doi.org/10.5281/zenodo.25617198) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607589](https://doi.org/10.5281/zenodo.25607589) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25550408](https://doi.org/10.5281/zenodo.25550408) |

## Cite

```bibtex
@misc{jung25550407,
  author = {Jung, Henry Chan},
  title = {Coefficientwise basis-cover inequalities for all matroids of rank four},
  year = {2026},
  version = {1.0.12},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25772984}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
