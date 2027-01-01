# Hub-Degree Threshold for Lower Rim Vetoes in Apex-Wheel Clusters

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25673408](https://doi.org/10.5281/zenodo.25673408) · [All versions: 10.5281/zenodo.25622798](https://doi.org/10.5281/zenodo.25622798) · [Zenodo record](https://zenodo.org/records/25673408)

**Keywords:** altruistic hedonic games, avg-EQ, arbitrary apex wheel, hub-degree threshold, local-star stability, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

In star-apex wheel clusters K_(1, k − 1) + C_(r), the degree-(k − 1) hub apex triggers a lower r = 3 veto at k ≥ 8 that splits the naked-core collapse band into a re-entrant √(k) island under the average-based equal-treatment (avg-EQ) altruistic hedonic game of Kerkmann et al.. Two k = 10, r = 3 contrasts (N = 26) show how sensitive this threshold is to maximum apex degree: the path-apex wheel P₁₀ + C₃ (Δ = 2) collapses across 3 ≤ r ≤ 22 with all three apex tiers locked onto r^(*) = 2k + 3 = 23, whereas (K_(1, 8) ⊔ K₁) + C₃ (δ = 8, Σ_(N) = 8) triggers an immediate r = 3 hub veto (+51 > 0) while δ = 7, Σ_(N) = 7 still fails (−150 < 0). Theorem 1 establishes the exact naked-core payoff-gap identity for any simple apex graph H_(k) on k vertices in terms of apex degree δ = deg_(H_(k))(a^(*)) and neighbor-degree sum Σ_(N)(a^(*)) = ∑_(b ∈ N_(H_(k))(a^(*)))deg_(H_(k))(b). It proves across the full range 3 ≤ r ≤ 2k + 2 that bounded-degree paths P_(k) + C_(r) (k ≥ 4) suppress the re-entrant island completely (r^(*) = 2k + 3 across all tiers), and that, maximizing over apex graphs with given hub degree δ (attained when all hub neighbors are leaves, Σ_(N)(a^(*)) = δ), a lower r = 3 hub veto is achievable if and only if δ ≥ δ_min(k) = ⌊ [(k-1) + √(24k^3+173k^2+234k-271)]/[2(k+4)] ⌋ + 1 = √(6k) + (1)/(2) + O(k^-1/2) before rounding up (impossible for k ≤ 7; first realized at k = 8, δ_(min) = 7 and k = 10, δ_(min) = 8; degree alone does not suffice for a given H_(k), since large Σ_(N)(a^(*)) suppresses the gap, e.g., K₁₀ + C₃ has δ = 9 but Σ_(N) = 81 and gap numerator −1664 < 0). Theorem 2 proves universal heavy-hub local-star immunity for every simple apex graph H_(k): heavy-rim gaps obey an exact H_(k)-invariant formula with sharp minima 30 (r = 3) and 101 (r ≥ 4), and every heavy apex has non-negative slope σ_(apex)(a₀) ≥ 0 and constant term ≥ (k + r)(k + r − 1) ≥ 30, closing the σ_(apex)(a₀) = 0 boundary case. Pure integer and rational replay verifies 7,810 grid checks (including 336 heavy-rim and triangle-apex checks), 193 exact closed-form δ_(min)(k) checks (8 ≤ k ≤ 200), 5 exhaustive connected-coalition SC(G) checks, and 2 negative controls (plus strict CLI flags).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| 6k-hub-degree-threshold-lower-rim-reproduction-1.0.3.zip |  | `a453cda164fee895b6017af2cd90faec3dfbfb02eab265321f615cd3c815df9c` | [Zenodo](https://zenodo.org/records/25673408/files/6k-hub-degree-threshold-lower-rim-reproduction-1.0.3.zip?download=1) |
| Jung_2026_6k-hub-degree-threshold-lower-rim.pdf |  | `a8afab9c862f16122a0069e5fe458dc59ac8e3fc815d5c2fff16d5de51afdae0` | [Zenodo](https://zenodo.org/records/25673408/files/Jung_2026_6k-hub-degree-threshold-lower-rim.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_general_apex_threshold_avg_eq.py` (-ISB, -ISBO): `GRID_CHECKS=7810 HEAVY_RIM_TRI_CHECKS=336 CLOSED_FORM_CHECKS=193 INSTANCE_CHECKS=5 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25673408](https://doi.org/10.5281/zenodo.25673408) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25658315](https://doi.org/10.5281/zenodo.25658315) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622799](https://doi.org/10.5281/zenodo.25622799) |

## Cite

```bibtex
@misc{jung25622798,
  author = {Jung, Henry Chan},
  title = {Hub-Degree Threshold for Lower Rim Vetoes in Apex-Wheel Clusters},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673408}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
