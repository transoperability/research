# Exact Distance-Filter Pruning and Gated Adaptive Probe Selection: Rational Certificates, Hardware-Cost Crossover Envelopes, and Negative Results

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25724252](https://doi.org/10.5281/zenodo.25724252) · [All versions: 10.5281/zenodo.25615204](https://doi.org/10.5281/zenodo.25615204) · [Zenodo record](https://zenodo.org/records/25724252)

**Keywords:** exact range search, metric pruning, triangle inequality, rational arithmetic certification, oracle-assisted cost ratio, k-d tree, VP-tree, negative results, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-d tree

## Abstract

Exact range-search and distance-filter kernels underpin spatial indexing, robotics localization, and metric database retrieval, yet headline pruning gains often conflate distinct cost metrics or omit strong classical baselines. This paper certifies an exact rational benchmark suite comparing a single-pivot ℓ₁ triangle-inequality filter (v5.3) and an oracle-assisted gated probe model (ρ_(gate) = 1/250, K = 4) against exact enumeration (EE), flattened k-d trees, and flattened vantage-point (VP) trees, using seven self-contained standard-library Python verifiers executed under strict isolated-mode exact rational arithmetic. Three positive results are proved on the evaluated workloads and given integer inputs: (i) the classical single-pivot triangle-inequality filter in ℓ₁⁴ (anchor a = (0, 0, 0, 0)) eliminates 3794 of 8192 candidate pairs (exact ratio 1897/4096 = 46.3134765625%) with zero false eliminations and zero mask mismatches at radius t = 24, and zero pruned pairs at the ℓ₁ diameter saturation bound R = 160; (ii) within the fixed candidate family {EE, 1-anchor, 2-anchor, 4-anchor}, an oracle-assisted cost model—which charges a probe cost of 4 EE-equivalents, amortized at rate ρ, and then assumes the oracle mode is known—has maximum cost ratio 210085/208292 ≈ 1.0086 over the 16 evaluated (workload, regime) cells, versus 36573875/28431017 ≈ 1.2864 for static enumeration on the same cells; this finite-cell maximum is not a competitive ratio in the sense of, and no probe procedure that identifies the oracle mode is specified or evaluated; and (iii) exact hardware-cost crossover, cache/branch penalty, symmetric penalty-surface, build/query amortization, and modelled cost-ratio envelopes separate regimes where multi-anchor distance-filter units outperform flattened trees from regimes where trees dominate under assumed coefficient triples. Two negative observations from the sealed benchmark harness are recorded: (a) on a general-purpose CPU (-O2) the anchor pipeline did not outperform flattened k-d/VP-trees, and (b) at R = 160 a triangle-inequality fast-accept was observed to favour the flattened trees. The timing tables behind both observations are not part of this archive, so they are reported as unarchived observations rather than certified rejections; the archived evidence is the counter table () and the exact envelopes derived from it. Throughout, the v5.2 operation-count figure (∼ 6×, unarchived) and the v5.3 pair-pruning ratio (1897/4096) are treated as distinct, non-combinable measures.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-distance-filter-pruning-reproduction-1.0.3.zip |  | `398ec49d325776ed08b7a9da225c7aae430679e1ada2a2df2f63ea2fcbcceb6e` | [Zenodo](https://zenodo.org/records/25724252/files/exact-distance-filter-pruning-reproduction-1.0.3.zip?download=1) |
| Jung_2026_exact-distance-filter-pruning.pdf |  | `73a7601bd4a1919dec514ce2d71703bc2a1211c9b0e5234226a4fcbac361b6b8` | [Zenodo](https://zenodo.org/records/25724252/files/Jung_2026_exact-distance-filter-pruning.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_build_query_amortization.py`, `verify_cache_branch_penalty_audit.py`, `verify_energy_thermal_ratio_envelope.py`, `verify_fusion_v53_halfspace_guard.py`, `verify_gated_adaptive_probe_k4.py`, `verify_hw_cost_crossover_kdvp.py`, `verify_symmetric_penalty_surface.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_build_query_amortization.py` (-ISB, -ISBO): `{"ast_violations":0,"large_N4096":{"BRANCHLESS_HW_R1":{"H_star":"0","status":"ALWAYS_DPU"},"CPU_SYMMETRIC":{"H_star":"52`
- `verify_cache_branch_penalty_audit.py` (-ISB, -ISBO): `RSTAR_P2_R160_KD=STRICTLY_DOMINATED,VP=STRICTLY_DOMINATED`
- `verify_energy_thermal_ratio_envelope.py` (-ISB, -ISBO): `{"output_sha256":"49fe8527a564c6832607521b9af2d6dc0010ff9ef7acd5c7a15ebe01e3cafd17","payload":{"ast_violations":0,"gate_`
- `verify_fusion_v53_halfspace_guard.py` (-ISB, -ISBO): `{"ast_violations":0,"candidates":256,"evaluated_pairs":4398,"false_eliminations":0,"gate":"FUSION_V53_HALFSPACE_GUARD","`
- `verify_gated_adaptive_probe_k4.py` (-ISB, -ISBO): `{"ast_violations":0,"basis":"C99_O2_MEDIAN_NS_FIXED_CANDIDATE_FAMILY","gate":"GATED_ADAPTIVE_K4","hygiene":"CUSTOM_GATE_`
- `verify_hw_cost_crossover_kdvp.py` (-ISB, -ISBO): `PARETO_R160=EE,flat_kd,dpu_2a,dpu_4a`
- `verify_symmetric_penalty_surface.py` (-ISB, -ISBO): `PTREE_STAR_PDPU_Q_LARGE_KD=188129/85608,UNSEEN_KD=18829/2400`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25724252](https://doi.org/10.5281/zenodo.25724252) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25666854](https://doi.org/10.5281/zenodo.25666854) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25628348](https://doi.org/10.5281/zenodo.25628348) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615205](https://doi.org/10.5281/zenodo.25615205) |

## Cite

```bibtex
@misc{jung25615204,
  author = {Jung, Henry Chan},
  title = {Exact Distance-Filter Pruning and Gated Adaptive Probe Selection: Rational Certificates, Hardware-Cost Crossover Envelopes, and Negative Results},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25724252}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
