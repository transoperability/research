# All-m Algebraic Proof of L-Shaped Apery-Set Decomposition, Uniform Eviction Drops, and Unbounded Envelope-Jump Attainment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25431234](https://doi.org/10.5281/zenodo.25431234) · [All versions: 10.5281/zenodo.25430739](https://doi.org/10.5281/zenodo.25430739) · [Zenodo record](https://zenodo.org/records/25431234)

**Keywords:** Numerical Semigroups, Apery Set, Frobenius Number, Bellman-Ford Certificate, Envelope Jump, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Previous computational verification established that the numerical semigroup template S₀ = ⟨x, g₁, g₂⟩ with x = 3d + 2, g₁ = 2d + 2, g₂ = 3d + 1, extended by h = 3d + 3 = x + 1, attains zero base clipping (L₁ = L₀), exact extension order a^(*)(h) = k, and unbounded envelope jump ΔM_(env)^(*) = kh along both parity branches d = 4m − 2 (k = 2m) and d = 4m − 1 (k = 2m + 1) for small m. Here we give a complete, self-contained algebraic proof valid for all integers m ≥ 1. First, we prove that Ap (S₀, x) equals the exact L-shaped two-rectangle region R_(A) ⊔ R_(B), where R_(A) = {0, 1, 2} × {0, …, k − 1} and R_(B) = {3, …, 3m} × {0, 1}, by mapping T₀ = R_(A) ⊔ R_(B) bijectively onto the contiguous integer interval [−2m, x − 2m − 1] modulo x and checking exactly three outer corners. Second, using 3g₁ = 2h and g₂ + h = 2x, we verify the exact Bellman–Ford shortest-path inequalities for S = S₀ + ⟨h⟩, proving that the eviction set is precisely Ev (h) = {(c₁, 1): 3 ≤ c₁ ≤ 3m} of cardinality 3m − 2, every evicted residue drops in weight by exactly 2x, and closed-form formulas for F(S₀), F(S), L₀ = L₁ = (3m, k − 1), a^(*)(h) = k, and ΔM_(env)^(*) = kh hold unconditionally for all m ≥ 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_all-m-algebraic-proof-l-shaped.pdf |  | `84c475e7e7d26cef78281bd82e5c3922406744a33c326c883d0cb0d71f111986` | [Zenodo](https://zenodo.org/records/25431234/files/Jung_2026_all-m-algebraic-proof-l-shaped.pdf?download=1) |
| all-m-algebraic-proof-l-shaped-reproduction-1.0.1.zip |  | `0157c96b9641389a769f2e6ad67d5fa9764df2d1001749b2b8f3f01294e7a2fa` | [Zenodo](https://zenodo.org/records/25431234/files/all-m-algebraic-proof-l-shaped-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq52.py` (-ISB, -ISBO): `SUMMARY: 8 passed / 0 failed`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25431234](https://doi.org/10.5281/zenodo.25431234) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25430740](https://doi.org/10.5281/zenodo.25430740) |

## Cite

```bibtex
@misc{jung25430739,
  author = {Jung, Henry Chan},
  title = {All-m Algebraic Proof of L-Shaped Apery-Set Decomposition, Uniform Eviction Drops, and Unbounded Envelope-Jump Attainment},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25431234}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
