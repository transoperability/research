# Unbounded Optimality-Gap Ratios and All-Pivot Strict-Gap Counterexamples to the Forced Apery Lower Bound

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25678472](https://doi.org/10.5281/zenodo.25678472) · [All versions: 10.5281/zenodo.25417326](https://doi.org/10.5281/zenodo.25417326) · [Zenodo record](https://zenodo.org/records/25678472)

**Keywords:** Frobenius problem, Apery set, unbounded optimality gap, pivot escape, irreducible generating set, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set

## Abstract

The forced coordinatewise lower bound M_(lb)^((p)) = ∑_(j ≠ p)(max_(r)min_(c ∈ ℛ_(p)(r))c_(j))a_(j) ≤ M_(env)^((p, *)) serves as the global optimality certificate in multi-representation Apéry envelope minimization. Here we resolve both open questions surrounding its worst-case failure. First, we prove that the relative optimality gap is unbounded: for every integer a₁ ≥ 8 and every q satisfying 2q > a₁ and gcd (a₁, q) = 1, the irreducible coprime triple ⟨a₁, 2q, 3q⟩ at pivot p = 0 has frozen lower bound M_(lb)⁽⁰⁾ = 7q (because every k ≥ 6 admits representations in ⟨2, 3⟩ with c₂ ≤ 2 and with c₃ ≤ 1) while its largest Apéry element forces M_(env)^((0, *)) ≥ (a₁ + 1)q, giving relative gap ≥ (a₁ − 6)/7 → +∞. Exact equality M_(env)^((0, *)) = (a₁ + 1)q is verified for a₁ ∈ {8, 9, 10, 11, 13, 15, 17, 18}, including (13, 14, 21) with an exact 100% gap (M_(lb) = 49, M_(env)^(*) = 98) and (15, 16, 24) with a 128.6% gap (56 vs. 128). Second, we refute pivot-escape universality: the minimal k = 4 product-grid semigroup {2, 3} × {5, 7} = ⟨10, 14, 15, 21⟩ exhibits a strictly positive optimality gap at all four pivots (gaps = (14, 15, 14, 15)), a phenomenon replicated across all six tested coprime pairs (r, s). A pure-integer dual-mode verifier checks all 17 assertions covering all 135 window integers in [86,220] (including both endpoints) with zero failures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_unbounded-optimality-gap-ratios-all-pivot.pdf |  | `3358c414651cb1288836a933ead51896ebe7d04ba0568620d23bea46851e632a` | [Zenodo](https://zenodo.org/records/25678472/files/Jung_2026_unbounded-optimality-gap-ratios-all-pivot.pdf?download=1) |
| unbounded-optimality-gap-ratios-all-pivot-reproduction-1.0.2.zip |  | `90402221c3bc05dffd997aed37376c88bbe92aa823b3df3c98757938b8673cb0` | [Zenodo](https://zenodo.org/records/25678472/files/unbounded-optimality-gap-ratios-all-pivot-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq36.py` (-ISB, -ISBO): `SUMMARY PASSED=17 FAILED=0 UNBOUNDED_CHECKS=8 ALL_PIVOT_CASES=6 WIN_INTS=135`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678472](https://doi.org/10.5281/zenodo.25678472) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25508972](https://doi.org/10.5281/zenodo.25508972) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25417327](https://doi.org/10.5281/zenodo.25417327) |

## Cite

```bibtex
@misc{jung25417326,
  author = {Jung, Henry Chan},
  title = {Unbounded Optimality-Gap Ratios and All-Pivot Strict-Gap Counterexamples to the Forced Apery Lower Bound},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25678472}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
