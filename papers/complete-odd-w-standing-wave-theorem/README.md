# Odd-w Standing-Wave Structure: Conjectured Pseudo-Frobenius and Trace-Ideal Laws

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25781963](https://doi.org/10.5281/zenodo.25781963) · [All versions: 10.5281/zenodo.25468473](https://doi.org/10.5281/zenodo.25468473) · [Zenodo record](https://zenodo.org/records/25781963)

**Keywords:** numerical semigroups, pseudo-Frobenius numbers, canonical module, canonical trace ideal, residue, colength, standing wave, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We formulate a closed-form description of the odd-w standing wave in the numerical semigroup family S_(j) = ⟨x_(j) − d, x_(j) − w, …, x_(j) + w⟩ with x_(j) = p_(j)d + 2, multiplicity e_(j) = x_(j) − d, and d = 2 − w + 2wm (w ≥ 3 odd, m ≥ 2, 0 ≤ j ≤ 2m − 2, with p_(j) as in Section 1), verified for w ∈ {3, 5, 7, 9} and 2 ≤ m ≤ 6 (2 ≤ m ≤ 5 for t, μ, colen). Across all 2m − 1 positions 0 ≤ j ≤ 2m − 2 on the verified grid (and conjecturally for all odd w ≥ 3, m ≥ 2), the Frobenius number advances linearly in quotient as F(j) = (q_(F, edge) + j)e_(j) + m(d − w) − 1, and PF(S_(j)) consists of {F(j)} together with a single consecutive block of length L_(j) = w(1 + (j mod 2)) ending at ℓ_(last)(j) = (q_(F, edge) + j − h)e_(j) + (m − 1 − h)(d − w) − 1, where h = ⌊(j + 1)/2⌋. This formula unifies the edge, all interior positions, the midpoint, and the exact right-edge wraparound at j ∈ {2m − 3, 2m − 2} where ℓ_(last)(j) ≡ −1 (mod e_(j)). We further state and verify symmetric closed-form laws for the Cohen–Macaulay type t(j) = μ(K(S_(j))), the trace-ideal minimal generator count μ(j) = μ(Q(S_(j))), and the trace-ideal colength (residue) colen(j) = res(S_(j)) = length(S_(j)/Q(S_(j))) of the canonical trace ideal Q(S_(j)) = K(S_(j)) + (S_(j) − K(S_(j))) on the verified grid. Keywords: numerical semigroups, pseudo-Frobenius numbers, canonical module, canonical trace ideal, residue, colength, standing wave, B2AGI, Transoperability, Theory of Transoperability, ToT.

Open question. Apéry-set proof of Conjecture (in the paper). Set a_(j) = q_(F, edge) + j − h and c_(j) = (m − 1 − h)Δ_(r) − 1, so that the lower block is {a_(j)e_(j) + c_(j) − i: 0 ≤ i < L_(j)}. Because the multiplicity e_(j) varies with j, this describes a coordinate-level transition in (a_(j), c_(j), L_(j)) rather than inclusion of absolute integer sets. Give a purely combinatorial proof that stepping p_(j) ↦ p_(j + 1) from even j keeps a_(j), lowers c_(j) by Δ_(r), and doubles L_(j) from w to 2w, and that …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-odd-w-standing-wave-theorem-reproduction-1.0.4.zip |  | `9f96e83486a0fc59503e67581815a195c17e4b3abc83235a0607d3b8592c7009` | [Zenodo](https://zenodo.org/records/25781963/files/complete-odd-w-standing-wave-theorem-reproduction-1.0.4.zip?download=1) |
| Jung_2026_complete-odd-w-standing-wave-theorem.pdf |  | `3681b1954c6ef6f4a4e8cc58d3118f2635ea58be5da596b0dc006212a0f99f07` | [Zenodo](https://zenodo.org/records/25781963/files/Jung_2026_complete-odd-w-standing-wave-theorem.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_standing_wave.py` (-ISB, -ISBO): `ALL_GATES_PASSED: 4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25781963](https://doi.org/10.5281/zenodo.25781963) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25773465](https://doi.org/10.5281/zenodo.25773465) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25656264](https://doi.org/10.5281/zenodo.25656264) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25506113](https://doi.org/10.5281/zenodo.25506113) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468474](https://doi.org/10.5281/zenodo.25468474) |

## Cite

```bibtex
@misc{jung25468473,
  author = {Jung, Henry Chan},
  title = {Odd-w Standing-Wave Structure: Conjectured Pseudo-Frobenius and Trace-Ideal Laws},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25781963}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
