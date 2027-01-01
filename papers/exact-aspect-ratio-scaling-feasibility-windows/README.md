# Exact Aspect-Ratio Scaling, Feasibility Windows, and Global Fourth-Moment Dominance of Double-Pinned Three-Point Laws on [-L, M]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25483417](https://doi.org/10.5281/zenodo.25483417) · [All versions: 10.5281/zenodo.25466519](https://doi.org/10.5281/zenodo.25466519) · [Zenodo record](https://zenodo.org/records/25483417)

**Keywords:** kurtosis minimization, asymmetric support, double-pinned distribution, aspect ratio, fourth-moment dominance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We classify the two canonical double-pinned three-point laws on an asymmetric bounded interval [−L, M] (0 < L < M) with zero mean 𝔼[X] = 0, mean absolute deviation d = 𝔼[|X|] ∈ (0, d_(harm)(L, M)) where d_(harm)(L, M):= 2LM/(L + M), and second moment v = 𝔼[X²]: the right-interior law μ₊ on {−L, b, M} (0 < b < M) and the left-interior law μ₋ on {−L, −a, M} (0 < a < L). Solving their exact moment systems yields linear interior-atom trajectories b = 2L(v_(hi) − v)/D and a = 2M(v_(hi) − v)/D with v_(hi):= (L + M)d/2 and D:= 2LM − d(L + M) > 0, revealing a universal aspect-ratio lock b/a = L/M independent of (d, v). Their exact feasibility windows are governed by the dual variance ceilings v_(L):= L²d/(2L − d) and v_(R):= M²d/(2M − d): μ₊ is feasible on (v_(L), v_(hi)) (with p_(M) = 0 at v = v_(L)), while μ₋ is feasible on (v_(R), v_(hi)) (with p_(L) = 0 at v = v_(R)). On the entire joint window v_(R) < v < v_(hi), their exact fourth-moment difference factors completely as E_μ_+[X^4]-E_μ_-[X^4] = -4(M^2-L^2)(LM-v)(v_hi-v)(LM-d(L+M)+v)D^2 < 0. Thus placing the free interior atom on the longer positive side (0, M) strictly dominates placing it on the shorter negative side (−L, 0) globally across all asymmetric supports [−L, M]. All identities are certified by pure rational arithmetic with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-aspect-ratio-scaling-feasibility-windows.pdf](Jung_2026_exact-aspect-ratio-scaling-feasibility-windows.pdf) | 220,040 | `c2de43a872f962a9605d8941665588e7ca03370c97b11ce561d8425fd167abbc` | [Zenodo](https://zenodo.org/records/25483417/files/Jung_2026_exact-aspect-ratio-scaling-feasibility-windows.pdf?download=1) |
| exact-aspect-ratio-scaling-feasibility-windows-reproduction-1.0.1.zip | 363,566 | `cfe06bfcda5b5fe7bc1151485de94759c388345123df25338f20ad5c43b9f150` | [Zenodo](https://zenodo.org/records/25483417/files/exact-aspect-ratio-scaling-feasibility-windows-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_double_pinned_asym.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_double_pinned_asym.py` (-ISB, -ISBO): `SUMMARY=5/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25483417](https://doi.org/10.5281/zenodo.25483417) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466520](https://doi.org/10.5281/zenodo.25466520) |

## Cite

```bibtex
@misc{jung25466519,
  author = {Jung, Henry Chan},
  title = {Exact Aspect-Ratio Scaling, Feasibility Windows, and Global Fourth-Moment Dominance of Double-Pinned Three-Point Laws on [-L, M]},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25483417}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
