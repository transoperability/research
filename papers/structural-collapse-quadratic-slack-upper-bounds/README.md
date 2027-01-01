# Structural Collapse, Quadratic-Slack Upper Bounds, Combinatorial-Design Dichotomies, and a (77-8 sqrt(10))/41 Lower Bound in Bit-String Bayesian Persuasion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25452535](https://doi.org/10.5281/zenodo.25452535) · [All versions: 10.5281/zenodo.25452534](https://doi.org/10.5281/zenodo.25452534) · [Zenodo record](https://zenodo.org/records/25452535)

**Keywords:** Bayesian persuasion, receiver utility, exchangeable prior, symmetric design, projective space, biplane, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Quantifying Theoretical AI Alignment Guarantees: Receiver-Utility Bounds in Bayesian Persuasion (arXiv:2606.22226v1, June 2026), Yachbes and Tardos study a sender choosing an obedient signaling scheme over a bit-string prior μ on {0, 1}^(n) to maximize accepted coordinates S, proving the universal receiver-utility ratio bound R_(max)(μ)/R₀(μ) ≤ 3/2, exact collapse R_(max)(μ) = R₀(μ) for product priors, a margin-dependent upper bound (Theorem 4.5), and a 6-bit lower bound of 39/31 ≈ 1.25806. Answering structural and extremal questions left open in their Section 5, we prove four results: (1) every exchangeable (S_(n)-invariant) prior collapses exactly (S^(*)(μ) = M(μ), R_(max)(μ) = R₀(μ)), even at total-variation distance 1 − 2^(1 − n) from its product prior; (2) retaining the quadratic slack in OR₂ strictly sharpens Theorem 4.5 under margin separation |p_(i) − 1/2| ≥ δ to (3 + 4δ²)/(2 + 4δ) < (3 + 2δ)/(2 + 4δ), and having b coordinates with p_(i) < 1/2 gives R_(max)(μ)/R₀(μ) ≤ 1 + 2b/n; (3) on line-transitive symmetric 2-(v, k, λ) designs, collapse forces (k − 2λ) ∣ (k − λ)—so PG(d, q) (d ≥ 2) collapses if and only if q = 2 (with exact S^(*)(PG(2, q)) = 2q + 1 = M − 1 for all q ≥ 3, separating vertex-transitivity from exchangeability), and biplanes (λ = 2) collapse if and only if k ∈ {5, 6}; and (4) an infinite 4-block family μ_((a, w)) (n = 4a + w) strictly beats 39/31 throughout 5a < 4w < 8a, attaining 29/23 ≈ 1.26087 at n = 11 and converging to (77-8√(10))/41≈ 1.26103. The exact universal constant in [(77-8√(10))/41, 3/2] remains open. All theorems are backed by two Lean 4 pure-Init formalizations (0 sorry) and exact rational stdlib Python verifiers (695/695 and 7/7 checks passing, zero floating point).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_structural-collapse-quadratic-slack-upper-bounds.pdf](Jung_2026_structural-collapse-quadratic-slack-upper-bounds.pdf) | 115,983 | `0ddff57eac6e2de5857916143ceebf6900c9b637f8a8c60eb489d083746a1635` | [Zenodo](https://zenodo.org/records/25452535/files/Jung_2026_structural-collapse-quadratic-slack-upper-bounds.pdf?download=1) |
| structural-collapse-quadratic-slack-upper-bounds-reproduction-1.0.0.zip | 142,191 | `943625b3f60dcb6a59754c42fefbc37ef4a7563ac1824e122bcc378238f7ca77` | [Zenodo](https://zenodo.org/records/25452535/files/structural-collapse-quadratic-slack-upper-bounds-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TardosFibonacciRecord.lean`, `TardosPersuasionStructureAndDesignDichotomyAddendum.lean`, `main.tex`, `verify_tardos_fibonacci.py`, `verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TardosFibonacciRecord.lean`: `'TardosFibonacciRecord.algebraic_limit_sos_identity' depends on axioms: [propext, Quot.sound]`
- `TardosPersuasionStructureAndDesignDichotomyAddendum.lean`: ` Quot.sound]`
- `verify_tardos_fibonacci.py` (-ISB, -ISBO): `POSCTRL=4 NEGCTRL=3 N11_RATIO=29_23 TOP_CONV=1114679_883951 PY_VERIFY_STATUS=PASS checks=7_7`
- `verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py` (-ISB, -ISBO): `VERIFICATION_STATUS=PASS checks=695 expected=695`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25452535](https://doi.org/10.5281/zenodo.25452535) |

## Cite

```bibtex
@misc{jung25452534,
  author = {Jung, Henry Chan},
  title = {Structural Collapse, Quadratic-Slack Upper Bounds, Combinatorial-Design Dichotomies, and a (77-8 sqrt(10))/41 Lower Bound in Bit-String Bayesian Persuasion},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25452535}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
