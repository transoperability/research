# Hyperplane constraints on (288)-point caps in (AG(7,3))

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-27 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25668510](https://doi.org/10.5281/zenodo.25668510) · [All versions: 10.5281/zenodo.24705589](https://doi.org/10.5281/zenodo.24705589) · [Zenodo record](https://zenodo.org/records/25668510) · [한국어](README_KO.md)

**Keywords:** cap sets, affine geometry, hyperplane sections, finite Fourier analysis, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\\[2pt]

## Abstract

H. R. Thackeray’s Theorem 4.2 bounds the size of a cap in AG(7, 3) by 288, and we show that any cap of that size has ν ∈ [54,144] hyperplane directions with section sizes 111,110, 67 and μ ∈ [0, 97] with 110,110, 68 (satisfying 70, 875ν + 10, 976μ ≥ 4,839,696 and 631ν + 588μ ≤ 91,152, forcing ν + μ ≥ 69 and at least 33 directions with largest section at most 103). A supporting line in Thackeray’s standard diagram forces this triple or (112,109, 67). We exclude the latter by summing slice constraints over the 56 directions in which Hill’s 112-point cap has sections of sizes 45, 45, 22. Exact arithmetic checks the supporting edge, the sections of the explicit Hill cap, and the maximum of the slice expression over integer arrays for one direction. Extending the version 1.0.4 baseline, we exclude (111,110, 67) as well—and hence prove c₇ ≤ 287—by representing the 110-point section as Hill’s 112-point cap minus two points p₁, p₂, deriving the exact Fourier identity 27∑_(d ∈ D₄₅)T_(d) = 108 ⋅ 67 ⋅ 111 + 2, 916k₀ − 729(k₁ + k₂) ≥ 27 ⋅ 26,130 from k₁ + k₂ ≤ 2 ⋅ 67 = 134, and showing across all 6,216 pairs {p₁, p₂} that the slice sum never exceeds 25,275 (antipodal) or 26,112 (non-antipodal). The Calderbank–Fishburn construction gives 236 ≤ c₇ ≤ 287. At the surviving s = 287 boundary, we exclude the profile (112,109, 66) by the same Hill-cap slice method (56 ⋅ 507 = 28,392 < 28,776 across 41,748 feasible arrays), forcing any 112-point section of a 287-point cap to satisfy b ≤ 108 and c ≥ 67, and use the s = 287 supporting edge from P(96, 96, 95) to P(111,110, 66) to bound the counts of (112,108, 67), (112,107, 68), and (111,110, 66) directions by 119, 69, and 137, respectively. Restricting 𝒯₂₈₇ to a ≤ 109 yields a supporting edge from P(96, 96, 95) to P(109,109, 69) lying 1,931,922/44,813 above P_(Cr)(7,287), which forces 73 to 157 directions among the six profiles below that edge (all having a ≥ 110 and b ≥ 108), at least 25 directions with a ∈ {110,111} even when a = 112 is maximized at 119, at least 205 directions with a ≤ 103, and at least 99 directions with a ≥ 109 (or 131 if (111,110, 66) is absent). Combining the L₂₈₇ vertical-slack inequality with the L₁₀₉ and x-excess bounds yields the joint trade-off 3,364 n_(112,108, 67) − 4,620 n_(111,110, 66) ≤ 290,235; if (111,110, 66) is absent, n_(112,108, 67) ≤ 85 and n_(112,107, 68) ≤ 31, whereas n_(112,108, 67) = 119 uniquely forces n_(111,110, 66) = 25.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-capset-c7-reproduction-1.0.10.zip | 246,048 | `e09353d533b0fd6afd03d955c351c8cfe73c33575b157aea54eadf89cfec584c` | [Zenodo](https://zenodo.org/records/25668510/files/mathematica-capset-c7-reproduction-1.0.10.zip?download=1) |
| [Jung_2026_mathematica-capset-c7.pdf](Jung_2026_mathematica-capset-c7.pdf) | 197,897 | `e7747946cda4c58145616d8696323afa72b8447a2530cb17e7208ef79a5eb7f3` | [Zenodo](https://zenodo.org/records/25668510/files/Jung_2026_mathematica-capset-c7.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_capset_c7.py` (-ISB, -ISBO): `ALL CHECKS PASS (0 FAIL, elapsed=0.18s) -> (7,288) REDUCTION + {111,110,67} & {110,110,68} ELIMINATION VERIFIED`
- `verify_capset_c7_v2.py` (-ISB, -ISBO): `ALL CHECKS PASS (0 FAIL, elapsed=0.24s) -> (7,288) REDUCTION + FULL {111,110,67}, {110,110,68}, {112,109,67} ELIMINATION`
- `verify_prop3_sensitivity.py` (-ISB, -ISBO): `ALL_PROP3_SENSITIVITY_VERIFIED`
- `verify_v103_profile_frequency.py` (-ISB, -ISBO): `V103_PROFILE_FREQUENCY_VERIFIED triples=213 nu_min=54 nu_min_no110=69 negative_controls=1`
- `verify_v104_joint_polytope.py` (-ISB, -ISBO): `V104_JOINT_POLYTOPE_VERIFIED lattice_points=3771 nu_range=[54,144] mu_range=[0,97] sum_range=[69,151] forced_a_le_103=33`
- `verify_v105_c7_287.py` (-ISB, -ISBO): `V105_C7_287_VERIFIED pairs=6216 antipodal=25275<26130 non_antipodal=26112<26130 negative_controls=2`
- `verify_v106_c7_287_constraints.py` (-ISB, -ISBO): `V106_C7_287_CONSTRAINTS_VERIFIED feasible=41748 max_p0=2567 max_td=507 maximizers=42 upper=28392<28776 deficit=384 tripl`
- `verify_v107_c7_287_forced_110.py` (-ISB, -ISBO): `V107_C7_287_FORCED_110_VERIFIED sub109=154 slope=3699/41 ord_diff=-1931922/44813 below=6 nb_range=[73,157] nb_no111_110_`
- `verify_v108_c7_287_joint_bounds.py` (-ISB, -ISBO): `V108_C7_287_JOINT_BOUNDS_VERIFIED n1_0_hull_max_112_108_67=86 n1_0_hull_max_112_107_68=31 n1_0_int_max_112_108_67=85 n4_`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-27 | [10.5281/zenodo.25668510](https://doi.org/10.5281/zenodo.25668510) |

## Cite

```bibtex
@misc{jung24705589,
  author = {Jung, Henry Chan},
  title = {Hyperplane constraints on (288)-point caps in (AG(7,3))},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668510}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
