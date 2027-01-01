# Decoupled FEF1 and phase boundaries under approximate oracles

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.17 · 2027-01-01 · Preprint · 27 pages

[Version DOI: 10.5281/zenodo.25852241](https://doi.org/10.5281/zenodo.25852241) · [All versions: 10.5281/zenodo.24748684](https://doi.org/10.5281/zenodo.24748684) · [Zenodo record](https://zenodo.org/records/25852241) · [한국어](README_KO.md)

**Keywords:** FEF1, approximate optimization oracle, budget constraints, fair division, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\medskip

## Abstract

In the baseline eight-good separation (v1.0.2), Lim and Teh’s Algorithm 1 failed feasible envy-freeness up to one good (FEF1) at desire multiplier 7/8 and succeeded at 48/49, while the general multi-agent extension and the subset-indistinguishability estimate m ≥ (2 − δ)k − O(1) remained unproved. Here we close these gaps and establish their multi-agent and heterogeneous extensions. First, for every n ≥ 1 agents, m ≥ 3 goods, hereditary feasibility profile (ℱ₁, …, ℱ_(n)), and oracle error ∈ [0,(1)/(m-1)), we prove unconditionally that Decoupled Algorithm 1 with desire multiplier θ = (1 - 1/(m-1))/(1 -) and membership short-circuit O_i(D)=D (D ∈ ℱ_(i)) terminates and returns an allocation satisfying both FEF1 and (1-(1)/(m-1))-FEFx, without assuming charity feasibility at termination. Second, we upgrade the single eight-good example to an explicit closed-form universal separation family for every m ≥ 7 at η = 1/m, with exact FEF1 failure gap m² − 7m + 3 > 0 under coupled Algorithm 1 (sharp at m = 6, where the gap is −3 < 0) and decoupled margin 3m > 0, and extend this separation to all n ≥ 1 agents and m ≥ 6n + 1 goods with coupled failure gap m² − (6n + 1)m + 3n > 0 (sharp at m = 6n, gap −3n < 0) and decoupled margin 3nm > 0. Third, we prove the valuation-spread conservation law m ≥ (1 + (1-)/(R))k for positive-value spread R = v_(max)/v_(min) ≥ 1, explaining the baseline m = k + 1 counterexample as the exact R = k extreme and recovering m ≥ (2 − η)k at R = 1. Fourth, we extend the single-agent m ≥ 7 separation from η = 1/m to the full continuous window ∈(1-√((m-4)/(m-3)), (1)/(m-1))[(1)/(m),(1)/(m-1)), and generalize valuation-spread conservation to n ≥ 1 agents with heterogeneous rational spreads R_(i) = p_(i)/q_(i) ≥ 1 and arbitrary rational η = a/d ∈ [0, 1), proving both m ≥ (1 + (1 − η)∑_(i)R_(i)⁻¹)k and an explicit pure-integer construction achieving global spread R_(i) on M, exact ceiling tightness m = k + ∑_i=0^n-1⌈ (1-)/(R_i)k⌉, equality whenever dp_(i) ∣ (d − a)q_(i)k for all i, and individual sharpness upon reducing any bundle by one good. Pure-rational Python verifiers certify the finite instances listed (the general statements rest on the proofs in the text), including the general-η window, multi-agent m ≥ 6n + 1 separation, heterogeneous general-η tightness, and the m = 8 baseline regressions. Finally, we extend the multi-agent m ≥ 6n + 1 separation from η = 1/m to the full continuous rational window ∈(1-√((m-3n-1)/(m-3n)), (1)/(m-1))[(1)/(m),(1)/(m-1)) via d²-scaled pure-integer valuations, prove that ≤ (1)/(m-1) is the exact termination threshold for Decoupled Algorithm 1 (extending Theorem 1 to =(1)/(m-1) and constructing an explicit 2-cycle for every rational ∈((1)/(m-1),1)), and establish agent-targeted spread-conservation tightness (Z = A_(j)) with individual bundle sharpness, characterize the exact (β, η)-FEFx phase boundary η ≤ 1 − β vs. η > 1 − β for general β = p/q ∈ (0, 1], and prove that across all subcritical < (1)/(m-1) the uniform-optimum decoy separation window is nonempty if and only if m ≥ 6n (lowering the fixed-η = 1/m threshold 6n + 1 by exactly one good), and prove a sharp FEF1-necessity converse for the (β, η)-FEFx phase boundary: whenever β < (1 - (1)/(m-1))^2, for every rational ∈ ((1)/(m-1), 1 - (β)/(1 - 1/(m-1))) Decoupled Algorithm 1 with θ(β,) = (β)/(1-) halts in one step satisfying β-FEFx while strictly violating FEF1 by exact gap 1 (whereas when C ∈ ℱ₀ and β ≥ (1 - (1)/(m-1))^2, no single-step FEF1 violation occurs if either the oracle output itself is {g₀} or ≥ 1 - (β)/(1 - 1/(m-1)); at smaller η a shrink-to-singleton counterexample exists), and establish generalized β-FEFx and FEF1 valuation-spread conservation bounds together with an exact FEF1-versus-(1-(1)/(m-1))-FEFx separation showing that whenever k < m − 1 and some agent satisfies s_i^FEF1 p_i < (1-(1)/(m-1)) k q_i (in particular when s_(i)^(FEF1)p_(i) = (k − 1)q_(i)), the tight FEF1 spread construction satisfies FEF1 while strictly violating (1-(1)/(m-1))-FEFx (coinciding at k = m − 1), and further generalize both the (β, η)-FEFx phase boundary and the β-FEFx valuation-spread conservation law to arbitrary agent-specific profiles (β_(i), η_(i))_(i ∈ N) with per-agent desire multipliers θ_i = (β_i)/(1 - _i) ≤ 1, proving unconditional finite termination, per-agent β_(i)-FEFx (plus FEF1 whenever β_i ≥ 1 - (1)/(m-1)), single-coordinate cycle sharpness when any η_(i₀) ∈ (1 − β_(i₀), 1), and tight pure-integer spread conservation m ≥ k + ∑_(i)⌈β_(i)k/R_(i)⌉, and establish both exact lower-bound tightness of the desire multiplier θ_0(β_0,_0) = (β_0)/(1-_0) (proving that every θ_0' < (β_0)/(1-_0) can violate β₀-FEFx whenever β_0 > (1-_0)/(m-2)) agent-targeted heterogeneous β_(i)-FEFx spread conservation m ≥ k + ∑_(i ≠ j)⌈β_(i)k/R_(i)⌉ with pure-integer proper-subset separation, budget-realizable desire-multiplier tightness (extending θ₀(β₀, η₀) to exact oracles η₀ = 0 for all m ≥ 3 and β_0 > (1)/(m-1) under a single knapsack budget, and to n ≥ 1 simultaneous sub-threshold agents under individual knapsack budgets), and agent-targeted FEF1 versus proper-subset (1-(1)/(m-1))-FEFx spread conservation (showing that against another agent’s bundle A_(j) of size k ≥ 3, FEF1 is strictly stricter than proper-subset (1-(1)/(m-1))-FEFx and constructing an explicit pure-integer family with R_(i) = k/(k − 1) satisfying proper-subset (1-(1)/(m-1))-FEFx while violating FEF1), and prove the exact multi-agent threshold k ≥ n for simultaneous (n − 1)-agent proper-subset (1-(1)/(m-1))-FEFx versus FEF1 separation against A_(j) at uniform spread R_(i) = k/(k − 1) (m = k + (n − 1)(k − 2)), showing exact equality at k = n, strict inequality at k > n, threshold collapse to s_(i)^(prop) = k − 1 for k < n, and FEF1 restoration upon adding one good.

Open question. Does Decoupled Algorithm 1 retain a polynomial-time guarantee or a matching lower bound for strong FEF1 (the complexity question raised by Lim and Teh [cited in the paper]) under approximate optimization oracles with ∈ [0, (1)/(m-1))? Start here. Reproduce the exact-oracle knapsack tightness cases at m = 3 (β₀ = 2/3, θ^(′) = 5/8) by running python3 -I -B on verification/verify_fef1_budget_multiplier_and_agent_fef1_sep_v113.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_ethos-lex-constrained-fef1-oracle-gap.pdf](Jung_2026_ethos-lex-constrained-fef1-oracle-gap.pdf) | 247,330 | `ea173e1bafcde4e0ca3482b7abd55aec94608a8ac0f14df6a78b66bfcebed316` | [Zenodo](https://zenodo.org/records/25852241/files/Jung_2026_ethos-lex-constrained-fef1-oracle-gap.pdf?download=1) |
| ethos-lex-constrained-fef1-oracle-gap-reproduction-1.0.17.zip | 302,511 | `040ef32c45a62076e1fdee77d971633d28aa2fb3efa210f309dd80494e83a683` | [Zenodo](https://zenodo.org/records/25852241/files/ethos-lex-constrained-fef1-oracle-gap-reproduction-1.0.17.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fef1_beta_necessity_v109.py` (-ISB, -ISBO): `FEF1_BETA_NECESSITY_PASS cases=10 total_gap=10 controls=2`
- `verify_fef1_budget_multiplier_and_agent_fef1_sep_v113.py` (-ISB, -ISBO): `BUDGET_MULT_AGENT_FEF1_PASS exact_eta0=6 multi_budget=3 agent_sep=5 fef1_failures=5 ctrl=1`
- `verify_fef1_general_eta_and_multiagent_v104.py` (-ISB, -ISBO): `ALL_FEF1_V104_VERIFIED`
- `verify_fef1_het_beta_eta_v111.py` (-ISB, -ISBO): `HET_BETA_ETA_PASS term_cases=8 cycle_cases=12 spread_cases=5 exact_eq=1`
- `verify_fef1_m6n_and_beta_phase_v108.py` (-ISB, -ISBO): `M6N_BETA_PHASE_PASS m6n_sep=5 m6n_minus_1_empty=5 neg_ctrl=1 beta_term=10 beta_cycle=5`
- `verify_fef1_multiagent_eta_window_v106.py` (-ISB, -ISBO): `MULTIAGENT_ETA_WINDOW_PASS cases=48 neg_ctrl=2`
- `verify_fef1_multiagent_proper_fefx_threshold_v114.py` (-ISB, -ISBO): `MULTIAGENT_PROPER_FEFX_THRESHOLD_PASS sep_instances=10 collapse_ctrl=3 restore_ctrl=1`
- `verify_fef1_multiagent_sep_and_het_tightness_v105.py` (-ISB, -ISBO): `ALL_FEF1_V105_VERIFIED`
- `verify_fef1_multiplier_tightness_and_agent_spread_v112.py` (-ISB, -ISBO): `MULTIPLIER_AGENT_SPREAD_PASS mult_cases=8 agent_tight=4 exact_eq=1 proper_sep=3`
- `verify_fef1_spread_vs_fefx_v110.py` (-ISB, -ISBO): `SPREAD_VS_FEFX_PASS beta_cases=48 sep_cases=10 fefx_failures=19 eq_ctrl=1`
- `verify_fef1_threshold_and_target_tightness_v107.py` (-ISB, -ISBO): `ALL_FEF1_V107_VERIFIED`
- `verify_fef1_universal_v103.py` (-ISB, -ISBO): `ALL_FEF1_V103_VERIFIED (elapsed_ms=8)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.17 | 2027-01-01 | [10.5281/zenodo.25852241](https://doi.org/10.5281/zenodo.25852241) |
| 1.0.16 | 2026-12-31 | [10.5281/zenodo.25822039](https://doi.org/10.5281/zenodo.25822039) |

## Cite

```bibtex
@misc{jung24748684,
  author = {Jung, Henry Chan},
  title = {Decoupled FEF1 and phase boundaries under approximate oracles},
  year = {2027},
  version = {1.0.17},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25852241}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
