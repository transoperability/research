# High-Probability O(loglog n)-Round Leader Election on Complete Graphs in Graphical Reconfigurable Circuits

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25681220](https://doi.org/10.5281/zenodo.25681220) · [All versions: 10.5281/zenodo.25614769](https://doi.org/10.5281/zenodo.25614769) · [Zenodo record](https://zenodo.org/records/25681220)

**Keywords:** graphical reconfigurable circuits, leader election, complete graph, high probability, anonymous distributed computing, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study randomized leader election on the complete graph K_(n) in the Graphical Reconfigurable Circuits (GRC) model with k = 1 pin per edge, anonymous identical initial states, adversarial port numbering, independent private fair coins, and degree-dependent state machines. Artmann, Kokkou, Michail, Padalkin, and Rosenbaum (arXiv:2612.37302v1, 2026) gave an O(log log n)-round edge-channel algorithm succeeding with probability 1 − o(1) and left open whether o(log n)-round Monte Carlo leader election can achieve probability 1 − n^(−c). We found no earlier sublogarithmic high-probability algorithm in this model. We present a parallel helper-bucket protocol running in exactly 5 + ℓ rounds, where ℓ = ⌈log₂(4(c + 1)⌈log₂n⌉)⌉, using only singleton edge channels. It deterministically never elects two or more leaders, and for every integer constant c ≥ 1 and every n ≥ n₀(c) (explicitly n₀(1) = 2¹⁵, n₀(2) = 2¹⁶, n₀(c) = 2¹⁸ for c ∈ {3, 4, 5}) it elects a unique leader with probability at least 1 - (7)/(4)n^-(c+1) > 1 - n^-c. Repeating a phase with fresh independent coins, synchronously upon silence, yields a zero-error Las Vegas variant whose expected runtime for n ≥ n₀(c) is at most (n^c)/(n^c-1)(5+) rounds; because the protocol uses singleton edge channels rather than a fixed global circuit, the Ω(log n) fixed-global-circuit Las Vegas lower bound of Artmann et al. (§4.3) does not apply. We document exact-rational failure probabilities for small n showing that the eventual bound (7)/(4)n^-(c+1) fails at small sizes such as (c, n) = (1, 32) and (2, 64), while P(fail) < n^(−c) already holds at the tested values n = 16 (c = 1) and n = 64 (c = 2). In the basic protocol each candidate stores O(nlog log n) bits and each helper stores O(log log n) bits (its bucket label plus a capped beep counter); achieving O(log log n) rounds, 1 − n^(−c) probability, and smaller candidate memory simultaneously (or operating in the boundedly uniform model) remains open.

Open question. Can a k = 1 GRC leader election algorithm on K_(n) simultaneously achieve O(log log n) rounds, high probability 1 − n^(−c), and O(log log n) (or O(log n)) bits of local memory per node? Separately, is Ω(log log n) rounds a lower bound for 1 − n^(−c) high-probability election under adversarial port numberings, or can O(log^(*)n) or O(1) rounds be reached? Start here. Inspect exact_failure_prob.py and the bucket-label round loop in verify_grc_kn_whp_loglogn_le.py, then test whether a subsampled helper pool or a constant-degree random graph partition reduces per-node state without raising the failure …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| high-probability-o-loglog-n-round-reproduction-1.0.4.zip |  | `62f1265733382e520ce18027e0f36a8cc5414b3d06c4391b0eaa77ccc2fcb998` | [Zenodo](https://zenodo.org/records/25681220/files/high-probability-o-loglog-n-round-reproduction-1.0.4.zip?download=1) |
| Jung_2026_high-probability-o-loglog-n-round.pdf |  | `e521c4ab3508f58c9d5be3d12deb0e98be8d325eec6c24798355423a65ee8cd9` | [Zenodo](https://zenodo.org/records/25681220/files/Jung_2026_high-probability-o-loglog-n-round.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `exact_failure_prob.py`, `grc_kn_whp_loglogn_le_proof.lean`, `paper.tex`, `verify_grc_kn_whp_loglogn_le.py`, `verify_grc_kn_whp_loglogn_le_c99.c`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `grc_kn_whp_loglogn_le_proof.lean`: `'GrcKnWhpLogLogNLE.thm12_concrete_regime_certificates' does not depend on any axioms`
- `verify_grc_kn_whp_loglogn_le_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_thresholds.py` (-ISB, -ISBO): `THRESHOLDS_STATUS=PASS_ALL`
- `exact_failure_prob.py` (-ISB, -ISBO): `violations of P<n^-c: 4`
- `verify_grc_kn_whp_loglogn_le.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25681220](https://doi.org/10.5281/zenodo.25681220) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25672370](https://doi.org/10.5281/zenodo.25672370) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618778](https://doi.org/10.5281/zenodo.25618778) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618523](https://doi.org/10.5281/zenodo.25618523) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614770](https://doi.org/10.5281/zenodo.25614770) |

## Cite

```bibtex
@misc{jung25614769,
  author = {Jung, Henry Chan},
  title = {High-Probability O(loglog n)-Round Leader Election on Complete Graphs in Graphical Reconfigurable Circuits},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25681220}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
