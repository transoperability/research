# Fiber-Wise Zero-Drop Coupling in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25624572](https://doi.org/10.5281/zenodo.25624572) · [All versions: 10.5281/zenodo.25624571](https://doi.org/10.5281/zenodo.25624571) · [Zenodo record](https://zenodo.org/records/25624572)

**Keywords:** laminar fault detours, jump-peel water-filling, target fibers, forced core, zero-drop coupling, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When pre-peel tie-breaking permutations σ ∈ 𝔖_(|S_(r)|) shift the first violated suffix level k^(*)(σ) across a reachable target set 𝒦_(r), the unconstrained joint zero-drop criterion of no longer applies directly. Here we unify target reachability and joint zero-drop invariance inside each finite reachable target fiber ℱ_(r)(k):= {σ ∈ 𝔖_(|S_(r)|): k^(*)(σ) = k} (k ∈ 𝒦_(r), k > r + 1). Because feasibility at every earlier suffix level r < i ≤ j forces a_j(σ) ≤ U_i:= W_i - H_S_i(h), the minimum outer tie spill inside ℱ_(r)(k) tightens from c_(min)(j) = max (0, m_(r) − t_(S_(j))) to c_(min)^(ℱ(k))(j):= m_(r) − min (m_(r), t_(S_(j)), min_(r < i ≤ j)U_(i)). We prove that _in^h(j, δ_0(k) + m_r - c_min^F(k)(j)) < _out^h(j, c_min^F(k)(j) + 1) is sufficient for zero drop across all (σ, π) ∈ ℱ_(r)(k) × 𝔖_(|A_(k)|)—and necessary whenever c_(min)^(ℱ(k))(j) is attained in ℱ_(r)(k)—collapsing universally to the deepest skipped level j = k − 1. Moreover, this fiber-tight bound is strictly sharper than the unconstrained bound of: on fib_shift_l3_1_5, c_(min)^(ℱ(2))(1) = 1 certifies all 24/24 fiber pairs (5 < 7), whereas the unconstrained bound c_(min)(1) = 0 reverses the inequality (7 > 5). Exhaustive dual-mode pure-integer verification over all 636 fiber pairs (190 fiber permutations) across 10 SHIFT, VANISH, and GAPPED instances (L ∈ {3, 4}) confirms every prediction with 100% attainment.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| fiber-wise-zero-drop-coupling-full-reproduction-1.0.0.zip | 157,796 | `4fb85b8773832348af446028a75f6437cec99c3b61c7f1f694a1e837063845a8` | [Zenodo](https://zenodo.org/records/25624572/files/fiber-wise-zero-drop-coupling-full-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_fiber-wise-zero-drop-coupling-full.pdf](Jung_2026_fiber-wise-zero-drop-coupling-full.pdf) | 151,613 | `9582ae1f571636ee20f8e3c83b56ff9e21bb2a75b78e45add880f913578d56b5` | [Zenodo](https://zenodo.org/records/25624572/files/Jung_2026_fiber-wise-zero-drop-coupling-full.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq25.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0 INSTANCES=10 TOTAL_FIBER_SIGS=190 TOTAL_PAIRS=636 TRICHOTOMY_COMPLETE=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624572](https://doi.org/10.5281/zenodo.25624572) |

## Cite

```bibtex
@misc{jung25624571,
  author = {Jung, Henry Chan},
  title = {Fiber-Wise Zero-Drop Coupling in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25624572}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
