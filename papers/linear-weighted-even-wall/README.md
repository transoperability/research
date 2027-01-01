# Correction: A Sidon-Set Counterexample to the Even-Redundancy Distance-Six Bound and the Surviving Linear-Weight Sieve Algebra

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-28 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25709357](https://doi.org/10.5281/zenodo.25709357) · [All versions: 10.5281/zenodo.25397586](https://doi.org/10.5281/zenodo.25397586) · [Zenodo record](https://zenodo.org/records/25709357)

**Keywords:** correction, binary linear codes, minimum distance 6, Sidon sets, Cauchy-Schwarz inequality, linear stratum weights, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Version 1.0.0 of this work (doi:10.5281/zenodo.25397587) claimed a universal upper bound n_0(2m) ≤ ⌊ 2^m / √(3) ⌋ + 10 on the length of binary linear codes of even redundancy and minimum distance at least six, together with a finite bound at redundancy twenty and a positive-density +9 corollary. Those coding-theory claims are false and are formally retracted in this correction. Adding an overall parity bit to the [191,176, 5] code of Czerwinski and Pott (equivalently, taking the parity-check columns (1, v)^(T) for v in their explicit 192-element Sidon set) produces a [192,176, 6] code (with A₆ = 2,028,096) proving n₀(16) ≥ 193 > 157, directly refuting the claimed bound and showing that the external moment-sieve reduction imported from earlier reports does not hold for general minimum-distance-six codes. By contrast, the internal algebraic results remain valid strictly inside the abstract moment-sieve system 𝒮: the linear-weight Cauchy–Schwarz certificate, optimality C₃(λ) ≥ 54 of the penalty functional over admissible soft weights, empty-wedge sharpness at c = 8, and all shifted-polynomial positivity certificates. A standalone pure-integer Python script certifies both the counterexample and all retained algebraic identities in 584 exact checks.

Open question. (1) What is the exact value of n₀(16) above the certified lower bound 193 from Czerwinski and Pott’s [192,176, 6] code [cited in the paper]? (2) Can a valid, corrected moment inequality for binary linear codes of minimum distance 6 be paired with Lemma (in the paper) to establish sound upper bounds on n₀(2m)? Start here. Reproduce the certified 192-point Sidon counterexample (m = 8, n = 192, r = 16, A₆ = 2,028,096) and all 584 algebraic checks by running python3 -I -S -B verification/verify_linear_weighted_even_wall.py (and --negative for the perturbed …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| linear-weighted-even-wall-reproduction-1.0.9.zip |  | `cb82c0e67287ff11dc2712b0d81e3bfdb354ef720e1359d5bf9243b9fc7e90e2` | [Zenodo](https://zenodo.org/records/25709357/files/linear-weighted-even-wall-reproduction-1.0.9.zip?download=1) |
| Jung_2026_linear-weighted-even-wall.pdf |  | `473efcd97b808db5c33dfc3a6d86c2fd315dfab40c3220e85f0a1b31c7b9850e` | [Zenodo](https://zenodo.org/records/25709357/files/Jung_2026_linear-weighted-even-wall.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `manifest.json`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_linear_weighted_even_wall.py` (-ISB, -ISBO): `  total_checks            : 584`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-28 | [10.5281/zenodo.25709357](https://doi.org/10.5281/zenodo.25709357) |
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25702797](https://doi.org/10.5281/zenodo.25702797) |
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25696272](https://doi.org/10.5281/zenodo.25696272) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25691885](https://doi.org/10.5281/zenodo.25691885) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25676116](https://doi.org/10.5281/zenodo.25676116) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25663855](https://doi.org/10.5281/zenodo.25663855) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25645837](https://doi.org/10.5281/zenodo.25645837) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25643861](https://doi.org/10.5281/zenodo.25643861) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25642035](https://doi.org/10.5281/zenodo.25642035) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397587](https://doi.org/10.5281/zenodo.25397587) |

## Cite

```bibtex
@misc{jung25397586,
  author = {Jung, Henry Chan},
  title = {Correction: A Sidon-Set Counterexample to the Even-Redundancy Distance-Six Bound and the Surviving Linear-Weight Sieve Algebra},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25709357}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
