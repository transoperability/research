# Simultaneous Denominator-Optimal Rational Enclosing Bracket Pairs and Semiconvergent Characterization for Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25877742](https://doi.org/10.5281/zenodo.25877742) · [All versions: 10.5281/zenodo.25417303](https://doi.org/10.5281/zenodo.25417303) · [Zenodo record](https://zenodo.org/records/25877742)

**Keywords:** Mean-MAD-variance, third central moment, continued fractions, semiconvergents, Stern-Brocot tree, Farey sequence, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Enclosing the exact square-root scale s = √(D(R,d,v)) of a bounded-support mean–MAD–variance third-moment envelope inside its branch-guarded admissible interval (A, U) with U = min (s_(e), S_(L)) requires a rational pair (ℓ, u) satisfying A < ℓ ≤ s ≤ u < U. Convergents of s are vulnerable to large partial quotients: a single partial quotient a₃ = 368 can inflate a convergent denominator to 2578 when denominator 16 already suffices. Here we solve the global bracket-pair optimization problem over all rationals. First, we prove a decoupled universality theorem: the pair (ℓ^(*), u^(*)) formed by the unique simplest rationals in (A, s] and [s, U) simultaneously minimizes every coordinatewise nondecreasing objective F(q_(ℓ), q_(u))—including max (q_(ℓ), q_(u)), q_(ℓ) + q_(u), and q_(ℓ)q_(u)—without evaluating any square root. Second, we prove an exact decomposition linking (ℓ^(*), u^(*)) to the single simplest witness r^(*) ∈ (A, U): one endpoint always equals r^(*) (both when s = r^(*)). Third, we prove that ℓ^(*) and u^(*) are always continued-fraction semiconvergents of s; when the admissible interval stays bounded away from s on the relevant side, the semiconvergent index j halts far below a large partial quotient a_(m), avoiding convergent denominator blow-up. Across 487 verified strict-interior rational cases (from a 3 × 5 × 39 = 585 parameter grid), the decomposition and semiconvergent theorems hold in 487/487 cases (100%), max (q_(ℓ)^(*), q_(u)^(*)) < 10^(k_(grid)^(*)) holds in 487/487 cases (100%, up to 222.2× reduction), and (ℓ^(*), u^(*)) strictly beats continued-fraction convergents in 323/487 cases (66.3%, tying 164/487, up to 161.1× reduction).

Open question. Unified multi-branch certified dispatcher: Integrating Theorems (in the paper)– (in the paper) with explicit contact guards across clipped-left, clipped-right, kink-contact, and two-point boundary transitions into one certified decision engine—and characterizing where the optimal pair jumps discontinuously across branch boundaries—remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| simultaneous-denominator-optimal-rational-enclosing-bracket-reproduction-1.0.1.zip | 184,790 | `42c5381e208d7eaf746cf8ae786b9e422b767b8957a0a0c6176cfd8f5d957872` | [Zenodo](https://zenodo.org/records/25877742/files/simultaneous-denominator-optimal-rational-enclosing-bracket-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_simultaneous-denominator-optimal-rational-enclosing-bracket.pdf](Jung_2026_simultaneous-denominator-optimal-rational-enclosing-bracket.pdf) | 152,457 | `76727eed8e8e2717a852d0d048f2036b1f08d8b93100f70d8c4abcb11e61be47` | [Zenodo](https://zenodo.org/records/25877742/files/Jung_2026_simultaneous-denominator-optimal-rational-enclosing-bracket.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_optimal_pairs.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_optimal_pairs.py` (-ISB, -ISBO): `SUMMARY PASSED=14 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25877742](https://doi.org/10.5281/zenodo.25877742) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25417304](https://doi.org/10.5281/zenodo.25417304) |

## Cite

```bibtex
@misc{jung25417303,
  author = {Jung, Henry Chan},
  title = {Simultaneous Denominator-Optimal Rational Enclosing Bracket Pairs and Semiconvergent Characterization for Mean-MAD-Variance Third-Moment Envelopes},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25877742}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
