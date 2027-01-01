# Exact k-Fold Symmetry-Drop Stabilization, Two-Step Rigidity, and Uniform All-k Quadratic Realization for Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25822501](https://doi.org/10.5281/zenodo.25822501) · [All versions: 10.5281/zenodo.25522071](https://doi.org/10.5281/zenodo.25522071) · [Zenodo record](https://zenodo.org/records/25822501)

**Keywords:** numerical semigroups, Apery set, symmetry drop, Kunz coordinates, Sidon sets, pseudo-Frobenius numbers, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S ≠ ℕ and a nonzero reference element m ∈ S {0}, the symmetry drop d_(m)(S):= m − max_(C ∈ ℤ)N_(m)(C) measures the failure of the Apéry set Ap (S, m) to be additively symmetric. How does d_(km₀)(S) evolve as the reference element is scaled along multiples m = km₀ (k ≥ 1), and do higher-k convolution constraints force the extremal quadratic ratio (t(S) − e(S))/d_(km₀)(S)² to decay with k? We establish an exact truncated-L¹ variational identity for every S, m₀, and k ≥ 1: d_(km₀)(S) = min_(C₀ ∈ ℤ)∑_(u ∈ ℤ)min (|u|,k) N_(m₀)(C₀ + um₀). As immediate structural consequences, k ↦ d_(km₀)(S) is non-decreasing, discretely concave, and stabilizes in finitely many steps at the Apéry L¹-dispersion d_(∞m₀)(S):= min_(C₀)∑_(u)|u| N_(m₀)(C₀ + um₀) for all k ≥ 2h_(max)(S, m₀) + 1. Moreover, we prove a two-step rigidity theorem: d_(2m₀)(S) = d_(m₀)(S) if and only if d_(km₀)(S) = d_(m₀)(S) for all k ≥ 1, equivalently, some maximizer of N_(m₀) has a tri-level sum-fiber supported on {C₀^(*) − m₀, C₀^(*), C₀^(*) + m₀}. On the extremal stabilization side, we prove that the constant-height-H semigroup S_(m₀, H) (m₀ ≥ 2H + 3) satisfies d_(km₀)(S_(m₀, H)) = min (k, 2H) for all k ≥ 1, exhibiting a sharp maximizer phase transition from residue 0 to residue m₀ − 1 at k = 2H. Finally, we construct two explicit height-3 families S_(h)^(even) (d = 2h + 2 ≥ 4) and S_(h)^(odd) (d = 2h + 3 ≥ 5) with bi-level optimal fibers (hence tri-level in the sense of(4)) from shifted sum-free Sidon sets that are completely k-invariant (d_(km₀) = d_(m₀) = d_(∞m₀) for all k ≥ 1) and satisfy t(S) − e(S) = (d² − 10d + 16)/8 (even d) and (d² − 12d + 19)/8 (odd d). This rules out any k-dependent decay of the quadratic constant: for every k ≥ 2—and even for the stabilized L¹-dispersion limit d_(∞m₀)—we have liminf_(d → ∞)T_(max)^(mult-k)(d)/d² ≥ 1/8.

Open question. Open: Does the asymptotic quadratic constant for tri-level (all-k invariant) numerical semigroups, and more generally for k-fold multiples m = km₀ (k ≥ 2), equal 1/8, or does some tri-level family achieve (t(S) − e(S))/d_(m₀)(S)² > 1/8 + ε for infinitely many d? Start here: The smallest open test case is whether a tri-level numerical semigroup of Apéry height ≥ 4 with d_(m₀) = d_(2m₀) = 10 or 12 can beat the height-3 values t(S) − e(S) = 2 (d = 10) and 5 (d = 12) in Table (in the paper) by activating …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-k-fold-symmetry-drop-stabilization.pdf |  | `a57c2e1288dc89a9c26640131282d95bc841a6c46d2d9534e622d6e166adc46a` | [Zenodo](https://zenodo.org/records/25822501/files/Jung_2026_exact-k-fold-symmetry-drop-stabilization.pdf?download=1) |
| exact-k-fold-symmetry-drop-stabilization-reproduction-1.0.1.zip |  | `16779a49d48ac9c5fc308abd5625efee14cb08e93196f1583a474e983e4f113d` | [Zenodo](https://zenodo.org/records/25822501/files/exact-k-fold-symmetry-drop-stabilization-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_kstabquad.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kstabquad.py` (-ISB, -ISBO): `=== ALL CHECKS PASSED (0 defects) ===`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25822501](https://doi.org/10.5281/zenodo.25822501) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25522072](https://doi.org/10.5281/zenodo.25522072) |

## Cite

```bibtex
@misc{jung25522071,
  author = {Jung, Henry Chan},
  title = {Exact k-Fold Symmetry-Drop Stabilization, Two-Step Rigidity, and Uniform All-k Quadratic Realization for Numerical Semigroups},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25822501}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
