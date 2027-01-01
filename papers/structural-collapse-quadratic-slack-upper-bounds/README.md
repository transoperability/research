# Design Dichotomies and Small-Support Bounds in Bit-String Bayesian Persuasion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2027-01-02 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25874543](https://doi.org/10.5281/zenodo.25874543) · [All versions: 10.5281/zenodo.25452534](https://doi.org/10.5281/zenodo.25452534) · [Zenodo record](https://zenodo.org/records/25874543)

**Keywords:** Bayesian persuasion, receiver utility, exchangeable prior, symmetric design, projective space, biplane, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Quantifying Theoretical AI Alignment Guarantees: Receiver-Utility Bounds in Bayesian Persuasion (arXiv:2606.22226v1, June 2026), E. Yachbes and É. Tardos study a sender choosing an obedient signaling scheme over a bit-string prior μ on {0, 1}^(n) to maximize accepted coordinates S, proving the universal receiver-utility ratio bound R_(max)(μ)/R₀(μ) ≤ 3/2 (Theorem 4.5), exact collapse R_(max)(μ) = R₀(μ) for product priors (Corollary 4.8), a TV-stability bound (Corollary 4.10), and a 6-bit lower bound of 39/31 ≈ 1.25806. Addressing structural and extremal questions from their Section 5, we prove four results: (1) every exchangeable (S_(n)-invariant) prior collapses exactly (S^(*)(μ) = M(μ), R_(max)(μ) = R₀(μ)), even at total-variation distance 1 − 2^(1 − n) from its product prior; (2) retaining the quadratic slack in the OR scheme gives R_(max)(μ)/R₀(μ) ≤ (3 + 4δ²)/(2 + 4δ) < (3 + 2δ)/(2 + 4δ) under margin separation |p_(i) − 1/2| ≥ δ ∈ (0, 1/2), and having b coordinates with p_(i) < 1/2 gives R_(max)(μ)/R₀(μ) ≤ 1 + 4∑_(p_(i) < 1/2)p_(i)/n ≤ 1 + 2b/n (strict when b ≥ 1); (3) on symmetric 2-(v, k, λ) designs, collapse forces (k − 2λ) ∣ (k − λ)—so PG(d, q) (d ≥ 2) collapses if and only if q = 2 (with exact S^(*)(PG(2, q)) = 2q + 1 = M − 1 for all q ≥ 3, separating vertex-transitivity from exchangeability), and biplanes (λ = 2) collapse if and only if k ∈ {5, 6}; and (4) an explicit 4-block family μ_((a, w)) (n = 4a + w) strictly beats 39/31 throughout 5a < 4w < 8a, attaining 29/23 ≈ 1.26087 at n = 11 on eight points and converging to (77-8√(10))/41≈ 1.261019. The family is a small-support construction: a slice-prior family with ratio (3m + 1)/(2m + 2) → 3/2 was posted in October 2026 with a Lean formalization, so the universal constant is not the quantity improved here; what μ_((a, w)) optimizes is the ratio within an explicit four-block family, attaining 29/23 already at n = 11 on eight points. The arithmetic kernels of the proofs are checked by two Lean 4 pure-Init files (0 sorry) and exact rational stdlib Python verifiers (695 and 7 checks passing, zero floating point); the signaling-model steps are proved in the text.

Open question. Fixed-n exact constants: For fixed dimension n, what is the exact maximum of R_(max)(μ)/R₀(μ)? In particular, is 29/23 optimal among all priors on n = 11 bits?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_structural-collapse-quadratic-slack-upper-bounds.pdf](Jung_2026_structural-collapse-quadratic-slack-upper-bounds.pdf) | 135,225 | `8b1a95d3ae140297dbd3967245103f98eb5ca545356c90aa8a53f47c8905d2d2` | [Zenodo](https://zenodo.org/records/25874543/files/Jung_2026_structural-collapse-quadratic-slack-upper-bounds.pdf?download=1) |
| structural-collapse-quadratic-slack-upper-bounds-reproduction-1.0.5.zip | 166,120 | `2c0e7b6716549557876b3859f4628b18b6e5f4128e5496250eab8c0b3e8901f4` | [Zenodo](https://zenodo.org/records/25874543/files/structural-collapse-quadratic-slack-upper-bounds-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `TardosFibonacciRecord.lean`, `TardosPersuasionStructureAndDesignDichotomyAddendum.lean`, `main.tex`, `verify_tardos_fibonacci.py`, `verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TardosFibonacciRecord.lean`: `'TardosFibonacciRecord.algebraic_limit_sos_identity' depends on axioms: [propext, Quot.sound]`
- `TardosPersuasionStructureAndDesignDichotomyAddendum.lean`: ` Quot.sound]`
- `verify_tardos_fibonacci.py` (-ISB, -ISBO): `POSCTRL=4 REJECTED=3 N11_RATIO=29_23 TOP_CONV=1114679_883951 PY_VERIFY_STATUS=PASS checks=7_7`
- `verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py` (-ISB, -ISBO): `VERIFICATION_STATUS=PASS checks=695 expected=695`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2027-01-02 | [10.5281/zenodo.25874543](https://doi.org/10.5281/zenodo.25874543) |
| 1.0.4 | 2027-01-02 | [10.5281/zenodo.25871348](https://doi.org/10.5281/zenodo.25871348) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25866516](https://doi.org/10.5281/zenodo.25866516) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25452535](https://doi.org/10.5281/zenodo.25452535) |

## Cite

```bibtex
@misc{jung25452534,
  author = {Jung, Henry Chan},
  title = {Design Dichotomies and Small-Support Bounds in Bit-String Bayesian Persuasion},
  year = {2027},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25874543}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
