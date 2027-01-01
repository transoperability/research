# Box-cap Frobenius windows for arithmetic-progression numerical semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25760902](https://doi.org/10.5281/zenodo.25760902) · [All versions: 10.5281/zenodo.25447781](https://doi.org/10.5281/zenodo.25447781) · [Zenodo record](https://zenodo.org/records/25760902)

**Keywords:** numerical semigroups, arithmetic progression, Frobenius problem, contiguous-moment zonotope, box-capped sumset, Bareiss determinant, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine closed-form sufficient box-cap thresholds for Frobenius-window completeness of arbitrary-dimension arithmetic-progression numerical semigroups a = (m, m + d, …, m + (s − 1)d) (s ≥ 3, m ≥ s, d ≥ 1, gcd (m, d) = 1), the uniform threshold V_(AP) exceeding the uniform permanence threshold V_(perm) by exactly 1 for every such tuple; we prove that these semigroups are non-complete-intersection with all leave-one-out greatest common divisors equal to 1 whenever s ≥ 4 (or s = 3 and m is odd), placing them outside both Chinese-remainder and recursive gluing-tree decompositions. Passing to the total coordinate sum T = ∑_j=0^s-1 v_j and weighted moment W = ∑_j=0^s-1 j v_j, we prove the T-Slice Contiguous-Moment Zonotope Theorem: whenever every interior box capacity satisfies V₁, …, V_(s − 2) ≥ 2, the projection Φ(v) = (T, W) maps the box B(V) = _j=0^s-1[1, V_j] surjectively onto all lattice points of a centrally symmetric convex lattice polygon ℛ(V) (a 2s-gon whenever every V_(j) ≥ 2) via an explicit greedy witness constructor, whereas dropping an interior cap to 1 can destroy slice contiguity (for instance, V = (3, 1, 3); in general, all T-slices are contiguous if and only if the indices j with V_(j) ≥ 2 are consecutive). Because the real chord length ΔT(N) = T_(hi)(N) − T_(lo)(N) of the lattice line mT + dW = N across ℛ(V) is concave in N, combining left and right palindromic Roberts collars with the middle chord condition ΔT ≥ d yields an Endpoint-Controlled Asymmetric Box-Cap Sufficiency Theorem: the closed-form endpoint thresholds V₀ ≥ V_(AP)(m, d, s):= 1 + d + ⌈m/(s − 1)⌉ and V_(s − 1) ≥ 1 + ⌈m(V₀ − 1)/(m + (s − 1)d)⌉, together with minimal interior mobility V₁ = … = V_(s − 2) = 2, guarantee zero holes across the entire full palindromic Frobenius window I_(V)^(pal)(a) = [g₊(a) + 1, Σ_(V)(a) − g_(F)(a) − 1]. We further prove unconditionally that the uniform box V = V_(AP)(m, d, s) − 2 is never window-complete (with explicit witness hole N = Σ₁(a) + m(V_(AP) − 2) whenever the window is nonempty), and we prove that the uniform box V_(AP)(m, d, s) − 1 is always window-complete, so that V_(perm)(a) = V_(AP)(m, d, s) − 1 = d + ⌈m/(s − 1)⌉ for the entire family. Finally, we construct explicit (r + s) × (r + s) quadratic cut-variance orbit matrices for certified non-complete-intersection arithmetic-progression profiles, verifying orbit-matrix full rank (det M ≠ 0) via fraction-free Bareiss determinants and demonstrating isolated chamber extinction at V = V_(perm) − 1 and full-rank revival at V = V_(perm) (without claiming that orbit-matrix full rank alone certifies full-dimensional realizability in CUT_(n)).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| arithmetic-progression-numerical-semigroups-contiguous-moment-reproduction-1.0.6.zip |  | `61a4aa7069c4329de1be193bb863b44f18eba0a54544dfdf4e5a7c00a95b78ad` | [Zenodo](https://zenodo.org/records/25760902/files/arithmetic-progression-numerical-semigroups-contiguous-moment-reproduction-1.0.6.zip?download=1) |
| Jung_2026_arithmetic-progression-numerical-semigroups-contiguous-moment.pdf |  | `8176d2b50f73a563c2fc55e962bd9e2e41eecdd43129532bd74aa961cc3e69df` | [Zenodo](https://zenodo.org/records/25760902/files/Jung_2026_arithmetic-progression-numerical-semigroups-contiguous-moment.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `manifest.json`, `verify_apbox_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_apbox_frob.py` (-ISB, -ISBO): `ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25760902](https://doi.org/10.5281/zenodo.25760902) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25747747](https://doi.org/10.5281/zenodo.25747747) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25739395](https://doi.org/10.5281/zenodo.25739395) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25734402](https://doi.org/10.5281/zenodo.25734402) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648072](https://doi.org/10.5281/zenodo.25648072) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510572](https://doi.org/10.5281/zenodo.25510572) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25447782](https://doi.org/10.5281/zenodo.25447782) |

## Cite

```bibtex
@misc{jung25447781,
  author = {Jung, Henry Chan},
  title = {Box-cap Frobenius windows for arithmetic-progression numerical semigroups},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25760902}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
