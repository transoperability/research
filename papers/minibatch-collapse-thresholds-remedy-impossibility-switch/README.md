# Minibatch collapse thresholds and remedy impossibility for Switch routing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25851990](https://doi.org/10.5281/zenodo.25851990) · [All versions: 10.5281/zenodo.25838724](https://doi.org/10.5281/zenodo.25838724) · [Zenodo record](https://zenodo.org/records/25851990)

**Keywords:** mixture of experts, Switch load balancing, Top-K routing, dead experts, minibatch collapse, soft-L2 penalty, B2AGI, Transoperability, Theory of Transoperability, ToT, Top-$K$ routing, soft-$L_2$ penalty

## Abstract

Liu, Chen, Wu, Chen, and Yan (arXiv:2612.49105v1, December 30, 2026) analyze the global geometry of the Switch load-balancing loss L_(sw) in Mixture-of-Experts (MoE) routing, showing when dead experts strictly lower L_(sw) below its uniform value 1. Prior to that preprint, Tyagi (hexagonmath.org/2612.07272, December 24, 2026) closed the exact Top-K Switch-loss global infimum min {N/(K(N − K + 1)), NK/⌊(N + K)²/4⌋} for all 2 ≤ K ≤ N and the crossover N_(*)(K) = 4K² − 3K. We explicitly credit Tyagi for those Top-K results and supply an independent pure-integer re-verification across 350,232 ranked quadratic entries and 57,733 disjoint splits (Propositions–). Using the fixed-load minibatch formula of Liu et al. (Proposition D.2), we add (not found in a limited search): (1) the sharp threshold proving that inf_(p)𝔼[L_(sw)^((T))(p)] < 1 if and only if T(N − 1) > N, with an explicit two-active witness x^* = (T(N-1)-N)/(2(T-1)N) ∈ (0, 1/2) giving deficit ((T(N-1)-N)^2)/(4T(T-1)N(N-1)) (e.g., 47/48 at N = 3, T = 2); and (2) remedy impossibility for the two remedy families considered, showing that every soft-L₂ convex blend L_(λ) = (1 − λ)L_(sw) + λN∑P_(i)² (λ ∈ [0, 1)) remains strictly below 1 across all three regimes (λ = 0, 0 < λ < 1/(N − 1), and 1/(N − 1) ≤ λ < 1), and every cross-monomial loss N^(α + β − 1)∑f_(i)^(α)P_(i)^(β) (α, β > 0) collapses at rate Θ(N^(−β)) → 0, in contrast to the hard-L₂ Lagrange identity N∑f_(i)² − (∑f_(i))² = ∑_(i < j)(f_(i) − f_(j))² ≥ 0 (as a function of the hard load alone).

Open question. Optimal load for IID minibatches. The two-active load of Theorem (in the paper) is not optimal in general: the k-active step loads of Liu et al. (Eq. (26)) give (N)/(N-k+1)((1-1/T)/(k)+1T), which at (N, T, k) = (3, 10, 2) equals (33)/(40)<1-(289)/(2160). Determine the minimum of their formula (25) over all loads for each (N, T).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| minibatch-collapse-thresholds-remedy-impossibility-switch-reproduction-1.0.1.zip | 166,452 | `2b1139fa1b8a508f50dbd628c9f082502a0981af431356fc86104a75a942a987` | [Zenodo](https://zenodo.org/records/25851990/files/minibatch-collapse-thresholds-remedy-impossibility-switch-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_minibatch-collapse-thresholds-remedy-impossibility-switch.pdf](Jung_2026_minibatch-collapse-thresholds-remedy-impossibility-switch.pdf) | 154,825 | `3d9d71d0db9a39f99dfadc908a74d3e3b2a914d38dc2d69e364f2b1acf0e5f33` | [Zenodo](https://zenodo.org/records/25851990/files/Jung_2026_minibatch-collapse-thresholds-remedy-impossibility-switch.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_switch_topk.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_SWITCH_TOPK_V1_0_0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25851990](https://doi.org/10.5281/zenodo.25851990) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25838725](https://doi.org/10.5281/zenodo.25838725) |

## Cite

```bibtex
@misc{jung25838724,
  author = {Jung, Henry Chan},
  title = {Minibatch collapse thresholds and remedy impossibility for Switch routing},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25851990}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
