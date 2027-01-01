# colornavy The Odd-w Standing-Wave Structure: Full Pseudo-Frobenius Set, Type, Trace-Ideal Generators, and Colength

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25506113](https://doi.org/10.5281/zenodo.25506113) · [All versions: 10.5281/zenodo.25468473](https://doi.org/10.5281/zenodo.25468473) · [Zenodo record](https://zenodo.org/records/25506113)

**Keywords:** numerical semigroups, pseudo-Frobenius numbers, canonical module, colength, standing wave, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We formulate a closed-form description of the odd-w standing wave in the numerical semigroup family S_(w, 2)(p, d) = ⟨x − d, x − w, …, x + w⟩ with x = pd + 2, multiplicity e = x − d, and d = 2 − w + 2wm (w ≥ 3 odd, m ≥ 2), verified for w ∈ {3, 5, 7, 9} and 2 ≤ m ≤ 6 (2 ≤ m ≤ 5 for t, μ, colen). Across all 2m − 1 positions 0 ≤ j ≤ 2m − 2, the Frobenius number advances linearly in quotient as F(j) = (q_(F, edge) + j)e_(j) + m(d − w) − 1, and PF(S_(j)) consists of {F(j)} together with a single consecutive block of length L_(j) = w(1 + (j mod 2)) ending at ℓ_(last)(j) = (q_(F, edge) + j − h)e_(j) + (m − 1 − h)(d − w) − 1, where h = ⌊(j + 1)/2⌋. This formula unifies the edge, all interior positions, the midpoint, and the exact right-edge wraparound at j ∈ {2m − 3, 2m − 2} where ℓ_(last)(j) ≡ −1 (mod e_(j)). We further state and verify symmetric closed-form laws for the Cohen–Macaulay type t(j) = μ(K(S_(j))), the trace-ideal minimal generator count μ(j) = μ(Q(S_(j))), and the trace-ideal colength colen(j) = length(S_(j)/Q(S_(j))) of the canonical trace ideal Q(S_(j)) = K(S_(j)) + (S_(j) − K(S_(j))) on the verified grid. Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, numerical semigroups, pseudo-Frobenius numbers, canonical module, colength, standing wave.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-odd-w-standing-wave-theorem-reproduction-1.0.1.zip | 137,318 | `48ac6e81f66bc006c42c8a59389390f40d6b207035a85d164d835b00971466bb` | [Zenodo](https://zenodo.org/records/25506113/files/complete-odd-w-standing-wave-theorem-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_complete-odd-w-standing-wave-theorem.pdf](Jung_2026_complete-odd-w-standing-wave-theorem.pdf) | 131,213 | `c24eb6514b5e4617653e025a0837a0ac6a60d00c5d514d74281605383c5ccb79` | [Zenodo](https://zenodo.org/records/25506113/files/Jung_2026_complete-odd-w-standing-wave-theorem.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq79.py` (-ISB, -ISBO): `G4_EDGE_MIDPOINT_REDUCTION: PASS (20/20)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25506113](https://doi.org/10.5281/zenodo.25506113) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468474](https://doi.org/10.5281/zenodo.25468474) |

## Cite

```bibtex
@misc{jung25468473,
  author = {Jung, Henry Chan},
  title = {colornavy The Odd-w Standing-Wave Structure: Full Pseudo-Frobenius Set, Type, Trace-Ideal Generators, and Colength},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25506113}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
