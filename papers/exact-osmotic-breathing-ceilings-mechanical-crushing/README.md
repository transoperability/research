# Exact Osmotic Breathing Ceilings, Mechanical Crushing Thresholds, Binary-Mixture OFAST Critical Compositions, and Closed-Pore Gate-Opening Bounds in Flexible Metal–Organic Frameworks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25640061](https://doi.org/10.5281/zenodo.25640061) · [All versions: 10.5281/zenodo.25607041](https://doi.org/10.5281/zenodo.25607041) · [Zenodo record](https://zenodo.org/records/25640061)

**Keywords:** Metal-Organic Frameworks, Osmotic Grand Potential, Breathing Transitions, OFAST, Gate Opening, Langmuir Adsorption, Flexible MOFs, B2AGI, Transoperability, Theory of Transoperability, ToT, Metal--Organic Frameworks

## Abstract

Flexible soft porous crystals—canonical examples of the metal–organic framework (MOF) architecture—exhibit guest-induced structural transitions including two-step breathing (lp → np → lp, as in MIL-53) and abrupt gate opening (cp → op, as in ELM-11 and ZIF-7), governed by the osmotic grand potential Ω_(os)^((k))(P) = F_(host)^((k)) + PV_(k) − RT∫₀^(P)(N_(tot)^((k))(p)/p) dp formulated by Coudert et al. (2008, 2009). Here we recast the Coudert et al. breathing ceiling in dimensionless form and establish three further exact results for the P ΔV terms they neglected and for binary-mixture and closed-pore regimes. First (Theorem 1 — Dimensionless Breathing Ceiling, restating Coudert et al. 2008, Eq. (14)), when P ΔV work is negligible (v = 0), two-step breathing occurs if and only if the narrow-pore Henry constant strictly exceeds the large-pore Henry constant (H_(np) = K_(np)N_(np) > K_(lp)N_(lp) = H_(lp), equivalently r > m > 1) and the empty-host free-energy gap satisfies 0 < F_(np) − F_(lp) < RTN_(np)ln [(r/m)^(m)((m − 1)/(r − 1))^(m − 1)], witnessed rationally at m = 2, r = 3, exp (−φ) = 10/9 < 9/8 with exact transition pressures x₁ = 1/5 and x₂ = 1/2 bracketing x_(*) = 1/3. Second (Theorem 2 — Exact Mechanical Crushing Threshold), incorporating full P ΔV mechanical work (v = ΔV/(RTN_(np)K_(lp)) > 0), the derivative Ψ^(′)(x) has a quadratic numerator whose discriminant factors algebraically to yield the exact critical crushing threshold v_crit(r,m) = [r/(r-1)](√(m)-1)^2: for v ≥ v_(crit), Ψ(x) is monotonically non-decreasing, so no re-entrant large-pore opening can occur and (when φ > 0) no gate opening (np → lp) can occur (witnessed at m = 4, r = 5, v_(crit) = 5/4 where Q(x) = (5x − 3)²/4, and at v = 9/8 < 5/4 where exact rational extrema occur at x_(max) = 1/3 and x_(min) = 17/15). Third (Theorem 3 — Closed-Form Binary-Mixture OFAST Critical Mole Fraction), for the competitive Langmuir (equal-saturation) special case of a breathing guest A and a non-breathing guest B with strictly positive affinities, we prove that breathing is triggered if and only if the gas-phase mole fraction y exceeds the exact Möbius-inverted threshold y_(crit) = (r_(*)K_(B, lp) − K_(B, np))/[(K_(A, np) − r_(*)K_(A, lp)) + (r_(*)K_(B, lp) − K_(B, np))] (witnessed rationally at y_(crit) = 2/3). Fourth (Theorem 4 — Closed-Pore Gate-Opening Bound and Re-Entrant Collapse), for non-porous closed-pore frameworks (N_(np) = 0, ΔF > 0) under P ΔV work, gate opening is thermodynamically possible if and only if v_(lp) = ΔV/(RTN_(lp)K_(lp)) < 1 and ΔF/(RTN_(lp)) < ln (1/v_(lp)) − (1 − v_(lp)), and whenever it opens at v_(lp) > 0 it necessarily re-closes at high pressure (cp → op → cp).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-osmotic-breathing-ceilings-mechanical-crushing.pdf |  | `5b122cfd1245f3cb1fac62e970c2b396c143beb3e800b207e17f93e7d5eb20c5` | [Zenodo](https://zenodo.org/records/25640061/files/Jung_2026_exact-osmotic-breathing-ceilings-mechanical-crushing.pdf?download=1) |
| exact-osmotic-breathing-ceilings-mechanical-crushing-reproduction-1.0.2.zip |  | `547554074fa2ed668934ea51381ecc9f5e5cc7ca3e6bb6210a2f7d8c52846a2f` | [Zenodo](https://zenodo.org/records/25640061/files/exact-osmotic-breathing-ceilings-mechanical-crushing-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mof_osmotic.py` (-ISB, -ISBO): `ALL 4 GATES PASSED: FLEXIBLE MOF OSMOTIC BREATHING AND OFAST VERIFIED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25640061](https://doi.org/10.5281/zenodo.25640061) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25635555](https://doi.org/10.5281/zenodo.25635555) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25607042](https://doi.org/10.5281/zenodo.25607042) |

## Cite

```bibtex
@misc{jung25607041,
  author = {Jung, Henry Chan},
  title = {Exact Osmotic Breathing Ceilings, Mechanical Crushing Thresholds, Binary-Mixture OFAST Critical Compositions, and Closed-Pore Gate-Opening Bounds in Flexible Metal–Organic Frameworks},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25640061}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
