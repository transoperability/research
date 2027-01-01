# The √(6k) Hub-Degree Threshold for Lower Rim-Veto Emergence and Universal Local-Star Immunity in Arbitrary Apex-Wheel Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25622799](https://doi.org/10.5281/zenodo.25622799) · [All versions: 10.5281/zenodo.25622798](https://doi.org/10.5281/zenodo.25622798) · [Zenodo record](https://zenodo.org/records/25622799)

**Keywords:** avg-EQ, arbitrary apex wheel, hub-degree threshold, local-star stability, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

In star-apex wheel clusters K_(1, k − 1) + C_(r), the degree-(k − 1) hub apex triggers a lower r = 3 veto at k ≥ 8 that splits the naked-core collapse band under the average-neighborhood egalitarian (avg-EQ) hedonic game into a re-entrant √(k) island. Two 26-vertex all-P₁ wheels at k = 10, r = 3 show how sensitive this threshold is to maximum apex degree: the path-apex wheel P₁₀ + C₃ (Δ = 2) collapses across the entire contiguous band 3 ≤ r ≤ 22 with all three apex tiers locked onto r^(*) = 2k + 3 = 23, whereas (K_(1, 8) ⊔ K₁) + C₃ (δ = 8) triggers an immediate r = 3 hub veto (+51 > 0) while δ = 7 still fails (−150 < 0). Theorem 1 establishes the exact naked-core payoff-gap identity for any simple apex graph H_(k) on k vertices in terms of apex degree δ = deg_(H_(k))(a^(*)) and neighbor-degree sum Σ_(N)(a^(*)) = ∑_(b ∈ N_(H_(k))(a^(*)))deg_(H_(k))(b). It proves that bounded-degree paths P_(k) + C_(r) (k ≥ 4) suppress the re-entrant island completely (r^(*) = 2k + 3 across all tiers), and that a lower r = 3 hub veto is achievable if and only if δ ≥ δ_min(k) = √(6k) + O(1) (impossible for k ≤ 7; first realized at k = 8, δ_(min) = 7 and k = 10, δ_(min) = 8). Theorem 2 proves universal heavy-hub local-star immunity for every simple apex graph H_(k): heavy-rim gaps are H_(k)-invariant, and every heavy apex has non-negative slope σ_(apex)(a₀) = (k − δ − 1)(r − 2) + (Σ_(N)(a₀) − δ − 2t(a₀)) ≥ 0 and strictly positive gap > 0. All identities (7,474 grid checks), 5 exhaustive connected-coalition SC(G) checks, and 2 negative controls are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| 6k-hub-degree-threshold-lower-rim-reproduction-1.0.0.zip | 147,116 | `629bfc40e64a14e5a4b223d7ce2cb68151d871350907115eb107235e80b293d1` | [Zenodo](https://zenodo.org/records/25622799/files/6k-hub-degree-threshold-lower-rim-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_6k-hub-degree-threshold-lower-rim.pdf](Jung_2026_6k-hub-degree-threshold-lower-rim.pdf) | 145,723 | `a5c15154894acd0db68f31d6af24d7f4ee67725a9f6399950502addfc8bcde97` | [Zenodo](https://zenodo.org/records/25622799/files/Jung_2026_6k-hub-degree-threshold-lower-rim.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_general_apex_threshold_avg_eq.py` (-ISB, -ISBO): `GRID_CHECKS=7474 INSTANCE_CHECKS=5 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622799](https://doi.org/10.5281/zenodo.25622799) |

## Cite

```bibtex
@misc{jung25622798,
  author = {Jung, Henry Chan},
  title = {The √(6k) Hub-Degree Threshold for Lower Rim-Veto Emergence and Universal Local-Star Immunity in Arbitrary Apex-Wheel Clusters under avg-EQ},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25622799}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
