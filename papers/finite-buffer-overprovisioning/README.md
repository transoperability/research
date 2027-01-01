# Finite-Buffer Overprovisioning in Strategic Queuing with No-Regret Learners: Buffer-Invariant Multi-Queue Bounds and Exact Stationary Single-Queue Scaling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25652124](https://doi.org/10.5281/zenodo.25652124) · [All versions: 10.5281/zenodo.25617474](https://doi.org/10.5281/zenodo.25617474) · [Zenodo record](https://zenodo.org/records/25652124)

**Keywords:** strategic queuing, finite buffer, no-regret learning, overprovisioning, birth-death chain, Lyapunov drift, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Foster and Tardos (arXiv:2610.19179v1, Section 6) and Abel et al. (arXiv:2502.08898v2, Section 5) ask how the overprovisioning factor required for stability in strategic queuing with no-regret learners scales when each server has a finite buffer of capacity K ∈ ℤ_(≥ 1). Using K for buffer capacity to avoid collision with the minimum busy-step count B of Foster and Tardos (p. 12), we establish three rigorous results and record exact boundaries. First, for multiple queues under high-probability no-regret learning and Foster–Tardos’s Section 2.3 acceptance rule, the stability upper bound ∑_(i)λ_(i) < (1 − λ_(max))∑_(j)μ_(j) (factor 1/(1 − λ_(max))) persists for every K ≥ 1 by extending their Lyapunov–Pemantle–Rosenthal framework with a single definition of F_(j) as pre-acceptance full steps (Q_(j)(t) = K) and carryover mK. Second, a fixed-epoch rotating-subset schedule of instance-tailored length E = ⌈8K/(η(1 − μ̄))⌉, where μ̄ = λ_(max) − η is the common per-server rate, shows that large finite buffers do not eliminate worst-case multi-queue overprovisioning: counting a queue’s own-server epochs (+μ̄/m) and requiring μ̄/m + K/E < η/2 (hence m sufficiently large), the factor approaches 1/(1 − λ_(max)) under arbitrary tie-breaking and stays at least (2 − λ_(max))/(2(1 − λ_(max))) under uniform random tie-breaking, independent of K. Third, for a single saturated queue running a stationary no-regret policy over servers of capacity K, each server forms a reversible birth–death chain yielding the exact many-server threshold 1 + x + … + x^(K) = 1/(1 − λ), which recovers 1/(1 − λ) at K = 1, gives α_2^stat(1/2)=√(5)-1≈ 1.236068, and satisfies 1 + (1 − λ)λ^(K) < α_(K)^(stat)(λ) ≤ 1 + 2(1 − λ)λ^(K) whenever both 4(K + 1)(1 − λ)λ^(K) ≤ 1 and λ^(K + 1) < 1/2. For K ≥ 2, the general (possibly non-stationary) single-queue overprovisioning factor remains open between α_(K)^(stat)(λ) and 1/(1 − λ).

Open question. General single-queue factor for K ≥ 2: Does every (possibly non-stationary) single-queue no-regret learner with buffer capacity K ≥ 2 achieve throughput at least the stationary equilibrium ν_(K)^(*)(μ) of Theorem (in the paper), or can a non-stationary learner force an overprovisioning factor strictly larger than α_(K)^(stat)(λ) (between α_(K)^(stat)(λ) and 1/(1 − λ))?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| finite-buffer-overprovisioning-reproduction-1.0.2.zip |  | `5e7993846bcaf8fd10fcf1391666b59c84bfffd5c30e58bc05500e93abc5ca00` | [Zenodo](https://zenodo.org/records/25652124/files/finite-buffer-overprovisioning-reproduction-1.0.2.zip?download=1) |
| Jung_2026_finite-buffer-overprovisioning.pdf |  | `fe6bffd44e460a9fe6516773c7cce17ac4f90d715ff6ad56f1c366bcd88387f9` | [Zenodo](https://zenodo.org/records/25652124/files/Jung_2026_finite-buffer-overprovisioning.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `src`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `tardos_2610_19179_finite_buffer_proof.lean`: `'TardosFiniteBuffer2610.thm12_concrete_witnesses_golden_ratio_and_multi_queue' does not depend on any axioms`
- `verify_tardos_2610_19179_finite_buffer.c` (-O0, -O3): `PASS TARDOS_2610_19179_FINITE_BUFFER MARKOV=80 SANDWICH=25 SEP=16 MULTI=18 BERN=81 TOTAL=220 FNV1A_64=14c8178d91ce82b7`
- `check_independent_finite_buffer.py` (-ISB, -ISBO): `PASS check_independent_finite_buffer CHECKS=1054`
- `verify_tardos_2610_19179_finite_buffer.py` (-ISB, -ISBO): `PASS TARDOS_2610_19179_FINITE_BUFFER MARKOV=80 SANDWICH=25 SEP=16 MULTI=18 BERN=81 TOTAL=220 FNV1A_64=14c8178d91ce82b7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25652124](https://doi.org/10.5281/zenodo.25652124) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617475](https://doi.org/10.5281/zenodo.25617475) |

## Cite

```bibtex
@misc{jung25617474,
  author = {Jung, Henry Chan},
  title = {Finite-Buffer Overprovisioning in Strategic Queuing with No-Regret Learners: Buffer-Invariant Multi-Queue Bounds and Exact Stationary Single-Queue Scaling},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25652124}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
