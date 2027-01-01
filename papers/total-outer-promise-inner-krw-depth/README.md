# Total-Outer Promise-Inner KRW Depth Collapse and Gallager Check-Width Thresholds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25826829](https://doi.org/10.5281/zenodo.25826829) · [All versions: 10.5281/zenodo.25826828](https://doi.org/10.5281/zenodo.25826828) · [Zenodo record](https://zenodo.org/records/25826829)

**Keywords:** KRW conjecture, Karchmer-Wigderson games, formula depth, LDPC codes, Gallager threshold, promise functions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze the composition limits and LDPC parameters of Karchmer and Karchmer (arXiv:2612.41222, live index v1, December 24, 2026; [cs.CC]). First, for total outer F (D(F) = 2r ± O(log r)) and promise inner G_(β) on 𝒟_(β) = {0, 1}^(A_(G)) × C (3log₂r ≤ A_(G) ≤ r, where D(G_(β)) denotes KW protocol depth / promise De Morgan formula depth), we prove D(G_(β)) = (r + A_(G)) ± O(log r) and D(F⋄G_(β)) = (2r + A_(G)) ± O(log r) (also satisfying Meir 2025, Definition 1.5 strong composition). At A_(G) = ⌈3log₂r⌉, D(F⋄G) = D(F) + O(log r), giving ε = 0 (total KRW in Section 9 remains open). Second, for k-fold composition we solve the exact coupled recurrences C_(prom)(k) = (k + 1)r (giving promise upper bound D(G_(bal, prom)^(⋄k)) ≤ (k + 1)r + O(k²log r), lower bound 2r − O(log r), under k = o(r/log r)) and C_(tot)(k) = ⌊(3k + 1)/2⌋r (gap open for k ≥ 3). Third, within the four-branch single-table LDPC protocol cost model D_(proto) (modulo O(log) terms), linear duality proves 4D_(proto) ≥ 3(D(F) + D(G)) and 2(D_(proto) − D(F)) ≥ D(G). Fourth, we prove d_(L) = 2, d_(R) = 4 cannot achieve linear distance (multigraph Moore bound) whereas every d_(L) ≥ 3 (d_(R) = 6, δ = 1/16040) succeeds, Pareto-dominating Appendix A at (d_(L) = 5, d_(R) = 10, δ = 1/256) and sharpening (6, 12) to δ = 1/156. A pure-integer Python verifier checks all 13 test suites with zero floats.

Open question. (1) Can a multi-table or recursive block-coded total Boolean function beat ratio 3/4 and resolve Section 9 for total functions? (2) Does D(G_(bal, prom)^(⋄k)) ≥ (k + 1)r − O(klog r) hold, and is D(F^(⋄3)) equal to 4r ± O(log r) or 5r ± O(log r)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| total-outer-promise-inner-krw-depth-reproduction-1.0.0.zip |  | `1c05e529233c4d5051f975e1594fbfd4b8a9359ec5a364ffea040af69c99688f` | [Zenodo](https://zenodo.org/records/25826829/files/total-outer-promise-inner-krw-depth-reproduction-1.0.0.zip?download=1) |
| Jung_2026_total-outer-promise-inner-krw-depth.pdf |  | `c13dd5f8f0edd6f31b809f6f5a6c45ce7cb17e0d878dcd09d23dd310e5d6b091` | [Zenodo](https://zenodo.org/records/25826829/files/Jung_2026_total-outer-promise-inner-krw-depth.pdf?download=1) |

## Machine check before release

- `verify_krw_composition_bounds.py` (-ISB, -ISBO): `SUMMARY checks=13 fails=0 neg_mode=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826829](https://doi.org/10.5281/zenodo.25826829) |

## Cite

```bibtex
@misc{jung25826828,
  author = {Jung, Henry Chan},
  title = {Total-Outer Promise-Inner KRW Depth Collapse and Gallager Check-Width Thresholds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826829}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
