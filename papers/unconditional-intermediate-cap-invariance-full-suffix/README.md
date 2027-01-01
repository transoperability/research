# Unconditional Intermediate-Cap Invariance in Full-Suffix Jump-Peel Laminar Water-Filling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25642812](https://doi.org/10.5281/zenodo.25642812) · [All versions: 10.5281/zenodo.25624377](https://doi.org/10.5281/zenodo.25624377) · [Zenodo record](https://zenodo.org/records/25642812)

**Keywords:** laminar fault detours, jump-peel water-filling, intermediate-cap invariance, greedy monotonicity, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When Full-Suffix Jump-Peel skips a non-binding intermediate block S_(j) (r < j < k^(*)) and peels the freed load δ = H_(S_(k^(*)))(h̃^((r))) − W_(k^(*)) > 0 into the merged annulus A = S_(r) S_(k^(*)), one might worry that hits landing inside S_(j) S_(k^(*)) could push H_(S_(j)) above its cap W_(j). We prove that this can never happen. By greedy restriction and prefix monotonicity on A, the freed load partitions non-negatively into Δ_(in)(j) + Δ_(out)(j) = δ with Δ_(in)(j), Δ_(out)(j) ≥ 0, yielding the exact load-monotonicity identity H_(S_(j))(h^(jp)) = H_(S_(j))(h̃^((r))) − Δ_(out)(j) ≤ H_(S_(j))(h̃^((r))) ≤ W_(j). Thus every skipped intermediate block only becomes weakly more slack, proving intermediate-cap feasibility unconditionally for all μ ≥ 1, all L-level laminar hierarchies with a unique nested violating chain, all repeat-budget vectors R ∈ ℤ_(≥ 0)^(L), and all separable integer-convex costs. Global optimality of fixed jump-peel additionally requires every jumped-to cap to be active in its subproblem optimum; the outermost condition H_(S₁)(h^(*)) = W₁ alone does not suffice (explicit counterexample: cost 51 versus optimum 45). Pure-integer dual-mode verification across eight L ∈ {3, 4, 5, 6} benchmarks confirms every partition identity and cost agreement with the bottom-up reference, alongside an independent exhaustive check of the optimality counterexample.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unconditional-intermediate-cap-invariance-full-suffix-reproduction-1.0.1.zip | 146,856 | `457b41a43a592df26052a2d395c4cc84e77536125827d331c792bc2ef3433950` | [Zenodo](https://zenodo.org/records/25642812/files/unconditional-intermediate-cap-invariance-full-suffix-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_unconditional-intermediate-cap-invariance-full-suffix.pdf](Jung_2026_unconditional-intermediate-cap-invariance-full-suffix.pdf) | 140,180 | `2b32d245a2e30edf14f2ec6372256410a648eaca012c4dbcb3d3ba8efe8b901c` | [Zenodo](https://zenodo.org/records/25642812/files/Jung_2026_unconditional-intermediate-cap-invariance-full-suffix.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq19.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0 INSTANCES=8 SKIPPED_LEVEL_AUDITS=6 COUNTEREXAMPLE_VERIFIED=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25642812](https://doi.org/10.5281/zenodo.25642812) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624378](https://doi.org/10.5281/zenodo.25624378) |

## Cite

```bibtex
@misc{jung25624377,
  author = {Jung, Henry Chan},
  title = {Unconditional Intermediate-Cap Invariance in Full-Suffix Jump-Peel Laminar Water-Filling},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25642812}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
