# Sharp Matching-Annihilator Cliffs for k-Uniform Hypergraphs and Arbitrary Linear Star Quotients

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-30 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25787087](https://doi.org/10.5281/zenodo.25787087) · [All versions: 10.5281/zenodo.25328095](https://doi.org/10.5281/zenodo.25328095) · [Zenodo record](https://zenodo.org/records/25787087)

**Keywords:** k-uniform hypergraph, perfect matching polynomial, exterior algebra over F2, linear quotient, matching annihilator, Boolean network controllability, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-uniform hypergraph, exterior algebra over $\F_2$

## Abstract

We determine the exact matching-annihilator cliff for complete k-uniform hypergraphs K_(mk)^((k)) over 𝔽₂ under both star-type coordinate quotients and arbitrary surjective 𝔽₂-linear quotients of the vertex-star E₀. Let V = {0, …, mk − 1}, E = C(V, k), and E₀ = {e ∈ E: 0 ∈ e}. For any surjective linear map π: 𝔽₂^(E₀) → 𝔽₂^(r) with quotient matching polynomial M_mk^(k,π)=∑_a=1^r u_a (S_a) ∈ ^m(F_2^r F_2^E∖ E_0), where Φ(S_(a)) = ∑_(e ∈ S_(a))M_(m − 1)^((k))(V e), we prove that the non-trivial degree-j annihilator excess vanishes for all m ≥ j + 2 and all r ≥ 1, vanishes at m = j + 1 whenever r ≥ 2, and equals 1 at m = j + 1, r = 1, spanned by Φ(S₁). These thresholds are sharp for every uniformity k ≥ 2 and every degree j ≥ 1 in the sense that the vanishing for m ≥ j + 2 fails at m = j + 1 when r = 1; for r ≥ 2 the failure at m = j ≥ 2 holds for every k and every surjective π, because M̄_(jk)^((k, π)) ≠ 0 lies in ann_(j) (it squares to zero over 𝔽₂) and not in J_(U)^((j)). The proof combines a greedy tainting cascade over arbitrary (disjoint or intersecting) basis wedges, a cyclic one-vertex-shift two-step connectivity construction on perfect k-matchings, and a reduced row echelon form (RREF) lexicographic weight-deformation bridge inequality E_(π)(j) ≤ E_(red)(j) ≤ E_(full)(j), valid for every m, with E_(π)(j) = E_(red)(j) at m = 2, separating the reduced quotient-space ideal from the full coordinate-space ideal with an exact Künneth-recurrence classification at m = 2 (the example k = m = j = 2, r = 1, π ≡ 1 gives E_(π)(2) = 2 < 4 = E_(full)(2), and whether E_(π)(j) < E_(red)(j) can occur at m = j ≥ 4, r ≥ 3 remains open (it is impossible for m ≥ j + 1 by the cliff, and at m = j = 3, k ≥ 3 both sides are settled)). For the below-cliff boundary k = m = j = 3, we also prove that every rank-one quotient yields reduced excess exactly 56 (full coordinate value 83), and note that at k = m = j = 3 every quotient rank is settled (56/83 at r = 1, 3 at r = 2, and 1 at every r ≥ 3). An independent pure-stdlib Python verifier over exact 𝔽₂ bitmask algebra confirms all nine test groups (including full-space intersecting pairs at k = 3, n = 9, j = 2, the graph case k = 2, j = 2, the reduced-versus-full regression at k = m = j = 2, r = 1, all 30 rank-20 minor checks at k = m = j = 3, r = 1, exact 𝔽₂ rank checks at k = m = j = 3 for r = 2 and r = 3, and four negative controls).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharp-matching-annihilator-cliffs-k-uniform.pdf |  | `d64689795baac372b44a9b74a7f06b48150b251a24dcaf3c522e0a62cac045e7` | [Zenodo](https://zenodo.org/records/25787087/files/Jung_2026_sharp-matching-annihilator-cliffs-k-uniform.pdf?download=1) |
| sharp-matching-annihilator-cliffs-k-uniform-reproduction-1.0.10.zip |  | `90b156639ba1bb184491d5f8e1138360afa3f8b79f05e036bd7a94dc4e1eb262` | [Zenodo](https://zenodo.org/records/25787087/files/sharp-matching-annihilator-cliffs-k-uniform-reproduction-1.0.10.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `out_opt.txt`, `out_std.txt`, `paper.tex`, `thm6p_opt.txt`, `thm6p_std.txt`, `verify_intake_flag07.py`, `verify_thm6_prime_m2.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_intake_flag07.py` (-ISB, -ISBO): `SUMMARY_PASS=True TESTS_PASSED=9/9`
- `verify_thm6_prime_m2.py` (-ISB, -ISBO): `THM6_PRIME_STATUS=PASS ce_j2=(2,4) ce_j3=(1,6) cases=6 grid_violations=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-30 | [10.5281/zenodo.25787087](https://doi.org/10.5281/zenodo.25787087) |
| 1.0.9 | 2026-12-29 | [10.5281/zenodo.25754268](https://doi.org/10.5281/zenodo.25754268) |
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25707304](https://doi.org/10.5281/zenodo.25707304) |
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25703208](https://doi.org/10.5281/zenodo.25703208) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25701301](https://doi.org/10.5281/zenodo.25701301) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25676360](https://doi.org/10.5281/zenodo.25676360) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25672249](https://doi.org/10.5281/zenodo.25672249) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25648060](https://doi.org/10.5281/zenodo.25648060) |
| 1.0.2 | 2026-12-21 | [10.5281/zenodo.25484140](https://doi.org/10.5281/zenodo.25484140) |

## Cite

```bibtex
@misc{jung25328095,
  author = {Jung, Henry Chan},
  title = {Sharp Matching-Annihilator Cliffs for k-Uniform Hypergraphs and Arbitrary Linear Star Quotients},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25787087}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
