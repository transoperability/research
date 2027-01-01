# Joint and Interleaved Quantum Advantage for Two-Pair Commutation Decisions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-02 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25877357](https://doi.org/10.5281/zenodo.25877357) · [All versions: 10.5281/zenodo.25871180](https://doi.org/10.5281/zenodo.25871180) · [Zenodo record](https://zenodo.org/records/25877357)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, joint, interleaved quantum advantage, two-pair commutation decisions, quantum switch

## Abstract

Carlo Comin (arXiv:2612.50285v1) proved an exact parity product law for distinguishing commuting from anticommuting pairs of unknown qubit gates in the ten-gate alphabet 𝒯 without indefinite causal order, and asked whether a joint two-pair test for AND beats every separate-block strategy. We answer yes, and establish a certified hierarchy across XOR, AND, and OR on 𝒯 × 𝒯 under fixed-order, parallel, sequential, interleaved, and classically controlled causal-order circuits (the integer certificates are exact for the 137-parameter Schur encoding of 𝒯 × 𝒯 derived in Section 3; the encoding itself—orbit evaluations, comb nullspaces, and the PPT permutation—is derived in the text and embedded as exact integer data in the verifiers). Using octahedral (O_(h)) Schur reduction, we derive exact closed forms for the single-pair optima p^*(T)=(109+2√(114))/150 and p^*_fix(T)=(620+12√(53))/841, plus a three-regime ROC frontier for q₀ ∈ [0, 1]. Using a 137-parameter rational (O × O) ⋊ ℤ₂^(conj) Schur basis and integer Bareiss–Sylvester primal-dual certificates, we prove s₂^(all-sep)(𝒯) ≤ 8583/10000 < 8600/10000 ≤ s₂^(Seq)(𝒯) ≤ s₂(𝒯) ≤ 8603/10000 for AND, and for OR certified strict gaps from separate-block to parallel strategies and from sequential to interleaved ones, in which cross-block interleaving (≥ 83146/100000) beats non-interleaved sequential quantum memory (≤ 83145/100000).

Open question. Do s₂(𝒯) ∈ [8600/10000, 8603/10000] and s₂^(OR, QC-CC)(𝒯) ≥ 83146/100000 admit low-degree radical closed forms analogous to p^*(T) = (109+2√(114))/150?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| joint-interleaved-quantum-advantage-two-pair-reproduction-1.0.2.zip | 207,088 | `82bb4ecd320b89178600daed7ac36b71b1b4ebe6042bdfdd5c35b595c4937214` | [Zenodo](https://zenodo.org/records/25877357/files/joint-interleaved-quantum-advantage-two-pair-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_joint-interleaved-quantum-advantage-two-pair.pdf](Jung_2026_joint-interleaved-quantum-advantage-two-pair.pdf) | 149,385 | `b4388e5d8c90c6dda5921bbf66528602fb990e11c84285d58a717c483f233f30` | [Zenodo](https://zenodo.org/records/25877357/files/Jung_2026_joint-interleaved-quantum-advantage-two-pair.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verify_comin_2612_50285_causal_switch.c`, `verify_comin_2612_50285_causal_switch.lean`, `verify_comin_2612_50285_causal_switch.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_comin_2612_50285_causal_switch.c` (-O0, -O3): `ALL_CHECKS_PASSED=8/8`
- `verify_comin_2612_50285_causal_switch.lean`: `'CausalSwitchTwoPair.thm_24_master_boolean_hierarchy' does not depend on any axioms`
- `verify_comin_2612_50285_causal_switch.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED=8/8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-02 | [10.5281/zenodo.25877357](https://doi.org/10.5281/zenodo.25877357) |
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25873696](https://doi.org/10.5281/zenodo.25873696) |
| 1.0.0 | 2027-01-02 | [10.5281/zenodo.25871181](https://doi.org/10.5281/zenodo.25871181) |

## Cite

```bibtex
@misc{jung25871180,
  author = {Jung, Henry Chan},
  title = {Joint and Interleaved Quantum Advantage for Two-Pair Commutation Decisions},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25877357}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
