# A Cut-Adaptive Tradeoff Point for Fault-Tolerant Connectivity Sketches Short Research Note on Khanna, Putterman, and Sudan (arXiv:2611.06626v1)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25618960](https://doi.org/10.5281/zenodo.25618960) · [All versions: 10.5281/zenodo.25614883](https://doi.org/10.5281/zenodo.25614883) · [Zenodo record](https://zenodo.org/records/25618960)

**Keywords:** fault-tolerant connectivity, linear graph sketches, cut-adaptive subsampling, edge deletions, deterministic connectivity oracles, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Khanna, Konrad, and Putterman obtained O(n√(f))-bit deterministic fault-tolerant distance oracles (hence connectivity sketches) under up to f edge deletions. Khanna, Putterman, and Sudan (Deterministic Connectivity Sketches Under Edge Deletions, arXiv:2611.06626v1, November 4, 2026) broke the n² barrier for unrestricted deletions with Õ(n^(7/4)) bits and asked (Section 1.5, item 6) whether Õ(nf^(1/2 − Ω(1))) bits suffice for all f; Parter and Tzalik (arXiv:2611.06857, same date) already answer that question affirmatively with Õ(min {f^(2/5), n^(3/4)} ⋅ n) bits for all f. Here we record a tradeoff point obtained by replacing the global additive error 4√(nm) in the mask-family subsampling lemma (Lemma 4.3 of) with the cut-adaptive bound 8√(n δ_G(S)) (in the same ×2 normalization) inside the same recursive scheme with the f-cut invariant and threshold k = 16√(nf) + 64n. Using the linear one-sided sketch of Lemma 4.2 of, this yields a deterministic f-fault-tolerant connectivity sketch of size Õ(n^(5/4)f^(1/4) + n^(3/2)) bits (with encoder knowing f and unrestricted preprocessing/decoding time). For f = n^(ϕ), the exponent max {3/2, 5/4 + ϕ/4} is strictly smaller than the Parter–Tzalik exponent min {1 + 2ϕ/5, 7/4} precisely for 5/3 < ϕ < 2, attaining its largest exponent gain of 1/32 at ϕ = 15/8 (55/32 versus 56/32). We also note two non-improvements that we deliberately exclude as main theorems: a streaming stored-state bound whose current naive decoder uses Θ(n²) working memory (contrast Claims C.1–C.2 of, which exhibit an O(nlog n)-bit decoder for their streaming sketch), and the classical Thorup–Zwick bound relative to Section 1.5, item 7. Machine-checked scripts verify arithmetic, constants, the f-cut algebraic step, and small-graph invariants only; the probabilistic mask-family lemma and induction are hand proofs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_cut-adaptive-connectivity-tradeoff.pdf |  | `9efd33ae6cb449a8247654c793d2011bf87a39597bae3d02ca84d56413716eed` | [Zenodo](https://zenodo.org/records/25618960/files/Jung_2026_cut-adaptive-connectivity-tradeoff.pdf?download=1) |
| cut-adaptive-connectivity-tradeoff-reproduction-1.0.1.zip |  | `abac8a19b854291ad41004b516dda8d49749c5ceda8eb002649f81f89ad20b8a` | [Zenodo](https://zenodo.org/records/25618960/files/cut-adaptive-connectivity-tradeoff-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KpsConnectivity.lean`: `'KpsConnectivity.thm16_dynamic_stream_range_beats_both' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_kps_connectivity.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_kps.py` (-ISB, -ISBO): `RESULT PASS 0 failed`
- `verify_kps_connectivity.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618960](https://doi.org/10.5281/zenodo.25618960) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614884](https://doi.org/10.5281/zenodo.25614884) |

## Cite

```bibtex
@misc{jung25614883,
  author = {Jung, Henry Chan},
  title = {A Cut-Adaptive Tradeoff Point for Fault-Tolerant Connectivity Sketches Short Research Note on Khanna, Putterman, and Sudan (arXiv:2611.06626v1)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618960}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
