# The n=4 versus n=5 Threshold and Certified Single-Sample Balance Bounds in Online Contention Resolution

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25643059](https://doi.org/10.5281/zenodo.25643059) · [All versions: 10.5281/zenodo.25615843](https://doi.org/10.5281/zenodo.25615843) · [Zenodo record](https://zenodo.org/records/25643059)

**Keywords:** online contention resolution, single-sample OCRS, prophet inequality, exact rational verification, dynamic programming dual, Hoeffding inequality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let c^(*)(n) denote the optimal selectable balance for single-sample online contention resolution (OCRS) with n independent elements under an adversarial order fixed independently of activity, samples, and policy randomness, as formulated by Dughmi, Livanos, and Nuti (arXiv:2611.08673v1, 2026). We determine the exact threshold in n where half-balance breaks: for 2 ≤ n ≤ 4, c^(*)(n) = 1/2 is attained by an explicit 16-row randomized policy with quarter weights that does not need the arrival order in advance (it depends only on the samples of arrived elements and the total number of active samples), whereas c^(*)(1) = 1 trivially. By contrast, for n ≥ 5, exact dual certificates against every history-dependent online policy—even when the arrival order is known—give c^(*)(5) ≤ 272/545 ≈ 0.499083 (16 instances) and c^(*)(5) ≤ 323/647 (11 instances), strictly below 1/2. On the algorithmic side, we develop the direct Hoeffding reduction noted in Footnote 3 (p. 31) of arXiv:2611.08673v1 with an explicit factor (1 − p_(i)/2) and certify by exact interval subdivision (using monotonicity in the boundary parameter b) that Algorithm 3 is at least 0.48424-balanced and a shifted variant (δ = 0.014) is at least 0.48567-balanced. We also record tighter upper bounds for larger n (c^(*)(42) < 0.496216, c^(*)(82) < 0.496070, and limit bound < 0.495924), show that single-threshold policies reach at most 107545/215784 at n = 4, and exhibit a 61-element unequal example whose sentinel value 0.485820 lies below the uniform sentinel limit 0.486307.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| n-4-versus-n-5-threshold-reproduction-1.0.2.zip | 142,754 | `966b1afc885e504e49a40bc100fbae779d4058ed62eb6bff77165d9d8634eb4e` | [Zenodo](https://zenodo.org/records/25643059/files/n-4-versus-n-5-threshold-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_n-4-versus-n-5-threshold.pdf](Jung_2026_n-4-versus-n-5-threshold.pdf) | 98,477 | `488ef9c6c0ec32fbec4a46bab82b5e5f793dfc17478b4839e7820ba27858dd2a` | [Zenodo](https://zenodo.org/records/25643059/files/Jung_2026_n-4-versus-n-5-threshold.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `logs`, `sample-ocrs-threshold.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `sample_ocrs.lean`: `'SampleOCRS.thm16_lower_bound_breaks_0484_and_0485' does not depend on any axioms`
- `verify_sample_ocrs.c` (-O0, -O3): `SUMMARY passed=60 total=60 status=PASS_ALL FNV1A_64=f8d3dd1304c9855f`
- `check_independent_ocrs.py` (-ISB, -ISBO): `RESULT PASS`
- `verify_sample_ocrs.py` (-ISB, -ISBO): `SUMMARY passed=60 total=60 status=PASS_ALL FNV1A_64=f8d3dd1304c9855f`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25643059](https://doi.org/10.5281/zenodo.25643059) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25629272](https://doi.org/10.5281/zenodo.25629272) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615844](https://doi.org/10.5281/zenodo.25615844) |

## Cite

```bibtex
@misc{jung25615843,
  author = {Jung, Henry Chan},
  title = {The n=4 versus n=5 Threshold and Certified Single-Sample Balance Bounds in Online Contention Resolution},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25643059}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
