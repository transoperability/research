# Lower Bounds, Step Sizes, and Minimax Values for Tarski Sign Rules

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-28 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25710547](https://doi.org/10.5281/zenodo.25710547) · [All versions: 10.5281/zenodo.25597556](https://doi.org/10.5281/zenodo.25597556) · [Zenodo record](https://zenodo.org/records/25710547)

**Keywords:** Tarski fixed point, sign rules, query complexity, lower bounds, minimax failures, step size, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Chen, Gao, Li, and Yannakakis (arXiv:2612.38252v1, 23 December 2026) study algorithms for Tarski fixed points on the k-dimensional grid [n]^(k) via sign rules and leave open closing the exponent of log n between Ω(log k) and O(log²k). To our knowledge, their preprint states no lower bound for sign rules, whereas the unrestricted query lower bound ((log n)^(1)/(2)⌈log k⌉) of Chen, Gao, Li, Rubinstein, and Yannakakis (arXiv:2610.07055v1) does not use a sign-rule model. We present three contributions and one heuristic remark. First (), using the explicit (n, T)-sign-rule model (Definition 2 of) and recursive domain size N(d, h) (proving N(d, h) + 1 ≤ 2^(dh + 1) by induction), we construct a complete inductive block adversary Adv(d, T) proving that for n ≥ N(d, h) and T ≤ h^(d), every deterministic rule incurs at least ⌈T/2^(d − 1)⌉ failures and a fixed oblivious distribution forces at least T/2^(d) expected failures. Whenever 2^(d − 1) < 2k (e.g., d = ⌈log₂(2k)⌉) and h ≥ 1, guaranteeing failure rate at most 1/(2k) requires T > ⌊(⌊log₂(n + 1)⌋ − 1)/d⌋^(d), giving T = Ω_(k)((log n)^(d)) for fixed k as n → ∞. Combined with Lemma 2 of, the minimal T achieving failure rate at most 1/(2k) is (log n)^(Θ(log k)) for fixed k. Second (), for step-size parameter η = 1/q ∈ (0, 1/3) (q ≥ 4) and ε ∈ (0, 1), choosing q = ⌈8/ε⌉ ≥ 9 yields the numerical inequality 2/log₂(2/(1 + 1/q)²) ≤ 2 + ε (lowering the arithmetic constant from ≈ 11.77 to 2 + ε as a numerical inequality; algorithmic validity is not proved here). Third, we tabulate exact minimax failure counts E^(*)(n, T) across 18 small instances. Finally, a heuristic remark (not proved here) notes why the fixed-T analysis template appears unable to improve below (log n/log k)^(Ω(log²k)).

Open question. Exact minimax values and exponent constant: Determine exact values of E^(*)(N(d, h), h^(d)) where the lower bound ⌈T/2^(d − 1)⌉ is slack (e.g., E^(*)(25, 4) = 3 > 2), and narrow the exponent constant for sign rules with failure rate at most 1/(2k) between ⌈log₂(2k)⌉ and ≈ 11.77log₂(2k).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_tarski-sign-rule.pdf |  | `3cdaf69652e543ac8b76324381698052b28b23b01a5746311432c094c6a69cfd` | [Zenodo](https://zenodo.org/records/25710547/files/Jung_2026_tarski-sign-rule.pdf?download=1) |
| tarski-sign-rule-reproduction-1.0.2.zip |  | `93b9dc7093f701863910c32044e7874388a2a3fab4322c546c891e4ba53aed00` | [Zenodo](https://zenodo.org/records/25710547/files/tarski-sign-rule-reproduction-1.0.2.zip?download=1) |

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
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25710547](https://doi.org/10.5281/zenodo.25710547) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25652303](https://doi.org/10.5281/zenodo.25652303) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25597557](https://doi.org/10.5281/zenodo.25597557) |

## Cite

```bibtex
@misc{jung25597556,
  author = {Jung, Henry Chan},
  title = {Lower Bounds, Step Sizes, and Minimax Values for Tarski Sign Rules},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25710547}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
