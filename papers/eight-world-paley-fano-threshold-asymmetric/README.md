# The Eight-World Paley-Fano Threshold for Asymmetric-Kernel Depth-1 Collapse

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-16 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25289287](https://doi.org/10.5281/zenodo.25289287) · [All versions: 10.5281/zenodo.25289286](https://doi.org/10.5281/zenodo.25289286) · [Zenodo record](https://zenodo.org/records/25289287)

**Keywords:** non-contingency logic, asymmetric kernel, Paley tournament, Fano plane, Property B, Kripke frames, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In asymmetric-kernel non-contingency logic, each Kripke frame 𝔉 = (W, R) is evaluated through its strictly one-way relation A = R^(≻) = R \ R⁻¹ (an oriented graph on W), where w p holds iff p is constant on the out-neighborhood A(w). Previous work established that the depth-1 collapse schema p → p collapses rigidly to p on all acyclic, C₃-free, and |W| ≤ 5 frames, leaving open whether separation occurs at |W| = 6 or higher. We resolve this threshold completely and sharply: the exact minimum cardinality of a finite Kripke frame separating p → p from p is |W| = 8. Specifically: (i) any separating frame satisfies a fork-covering condition forcing every fork w ∈ F to have at least 3 fork out-neighbors, whence handshaking gives |F| ≥ 7 and eliminates |W| ≤ 6 directly; (ii) a self-contained first-moment 2-coloring argument on the local neighborhood hypergraph {A(w)} ∪ {A(u): u ∈ A(w)} proves that every minimum-out-degree fork must point to a non-fork, ruling out all finite fork-only frames of arbitrary size (|W \ F| ≥ 1) and immediately giving |W| ≥ 8 (with the Fano-plane valuation V = {1, 3} explicitly refuting the unique 7-world locally-C₃ tournament); (iii) a general Sink-Coned Locally-Cyclic Construction realizes separation at every cardinality |W| ≥ 8 (finite or infinite); and (iv) up to isomorphism, the sink-coned Paley tournament is the unique separating oriented graph on 8 vertices, accounting for exactly 1, 920 labeled oriented graphs and 491, 520 labeled Kripke frames, while simultaneously refuting p, p, and p → p. All finite uniqueness, fiber, and negative-control claims are certified by a standalone zero-dependency exact-integer Python 3 verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| eight-world-paley-fano-threshold-asymmetric-reproduction-1.0.0.zip | 120,459 | `c5ca15355ba9b3f73d8580f43c69b1514a78dc0dd5ca23a3ae8f3d4241131fd2` | [Zenodo](https://zenodo.org/records/25289287/files/eight-world-paley-fano-threshold-asymmetric-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_eight-world-paley-fano-threshold-asymmetric.pdf](Jung_2026_eight-world-paley-fano-threshold-asymmetric.pdf) | 108,017 | `9fe41d1f5110203b6623a704e23ca1493db804e067308614934fc6045d657ed4` | [Zenodo](https://zenodo.org/records/25289287/files/Jung_2026_eight-world-paley-fano-threshold-asymmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_paley_fano_threshold.py` (-ISB, -ISBO): `PALEY_FANO_THRESHOLD_PASS ast_exact_int={'float_lit': 0, 'float_call': 0, 'assert': 0, 'div': 0, 'floordiv': 0, 'eval_ex`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25289287](https://doi.org/10.5281/zenodo.25289287) |

## Cite

```bibtex
@misc{jung25289286,
  author = {Jung, Henry Chan},
  title = {The Eight-World Paley-Fano Threshold for Asymmetric-Kernel Depth-1 Collapse},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25289287}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
