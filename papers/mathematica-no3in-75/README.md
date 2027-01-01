# Collinearity counts on the 75x75 grid and symmetry on odd grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.10 · 2026-12-28 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25695812](https://doi.org/10.5281/zenodo.25695812) · [All versions: 10.5281/zenodo.24712581](https://doi.org/10.5281/zenodo.24712581) · [Zenodo record](https://zenodo.org/records/25695812) · [한국어](README_KO.md)

**Keywords:** no-three-in-line problem, lattice points, square symmetries, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the no-three-in-line problem studied by Guy and Kelly, we give explicit sets of 146 points (Heule’s 73 × 73 configuration translated into the interior) and 138 points with no collinear triple on the 75 × 75 grid, and a set of 150 points with two in each row and exactly 10 collinear triples. Integer direction counts check all three sets, deleting the unique four-point hitting set of the 10 triples yields a second 146-point set, and an inclusion-maximality check proves that both 146-point sets and the 138-point set are saturated in G₇₅ (zero extendable sites remain). An exact computation leaves 64 sites eligible to extend a specified 106-point subset, and combining row capacities with forced-site collinearity proves that its maximum extension size is exactly 146 without a satisfiability solver; an exact branch-and-bound search over all 2⁶⁴ subsets of those 64 sites further proves that the primary 146-point set is the unique 146-point completion (even without imposing half-turn symmetry) and that all 40 completions of size 145 are its one-point deletions; full dihedral (D₄) classification further establishes exact stabilizers across all archived witnesses, proves that the residual 146-point set is the diagonal reflection of the primary 146-point set (which consists of 36 quarter-turn orbits plus one diagonal half-turn pair), and shows that both non-subset 144-point completions of the 106-point subset are inclusion-maximal in G₇₅. Orbit sizes and row parity give a proof of Flammenkamp’s exclusions of 90^(∘) rotation and reflection in a middle row or column for 2n-point sets on every odd n × n grid with n ≥ 3. Prellberg’s 148-point configuration on the 74 × 74 grid already gives 148 points on the 75 × 75 grid; a 150-point configuration by Samridh, recorded in Flammenkamp’s configuration archive as n75_rct4, has since settled D(75) = 150. The sets below predate that configuration and remain of interest for their saturation and completion rigidity.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_mathematica-no3in-75.pdf |  | `407b051e7dcd11217ad315d09e8586de53b351932baea4ce0fb7938162a2f3a3` | [Zenodo](https://zenodo.org/records/25695812/files/Jung_2026_mathematica-no3in-75.pdf?download=1) |
| mathematica-no3in-75-reproduction-1.0.10.zip |  | `18bf799ea52e93a2b86ece6574b9ef3d6360ba10e702bae3fc729a7b5a96aba9` | [Zenodo](https://zenodo.org/records/25695812/files/mathematica-no3in-75-reproduction-1.0.10.zip?download=1) |

## Machine check before release

- `verify_completion_uniqueness.py` (-ISB, -ISBO): `COMPLETION_UNIQUENESS_VERIFIED surv=64 edges=159 triples=51 nodes40=131 sol40=1 nodes38=22169 sol39=40 non_sub39=0 sol38`
- `verify_d4_classification_and_144_sat.py` (-ISB, -ISBO): `D4_AND_144_SAT_VERIFIED d4_checks=12 s146_rot4_orbits=36 s146_prime_d1_diff=0 max_s138_d4_overlap=8 non_sub_144_sat=2 re`
- `verify_no3in_75_20261201.py` (-ISB, -ISBO): `ALL STANDALONE VERIFICATIONS PASSED`
- `verify_parity_and_hitting_set.py` (-ISB, -ISBO): `PARITY_AND_HITTING_SET_PASS fails=0 dia2_checked=4 g11_dia1=1 hs_le4_count=1 rem146_triples=0 sym_diff_with_146=280`
- `verify_saturation_and_cap146.py` (-ISB, -ISBO): `SATURATION_AND_CAP146_PASS free_pri=0 free_alt=0 free_138=0 row_cap=147 sharp_max=146 det1=0 det2=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.10 | 2026-12-28 | [10.5281/zenodo.25695812](https://doi.org/10.5281/zenodo.25695812) |
| 1.0.9 | 2026-12-27 | [10.5281/zenodo.25688258](https://doi.org/10.5281/zenodo.25688258) |
| 1.0.8 | 2026-12-27 | [10.5281/zenodo.25676706](https://doi.org/10.5281/zenodo.25676706) |
| 1.0.7 | 2026-12-26 | [10.5281/zenodo.25658158](https://doi.org/10.5281/zenodo.25658158) |
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24981023](https://doi.org/10.5281/zenodo.24981023) |

## Cite

```bibtex
@misc{jung24712581,
  author = {Jung, Henry Chan},
  title = {Collinearity counts on the 75x75 grid and symmetry on odd grids},
  year = {2026},
  version = {1.0.10},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25695812}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
