# Strict Optimality Gaps of the Forced Apery Lower Bound and Infinite (a1, 2q, 3q) Families for Arbitrary Coprime k-Tuples

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25416044](https://doi.org/10.5281/zenodo.25416044) · [All versions: 10.5281/zenodo.25416043](https://doi.org/10.5281/zenodo.25416043) · [Zenodo record](https://zenodo.org/records/25416044)

**Keywords:** Frobenius problem, Apery set, optimality gap, minimax optimization, irreducible generating set, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

In multi-representation Apéry envelope minimization, each residue r ∈ {0, …, a_(p) − 1} carries its finite set ℛ_(p)(r) of minimal-value representations of w^((p))(r) ∈ Ap(S; a_(p)), and the forced coordinatewise lower bound M_(lb)^((p)) = ∑_(j ≠ p)(max_(r)min_(c ∈ ℛ_(p)(r))c_(j))a_(j) satisfies M_(lb)^((p)) ≤ M_(env)^((p, *)) unconditionally. Answering the open question of whether this bound can be strictly loose on minimal (irreducible) coprime generating sets, we prove two exact infinite families. First, for every integer q ≥ 3 with gcd (5, q) = 1, the irreducible triple S_(5, q) = ⟨5, 2q, 3q⟩ at pivot p = 0 satisfies M_(lb)⁽⁰⁾ = 7q < 9q = M_(env)^((0, *)) (exact gap ratio 2/7), with smallest member (5, 6, 9) (21 < 27). Second, for every integer q ≥ 4 with gcd (7, q) = 1, the irreducible triple S_(7, q) = ⟨7, 2q, 3q⟩ exhibits a coupled two-residue collision (w = 6q, 8q) that reverses the naive greedy choice and forces M_(lb)⁽⁰⁾ = 7q < 10q = M_(env)^((0, *)) (exact gap ratio 3/7, while worst-case tie-breaking reaches M_(worst)⁽⁰⁾ = 14q). We also document four minimal k = 4 strict-gap witnesses and prove empirically that switching the pivot to p = 1 eliminates the optimality gap on all four tested families. A pure-integer dual-mode verifier checks all 20 assertions covering 146 interior window integers with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_strict-optimality-gaps-forced-apery-lower.pdf |  | `7f3e2ef273c7de3097cb9552c317fe766421ced5739d22341caad4bd8c5649d8` | [Zenodo](https://zenodo.org/records/25416044/files/Jung_2026_strict-optimality-gaps-forced-apery-lower.pdf?download=1) |
| strict-optimality-gaps-forced-apery-lower-reproduction-1.0.0.zip |  | `cfe0ef8d8d740a1424a1ca6dce833433e81351754868c7c82eed703a12115481` | [Zenodo](https://zenodo.org/records/25416044/files/strict-optimality-gaps-forced-apery-lower-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq35.py` (-ISB, -ISBO): `SUMMARY PASSED=20 FAILED=0 STRICT_CASES=12 PIVOT_ESCAPES=4 WIN_INTS=146`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25416044](https://doi.org/10.5281/zenodo.25416044) |

## Cite

```bibtex
@misc{jung25416043,
  author = {Jung, Henry Chan},
  title = {Strict Optimality Gaps of the Forced Apery Lower Bound and Infinite (a1, 2q, 3q) Families for Arbitrary Coprime k-Tuples},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25416044}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
