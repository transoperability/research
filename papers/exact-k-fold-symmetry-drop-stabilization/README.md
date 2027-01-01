# Exact k-Fold Symmetry-Drop Stabilization, Two-Step Rigidity, and Uniform All-k Quadratic Realization for Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25522072](https://doi.org/10.5281/zenodo.25522072) · [All versions: 10.5281/zenodo.25522071](https://doi.org/10.5281/zenodo.25522071) · [Zenodo record](https://zenodo.org/records/25522072)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact k-fold symmetry-drop stabilization, two-step rigidity, uniform all-k quadratic realization

## Abstract

For a numerical semigroup S ≠ ℕ and a nonzero reference element m ∈ S {0}, the symmetry drop d_(m)(S):= m − max_(C ∈ ℤ)N_(m)(C) measures the failure of the Apéry set Ap (S, m) to be additively symmetric. How does d_(km₀)(S) evolve as the reference element is scaled along multiples m = km₀ (k ≥ 1), and do higher-k convolution constraints force the extremal quadratic ratio (t(S) − e(S))/d_(km₀)(S)² to decay with k? We establish an exact truncated-L¹ variational identity for every S, m₀, and k ≥ 1: d_(km₀)(S) = min_(C₀ ∈ ℤ)∑_(u ∈ ℤ)min (|u|,k) N_(m₀)(C₀ + um₀). As immediate structural consequences, k ↦ d_(km₀)(S) is non-decreasing, discretely concave, and stabilizes in finitely many steps at the exact Apéry L¹-dispersion d_(∞m₀)(S):= min_(C₀)∑_(u)|u| N_(m₀)(C₀ + um₀) for all k ≥ 2h_(max)(S, m₀) + 1. Moreover, we prove a two-step rigidity theorem: d_(2m₀)(S) = d_(m₀)(S) if and only if d_(km₀)(S) = d_(m₀)(S) for all k ≥ 1, equivalently if and only if some maximizer of N_(m₀) has a tri-level sum-fiber supported on {C₀^(*) − m₀, C₀^(*), C₀^(*) + m₀}. On the extremal stabilization side, we prove that the constant-height-H semigroup S_(m₀, H) (m₀ ≥ 2H + 3) satisfies d_(km₀)(S_(m₀, H)) = min (k, 2H) for all k ≥ 1, exhibiting a sharp maximizer phase transition from residue 0 to residue m₀ − 1 at k = 2H. Finally, we construct two explicit height-3 tri-level families S_(h)^(even) (d = 2h + 2 ≥ 4) and S_(h)^(odd) (d = 2h + 3 ≥ 5) from shifted sum-free Sidon sets that are completely k-invariant (d_(km₀) = d_(m₀) = d_(∞m₀) for all k ≥ 1) and satisfy t(S) − e(S) = (d² − 10d + 16)/8 (even d) and (d² − 12d + 19)/8 (odd d). This rules out any k-dependent decay of the quadratic constant: for every k ≥ 2—and even for the stabilized L¹-dispersion limit d_(∞m₀)—we have liminf_(d → ∞)T_(max)^(mult-k)(d)/d² ≥ 1/8.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-k-fold-symmetry-drop-stabilization.pdf](Jung_2026_exact-k-fold-symmetry-drop-stabilization.pdf) | 168,981 | `28828c015f22ba6fab9760a0ba53b5836fe2d0f29715fde1d0ef5df623f2bf6e` | [Zenodo](https://zenodo.org/records/25522072/files/Jung_2026_exact-k-fold-symmetry-drop-stabilization.pdf?download=1) |
| exact-k-fold-symmetry-drop-stabilization-reproduction-1.0.0.zip | 217,443 | `88eafb94317b328adc58a8871cc0a17f2c3475223cce2f08fc776586d5741042` | [Zenodo](https://zenodo.org/records/25522072/files/exact-k-fold-symmetry-drop-stabilization-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_kstabquad.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kstabquad.py` (-ISB, -ISBO): `=== ALL CHECKS PASSED (0 defects) ===`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25522072](https://doi.org/10.5281/zenodo.25522072) |

## Cite

```bibtex
@misc{jung25522071,
  author = {Jung, Henry Chan},
  title = {Exact k-Fold Symmetry-Drop Stabilization, Two-Step Rigidity, and Uniform All-k Quadratic Realization for Numerical Semigroups},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25522072}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
