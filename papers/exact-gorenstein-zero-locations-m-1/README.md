# Exact Gorenstein Zero Locations, the m=1 Twin-Bump Law, and the Linear 4w+2 Midpoint Spike on the Bounded Branches of ⟨ x-d, x-w, …, x+w ⟩

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25616909](https://doi.org/10.5281/zenodo.25616909) · [All versions: 10.5281/zenodo.25468062](https://doi.org/10.5281/zenodo.25468062) · [Zenodo record](https://zenodo.org/records/25616909)

**Keywords:** numerical semigroups, canonical trace ideal, Gorenstein zero, midpoint spike, colength, trace residue, B2AGI, Transoperability, Theory of Transoperability, ToT, trace residue. \textbfMSC 2020: 20M14, 13H10, 13D02

## Abstract

On the bounded branches d = 2 − w + 2wm (m ≥ 1) of the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2 and even period T = d + w = 2(wm + 1), we certify exact closed-form laws on the tested grid for four structural features left open by earlier work. For p = 2T + r (0 ≤ r < T), full-period sweeps show that the Gorenstein zeros (colen (tr (S)) = 0, μ(tr (S)) = 1) occur uniquely at {r₀, r₀ + T/2} (mod T) with r₀ ≡ (w − 2)m + 2 (mod T) for even w across (w, m) ∈ {(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (6, 1)}, and uniquely at r₀ ≡ 2(w − 1)m + 3 (mod T) for odd w across (w, m) ∈ {(3, 1), (3, 2), (5, 1), (5, 2), (7, 1), (7, 2)} (and also at (3, 3) and (4, 3)). Second, at m = 1 (d = w + 2), every non-Gorenstein class has μ(tr (S)) = 2w + 2; for even w ∈ {2, 4, 6}, colen = 1 identically, while for odd w ∈ {3, 5, 7}, colen = 2 at the twin bumps k ∈ {w, w + 2} and 1 elsewhere. Third, at m = 2, the rotated colength and generator counts lock onto the five-point stencil colen (0…4) = [0, w + 1, 2w + 2, w + 3, 3] and μ(0…4) = [1, 2w + 2, 2w + 1, 2w + 2, 2w + 2] for each tested w ∈ {3, 4, 5, 7}. Fourth, at m = 2, the midpoint k = T/2 = 2w + 1 produces a spike colen (T/2) = 4w + 3 and μ(T/2) = 4w + 2 at each tested odd w ∈ {3, 5, 7}, flanked by colen (T/2 ± 1) = w + 2 and μ(T/2 ± 1) = 2w + 2. Whether μ(T/2) = 4w + 2 persists for all odd w (and hence is unbounded) is conjectured, not certified here. All results are certified by a pure-integer Python verifier with zero floating-point operations and a failing negative control.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-gorenstein-zero-locations-m-1.pdf |  | `9cf233f184ed5c99dc19e9b683602887b5c505c667158e0141a5d61ef7affb32` | [Zenodo](https://zenodo.org/records/25616909/files/Jung_2026_exact-gorenstein-zero-locations-m-1.pdf?download=1) |
| exact-gorenstein-zero-locations-m-1-reproduction-1.0.4.zip |  | `77707fe3e251879f733525362dd2fe41772d00014b3fde3a824cbbde592501d3` | [Zenodo](https://zenodo.org/records/25616909/files/exact-gorenstein-zero-locations-m-1-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gorenstein_zeros.py` (-ISB, -ISBO): `SUMMARY: 10/10 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25616909](https://doi.org/10.5281/zenodo.25616909) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25604543](https://doi.org/10.5281/zenodo.25604543) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25553680](https://doi.org/10.5281/zenodo.25553680) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509086](https://doi.org/10.5281/zenodo.25509086) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468063](https://doi.org/10.5281/zenodo.25468063) |

## Cite

```bibtex
@misc{jung25468062,
  author = {Jung, Henry Chan},
  title = {Exact Gorenstein Zero Locations, the m=1 Twin-Bump Law, and the Linear 4w+2 Midpoint Spike on the Bounded Branches of ⟨ x-d, x-w, …, x+w ⟩},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25616909}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
