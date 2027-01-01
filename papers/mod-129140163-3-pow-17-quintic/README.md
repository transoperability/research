# Mod-129140163 (3-pow-17) Quintic Perturbation Law and Exact v3 = 16 Resolution in the Odd-Cycle Luce-Mixture Laurent Tower

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25418181](https://doi.org/10.5281/zenodo.25418181) · [All versions: 10.5281/zenodo.25418180](https://doi.org/10.5281/zenodo.25418180) · [Zenodo record](https://zenodo.org/records/25418181)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, mod-129140163, 3-pow-17, quintic perturbation law

## Abstract

We lift the odd-cycle perturbation expansion of the two-component finite Luce-mixture Laurent tower from precision 3¹⁶ = 43,046,721 to precision 3¹⁷ = 129,140,163. First, we prove that the binomial-series sextic term satisfies v₃(C(1/2, 6)54⁶) = 19 rather than 18, so the quintic truncation remains exact through 3¹⁸ = 387,420,489; at 3¹⁷, only the degree-16 Hensel contribution T₁₆ ≡ 86,093,442 (mod 3¹⁷) activates (v₃ = 16) while T₁₇, …, T₂₀ vanish. Second, we prove a Wolstenholme-block unit-factorial identity at block size B = 3⁹ = 19,683 that reduces evaluation modulo 3¹⁷ to O(log₃n) arithmetic operations. Third, we resolve the exact 3-adic valuation of both t = 40 = (1111)₃ witnesses discovered at precision 3¹⁶: on the d₃ = 1 branch (q^(′) = 3,286, k = 7,186,849) and on the d₃ = 2 branch (q^(′) = 9,874, k = 21,594,805), we obtain y_(k) ≡ 86,093,442 = 2 ⋅ 3¹⁶ (mod 3¹⁷), establishing v₃(y_(k)) = 16 exactly in both cases. Finally, we establish the mod-9 quintic cancellation law t₅(27r + 7) ≡ 0 (mod 9) for all r ≥ 1 and show that t₅(k) ≡ 0 (mod 9) at all seven analyzed branch indices. All claims are independently checked by a standalone read-only Python verifier (48/48 PASS, DIFF=0).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mod-129140163-3-pow-17-quintic-reproduction-1.0.0.zip |  | `97e8bc5489e056c44fcd733ebb0b3a397b51287ce9c2cc9a79a801c48947fd88` | [Zenodo](https://zenodo.org/records/25418181/files/mod-129140163-3-pow-17-quintic-reproduction-1.0.0.zip?download=1) |
| Jung_2026_mod-129140163-3-pow-17-quintic.pdf |  | `2c34d98d8634922ae91c1ff9dc00b7577b49df6573af8f993793b2a437be226e` | [Zenodo](https://zenodo.org/records/25418181/files/Jung_2026_mod-129140163-3-pow-17-quintic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mod129140163_quintic.py` (-ISB, -ISBO): `TOTAL: 48/48 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25418181](https://doi.org/10.5281/zenodo.25418181) |

## Cite

```bibtex
@misc{jung25418180,
  author = {Jung, Henry Chan},
  title = {Mod-129140163 (3-pow-17) Quintic Perturbation Law and Exact v3 = 16 Resolution in the Odd-Cycle Luce-Mixture Laurent Tower},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25418181}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
