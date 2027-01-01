# Solvable-Pair Counts in Small Finite Lie Algebras: Witt Algebras, Minimum Dimension for p ≥ 5, Characteristic 2, Unitary Forms in Characteristic 3, and Direct Enumeration of A3(3)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25631166](https://doi.org/10.5281/zenodo.25631166) · [All versions: 10.5281/zenodo.25617334](https://doi.org/10.5281/zenodo.25617334) · [Zenodo record](https://zenodo.org/records/25631166)

**Keywords:** finite Lie algebras, solvable pairs, Witt algebra, unitary Lie algebras, modular representation theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Gutierrez, Newton, and Towers (arXiv:2612.33011v1 [math.RT], 20 December 2026) answered Conjecture 1 of Towers, Gutierrez, and Fernández (arXiv:2511.08290) in the negative in every characteristic, exhibiting finite Lie algebras L for which |L| does not divide the number N(L) of ordered pairs (x, y) ∈ L² generating a solvable subalgebra. Here we record five complementary results and exact prime-field enumerations: (1) a closed form N(W₁(p)(𝔽_(q))) = q^(p)(q^(p − 2) + q² − 1) for the simple Witt algebra W(1; 1) (derived from the subalgebra partition relative to the maximal subalgebra W₀ and checked by direct enumeration at p = q = 5, N = 465,625 = 5⁵ ⋅ 149); (2) a proof resting on cited small-dimension classification theorems (Strade; Premet–Strade) that the minimum counterexample dimension in characteristic p ≥ 5 is 8, including non-absolutely-simple 𝔽_(q)-forms such as 𝔰𝔩₂(𝔽_(q²))|_(𝔽_(q)); (3) in characteristic 2, the identity A₂(q) = q⁴(q − 1) (enumerated at q = 2 and q = 4) and the exact enumeration N(𝔰𝔩₃(𝔽₂)) = 33,280 = 2⁹ ⋅ 65, together with a conjectured general-q sector formula N(𝔰𝔩₃(𝔽_(q))) = q⁹(2q⁵ + q⁴ − q³ − 2q² + 1) verified as a polynomial identity; (4) in characteristic 3, exact GU₃(3) orbit enumerations of the unitary forms 𝔭𝔰𝔲₃(𝔽₃) = 𝔰𝔲₃/𝔽₃iI₃ (N = 1,598,697 = 3⁷ ⋅ 731, divisible, using the trace-form Gram criterion of pp. 7–8 of arXiv:2612.33011v1) and 𝔭𝔤𝔲₃(𝔽₃) = 𝔲₃/𝔽₃iI₃ (N = 3,066,417 = 3⁵ ⋅ 12,619, valuation deficit 3, a non-split companion to 𝔭𝔤𝔩₃(𝔽₃)); and (5) a direct enumeration of one case of the conditional formula (2) at p = q = 3, recovering A₃(3) = 2,106 (11,827,296 = 5,616 ⋅ 2,106 absolutely irreducible solvable pairs) and N(𝔤𝔩₃(𝔽₃)) = 34,876,089. All exact counts for W₁(5), 𝔭𝔤𝔲₃(𝔽₃), M₂(𝔽₄), and the A₃(3) pair sectors are computed by the standalone Python enumerator check_independent_solvable_pairs.py. Twelve supporting polynomial and numeric identities are packaged in SolvablePairCounts.lean (not re-compiled in the present environment because Lean is not installed locally).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| solvable-pair-counts-reproduction-1.0.1.zip | 149,539 | `6f8a06a7733bcf515872a158288e3ae06c26a4f9d9f32a70c51247703752234a` | [Zenodo](https://zenodo.org/records/25631166/files/solvable-pair-counts-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_solvable-pair-counts.pdf](Jung_2026_solvable-pair-counts.pdf) | 116,789 | `7db5d091b795974a373897f72c8d259945abbfd094d5c1f3531edf84201d5de2` | [Zenodo](https://zenodo.org/records/25631166/files/Jung_2026_solvable-pair-counts.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SolvablePairCounts.lean`: `'GutierrezNewtonTowersLie.char_gt3_sl3_exact_deficit_one' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `solvable_pair_count_checks.c` (-O0, -O3): `TOTAL_FNV1A_64=e39cd798b921adde`
- `check_independent_solvable_pairs.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `solvable_pair_count_checks.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=e39cd798b921adde`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631166](https://doi.org/10.5281/zenodo.25631166) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617335](https://doi.org/10.5281/zenodo.25617335) |

## Cite

```bibtex
@misc{jung25617334,
  author = {Jung, Henry Chan},
  title = {Solvable-Pair Counts in Small Finite Lie Algebras: Witt Algebras, Minimum Dimension for p ≥ 5, Characteristic 2, Unitary Forms in Characteristic 3, and Direct Enumeration of A3(3)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25631166}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
