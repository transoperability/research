# Correction: Refutation of Unconditional n0(2m) Bounds under A3(C) ≥ n and Retained Half-Stratum Trimmed Sieve Polynomial Certificates

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25677623](https://doi.org/10.5281/zenodo.25677623) · [All versions: 10.5281/zenodo.25314351](https://doi.org/10.5281/zenodo.25314351) · [Zenodo record](https://zenodo.org/records/25677623)

**Keywords:** binary linear codes, correction, counterexample, Hamming code, half-stratum trimming, Weighted Cauchy-Schwarz, exact-integer polynomial certificates, B2AGI, Transoperability, Theory of Transoperability, ToT, Weighted Cauchy--Schwarz

## Abstract

This Version 1.0.2 correction supersedes Version 1.0.1 (doi:10.5281/zenodo.25549070) and withdraws all unconditional upper bounds on n₀(2m) claimed there. Under the definition used in Version 1.0.1—where n₀(r) is the smallest integer such that no binary linear [n, n − r, d] code C with d ≥ 3 and A₃(C) ≥ n exists for any n ≥ n₀(r)—we give an explicit [263,247, 3] counterexample at r = 16 with A₃(C) = 10,795 ≥ 263 (proving n₀(16) ≥ 264 > 164) and verify via binary Hamming codes that n₀(r) = 2^(r) for all r ≥ 3. We then isolate and preserve the self-contained algebraic results of the manuscript: (1) the half-stratum Markov trimming lemma () reducing the inverse-weight penalty from 3 to 6/δ conditional on the gap₂ inequality and stratum balance ∑_k=1^δ k n_k = 3δ; (2) the arithmetic sign-reversal check at (r, n, t, δ, ι) = (16,164,164, 33, 0) (−373,327,136 → +56,674,672); (3) the exact algebraic shared-factor identity (3α² − 2) at (α^**, D/n) = (√(2/3), 1/4); and (4) the shifted-variable exact-integer positivity certificates for the Case 1 (16 polynomials), Case 2 (3 cubics), Trimmed Case 3 (5 polynomials), and 104 finite algebraic tuples across r ∈ {14, 16, 18, 20}. All counterexample checks and retained polynomial certificates are independently verified by a standalone zero-division, zero-float pure-integer Python script. Keywords: binary linear codes; correction; counterexample; Hamming code; half-stratum trimming; Weighted Cauchy–Schwarz; exact-integer polynomial certificates.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| half-stratum-trimmed-sieve-reproduction-1.0.3.zip |  | `33eeb51fb9515fe38db0a6cdca3ad92be5678015e63a2b06482b6cd4dde6f62c` | [Zenodo](https://zenodo.org/records/25677623/files/half-stratum-trimmed-sieve-reproduction-1.0.3.zip?download=1) |
| Jung_2026_half-stratum-trimmed-sieve.pdf |  | `665ac8e7642111637681d9750fefe860b66953e1840c289bec68b9f8d424e200` | [Zenodo](https://zenodo.org/records/25677623/files/Jung_2026_half-stratum-trimmed-sieve.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `manifest.json`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_half_stratum_trimmed_sieve.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25677623](https://doi.org/10.5281/zenodo.25677623) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25641922](https://doi.org/10.5281/zenodo.25641922) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25549070](https://doi.org/10.5281/zenodo.25549070) |

## Cite

```bibtex
@misc{jung25314351,
  author = {Jung, Henry Chan},
  title = {Correction: Refutation of Unconditional n0(2m) Bounds under A3(C) ≥ n and Retained Half-Stratum Trimmed Sieve Polynomial Certificates},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677623}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
