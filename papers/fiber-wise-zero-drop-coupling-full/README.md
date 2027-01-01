# Fiber-Wise Zero-Drop Coupling in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25784409](https://doi.org/10.5281/zenodo.25784409) · [All versions: 10.5281/zenodo.25624571](https://doi.org/10.5281/zenodo.25624571) · [Zenodo record](https://zenodo.org/records/25784409)

**Keywords:** laminar fault detours, jump-peel water-filling, target fibers, forced core, zero-drop coupling, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT\endcenter

## Abstract

When pre-peel tie-breaking permutations σ ∈ 𝔖_(|S_(r)|) shift the first violated suffix level k^(*)(σ) across a reachable target set 𝒦_(r), the unconstrained joint zero-drop criterion of no longer applies directly. Here we unify target reachability and joint zero-drop invariance inside each finite reachable target fiber ℱ_(r)(k):= {σ ∈ 𝔖_(|S_(r)|): k^(*)(σ) = k} (k ∈ 𝒦_(r), k > r + 1). Because feasibility at every earlier suffix level r < i ≤ j forces a_j(σ) ≤ U_i:= W_i - H_S_i(h), the minimum outer tie spill inside ℱ_(r)(k) tightens from c_(min)(j) = max (0, m_(r) − t_(S_(j))) to c_(min)^(ℱ(k))(j):= m_(r) − min (m_(r), t_(S_(j)), min_(r < i ≤ j)U_(i)). We prove that _in^h(j, δ_0(k) + m_r - c_min^F(k)(j)) < _out^h(j, c_min^F(k)(j) + 1) is sufficient for zero drop across all (σ, π) ∈ ℱ_(r)(k) × 𝔖_(|A_(k)|)—and necessary whenever c_(min)^(ℱ(k))(j) is attained in ℱ_(r)(k)—collapsing to the deepest skipped level j = k − 1 whenever c_(min)^(ℱ(k))(k − 1) is attained in ℱ_(r)(k) (at j = k − 1 the extra minimum in a_(j)^(max, +) is empty, so under unit tie slots this attainment holds automatically by Proposition). Attainment of c_(min)^(ℱ(k)) can fail in general even on feasible chains with unit tie slots (Remark). Incorporating deeper caps j < i < k, we then introduce the strengthened upper bound a_(j)^(max, +):= min (a_(j)^(max, ℱ(k)), min_(j < i < k)(U_(i) + t_(S_(j) S_(i)))) and prove by an exchange argument (Proposition) that c_(min)^(ℱ, +)(j):= m_(r) − a_(j)^(max, +) is always attained inside ℱ_(r)(k) under the unit-tie-slot hypothesis, making necessity and single-level collapse unconditional. Moreover, the fiber-tight bound is strictly sharper than the unconstrained bound of: on fib_shift_l3_1_5, c_(min)^(ℱ(2))(1) = 1 certifies all 24/24 fiber pairs (5 < 7), whereas the unconstrained bound c_(min)(1) = 0 reverses the inequality (7 > 5). Exhaustive dual-mode pure-integer verification over all 636 fiber pairs (190 fiber permutations) across 10 SHIFT, VANISH, and GAPPED instances (L ∈ {3, 4}) confirms every prediction, with 100% attainment for both c_(min)^(ℱ(k)) and c_(min)^(ℱ, +) on these 10 tested instances.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| fiber-wise-zero-drop-coupling-full-reproduction-1.0.3.zip |  | `a3410c699b997e0aa67904a5ff4e1c6d1e2906a87958449f68f95f819ecbbed5` | [Zenodo](https://zenodo.org/records/25784409/files/fiber-wise-zero-drop-coupling-full-reproduction-1.0.3.zip?download=1) |
| Jung_2026_fiber-wise-zero-drop-coupling-full.pdf |  | `84965ecbd7ed801ebbfe4d7546e9a0457eb996cc4043cb665f8cb7217e9efb78` | [Zenodo](https://zenodo.org/records/25784409/files/Jung_2026_fiber-wise-zero-drop-coupling-full.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fiber_coupling.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0 INSTANCES=10 TOTAL_FIBER_SIGS=190 TOTAL_PAIRS=636 TRICHOTOMY_COMPLETE=True NONATT_REGR=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25784409](https://doi.org/10.5281/zenodo.25784409) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25773854](https://doi.org/10.5281/zenodo.25773854) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25668555](https://doi.org/10.5281/zenodo.25668555) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624572](https://doi.org/10.5281/zenodo.25624572) |

## Cite

```bibtex
@misc{jung25624571,
  author = {Jung, Henry Chan},
  title = {Fiber-Wise Zero-Drop Coupling in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25784409}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
