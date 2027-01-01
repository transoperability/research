# Exponential lower bound for well-specified logistic regression under coordinate erasures

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25864651](https://doi.org/10.5281/zenodo.25864651) · [All versions: 10.5281/zenodo.25826154](https://doi.org/10.5281/zenodo.25826154) · [Zenodo record](https://zenodo.org/records/25864651)

**Keywords:** logistic regression, coordinate erasures, sample complexity, moment matching, Vandermonde-Lagrange, B2AGI, Transoperability, Theory of Transoperability, ToT, Vandermonde--Lagrange

## Abstract

Kou, Wang, and Meka (arXiv:2612.39885v1) prove an exponential separation for distribution-free PAC learning of γ-margin halfspaces under i.i.d. Bernoulli(q) coordinate erasures and ask in Section 6 how much clean unlabeled examples help logistic regression under erasures. Prior public work on the same question (GitHub issue #394, writing radius R for our weight-norm bound B = R) established the clean-unlabeled O(R²/(qε²)) upper bound, the fixed-radius well-specified Θ_(R, q)(ε⁻²) sample complexity (using the exponential-loss factorization of Ray Choudhury, Verchand, Samworth, and Pananjady, arXiv:2610.07292), an agnostic erased-only lower bound (_q(min,√(R))), and a well-specified erased-only lower bound exp (Ω_(q)(min {d, R^(1/3)})). Building on that boundary, our main result upgrades the well-specified erased-only lower bound to (ε^-1)(_q(min,√(B))) using an alternating signed-quadratic support, a closed-form Vandermonde–Lagrange perturbation identity with telescoping Neumann positivity, and a zero-jitter Mehler–Hermite contraction. We also give an independent confirmation of the clean-unlabeled O(B²/(qε²)log (1/δ)) bound, a globally convex squared-Chebyshev surrogate yielding poly_(q, B)(1/ε) erased-only complexity at fixed B (without improving the prior fixed-radius well-specified ε-exponent), and a moment-matching risk-transfer cap isolating the remaining √(B) versus B frontier.

Open question. The standalone verifier checks the exact rational identities, telescoping bounds, Lagrange cancellation (90/90 exact), Neumann-perturbed logistic solver (K = 1, …, 4), surrogate error envelopes, and risk-transfer caps; standard SGD concentration, Bernstein ellipse analyticity, and Mehler–Hermite expansion steps remain in the prose proofs building on [cited in the paper]. Two questions left open in [cited in the paper] remain open here: (1) closing the growing-radius gap between the …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exponential-lower-bound-well-specified-logistic-reproduction-1.0.3.zip | 166,625 | `d48f99ea32a6d341bf1881849b4cd71b323bc661bc570f30e3123389629c3eae` | [Zenodo](https://zenodo.org/records/25864651/files/exponential-lower-bound-well-specified-logistic-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_exponential-lower-bound-well-specified-logistic.pdf](Jung_2026_exponential-lower-bound-well-specified-logistic.pdf) | 146,078 | `ebfdcbd63b05402956fec512c34ca8f542156a3a4227c4bd1b00948c31d5d07f` | [Zenodo](https://zenodo.org/records/25864651/files/Jung_2026_exponential-lower-bound-well-specified-logistic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verify_logistic_erasures.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_logistic_erasures.py` (-ISB, -ISBO): `PASS_ALL=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25864651](https://doi.org/10.5281/zenodo.25864651) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25838207](https://doi.org/10.5281/zenodo.25838207) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25832159](https://doi.org/10.5281/zenodo.25832159) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826155](https://doi.org/10.5281/zenodo.25826155) |

## Cite

```bibtex
@misc{jung25826154,
  author = {Jung, Henry Chan},
  title = {Exponential lower bound for well-specified logistic regression under coordinate erasures},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25864651}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
