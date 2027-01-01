# Multiple Redundant Blocks, Coin-Problem Lower-Bound Collapse, and Universal Envelope Invariance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25426437](https://doi.org/10.5281/zenodo.25426437) · [All versions: 10.5281/zenodo.25425354](https://doi.org/10.5281/zenodo.25425354) · [Zenodo record](https://zenodo.org/records/25426437)

**Keywords:** numerical semigroup, Apery set, Frobenius number, coordinate-envelope gap, redundant block, coin problem, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, envelope invariance

## Abstract

Earlier work proved that adjoining a single redundant scaled block qm_(I)G₀ (q ≥ 2) to a numerical semigroup presentation S₀ = ⟨x, m_(I)G₀⟩ preserves the Apéry set Ap (S; x), Frobenius number F(S), and optimal coordinate-envelope weight M_(env)^(*)(S; x), while collapsing base lower bounds modulo q. Here we resolve the multi-block generalization for an arbitrary finite tuple of redundant multipliers Q = (q₀, …, q_(r − 1)) with q_(k) ≥ 2. Defining the multiplier submonoid T_(Q) = ⟨q₀, …, q_(r − 1)⟩ ⊆ ℤ_(≥ 0) and its coin-problem residual ρ_(Q)(t) = min {t − s: s ∈ T_(Q), s ≤ t}, we prove that S = ⟨x, m_(I)G₀, q₀m_(I)G₀, …, q_(r − 1)m_(I)G₀⟩ preserves Ap, M_(S), F, and M_(env)^(*) identically, while collapsing every base lower bound to lb_(S)(m_(I)g_(j)) = max_(w ∈ Ap (S₀; x))min_(c ∈ R_(S₀)(w))ρ_(Q)(c_(j)) with lb_(S)(q_(k)m_(I)g_(j)) = 0. We also give an exact necessary-and-sufficient criterion for zero gap inflation, resolving a subtlety concerning non-minimal Apéry representations, and prove that every base lower bound satisfies the sharp universal upper bound lb_(S)(m_(I)g_(j)) ≤ min Q − 1 (regardless of gcd (Q), strictly sharper in general than the Frobenius ceiling F(T_(Q)) when gcd (Q) = 1), while the lower bound 1 applies conditionally to any base generator that is minimal and uniquely represented in Ap (S₀; x) (for example, x = 2, G = (3, 5) has Ap = {0, 3} and lb (5) = 0). All statements are verified by a pure-integer dual-mode script across seven suites.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_multiple-redundant-blocks-coin-problem-lower.pdf |  | `01a08dc89ed6bae93a913df86592e0a431821ba11d22c56fb120e3582efd9e77` | [Zenodo](https://zenodo.org/records/25426437/files/Jung_2026_multiple-redundant-blocks-coin-problem-lower.pdf?download=1) |
| multiple-redundant-blocks-coin-problem-lower-reproduction-1.0.1.zip |  | `8c77b4e0f6d30c5b9f770c61f4e9558cbf278c534c26cfbf496c66b2d290f9a7` | [Zenodo](https://zenodo.org/records/25426437/files/multiple-redundant-blocks-coin-problem-lower-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq46.py` (-ISB, -ISBO): `SUMMARY: passed=7 failed=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25426437](https://doi.org/10.5281/zenodo.25426437) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25425355](https://doi.org/10.5281/zenodo.25425355) |

## Cite

```bibtex
@misc{jung25425354,
  author = {Jung, Henry Chan},
  title = {Multiple Redundant Blocks, Coin-Problem Lower-Bound Collapse, and Universal Envelope Invariance},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25426437}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
