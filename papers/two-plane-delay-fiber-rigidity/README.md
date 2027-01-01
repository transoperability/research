# Continuum Time-Delay Rigidity and Exponential Instability in Two-Plane Gravitational Lensing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25666220](https://doi.org/10.5281/zenodo.25666220) · [All versions: 10.5281/zenodo.25527905](https://doi.org/10.5281/zenodo.25527905) · [Zenodo record](https://zenodo.org/records/25666220)

**Keywords:** gravitational lensing, multi-plane time delays, mass-sheet degeneracy, monodromy of rational maps, Bernstein approximation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Two unknown spherical gravitational deflectors at distinct redshifts can reproduce both static source correspondences and—for sufficiently small nonzero Hubble shifts λ − 1 on a compact protected set, under a finite-dimensional decaying-mode Jacobian surjectivity hypothesis at the limiting smooth cutoff profile—the reference values of any finite set of point time-delay measurements while rescaling the Hubble constant H₀. We prove that for an explicitly certified positive two-Plummer reference lens (K = 85/56, L = 1/100, a = 2275/1972), the farther lens map V(s) = P(s)/Q(s) has exact degree 9, 8 simple finite poles, and 16 pairwise distinct nonzero critical values, so its monodromy group is the full symmetric group S₉. Combining S₉ double transitivity with an unequal scaling obstruction at the common simple pole s = i (V(s)/U(s) → a > 1 versus V(s)/U(s) → 1 at infinity) proves that matching the physical relative time delay on a single regular image pair over an open interval of the farther source plane forces H_(0, 2) = H_(0, 1) and exact identity of both deflectors within the compensated family having a globally meromorphic near-plane chart h(t) = t + O(t⁻¹). Under a rational degree cap deg h ≤ d, factoring out U(s) − U(t) via a ≠ 1, intersection theory on ℙ¹ × ℙ¹, and Rolle’s theorem yield a sufficient finite sample count of 24d − 22 matched lags on one regular pair (sharp at d = 1, where 2 samples suffice). A separate static theorem fixes both profiles when the alternative deflectors are finite-mass rational functions at the same redshifts with g̃ > 0 on (0, ∞). Conversely, when chart degree is unrestricted, for sufficiently small nonzero λ − 1 on a compact set covering the protected image intervals, calibration points, and connecting segments [s₁(β), s₂(β)], Bernstein polynomial approximation constructs positive globally real-analytic alternatives that preserve both static correspondences, match exactly the reference point timing/flux calibration values (at Hubble ratio λ) whenever the calibration derivative at the limiting smooth profile η_(∞)(t) = t χ(ξ(t)) is surjective on decaying rational modes t ξ(t)^(k)(1 − ξ(t))^(q) (q ≥ 3) and any prescribed values, within the positivity margin, of any finite set of independent linear primary stellar observables depending only on the outer band, and match the full continuum delay field to order O(e^(−cn)). All algebraic, finite-field, sign-bracket, segment-interior, and Bernstein identities are certified by a zero-float standard-library Python verifier.

Open question. Sharpness of the finite lag threshold 24d − 22 for d ≥ 2. While 24(1) − 22 = 2 is sharp for d = 1, does there exist a rational chart h of degree d ≥ 2 matching Θ(d) distinct lags on a single regular real branch pair at λ ≠ 1, or can real-algebraic sign constraints reduce the sufficient count 24d − 22 of Theorem (in the paper) substantially below the complex Bézout bound?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_two-plane-delay-fiber-rigidity.pdf |  | `5ec28f21d0c4bd45273b65867a7fe750ff122019396129479705ff7d5a361e27` | [Zenodo](https://zenodo.org/records/25666220/files/Jung_2026_two-plane-delay-fiber-rigidity.pdf?download=1) |
| two-plane-delay-fiber-rigidity-reproduction-1.0.4.zip |  | `09a63162df92b1e70a179326fab2876a5df1bf46ec012dae52864fc8f5c537d0` | [Zenodo](https://zenodo.org/records/25666220/files/two-plane-delay-fiber-rigidity-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_delay_fiber_rigidity.py` (-ISB, -ISBO): `DELAY_FIBER_RIGIDITY_VERIFIED_OK degree=9 simple_poles=8 distinct_crit_vals=16 neg_controls=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25666220](https://doi.org/10.5281/zenodo.25666220) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25649403](https://doi.org/10.5281/zenodo.25649403) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25614281](https://doi.org/10.5281/zenodo.25614281) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25550477](https://doi.org/10.5281/zenodo.25550477) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25527906](https://doi.org/10.5281/zenodo.25527906) |

## Cite

```bibtex
@misc{jung25527905,
  author = {Jung, Henry Chan},
  title = {Continuum Time-Delay Rigidity and Exponential Instability in Two-Plane Gravitational Lensing},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25666220}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
