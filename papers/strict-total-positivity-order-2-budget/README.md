# Strict Total Positivity of Order 2 and Budget Monotonicity of the Normalized Defect Function

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25860810](https://doi.org/10.5281/zenodo.25860810) · [All versions: 10.5281/zenodo.25435403](https://doi.org/10.5281/zenodo.25435403) · [Zenodo record](https://zenodo.org/records/25860810)

**Keywords:** neighborhood-supported weightings, total positivity, Cauchy-Binet formula, binomial determinants, defect ratio, budget monotonicity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For integers d ≥ 2 and â ≥ 2, the normalized defect function g_a(d):=[a+d-1d-1-d]/(d-1) governs the exact ratio D_(twin)/D_(block) = g_(â)(s)/g_(â)(k) between twin-duplication and shared-block defects on star blow-ups K_(1, s)(k, 1, …, 1) of C₄-free graphs. Here we prove that the kernel (d, â) ↦ g_(â)(d) is strictly totally positive of order 2 (STP₂) on ℤ_(≥ 2) × ℤ_(≥ 2): for all k > s ≥ 2 and all â₂ > â₁ ≥ 2, g_(â₂)(k) g_(â₁)(s) − g_(â₁)(k) g_(â₂)(s) > 0. The proof derives the exact Vandermonde factorization g_a(d)=(1)/(d-1)∑_r=2^min(d,a)C(d,r)a-1r-1 and reduces the 2 × 2 determinant via the Cauchy–Binet formula to a sum of products of two nonpositive 2 × 2 minors, with the (r₁, r₂) = (2, 3) term strictly positive. We also record the direct STP_(∞) upgrade: by the Gessel–Viennot theorem on binomial determinants, every n × n minor of (d, â) ↦ g_(â)(d) is strictly positive for all n ≥ 2. Consequently, for every fixed k > s ≥ 2, the budget map â ↦ g_(â)(s)/g_(â)(k) is strictly decreasing (and â ↦ g_(â)(k)/g_(â)(s) is strictly increasing), exhibiting a two-sided decay to 0 both as â → ∞ (as ((k-1)(k-1)!)/((s-1)(s-1)!)a^s-k) and as k → ∞ (as Θ(k^(1 − â))). All identities, non-symmetry counterexamples, and minors (including all 1,225 order-3 minors for 2 ≤ d, â ≤ 8) are verified by dual-mode, zero-assert pure-rational computation (258 exact checks, 0 failures).

Open question. Which blow-ups are monotone? Monotonicity does not persist for general connected C₄-free graphs: K₃ with weights (1, 2, 5) has D_ twin/D_ block=(4W(3, a)+W(6, a))/(W(2, a)+W(5, a)), equal to 27/11, 39/16, 42/17 at â = 2, 3, 4. The path P₅ with weights (1, 5, 1, 6, 2) even gives a non-monotone ratio crossing 1 (R(4) = 192/185, R(5) = 352/367, R(12) = 606/727 < R(13) = 9120/10937). Characterize the pairs (G, k) for which the ratio is monotone.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| strict-total-positivity-order-2-budget-reproduction-1.0.3.zip | 117,955 | `fb3166ef765948da18eedb1ce0e705ec30bc36ba2881724ee77035ac940fc636` | [Zenodo](https://zenodo.org/records/25860810/files/strict-total-positivity-order-2-budget-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_strict-total-positivity-order-2-budget.pdf](Jung_2026_strict-total-positivity-order-2-budget.pdf) | 107,082 | `23dcc77691382d694f8f5004aff7ecd53f3b9ca9d039684f02add21e3056b759` | [Zenodo](https://zenodo.org/records/25860810/files/Jung_2026_strict-total-positivity-order-2-budget.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h104.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h104.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25860810](https://doi.org/10.5281/zenodo.25860810) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25435404](https://doi.org/10.5281/zenodo.25435404) |

## Cite

```bibtex
@misc{jung25435403,
  author = {Jung, Henry Chan},
  title = {Strict Total Positivity of Order 2 and Budget Monotonicity of the Normalized Defect Function},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25860810}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
