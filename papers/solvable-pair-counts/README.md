# Solvable-Pair Counts and Minimum Counterexample Dimension in Finite Lie Algebras

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-29 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25730754](https://doi.org/10.5281/zenodo.25730754) · [All versions: 10.5281/zenodo.25617334](https://doi.org/10.5281/zenodo.25617334) · [Zenodo record](https://zenodo.org/records/25730754)

**Keywords:** finite Lie algebras, solvable pairs, Witt algebra, unitary Lie algebras, modular representation theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Gutierrez, Newton, and Towers (arXiv:2612.33011v1 [math.RT], 20 December 2026) answered Conjecture 1 of Towers, Gutierrez, and Fernández (arXiv:2511.08290) in the negative in every characteristic, exhibiting finite Lie algebras L for which |L| does not divide the number N(L) of ordered pairs (x, y) ∈ L² generating a solvable subalgebra. Here we record five complementary results and exact enumerations: (1) an unconditional closed form N(W₁(p)(𝔽_(q))) = q^(p)(q^(p − 2) + q² − 1) for the simple Witt algebra W(1; 1), derived from the subalgebra partition relative to the maximal subalgebra W₀ and a proof that W₁(p)(𝔽_(q)) has no transitive solvable subalgebras of dimension ≥ 3 and exactly q^(p − 2) of dimension 2 (; checked by direct enumeration at p = q = 5, N = 465,625 = 5⁵ ⋅ 149); (2) a proof resting on cited small-dimension classification theorems (Strade; Premet–Strade), Block’s minimal-ideal theorem with derivation-algebra closure in dimension ≤ 7, and for W₁(5) and W₁(7) that the minimum counterexample dimension in characteristic p ≥ 5 is 8, including non-absolutely-simple 𝔽_(q)-forms such as 𝔰𝔩₂(𝔽_(q²))|_(𝔽_(q)); (3) in characteristic 2, the identity A₂(q) = q⁴(q − 1) (with U₂(q) derived by flag counting and enumerated at q = 2 and q = 4) and the exact enumeration N(𝔰𝔩₃(𝔽₂)) = 33,280 = 2⁹ ⋅ 65, together with a proof from the submodule-lattice recurrence of that N(𝔰𝔩₃(𝔽_(q))) = q⁹(2q⁵ + q⁴ − q³ − 2q² + 1) for every q = 2^(f) (surplus +f); (4) in characteristic 3, exact GU₃(3) orbit enumerations of 𝔭𝔰𝔲₃(𝔽₃) = 𝔰𝔲₃/𝔽₃iI₃, which is isomorphic to 𝔭𝔰𝔩₃(𝔽₃) (N = 1,598,697 = 3⁷ ⋅ 731, divisible), and of 𝔭𝔤𝔲₃(𝔽₃) = 𝔲₃/𝔽₃iI₃ (N = 3,066,417 = 3⁵ ⋅ 12,619, valuation deficit 3, a non-split companion to 𝔭𝔤𝔩₃(𝔽₃)); and (5) a direct enumeration of one case of the conditional formula at p = q = 3, recovering A₃(3) = 2,106 (11,827,296 = 5,616 ⋅ 2,106 absolutely irreducible solvable pairs) and N(𝔤𝔩₃(𝔽₃)) = 34,876,089. All exact counts for W₁(5), 𝔭𝔤𝔲₃(𝔽₃), M₂(𝔽₄), and the A₃(3) pair sectors are computed by the standalone Python enumerator check_independent_solvable_pairs.py; derivation-algebra dimensions for the dim- ≤ 7 socle candidates and the U₂(q) flag count are checked by check_der_dimensions.py. Twelve supporting arithmetic and polynomial identities are packaged in SolvablePairCounts.lean (checked with Lean 4.35.0, core Init only, prior to packaging).

Open question. Exhaustiveness of formula (in the paper) for p ≥ 5: Confirming whether A_(p)(q) = q^(p + 3)(q + 1) − q⁶ − q⁴ holds for all primes p ≥ 5 remains open for specialist review (pp. 10 and 18 of [cited in the paper]).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_solvable-pair-counts.pdf |  | `606648a18e9ab23f54270d31ad80a91f8bb0b4200a11deddb6cfe05056a480fd` | [Zenodo](https://zenodo.org/records/25730754/files/Jung_2026_solvable-pair-counts.pdf?download=1) |
| solvable-pair-counts-reproduction-1.0.8.zip |  | `18bbfd6b63e6dd2de49eea2b7676793598ba430b0f141002923999178bfc8e4f` | [Zenodo](https://zenodo.org/records/25730754/files/solvable-pair-counts-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `SolvablePairCounts.lean`: `'GutierrezNewtonTowersLie.char_gt3_sl3_exact_deficit_one' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `solvable_pair_count_checks.c` (-O0, -O3): `TOTAL_FNV1A_64=e39cd798b921adde`
- `check_der_dimensions.py` (-ISB, -ISBO): `STATUS=PASS_DER_AND_U2`
- `check_independent_solvable_pairs.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `solvable_pair_count_checks.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=e39cd798b921adde`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25730754](https://doi.org/10.5281/zenodo.25730754) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25723087](https://doi.org/10.5281/zenodo.25723087) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25703516](https://doi.org/10.5281/zenodo.25703516) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25701848](https://doi.org/10.5281/zenodo.25701848) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25695391](https://doi.org/10.5281/zenodo.25695391) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25683589](https://doi.org/10.5281/zenodo.25683589) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25672534](https://doi.org/10.5281/zenodo.25672534) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631166](https://doi.org/10.5281/zenodo.25631166) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617335](https://doi.org/10.5281/zenodo.25617335) |

## Cite

```bibtex
@misc{jung25617334,
  author = {Jung, Henry Chan},
  title = {Solvable-Pair Counts and Minimum Counterexample Dimension in Finite Lie Algebras},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25730754}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
