# Breaking the Quarter-Quadratic Barrier: Sidon-Interval Hybrid Apery Sets, One-Third Quadratic Type Explosion, Positive Non-Multiplicity Excess for All d >= 8, and the Exact Shifted-Center Height-2 Ceiling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25469446](https://doi.org/10.5281/zenodo.25469446) · [All versions: 10.5281/zenodo.25469445](https://doi.org/10.5281/zenodo.25469445) · [Zenodo record](https://zenodo.org/records/25469446)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, breaking the quarter-quadratic barrier, sidon-interval hybrid apery sets, one-third quadratic type explosion

## Abstract

Previous work established a universal 1/4 quadratic lower bound on the excess t(S) − e(S) of the type over the embedding dimension of a numerical semigroup S as a function of its Apéry drop d = d_(m)(S), both at the multiplicity (m = μ(S)) and at non-multiplicity elements (m > μ(S)), and proved that 1/4 is the exact ceiling for height-2 Apéry sets whose height-2 layer R₂ is reflection-symmetric about the unshifted center m/2. We break the 1/4 barrier in both regimes by introducing an explicit Sidon-interval hybrid family ℋ_(h, s) whose height-2 layer is reflection-symmetric about a shifted center (m + h)/2 (h ≥ 1). Using an explicit odd Erdős–Turán Sidon set B_(s) of size s scaled by h + 1, we prove four main results: (i) ℋ_(h, s) has exact Apéry drop d_(m)(ℋ_(h, s)) = 1 + h + 2s, unique maximizer C^(*) = 5m + h with exact runner-up gap 2s + 1, and exact excess t − e = 2hs + s² − 2s − 1, breaching d²/4 already at d = 17 (t − e = 74, (t − e)/d² = 74/289 > 1/4) and yielding liminf_(d → ∞)T_(max)(d)/d² ≥ 1/3; (ii) for every height-2 multiplicity Apéry set with d = 1 + |R₁| whose height-2 layer is symmetric about a shifted center (m + h)/2 (h ≥ 0), |(R₁ + R₁) ∩ R₂| ≤ (d² − d + 1)/3 and, whenever no height-1 element is maximal, t(S) − e(S) ≤ ⌊(d² − 4d + 1)/3⌋, which ℋ_(h, s) attains to the last integer for every d ≡ 1, 2 (mod 3) (d ≥ 4); (iii) adjoining m − 1 to ℋ_(h, s) produces a non-multiplicity family ℋ_(h, s)^(nm) (μ = m − 1 < m) with exact drop d_(m) = 5 + h + 2s, exact excess t − e = 2hs + s² − 1, exact runner-up gap 2s − 2 (s ≥ 2), a concrete d = 8 witness (m = 193, μ = 192, e = 185, t = 187, t − e = 2) establishing positive non-multiplicity excess (T_(max)^(non-mult)(d) > 0, i.e., t(S) > e(S)) for all d ≥ 8 (while the universal super-linear excess threshold t(S) − e(S) > d − 2 remains d ≥ 9 per prior step-boosted lifting, and ℋ_(h, s)^(nm) itself achieves t − e > d − 2 from d = 11 onward), a breach of d²/4 at d = 38 (t − e = 362), and liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/3; and (iv) shifting the ambient modulus by 2(h + 1)K (K ≥ 0) lifts every member of both families to unbounded embedding dimension e → ∞ at fixed drop, fixed excess, and fixed runner-up gap. All finite witnesses, exact drop and runner-up gaps, ceiling identities, and lifting steps are independently certified by a standalone pure-integer and exact-rational Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| breaking-quarter-quadratic-barrier-sidon-interval-reproduction-1.0.0.zip | 218,444 | `274b84f3be3fffa4f3b442a87f9c727220ec850155f3f14422100012e1c8a883` | [Zenodo](https://zenodo.org/records/25469446/files/breaking-quarter-quadratic-barrier-sidon-interval-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_breaking-quarter-quadratic-barrier-sidon-interval.pdf](Jung_2026_breaking-quarter-quadratic-barrier-sidon-interval.pdf) | 173,955 | `c5cf38193e6ac218617336caa51b294fc64786d0ccaf1285144f366781569d2d` | [Zenodo](https://zenodo.org/records/25469446/files/Jung_2026_breaking-quarter-quadratic-barrier-sidon-interval.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_onethirdquad.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_onethirdquad.py` (-ISB, -ISBO): `VERIFICATION COMPLETE: defects=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469446](https://doi.org/10.5281/zenodo.25469446) |

## Cite

```bibtex
@misc{jung25469445,
  author = {Jung, Henry Chan},
  title = {Breaking the Quarter-Quadratic Barrier: Sidon-Interval Hybrid Apery Sets, One-Third Quadratic Type Explosion, Positive Non-Multiplicity Excess for All d >= 8, and the Exact Shifted-Center Height-2 Ceiling},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469446}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
