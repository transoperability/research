# Universal All-n Canalizing (n-2)-Observability for Asynchronous Boolean Gene Regulatory Networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25613391](https://doi.org/10.5281/zenodo.25613391) · [All versions: 10.5281/zenodo.25406484](https://doi.org/10.5281/zenodo.25406484) · [Zenodo record](https://zenodo.org/records/25613391)

**Keywords:** Boolean GRN, asynchronous dynamics, canalization, observability, hypercube cuts, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT, Boolean gene regulatory networks, Lean~4 formal verification

## Abstract

Can a single canalizing gene prevent two distinct steady states of an arbitrarily large asynchronous Boolean gene regulatory network from looking identical on every (n − 2)-gene reporter panel? We prove that it can, for every dimension n ≥ 3, without unateness, nested canalization, threshold structure, equal-size, or antipodality assumptions. In the asynchronous logical framework of René Thomas (1981) and the canalizing-rule framework of Stuart Kauffman (1969), we establish a universal all-n obstruction: whenever F: {0, 1}^(n) → {0, 1}^(n) has at least one canalizing gene i (self-canalizing or externally canalizing), no two distinct asynchronous bottom strongly connected components (BSCCs) A ≠ B can share identical projections across all C(n, 2) panels of size n − 2. All three proof cases—self-canalizing trap, self-canalizing repeller, and external canalization (for both n ≥ 4 and n = 3)—are mechanized directly over arbitrary n ≥ 3 in pure Init Lean 4 (AllNCanalizingObservabilityAddendum.lean, repaired in v1.0.5 to enforce p ≠ q in AliasedNMinus2 and in the trap case; static audit confirms 16/16 distinct call sites, pending re-compilation in a Lean 4 environment). We pair the theorem with an exact two-axis sharpness boundary verified by dual-mode pure Python replay: aliasing becomes possible both when the panel shrinks to k = n − 3 (witness F_(5, can) at n = 5, k = 2 with a nested-canalizing gene) and when the canalizing-gene count drops to zero (witnesses F_(maj, 4) at n = 4, k = 2 and F_(5, noncan) at n = 5, k = 3). Keywords: Boolean gene regulatory networks; asynchronous dynamics; canalization; observability; hypercube cuts; Lean 4 formal verification.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-all-n-canalizing-n-2-reproduction-1.0.5.zip |  | `9c057451a34d3f2c4c30e0a9e0d802efcc3c0232e63842392544c613e32fb2f2` | [Zenodo](https://zenodo.org/records/25613391/files/universal-all-n-canalizing-n-2-reproduction-1.0.5.zip?download=1) |
| Jung_2026_universal-all-n-canalizing-n-2.pdf |  | `f54d21646f522e851ee870d8f45f505060b81b4ade545c8673ecf0cbaa23de29` | [Zenodo](https://zenodo.org/records/25613391/files/Jung_2026_universal-all-n-canalizing-n-2.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`AllNCanalizingObservabilityAddendum.lean`, `CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_all_n_canalizing_observability_addendum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AllNCanalizingObservabilityAddendum.lean`: ` Quot.sound]`
- `verify_all_n_canalizing_observability_addendum.py` (-ISB, -ISBO): `ALL_CHECKS_PASS=TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25613391](https://doi.org/10.5281/zenodo.25613391) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25557035](https://doi.org/10.5281/zenodo.25557035) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25545121](https://doi.org/10.5281/zenodo.25545121) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25510356](https://doi.org/10.5281/zenodo.25510356) |
| 1.0.1 | 2026-12-19 | [10.5281/zenodo.25406485](https://doi.org/10.5281/zenodo.25406485) |

## Cite

```bibtex
@misc{jung25406484,
  author = {Jung, Henry Chan},
  title = {Universal All-n Canalizing (n-2)-Observability for Asynchronous Boolean Gene Regulatory Networks},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613391}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
