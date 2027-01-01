# Exponential Proper-versus-Improper Separation and a Worst-Case Width-x Threshold for Sorting from Conditionally Noisy Counterexamples

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25722707](https://doi.org/10.5281/zenodo.25722707) · [All versions: 10.5281/zenodo.25585333](https://doi.org/10.5281/zenodo.25585333) · [Zenodo record](https://zenodo.org/records/25722707)

**Keywords:** sorting from counterexamples, conditional noise, proper versus improper learning, weighted majority, poset width, Kullback-Leibler divergence, B2AGI, Transoperability, Theory of Transoperability, ToT, Kullback--Leibler divergence

## Abstract

We study learning an unknown linear order π^(⋆) ∈ ℋ ⊆ S_(n) from counterexamples under the adaptive conditional-p noise model introduced by Emamjomeh-Zadeh and Kempe (NIPS 2017, arXiv:1710.05422) and revisited in Section 6 (p. 28) of Alon, Moran, and Moran (arXiv:2608.21579v1). In each round, conditional on the entire interaction history and the learner’s query, the oracle may return an arbitrary untruthful counterexample with probability at most p ∈ [0, 1/2), and otherwise must return a truthful counterexample. Our main new result () is an exponential lower bound for learners that query linear orders. For any integers r ≥ 3 and m ≥ 1, on the width-r ordinal-sum poset A_(r)^(⊕m) (n = mr, L = (r!)^(m)), every possibly randomized adaptive learner whose queries are arbitrary linear orders requires E[Q] ≥ max1, (1)/(2)(m · D_KL(p | 1/r)) queries against the standard conditional-p oracle whenever p ∈ (1/r, 1/2). For unrestricted rankings, choosing r = ⌈5/p⌉ yields 𝔼[Q] ≥ 2^(Ω(n)) for every fixed constant p ∈ (0, 1/2) (and (1)/(2)(0.12 p^2 n) for p ≥ 4/√(n), with asymptotically optimal coefficient 0.162 near 1/r ≈ 0.203p), contrasting sharply with the O(nlog n/(1 − 2p)²) improper upper bound obtained by tuning Littlestone–Warmuth weighted majority to β^(⋆) = p/(1 − p) (, matching the ln 2 − H(p) rate of Emamjomeh-Zadeh, Kempe, and Singhal, STOC 2016, arXiv:1503.00805). This settles that noisy arbitrary-swap learning by ranking queries is exponential—not subexponential—in the regime the graph framework of Emamjomeh-Zadeh and Kempe (§3.4, p. 15) could not reach (a matching proper upper bound beyond trivial enumeration of all n! orders remains open) (their stated future-work question there—generalizing the model to contain the noiseless O(nlog n) arbitrary-swap algorithm—remains open), and shows that no learner that queries rankings has a subexponential expected query bound under conditional-p noise. It is consistent with their adjacent-swap proper learner (Corollary 3.2, p. 10) because our oracle is not restricted to adjacent feedback. As supporting results, we give an explicit antichain-chord proof that the strict (1 − 1/x)-majority digraph over linear extensions of any width-x poset is acyclic (), yielding routine KL-tuned subcritical proper upper bounds for width-x posets (p < 1/x), d-dimensional geometric classes (p < 1/(d + 1)), and the log-concave weighted majority algorithm of Alon, Moran, and Moran (§4.1, pp. 14–17) for p ≤ α²/(8n + 4α) (). The same KL function governs both sides—D_(KL)(p ∥ 1/x) in the subcritical denominator and in the supercritical exponent—so for every x ≥ 3, 1/x is the worst-case critical noise threshold over width-x posets as n → ∞ (not a per-poset threshold; for x = 2 every p < 1/2 is subcritical), while the boundary p = 1/x, the intermediate unrestricted window (1/n) p (1/√(n)), and any subexponential or matching proper upper bound at fixed p (beyond trivial enumeration, Q ≤ n! under the standard oracle) remain open.

Open question. (1) The exact transition curve for unrestricted rankings in the intermediate window (1/n) p (1/√(n)). (2) The knife-edge boundary p = 1/x for width-x posets (x ≥ 3). (3) Closing the gap between Ω(log L + xk) and O(x(log L + k)) for arbitrary posets of width x ≥ 3 in the deterministic k-lie model. (4) Whether the O(d²log n) vs. Ω(dlog n) noiseless gap in [cited in the paper] can be closed. (5) Subexponential or matching proper upper bounds at fixed p (beyond trivial enumeration, Q ≤ n! under the … Start here. Inspect the reference-oracle coupling in Section 5 together with the pure-integer verifier code/verify_alon_moran_2608_21579.py and the independent checker code/check_independent_conditional_noise.py, then test overlapping block …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exponential-proper-versus-improper-separation-worst-reproduction-1.0.6.zip |  | `6fa73b94b6755976b8940de46216e6e18220283479aafcf2d3cf46e79d489e4d` | [Zenodo](https://zenodo.org/records/25722707/files/exponential-proper-versus-improper-separation-worst-reproduction-1.0.6.zip?download=1) |
| Jung_2026_exponential-proper-versus-improper-separation-worst.pdf |  | `42e294d5a843a51e51a8795210dbd25492c7daa729266e2ea85f94a208f300a2` | [Zenodo](https://zenodo.org/records/25722707/files/Jung_2026_exponential-proper-versus-improper-separation-worst.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_alon_moran_2608_21579.c` (-O0, -O3): `TOTAL=123 FNV1A_64=3b3468130b8053a1`
- `alon_moran_2608_21579_phase_transition.lean`: `'AlonMoranPhaseTransition.width_two_exact_improper_match' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_independent_conditional_noise.py` (-ISB, -ISBO): `CHECKS=52491 FAILS=0`
- `verify_alon_moran_2608_21579.py` (-ISB, -ISBO): `TOTAL=123 FNV1A_64=3b3468130b8053a1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25722707](https://doi.org/10.5281/zenodo.25722707) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25671639](https://doi.org/10.5281/zenodo.25671639) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25644789](https://doi.org/10.5281/zenodo.25644789) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25632194](https://doi.org/10.5281/zenodo.25632194) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617406](https://doi.org/10.5281/zenodo.25617406) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609261](https://doi.org/10.5281/zenodo.25609261) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25585334](https://doi.org/10.5281/zenodo.25585334) |

## Cite

```bibtex
@misc{jung25585333,
  author = {Jung, Henry Chan},
  title = {Exponential Proper-versus-Improper Separation and a Worst-Case Width-x Threshold for Sorting from Conditionally Noisy Counterexamples},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25722707}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
