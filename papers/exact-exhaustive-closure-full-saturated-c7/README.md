# Exact Exhaustive Closure of the Full-Saturated C7 Branch and Unconditional Minimum Covers in PG(3,2)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25707175](https://doi.org/10.5281/zenodo.25707175) · [All versions: 10.5281/zenodo.25327979](https://doi.org/10.5281/zenodo.25327979) · [Zenodo record](https://zenodo.org/records/25707175)

**Keywords:** finite geometry, PG(3, 2), projective spreads, quotient bijection, exact exhaustive verification, minimum covering sets, B2AGI, Transoperability, Theory of Transoperability, ToT, $\mathrmPG(3, 2)$

## Abstract

We document the exact exhaustive closure of the full-saturated C₇ branch (M = 105, d = q = 6, dim S = 9, with K full-saturated) across all t ∈ {0, 1, 2, 3} and all dim (U_(i) ∩ K) ∈ {0, 1, 2}, establishing zero survivors conditional on the inherited constant-wing, origin-reduction, and dim S = 9 reductions. For the sole remaining branch t = 3 (three non-transverse rows each meeting K in dimension 1), the symmetry group Aut(E, 15, Z) partitions all 168 valid (r, t) maps across 5 Z-orbits (1,932 slots) into exactly 30 orbits, and an exact low-6-bit transverse quotient sweep checks 1,760,458,116 representative p-states (5,837,510,536 unweighted) with 0 survivors. We also record an integer-carry collision discovered in a prior quotient implementation (64 cosets collapsed to 40 values, repaired in one line to a 64/64 bijection without altering the t ∈ {1, 2} closure), a reduction from 9 to 6 to 0 axis terms on the 4,440-record intermediate ledger, and the unconditional minimum covering number over all 35 lines of PG(3, 2): 17 (down from conditional 21), with exactly 12 optimal covers (3 star-cone and 9 dual-subplane), plus pure non-marked minimum 18 (8 covers). Global C₇ closure outside the full-saturated / T₀ scope and independent replay of the 8-dimensional exclusion remain open.

Open question. Global C₇ closure outside the full-saturated / T₀ scope. This manuscript closes only the full-saturated branch (M = 105, d = q = 6, dim S = 9, K full-saturated) conditional on the inherited constant-wing, origin-reduction, and dim S = 9 assumptions. The remaining cases—including d = 7, 8, origin reduction, non-full-saturated configurations, and the global C₇ statement outside T₀—remain open. In particular, which hypotheses can be removed from the branch reduction?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-exhaustive-closure-full-saturated-c7-reproduction-1.0.2.zip |  | `be11d0fa0d679e5fadba7fdeb3bd453f52dbc3387382055fff4eae7d3ad42f88` | [Zenodo](https://zenodo.org/records/25707175/files/exact-exhaustive-closure-full-saturated-c7-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-exhaustive-closure-full-saturated-c7.pdf |  | `963810d22eb0c12616549a08c77b2a75916f4e1e34c7cc3894749f96b9881053` | [Zenodo](https://zenodo.org/records/25707175/files/Jung_2026_exact-exhaustive-closure-full-saturated-c7.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_flag13_c7_fullsat.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_flag13_c7_fullsat.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25707175](https://doi.org/10.5281/zenodo.25707175) |

## Cite

```bibtex
@misc{jung25327979,
  author = {Jung, Henry Chan},
  title = {Exact Exhaustive Closure of the Full-Saturated C7 Branch and Unconditional Minimum Covers in PG(3,2)},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25707175}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
