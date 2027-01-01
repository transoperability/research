# Exact Minimal Canonical Trace Element and Degree-Two Threshold for ⟨ x, x-d, x-1, x+1 ⟩

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25624763](https://doi.org/10.5281/zenodo.25624763) · [All versions: 10.5281/zenodo.25624762](https://doi.org/10.5281/zenodo.25624762) · [Zenodo record](https://zenodo.org/records/25624763)

**Keywords:** numerical semigroups, canonical trace, minimal trace element, Frobenius problem, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the four-generator numerical semigroup S(p, d) = ⟨x, x − d, x − 1, x + 1⟩ with p ≥ 4, d ≥ 2, and x = pd + 2, write p − 3 = q(d + 1) + r with 0 ≤ r ≤ d. Earlier work showed that the canonical trace ideal tr (S(p, d)) misses every minimal generator precisely on the zero-trace locus {d ≥ 3 odd, r odd, 1 ≤ r ≤ d − 2} ∪ {d ≥ 4 even, 2 ≤ r ≤ d − 1}. This paper determines the exact smallest element m_(tr)(p, d) = min tr (S(p, d)) across the entire family. Across every admissible pair (p, d), m_(tr)(p, d) assumes only four values: x − d, x − 1, 2x − d − 1, and 2x − d. Consequently, the minimal 𝔪-adic degree k_(min)(p, d) = min {k ≥ 1: 𝔪^(k) ∩ tr (S(p, d)) ≠ ∅} never exceeds 2: whenever all four generators lie outside tr (S(p, d)), the smallest two-generator sum 2x − 2d is still excluded, and the trace enters immediately at 2x − d − 1 = (x − d) + (x − 1)—except when d ≥ 6 is even and r is odd with 3 ≤ r ≤ d − 3, where a single pseudo-Frobenius gap pushes the entry point up by exactly 1 to 2x − d = (x − d) + x. Moreover, for every zero-trace pair, f₀ = min PF (S(p, d)) is the unique witnessing pseudo-Frobenius shift for m_(tr)(p, d). Every statement is proved structurally and cross-checked by a standalone pure-integer verifier across all 176 pairs with 2 ≤ d ≤ 12 and two full periods per d.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-minimal-canonical-trace-element-degree-reproduction-1.0.0.zip | 141,275 | `53eabe5e5242d23653b28db062dbbd7d2fb56200a8cc2b841716c4e949cd2f63` | [Zenodo](https://zenodo.org/records/25624763/files/exact-minimal-canonical-trace-element-degree-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-minimal-canonical-trace-element-degree.pdf](Jung_2026_exact-minimal-canonical-trace-element-degree.pdf) | 135,537 | `3e6a3565d8f0dbd9d78b72200a9beec5431d73a57ac50b903b8efc9d3cb3c51b` | [Zenodo](https://zenodo.org/records/25624763/files/Jung_2026_exact-minimal-canonical-trace-element-degree.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq64.py` (-ISB, -ISBO): `SUMMARY=8/8 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624763](https://doi.org/10.5281/zenodo.25624763) |

## Cite

```bibtex
@misc{jung25624762,
  author = {Jung, Henry Chan},
  title = {Exact Minimal Canonical Trace Element and Degree-Two Threshold for ⟨ x, x-d, x-1, x+1 ⟩},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25624763}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
