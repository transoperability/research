# Lower Bounds, Generalized Step Sizes, and Exact Small Minimax Values for Sign Rules in Tarski Fixed-Point Algorithms

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25597557](https://doi.org/10.5281/zenodo.25597557) · [All versions: 10.5281/zenodo.25597556](https://doi.org/10.5281/zenodo.25597556) · [Zenodo record](https://zenodo.org/records/25597557)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, lower bounds, generalized step sizes, exact small minimax values

## Abstract

Chen, Gao, Li, and Yannakakis (arXiv:2612.38252v1, 23 December 2026, 13 pp.) study deterministic algorithms for Tarski fixed points on the k-dimensional grid [n]^(k) via sign rules and leave open closing the exponent of log n between Ω(log k) and O(log²k). The paper itself contains no lower bound for sign rules. We establish three results and one methodological remark. First (), for n ≥ N(d, h) and T ≤ h^(d), every deterministic (n, T)-sign rule fails at least ⌈T/2^(d − 1)⌉ times on a worst-case sequence; by Yao’s principle, a fixed oblivious distribution forces expected failures at least T/2^(d). Achieving failure rate at most 1/(2k) therefore requires T > ⌊(⌊log₂(n + 1)⌋ − 1)/d⌋^(d), showing that Lemma 2’s (log n)^(O(log k)) bound is optimal up to a factor 2 in the exponent for fixed k as n → ∞. Second (), generalizing the step size to η ∈ (0, 1/3) lowers the exponent 2r from ≈ 11.77log₂(2k) (using one fixed T at every level) to (2 + ε)log₂(2k) (constant factor improvement; per-level T variants achieve 5.88 and (1 + ε)). Third, we tabulate exact minimax failure counts E^(*)(n, T) for small verified cases. Finally, a remark explains why the paper’s analysis template, treated as a black box under independent worst-case sequences with fixed T and ⌈log k⌉ halvings, cannot improve beyond (log n/log k)^(Ω(log²k))—a limitation of the proof technique rather than a lower bound on Tarski fixed points itself.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_tarski-sign-rule.pdf](Jung_2026_tarski-sign-rule.pdf) | 101,927 | `836f828f1a09016b3982563fd27c2f174a9ede1a6fb7bd12eff65551a8ddb0ff` | [Zenodo](https://zenodo.org/records/25597557/files/Jung_2026_tarski-sign-rule.pdf?download=1) |
| tarski-sign-rule-reproduction-1.0.0.zip | 124,863 | `c71a403ecd12d2fabaf84b5380fd019f6f316ac273ca0ec8bbb64e77b383b15e` | [Zenodo](https://zenodo.org/records/25597557/files/tarski-sign-rule-reproduction-1.0.0.zip?download=1) |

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
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25597557](https://doi.org/10.5281/zenodo.25597557) |

## Cite

```bibtex
@misc{jung25597556,
  author = {Jung, Henry Chan},
  title = {Lower Bounds, Generalized Step Sizes, and Exact Small Minimax Values for Sign Rules in Tarski Fixed-Point Algorithms},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25597557}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
