# Exact Dual-Ceiling Hierarchy, Orientation Flip, and Fourth-Moment Gap on Asymmetric Bounded Supports [-L, M]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25498756](https://doi.org/10.5281/zenodo.25498756) · [All versions: 10.5281/zenodo.25466485](https://doi.org/10.5281/zenodo.25466485) · [Zenodo record](https://zenodo.org/records/25498756)

**Keywords:** kurtosis minimization, asymmetric support, dual variance ceiling, fourth-moment gap, moment bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the exact two-point variance ceiling and phase diagram of the pinned-endpoint kurtosis-minimization problem from the symmetric interval [−M, M] to general asymmetric bounded supports [−L, M] with 0 < L < M. For a zero-mean random variable X supported on [−L, M] with mean absolute deviation d = 𝔼[|X|] and second moment v = 𝔼[X²], the admissible moment domain is 0 < d ≤ d_(harm)(L, M):= 2LM/(L + M) and v_(min)(d; L) ≤ v ≤ v_(hi)(d; L, M):= (L + M)d/2, where v_(min)(d; L):= d² for 0 < d ≤ L and v_(min)(d; L):= v_(L)(d; L):= L²d/(2L − d) for L < d ≤ d_(harm)(L, M) (so d² ≤ v < v_(L) is infeasible whenever d > L). Together with v_(R)(d; M):= M²d/(2M − d), we prove the exact algebraic dual-ceiling hierarchy d² ≤ v_(L)(d; L) < v_(R)(d; M) < v_(hi)(d; L, M) for every 0 < d < d_(harm)(L, M) (with v_(L) = d² uniquely at d = L), terminating in a triple coalescence v_(L) = v_(R) = v_(hi) = LM at d = d_(harm)(L, M). Across this partition, for 0 < d ≤ L the unpinned two-point law {−r₋, r₊} transitions from two feasible orientations (d² ≤ v ≤ v_(L)), to a single right-heavy orientation (v_(L) < v ≤ v_(R)), to total infeasibility (v > v_(R)); for L < d ≤ d_(harm), the lower boundary is v = v_(L) (attained only by {−L, r₊}) with the remaining two strips unchanged. Comparing the two endpoint-pinned three-point laws {−a₃, 0, M} and {−L, 0, b₃} against the unpinned fourth moment γ_(2pt)^(unpin)(d, v) = v²(4v/d² − 3) yields the exact factorization γ_3^R-γ_3^L=(6v(M-L))/(d)(v_hi-v)>0: pinning the shorter endpoint −L strictly dominates pinning +M on the entire interior v_(L) < v < v_(hi). All identities are certified in pure rational arithmetic with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-dual-ceiling-hierarchy-orientation-flip-reproduction-1.0.1.zip | 506,484 | `97038777c9dbe8aa0b521b1ebaca498aa86a0ddf85e5a763613987984be0a3f0` | [Zenodo](https://zenodo.org/records/25498756/files/exact-dual-ceiling-hierarchy-orientation-flip-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-dual-ceiling-hierarchy-orientation-flip.pdf](Jung_2026_exact-dual-ceiling-hierarchy-orientation-flip.pdf) | 291,017 | `9c7809a568b27476c4f42c297efa7696480dc76931704a3750b357a6ee7bca77` | [Zenodo](https://zenodo.org/records/25498756/files/Jung_2026_exact-dual-ceiling-hierarchy-orientation-flip.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_asym_dual_ceiling.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asym_dual_ceiling.py` (-ISB, -ISBO): `SUMMARY=6/6`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25498756](https://doi.org/10.5281/zenodo.25498756) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466486](https://doi.org/10.5281/zenodo.25466486) |

## Cite

```bibtex
@misc{jung25466485,
  author = {Jung, Henry Chan},
  title = {Exact Dual-Ceiling Hierarchy, Orientation Flip, and Fourth-Moment Gap on Asymmetric Bounded Supports [-L, M]},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25498756}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
