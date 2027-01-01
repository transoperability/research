# Quartic certificates for the refined Bessis–Moussa–Villani inequality (En,3) on 3x3 matrices for n <= 39 and multiples of 3 up to 72, full-interval edge certificates on x = 0, and a conditional obstruction to triangle-local proofs for d >= 4

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25533331](https://doi.org/10.5281/zenodo.25533331) · [All versions: 10.5281/zenodo.24989300](https://doi.org/10.5281/zenodo.24989300) · [Zenodo record](https://zenodo.org/records/25533331) · [한국어](README_KO.md)

**Keywords:** refined Bessis-Moussa-Villani conjecture, trace inequalities, Bernstein certificates, positive semidefinite matrices, B2AGI, Transoperability, Theory of Transoperability, ToT, refined Bessis--Moussa--Villani conjecture

## Abstract

Hägele reduced the inequality (E_(n, 3)), 𝒜_(n, 3)(A, B) ≥ Tr (A^(n/3)B)³ for positive semidefinite matrices, to polynomial inequalities in dimension d = 3 and proved it for n = 3, 4; (E_(n, 3)) implies the refined Bessis–Moussa–Villani lower bounds (L_(n, 3)) and (L_(3, n)). Our preprint replaced his sextic P_(n) by a quartic P̃_(n) and certified 3 ≤ n ≤ 30. The exact Bernstein certificate program of passes for n = 31, …, 39 and n = 42, 45, …, 72; with facts (J1)–(J3) taken from, this gives (E_(n, 3)), (L_(n, 3)) and (L_(3, n)) for 3 × 3 matrices at these n. On the edge x = 0 with y = Y³, we upgrade our earlier finite point sample to an exact proof on the entire closed interval Y ∈ [0, 1] for all 98 values n ∈ {5, …, 100} ∪ {200,300}: clearing denominators produces an integer-coefficient quartic form Φ_(n)(Y) whose shifted reciprocal (1 + u)^(12n)Φ_(n)(1/(1 + u)) has 66,578 coefficients (49,762 positive, 0 negative), while P₆₈(0, (61/62)³) < 0 < Φ₆₈(61/62). For (E_(3, 3)), the triangle form carrying half of each pair term is negative at an exact rational input, and a second input needs weight at least 0.9749; under stated hypotheses (H1)–(H4) this rules out triangle-local split proofs of (E_(3, 3)) for d ≥ 4. Open: n = 40, 41 and the other non-multiples of 3 above 39, the multiples of 3 from 75 on, general-n or two-variable extensions of the edge certificate, and (E_(3, 3)), (E_(4, 3)) for d ≥ 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| quartic-certificates-for-the-refined-bessis-reproduction-1.0.1.zip |  | `c0f840729202b0e273663f2b97e87d1e014ac2951b9f4e208bbec1416cee7a60` | [Zenodo](https://zenodo.org/records/25533331/files/quartic-certificates-for-the-refined-bessis-reproduction-1.0.1.zip?download=1) |
| Jung_2026_quartic-certificates-for-the-refined-bessis.pdf |  | `bb873ee678995e9d9e0c07ee76f54bc026f140a719317ff70eaf1c5d0dde7ca6` | [Zenodo](https://zenodo.org/records/25533331/files/Jung_2026_quartic-certificates-for-the-refined-bessis.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_refined_bmv_20261201.py` (-IB, -IBO): `MATHEMATICA_REFINED_BMV_PASS cases=28 consec=3..30 edge=3..67 edge_boxes=73 n67_edge_boxes=4 n68_witness=P68<0_Pt68>0`
- `search_psd_higher_dim.py` (-IB, -IBO): `R1/R2 verdict: E holds numerically`
- `verify_psd_identity.py` (-IB, -IBO): `CHECK_SUMMARY FAILS=1 ['NEG single word below the evenly-spread word: composition None']`
- `verify_psd_trace_norm.py` (-IB, -IBO): `PASS Q1 (rerun after exposure, n=5)`
- `recheck_cells.py` (-IB, -IBO): `CELL_RECHECK certified 20 of 20`
- `check_gn_grid_260digits.py` (-IB, -IBO): `CHECK_SUMMARY FAILS=1 ['S3a negative control reproduces P_68(0,y) < 0 (sextic failure point)']`
- `verify_edge_interval.py` (-IB, -IBO): `PASS: negative control (-Phi_5) rejected (min_coeff=-842356509898266)`
- `profile_triangle_weight.py` (-IB, -IBO): `(x,y)=(0.3,0.6): ratio sup ~ 0.318201`
- `verify_triangle_bound.py` (-IB, -IBO): `L = [['5289009/40840804', '0', '0'], ['3542581/77660598', '61492043/87867691', '0'], ['-4086079/89669332', '60696319/867`
- `verify_triangle_half_weight.py` (-IB, -IBO): `CHECK_SUMMARY FAILS=0 []`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25533331](https://doi.org/10.5281/zenodo.25533331) |

## Cite

```bibtex
@misc{jung24989300,
  author = {Jung, Henry Chan},
  title = {Quartic certificates for the refined Bessis–Moussa–Villani inequality (En,3) on 3x3 matrices for n <= 39 and multiples of 3 up to 72, full-interval edge certificates on x = 0, and a conditional obstruction to triangle-local proofs for d >= 4},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25533331}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
