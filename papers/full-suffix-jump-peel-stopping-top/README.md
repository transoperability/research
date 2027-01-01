# Full-Suffix Jump-Peel Stopping for Top-Down Laminar Fault-Detour Water-Filling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25642234](https://doi.org/10.5281/zenodo.25642234) · [All versions: 10.5281/zenodo.25624345](https://doi.org/10.5281/zenodo.25624345) · [Zenodo record](https://zenodo.org/records/25642234)

**Keywords:** laminar fault detours, ring water-filling, integer convex optimization, early stopping, jump peel, active-cap condition, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Top-down single-pass ring water-filling collapses multi-level laminar fault-detour optimization by assigning y₀^(*) = μ − W₁ to the exterior ring and recursing inside the unique violating chain S₁ ⊃ S₂ ⊃ ⋯ ⊃ S_(m). Its immediate-child stopping rule halts as soon as H_(S_(r + 1))(h̃^((r))) ≤ W_(r + 1), which is exact whenever deeper caps coincide with W_(r + 1) but leaves strictly decreasing caps W_(r + 2) < W_(r + 1) open. Here we construct an explicit minimal L = 3 counterexample (μ = 8, n = 5)—and a strictly slack L = 3 witness where H_(S₂)(h̃⁽¹⁾) = 6 < 7 = W₂ while H_(S₃)(h̃⁽¹⁾) = 6 > 5 = W₃—proving that immediate-child stopping can return infeasible allocations. We then give the repair: check all suffix levels V_(r) = {k > r: H_(S_(k))(h̃^((r))) > W_(k)}, halt if and only if V_(r) = ∅, and otherwise jump directly to k^(*) = min V_(r) by peeling the merged annulus S_(r) S_(k^(*)) with load B_(r) − W_(k^(*)). We prove that skipped intermediate caps never become binding under any jump, and that exactness holds when every jumped-to cap is active in its subproblem optimum; without that condition fixed jump-peel can be suboptimal (explicit counterexamples), and the load on S_(k^(*)) must instead be chosen by one-dimensional discrete-convex minimization over s ≤ W_(k^(*)). Pure-integer dual-mode verification across nine L ∈ {3, 4, 5} instances (certified by exact laminar-tree dynamic programming on every instance and brute-force enumeration over all 495 compositions for the minimal witness) confirms every theorem, counterexample, and repair.

Open question. Local marginal-cost test for active caps. Can one certify whether a jump target k^(*) is active in its subproblem optimum purely from the crossing of the annulus and S_(k^(*)) marginal cost schedules, without invoking s^(*)-search?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_full-suffix-jump-peel-stopping-top.pdf](Jung_2026_full-suffix-jump-peel-stopping-top.pdf) | 158,200 | `ee73ed4a1dd33b0bb941ec7a52b914cdeb4c896e3d6b7ccb6d851a71aba879d7` | [Zenodo](https://zenodo.org/records/25642234/files/Jung_2026_full-suffix-jump-peel-stopping-top.pdf?download=1) |
| full-suffix-jump-peel-stopping-top-reproduction-1.0.1.zip | 167,972 | `4b513d66190607892843c4be130bc58e2fb1b05779e8da339b5406f059d44e2c` | [Zenodo](https://zenodo.org/records/25642234/files/full-suffix-jump-peel-stopping-top-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq18.py` (-ISB, -ISBO): `SUMMARY PASSED=9 FAILED=0 INSTANCES=9 NAIVE_CAUGHT=5 INACTIVE_CAUGHT=2 TOTAL_BU=27 TOTAL_TD=17`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25642234](https://doi.org/10.5281/zenodo.25642234) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624346](https://doi.org/10.5281/zenodo.25624346) |

## Cite

```bibtex
@misc{jung25624345,
  author = {Jung, Henry Chan},
  title = {Full-Suffix Jump-Peel Stopping for Top-Down Laminar Fault-Detour Water-Filling},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25642234}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
