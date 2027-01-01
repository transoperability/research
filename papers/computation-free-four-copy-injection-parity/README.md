# A Computation-Free Four-Copy Injection for Parity-Separated Partitions (Conjecture 10.3, First Part)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25724597](https://doi.org/10.5281/zenodo.25724597) · [All versions: 10.5281/zenodo.25645725](https://doi.org/10.5281/zenodo.25645725) · [Zenodo record](https://zenodo.org/records/25724597)

**Keywords:** integer partitions, parity-separated partitions, injective proof, parity bias, Convention (A), formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT, Convention~(A)

## Abstract

In Section 10 of arXiv:2611.38934v1, Alanazi, Kalita, Mahanta, and Saikia conjectured that in Convention (A) (no part 1, and every partition in Q_(od)^(eu, (A))(n) contains at least one odd part), q_(eu)^(od, (A))(n) > 5 q_(od)^(eu, (A))(n) for every even n ≥ 2 (Conjecture 10.3, first part). By their Remark 10.4 (using the staircase-transfer injection in the proof of Theorem 1.7), this reduces to p(m) > 4 q_(od)^(eu, (A))(2m) for all m ≥ 1. That inequality is already known from several earlier public proofs—each of which finishes a finite range by computation (m ≤ 21 to m ≤ 2504). Here we give a single explicit four-copy injection Ψ: Q_(od)^(eu, (A))(2m) × {1, 2, 3, 4} ↪ P(m) {(m)} valid uniformly for every m ≥ 1 with no finite-range computation. To our knowledge, this is the first proof of the even case that requires no computed base range (literature and repository search as of 27 December 2026). We prove by hand that every image list is weakly decreasing (), so that list injectivity transfers directly to partitions. A companion Lean 4.35.0 file verifies weight preservation, length at least 2, the explicit left inverse, and injectivity on the list representation of valid triples (together with kernel dynamic-programming checks for m ≤ 14); it does not formalize the bijection with partitions, the sortedness lemma, the counting step, or Remark 10.4. Standalone Python 3 and ISO C99 scripts verify exact dynamic-programming counts to m = 60 (n = 120) and exhaustive injectivity for m ≤ 34 (7641 domain partitions, 30564 encodings).

Open question. A complete, end-to-end formalization of Ψ as a theorem about partition counts, a computation-free proof for the odd-index threshold n ≥ 61 (Remark 10.6), and the sharp growth of p(m)/q_(od)^(eu, (A))(2m) (Proposition 10.5 of [cited in the paper] gives q_(od)^(eu, (A))(2m) = o(p(m)) via exact cancellation of the main terms p_(od)^(eu, (BW))(2m) and p(m), so the next term decides the rate). Note that in Convention (BW), q_(ed)^(ou, (BW))(2m) ≤ p(m) (related to Conjecture 10.1, first part, and … Start here. Prove sorted_encode in lean/parity_four_copy.lean alongside encode_weight_preserved, then connect the triple parametrization to truth-mines’ q_od_eu.andrews definition so Lean states 4 q_(od)^(eu, (A))(2m) < p(m) directly on partition counts.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| computation-free-four-copy-injection-parity-reproduction-1.0.2.zip |  | `fe201e0b2dfab14bffc21b4372b7a6aa1bb0204cb7b62aabbf5fb82efbe84dea` | [Zenodo](https://zenodo.org/records/25724597/files/computation-free-four-copy-injection-parity-reproduction-1.0.2.zip?download=1) |
| Jung_2026_computation-free-four-copy-injection-parity.pdf |  | `4aa11f86d5428c1e4feb62582caa6715906c4ce1e36ee7ad925213b373fbc82e` | [Zenodo](https://zenodo.org/records/25724597/files/Jung_2026_computation-free-four-copy-injection-parity.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_parity_partitions_c99.c` (-O0, -O3): `FNV1A_64=00788268a3576e5c`
- `parity_four_copy.lean`: `'ParityFourCopy.dp_q_od_eu_A_28_eq_22' does not depend on any axioms`
- `verify_parity_partitions.py` (-ISB, -ISBO): `FNV1A_64=00788268a3576e5c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25724597](https://doi.org/10.5281/zenodo.25724597) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25672353](https://doi.org/10.5281/zenodo.25672353) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25645726](https://doi.org/10.5281/zenodo.25645726) |

## Cite

```bibtex
@misc{jung25645725,
  author = {Jung, Henry Chan},
  title = {A Computation-Free Four-Copy Injection for Parity-Separated Partitions (Conjecture 10.3, First Part)},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25724597}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
