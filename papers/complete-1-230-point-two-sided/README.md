# Complete 1,230-Point Two-Sided Skewness Ledger via Kink-Contact Three-Point Duality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25423677](https://doi.org/10.5281/zenodo.25423677) · [All versions: 10.5281/zenodo.25423676](https://doi.org/10.5281/zenodo.25423676) · [Zenodo record](https://zenodo.org/records/25423677)

**Keywords:** moment problem, skewness, MAD, duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a probability distribution X on [0, 1] with prescribed mean μ = L ∈ (0, 1), mean absolute deviation d = 𝔼|X − μ| ∈ (0, 2LR] (where R = 1 − L), and central variance v = 𝔼[(X − μ)²] ∈ [v_(min)(L, d), d/2], the companion two-sided skewness ledger closed 604/1,230 benchmark points on both sides while leaving 626 lower bounds open inside the mirrored upper band v ∈ (v_(2pt)^(L), d/2]. Here we close all 626 remaining lower bounds in closed rational form by certifying the kink-contact right-anchored three-point law {−a^(*), 0, +R} with a^(*) = 2v/d − R together with a global piecewise-quadratic dual certificate ϕ(y) = c₁y + c₂|y|+c₃y². Exact factorization yields ϕ(y) − y³ = −y(y + a^(*))² ≥ 0 on [−L, 0] and ϕ(y) − y³ = y(R − y)(y + 2a^(*) + R) ≥ 0 on [0, R], attaining μ₃^(max)(L, d, v) = v(2R − 2v/d) for every v ∈ [v_(2pt)^(R), d/2] and interpolating continuously between the right two-point law at v = v_(2pt)^(R) and the upper wall law at v = d/2. Applying mirror duality μ₃^(min)(L, d, v) = −μ₃^(max)(R, d, v) closes all 626 open entries and establishes a complete 1,230/1,230 exact rational ledger (0 open) with 110 zero-width points and 194 symmetric interior two-point pairs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_complete-1-230-point-two-sided.pdf |  | `dabcabfae17e9679b6ba7021d923297695727fb3fdb08e636efaa48aed4b139a` | [Zenodo](https://zenodo.org/records/25423677/files/Jung_2026_complete-1-230-point-two-sided.pdf?download=1) |
| complete-1-230-point-two-sided-reproduction-1.0.0.zip |  | `ee4b7a253594398ef6dd364bdd219cafbb3eaee86c1d869121bb4b95fb772e2c` | [Zenodo](https://zenodo.org/records/25423677/files/complete-1-230-point-two-sided-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_complete_twosided.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_complete_twosided.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25423677](https://doi.org/10.5281/zenodo.25423677) |

## Cite

```bibtex
@misc{jung25423676,
  author = {Jung, Henry Chan},
  title = {Complete 1,230-Point Two-Sided Skewness Ledger via Kink-Contact Three-Point Duality},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25423677}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
