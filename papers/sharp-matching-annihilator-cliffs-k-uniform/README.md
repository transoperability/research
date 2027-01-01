# Sharp Matching-Annihilator Cliffs for k-Uniform Hypergraphs and Arbitrary Linear Star Quotients

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25648060](https://doi.org/10.5281/zenodo.25648060) · [All versions: 10.5281/zenodo.25328095](https://doi.org/10.5281/zenodo.25328095) · [Zenodo record](https://zenodo.org/records/25648060)

**Keywords:** k-uniform hypergraph, perfect matching polynomial, exterior algebra over F2, linear quotient, matching annihilator, Boolean network controllability, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-uniform hypergraph, exterior algebra over $\F_2$

## Abstract

We determine the exact matching-annihilator cliff for complete k-uniform hypergraphs K_(mk)^((k)) over 𝔽₂ under both star-type coordinate quotients and arbitrary surjective 𝔽₂-linear quotients of the vertex-star E₀. Let V = {0, …, mk − 1}, E = C(V, k), and E₀ = {e ∈ E: 0 ∈ e}. For any surjective linear map π: 𝔽₂^(E₀) → 𝔽₂^(r) with quotient matching polynomial M_mk^(k,π)=∑_a=1^r u_a (S_a) ∈ ^m(F_2^r F_2^E∖ E_0), where Φ(S_(a)) = ∑_(e ∈ S_(a))M_(m − 1)^((k))(V e), we prove that the non-trivial degree-j annihilator excess vanishes for all m ≥ j + 2 and all r ≥ 1, vanishes at m = j + 1 whenever r ≥ 2, and equals 1 at m = j + 1, r = 1, spanned by Φ(S₁). These thresholds are sharp for every uniformity k ≥ 2 and every degree j ≥ 1. The proof combines a greedy tainting cascade over arbitrary (disjoint or intersecting) basis wedges, a cyclic one-vertex-shift two-step connectivity construction on perfect k-matchings, and a reduced row echelon form (RREF) lexicographic weight-deformation bridge inequality E_(π)(j) ≤ E_(red)(j) ≤ E_(full)(j), valid for every m, with E_(π)(j) = E_(red)(j) at m = 2, separating the reduced quotient-space ideal from the full coordinate-space ideal (replacing the earlier erroneous full-space equality claim at m = 2 with an exact Künneth-recurrence classification; the counterexample k = m = j = 2, r = 1, π ≡ 1 gives E_(π)(2) = 2 < 4 = E_(full)(2). Whether E_(π)(j) < E_(red)(j) can occur for m ≥ 3 remains open). For the below-cliff boundary k = m = j = 3, we also prove that every rank-one quotient yields reduced excess exactly 56 (full coordinate value 83). An independent pure-stdlib Python verifier over exact 𝔽₂ bitmask algebra confirms all eight test groups (including full-space intersecting pairs at k = 3, n = 9, j = 2, the graph case k = 2, j = 2, the reduced-versus-full regression at k = m = j = 2, r = 1, all 30 rank-20 minor checks at k = m = j = 3, r = 1, and four negative controls).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharp-matching-annihilator-cliffs-k-uniform.pdf](Jung_2026_sharp-matching-annihilator-cliffs-k-uniform.pdf) | 149,323 | `1f95fc142d5d05d34d8e87495b25a1ea1559c4d1a7923576109a0d12b9741eb9` | [Zenodo](https://zenodo.org/records/25648060/files/Jung_2026_sharp-matching-annihilator-cliffs-k-uniform.pdf?download=1) |
| sharp-matching-annihilator-cliffs-k-uniform-reproduction-1.0.3.zip | 177,806 | `882cb83331a3b3f94006c7dd05d679fe816e5e8ab2260158fb09735fbfb805c0` | [Zenodo](https://zenodo.org/records/25648060/files/sharp-matching-annihilator-cliffs-k-uniform-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `out_opt.txt`, `out_std.txt`, `paper.tex`, `thm6p_opt.txt`, `thm6p_std.txt`, `verify_intake_flag07.py`, `verify_thm6_prime_m2.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_intake_flag07.py` (-ISB, -ISBO): `SUMMARY_PASS=True TESTS_PASSED=8/8`
- `verify_thm6_prime_m2.py` (-ISB, -ISBO): `THM6_PRIME_STATUS=PASS ce_j2=(2,4) ce_j3=(1,6) cases=6 grid_violations=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25648060](https://doi.org/10.5281/zenodo.25648060) |
| 1.0.2 | 2026-12-21 | [10.5281/zenodo.25484140](https://doi.org/10.5281/zenodo.25484140) |
| 1.0.1 | 2026-12-18 | [10.5281/zenodo.25341467](https://doi.org/10.5281/zenodo.25341467) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25328096](https://doi.org/10.5281/zenodo.25328096) |

## Cite

```bibtex
@misc{jung25328095,
  author = {Jung, Henry Chan},
  title = {Sharp Matching-Annihilator Cliffs for k-Uniform Hypergraphs and Arbitrary Linear Star Quotients},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648060}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
