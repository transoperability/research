# Single-Pivot Block Quantization and Multi-Slot Attainment in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25800994](https://doi.org/10.5281/zenodo.25800994) · [All versions: 10.5281/zenodo.25406913](https://doi.org/10.5281/zenodo.25406913) · [Zenodo record](https://zenodo.org/records/25800994)

**Keywords:** laminar hierarchy, jump-peel, multi-slot multiplicities, block quantization, single-pivot, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under strict integer convexity (q_(p) > 0), each site carries at most one tie slot at the common water level λ_(r), and Corollary 1 of (hereafter OQ26-C1) asserts that for k > r + 1 the deepest skipped level j = k − 1 always attains the fiber-tight outer spill a_(k − 1)^(max, ℱ(k)) on every nonempty reachable fiber ℱ_(r)(k) of any laminar chain of at least three rings (depth L + 1 ≥ 3). Here we address Open Question 1 of by relaxing strict convexity to allow multi-slot site multiplicities c_(p) ≥ 1 (e.g., piecewise-linear or linear sites with q_(p) = 0). Because a pre-peel site permutation σ ∈ S_(|S_(r)|) exhausts sites sequentially, it creates a single-pivot block constraint: every site before the unique pivot site p^(*) contributes all c_(p) slots, p^(*) contributes a partial block 1 ≤ r^(*) ≤ c_(p^(*)), and all later sites contribute zero. We establish five exact results: (i) a counterexample already at the smallest depth of three rings (depth 3, last index L = 2) showing that OQ26-C1’s unconditional attainment at j = k − 1 fails under multi-slot multiplicities (gap(1) = 1 > 0 on multislot_l3_c2); (ii) an exact necessary-and-sufficient single-pivot subset-sum characterization of all realizable ring tie-hit tuples (d_(r), …, d_(L)), corrected for overlap between 𝒫_(i) and 𝒮_(i); (iii) the Uniform-c Block Quantization Law (proved unconditionally here via a self-contained unit-slot attainment lemma): whenever all sites share multiplicity c ≥ 2 and c ∣ m_(r), a_(k − 1)^(*, ℱ(k)) = c⌊a_(k − 1)^(max, ℱ(k))/c⌋ and gap(k − 1) = a_(k − 1)^(max, ℱ(k)) mod c; (iv) an exact bidirectional O(m_(r)|S_(r)|) dynamic program (for nonempty rings) for a_(j)^(*, ℱ(k)) via sliding-window prefix sums (beating the naive O(L ⋅ m_(r) ⋅ |S_(r)|) bound); and (v) a modular healing obstruction: when c ∣ m_(r) and all sites have multiplicity c ≥ 2 except one unit site (c_(p) = 1), every realizable suffix count satisfies a_(i) ≡ 0, 1, or −1 (mod c), forcing gap(k − 1) > 0 whenever a_(k − 1)^(max, ℱ(k)) mod c ∉ {0, 1, c − 1}. Pure-integer dual-mode verification across 10 curated instances (ring counts L + 1 ∈ {3, 4, 5}; 231 box-feasible ring-tuple checks spanning 78 realizable tuples and 20 fiber tuples) plus 7 extra witnesses (including c = 4 obstruction and t = 2, c = 5 witnesses) and strict CLI flag rejection confirms exact agreement with zero mismatches.

Open question. Optimal pseudopolynomial complexity. Deciding membership in 𝒮_(i) is weakly NP-complete [cited in the paper] under binary encoding of c_(p). Theorem (in the paper) computes a_(j)^(*, ℱ(k)) in O(m_(r)|S_(r)|) time; can this bound be improved further (e.g., via word-level bitsets or sub-quadratic subset-sum convolutions)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_single-pivot-block-quantization-multi-slot.pdf |  | `7429c556381945c29f5d0eb4604af4fe1e0dd9e5ef7c18d544cf3b4c0a85d57a` | [Zenodo](https://zenodo.org/records/25800994/files/Jung_2026_single-pivot-block-quantization-multi-slot.pdf?download=1) |
| single-pivot-block-quantization-multi-slot-reproduction-1.0.5.zip |  | `d677239d7f0e8a4211d7b510c710fdf718d180f3afd5c05af841cd681f3959e5` | [Zenodo](https://zenodo.org/records/25800994/files/single-pivot-block-quantization-multi-slot-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq27.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0 TOTAL_REAL_D=78 TOTAL_FIB_D=20 THM2_CHECKS=231 THM2_MATCH=231 DP_CHECKS=10 DP_MATCH=10 MOD_CH`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25800994](https://doi.org/10.5281/zenodo.25800994) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25778553](https://doi.org/10.5281/zenodo.25778553) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25675010](https://doi.org/10.5281/zenodo.25675010) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25664068](https://doi.org/10.5281/zenodo.25664068) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25513404](https://doi.org/10.5281/zenodo.25513404) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406914](https://doi.org/10.5281/zenodo.25406914) |

## Cite

```bibtex
@misc{jung25406913,
  author = {Jung, Henry Chan},
  title = {Single-Pivot Block Quantization and Multi-Slot Attainment in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25800994}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
