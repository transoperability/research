# Exact Gap Factorization and Complete All-Pivot Characterization for Product Grids 2, 3 x r, s

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25876947](https://doi.org/10.5281/zenodo.25876947) · [All versions: 10.5281/zenodo.25417353](https://doi.org/10.5281/zenodo.25417353) · [Zenodo record](https://zenodo.org/records/25876947)

**Keywords:** Apery sets, Frobenius problem, product grids, optimality gap, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Given a minimal generating tuple a = (a₁, …, a_(k)) of positive integers with gcd (a) = 1 and a pivot a_(p), the Apéry envelope minimax problem chooses non-pivot coordinate ceilings m_(j) minimizing ∑_(j ≠ p)m_(j)a_(j) so that every Apéry element w(R) ∈ Ap(a, a_(p)) admits at least one minimum-sum representation with c_(j) ≤ m_(j). Earlier work proved that the forced lower bound M_(lb)^((p)) can suffer arbitrarily large relative gaps on 3-tuples (a₁, 2q, 3q) and conjectured that every minimal k = 4 product grid {2, 3} × {r, s} with gcd (r, s) = 1 and r, s ≥ 5 has strictly positive gap at all four pivots. We refute that conjecture and give the complete closed-form characterization. For all r, s ≥ 5 with gcd (r, s) = 1, any u ∈ {2, 3}, and complementary v = 5 − u, the pivot a_(p) = ur satisfies M_(lb)(ur) = (u − 1)vr + 7s, gap(ur) = s ⋅ f(r), and M_(env)^(*)(ur) = (u − 1)vr + (7 + f(r))s, where f(5) = 2, f(6) = 0, f(7) = 3, and f(x) = x − 6 for all x ≥ 8 (and symmetrically for us). Consequently, all four pivots have strictly positive gap if and only if 6 ∉ {r, s}. In particular, (5, 6), (6, 7), (6, 11), and (6, 13) have exact gap 0 at pivots 12 and 18, whereas (11, 12) and (12, 13) have strictly positive gaps at all four pivots (f(12) = 6).

Open question. Closed forms for general base pairs {p₁, p₂} × {r, s}. The exact same k_(min) reduction argument used in the proof of Theorem (in the paper) generalizes the factorization to arbitrary coprime pairs p₁, p₂ ≥ 2 with gcd (p₁, p₂) = 1 and gcd (r, s) = 1 (assuming the four products p₁r, p₂r, p₁s, p₂s are distinct): at pivot p_(i)r ({i, j} = {1, 2}), whenever s > (p_(i) − 1)p_(j), M_(lb)(p_(i)r) = (p_(i) − 1)p_(j)r + s M_(lb)^(base)(r), gap(p_(i)r) = s ⋅ f_(p₁, p₂)(r), where the base problem is (r, …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-gap-factorization-complete-all-pivot.pdf](Jung_2026_exact-gap-factorization-complete-all-pivot.pdf) | 130,624 | `539d2277efc6d7028bc4aaaad2a120590f616d56d2148d7694aef8564bd063c5` | [Zenodo](https://zenodo.org/records/25876947/files/Jung_2026_exact-gap-factorization-complete-all-pivot.pdf?download=1) |
| exact-gap-factorization-complete-all-pivot-reproduction-1.0.1.zip | 142,856 | `23d4130a8d96a482fa6dd03240e79ead2fb1900ff1dc8905838505d687ab2b82` | [Zenodo](https://zenodo.org/records/25876947/files/exact-gap-factorization-complete-all-pivot-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq37.py` (-ISB, -ISBO): `SUMMARY PASSED=22 FAILED=0 THREE_CHECKS=10 GRID_PAIRS=12 PIVOT_CHECKS=48 ZERO_GAP_PAIRS=4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25876947](https://doi.org/10.5281/zenodo.25876947) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25417354](https://doi.org/10.5281/zenodo.25417354) |

## Cite

```bibtex
@misc{jung25417353,
  author = {Jung, Henry Chan},
  title = {Exact Gap Factorization and Complete All-Pivot Characterization for Product Grids 2, 3 x r, s},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876947}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
