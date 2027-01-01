# Lower Bounds, Generalized Step Sizes, and Exact Small Minimax Values for Sign Rules in Tarski Fixed-Point Algorithms

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25652303](https://doi.org/10.5281/zenodo.25652303) · [All versions: 10.5281/zenodo.25597556](https://doi.org/10.5281/zenodo.25597556) · [Zenodo record](https://zenodo.org/records/25652303)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, lower bounds, generalized step sizes, exact small minimax values

## Abstract

Chen, Gao, Li, and Yannakakis (arXiv:2612.38252v1, 23 December 2026) study algorithms for Tarski fixed points on the k-dimensional grid [n]^(k) via sign rules and leave open closing the exponent of log n between Ω(log k) and O(log²k). Their paper contains no lower bound for sign rules, whereas the unrestricted query lower bound ((log n)^(1)/(2)⌈log k⌉) of Chen, Gao, Li, Rubinstein, and Yannakakis (arXiv:2610.07055v1) does not use a sign-rule model. We present three contributions and one heuristic remark. First (), we state the explicit (n, T)-sign-rule model and recursive domain size N(d, h) (proving N(d, h) + 1 ≤ 2^(dh + 1) by induction). For n ≥ N(d, h) and T ≤ h^(d), our hand-proof outline targets deterministic failure lower bound ⌈T/2^(d − 1)⌉ and Yao oblivious expected failure lower bound T/2^(d). Whenever 2^(d − 1) < 2k (e.g., d = ⌈log₂(2k)⌉), guaranteeing failure rate at most 1/(2k) requires T > ⌊(⌊log₂(n + 1)⌋ − 1)/d⌋^(d), giving T = Ω_(k)((log n)^(d)) for fixed k. Second (Proposition), for step-size parameter η = 1/q ∈ (0, 1/3) (q ≥ 4) and ε ∈ (0, 1), choosing q = ⌈8/ε⌉ ≥ 9 yields the numerical inequality 2/log₂(2/(1 + 1/q)²) ≤ 2 + ε (lowering the arithmetic constant from ≈ 11.77 to 2 + ε with fixed T; per-level T variants give 5.88 and 1 + ε). Third, we tabulate exact minimax failure counts E^(*)(n, T) across 18 small instances. Finally, a heuristic remark (not proved here) notes why the fixed-T analysis template appears unable to improve below (log n/log k)^(Ω(log²k)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_tarski-sign-rule.pdf](Jung_2026_tarski-sign-rule.pdf) | 107,958 | `51b22903e3e80dba8d3b049aaa5db4eb92e0414edb13d973c1b276f0b564d0bf` | [Zenodo](https://zenodo.org/records/25652303/files/Jung_2026_tarski-sign-rule.pdf?download=1) |
| tarski-sign-rule-reproduction-1.0.1.zip | 132,379 | `68f3b793d461718c253edb4a07b733652e4c3515579e713c16810b47a8e88352` | [Zenodo](https://zenodo.org/records/25652303/files/tarski-sign-rule-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TarskiSignRuleBarrier.lean`: `'TarskiSignRuleBarrier.thm16_pade_contraction_bound' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_tarski_sign_rule.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_tarski.py` (-ISB, -ISBO): `RESULT=PASS checks=37 mutate=0`
- `verify_tarski_sign_rule.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652303](https://doi.org/10.5281/zenodo.25652303) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25597557](https://doi.org/10.5281/zenodo.25597557) |

## Cite

```bibtex
@misc{jung25597556,
  author = {Jung, Henry Chan},
  title = {Lower Bounds, Generalized Step Sizes, and Exact Small Minimax Values for Sign Rules in Tarski Fixed-Point Algorithms},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25652303}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
