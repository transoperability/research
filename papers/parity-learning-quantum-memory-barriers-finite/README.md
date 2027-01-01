# Parity Learning Quantum Memory Barriers and Finite-Field Extensions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25838646](https://doi.org/10.5281/zenodo.25838646) · [All versions: 10.5281/zenodo.25828758](https://doi.org/10.5281/zenodo.25828758) · [Zenodo record](https://zenodo.org/records/25838646)

**Keywords:** parity learning, quantum memory, time-space lower bound, Lagrangian subspaces, finite fields, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Following Hamoudi, Magniez, Vidick, and Wu’s tight time-space lower bound for parity learning with quantum memory (arXiv:2612.45339v1, 2026), we record the parameter scope of the κ = 1/8 barrier (which we call an uncoupled-method barrier), formulate the proposed 𝔽_(q) prepared-state extension as a conditional programme (not a proved lower bound) with gap threshold ε < (1 − 1/q)², prove the exact unique-zero-coset count over 𝔽₂ and the superspace zero fraction (2q − 1)/q² over any prime power q (Propositions 1–2), and state the closed-form minimizer α^(*) = B/4 of the trade-off ansatz Φ = κ + 2α² − Bα with B:= 1 − 3c_(T) − 2c_(p). The finite identities behind the counts (k ≤ 3 over 𝔽₂; prime fields (q, k) ∈ {(2, 1), (2, 2), (3, 1), (3, 2), (5, 1)}), a Parseval identity, and exponent-cancellation arithmetic are checked deterministically in Python (616 checks, 4 negative controls). These finite checks do not prove the 𝔽_(q) lower bound or the Pareto frontier.

Open question. Does the prepared-state simulation and essentiality framework of [cited in the paper] actually transfer to 𝔽_(q), and does the threshold remain κ < 1/8 after the log q rescaling?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| parity-learning-quantum-memory-barriers-finite-reproduction-1.0.1.zip |  | `1f10643e2843c96eed178b0c1c1840860e21b19987d08b35b9897da5ab0500ac` | [Zenodo](https://zenodo.org/records/25838646/files/parity-learning-quantum-memory-barriers-finite-reproduction-1.0.1.zip?download=1) |
| Jung_2026_parity-learning-quantum-memory-barriers-finite.pdf |  | `034fc519e78c1b1d93292d97cec5415915c495c19848e4c5c336c73e037dd91d` | [Zenodo](https://zenodo.org/records/25838646/files/Jung_2026_parity-learning-quantum-memory-barriers-finite.pdf?download=1) |

## Machine check before release

- `verify_quantum_parity_barrier_fq.py` (-ISB, -ISBO): `PASS_ALL CHECKS=616 F2_BENT=235 FQ_HYP=15 FQ_PARSEVAL=8 PARETO_SHARP=358`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25838646](https://doi.org/10.5281/zenodo.25838646) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828759](https://doi.org/10.5281/zenodo.25828759) |

## Cite

```bibtex
@misc{jung25828758,
  author = {Jung, Henry Chan},
  title = {Parity Learning Quantum Memory Barriers and Finite-Field Extensions},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25838646}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
