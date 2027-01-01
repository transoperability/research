# Full-Suffix Jump-Peel Stopping for Top-Down Laminar Fault-Detour Water-Filling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-30 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25774552](https://doi.org/10.5281/zenodo.25774552) · [All versions: 10.5281/zenodo.25624345](https://doi.org/10.5281/zenodo.25624345) · [Zenodo record](https://zenodo.org/records/25774552)

**Keywords:** laminar fault detours, ring water-filling, integer convex optimization, early stopping, jump peel, active-cap condition, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Top-down single-pass ring water-filling collapses multi-level laminar fault-detour optimization by assigning y₀^(*) = μ − W₁ to the exterior ring and recursing inside the unique violating chain S₁ ⊃ S₂ ⊃ ⋯ ⊃ S_(m). Its immediate-child stopping rule halts as soon as H_(S_(r + 1))(h̃^((r))) ≤ W_(r + 1), which is exact whenever deeper caps coincide with W_(r + 1) but leaves strictly decreasing caps W_(r + 2) < W_(r + 1) open. Here we construct an explicit small L = 3 counterexample (μ = 8, n = 5)—and a strictly slack L = 3 witness where H_(S₂)(h̃⁽¹⁾) = 6 < 7 = W₂ while H_(S₃)(h̃⁽¹⁾) = 6 > 5 = W₃—proving that immediate-child stopping can return infeasible allocations. We then give the repair: check all suffix levels V_(r) = {k > r: H_(S_(k))(h̃^((r))) > W_(k)}, halt if and only if V_(r) = ∅, and otherwise jump directly to k^(*) = min V_(r) by peeling the merged annulus S_(r) S_(k^(*)) with load B_(r) − W_(k^(*)). We prove that skipped intermediate caps never become binding under any jump, and that exactness holds when the initial cap and every jumped-to cap are active in their subproblem optima; without that condition fixed jump-peel can be suboptimal (explicit counterexamples), and the load on S_(k^(*)) must instead be chosen by one-dimensional discrete-convex minimization over s ≤ W_(k^(*)). Pure-integer dual-mode verification across nine L ∈ {3, 4, 5} instances (certified by exact laminar-tree dynamic programming on every instance and brute-force enumeration over all 495 compositions for the first witness) agrees with every stated counterexample value and with the repair on all nine instances.

Open question. Closed-form active-cap marginal test. At a jump r → k^(*), fixed jump-peel is exact (s^(*) = W_(k^(*))) if and only if the one-unit exchange inequality Φ_(S_(k^(*)))(W_(k^(*))) − Φ_(S_(k^(*)))(W_(k^(*)) − 1) ≤ Ψ_(S_(r) S_(k^(*)))(B_(r) − W_(k^(*)) + 1) − Ψ_(S_(r) S_(k^(*)))(B_(r) − W_(k^(*))) holds (local optimality is global by discrete convexity of Φ_(S_(k^(*))) and Ψ_(S_(r) S_(k^(*))) as value functions of separable convex costs under nested caps [cited in the paper]; the test assumes …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_full-suffix-jump-peel-stopping-top.pdf |  | `137447d1c425770fa5f106db937359936fa535da4980bfa6d0523dcc1e83275f` | [Zenodo](https://zenodo.org/records/25774552/files/Jung_2026_full-suffix-jump-peel-stopping-top.pdf?download=1) |
| full-suffix-jump-peel-stopping-top-reproduction-1.0.3.zip |  | `dafd3ea31c65b9f6643e90599be6d7aa76fac03a6c9e992ca099d0509ab0ea1d` | [Zenodo](https://zenodo.org/records/25774552/files/full-suffix-jump-peel-stopping-top-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_jump_peel.py` (-ISB, -ISBO): `SUMMARY PASSED=9 FAILED=0 INSTANCES=9 NAIVE_CAUGHT=5 INACTIVE_CAUGHT=2 TOTAL_BU=27 TOTAL_TD=17`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25774552](https://doi.org/10.5281/zenodo.25774552) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25770921](https://doi.org/10.5281/zenodo.25770921) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25642234](https://doi.org/10.5281/zenodo.25642234) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624346](https://doi.org/10.5281/zenodo.25624346) |

## Cite

```bibtex
@misc{jung25624345,
  author = {Jung, Henry Chan},
  title = {Full-Suffix Jump-Peel Stopping for Top-Down Laminar Fault-Detour Water-Filling},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25774552}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
