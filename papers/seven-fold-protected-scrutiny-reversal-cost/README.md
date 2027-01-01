# A Seven-Fold Protected-Scrutiny Reversal and Cost-Sustainability Thresholds in Consensus Bandwagons

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-21 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25487897](https://doi.org/10.5281/zenodo.25487897) · [All versions: 10.5281/zenodo.25325478](https://doi.org/10.5281/zenodo.25325478) · [Zenodo record](https://zenodo.org/records/25487897)

**Keywords:** committee design, public pressure, protected scrutiny, bandwagons, phase reversal, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In a unanimity committee under strong public pressure, how many independent investigations should an implementation-seeking sponsor protect before public endorsements begin? In Auer (arXiv:2612.24564v1, Section 5.2, Proposition 6, Equations (23)–(26)), every positive-implementation procedure in the symmetric linear-signal model reduces to choosing the size m ∈ {1, …, n} of an initial simultaneous scrutiny block followed by n − m uninformed bandwagon approvals. We introduce the exact likelihood-ratio coordinate s:= h^((m))/ℓ^((m)) > 1, collapsing Auer’s transcendental cutoff equation to the polynomial relation s^(m − 1)(s − 1) = 2λ and yielding exact rational closed forms for the implementation probability Q^((m))(s) and normalized cost ceiling C_(m)(s):= c^((m))/G. Four structural phenomena follow across all finite committee sizes. First, at stakes ratio λ = 5459/5000 = 1.0918, a 20% reduction in normalized investigation cost from c/G = 0.005 to c/G = 0.004 triggers a discontinuous seven-fold jump in the uniquely optimal protected block size from m^(*) = 2 to m^(*) = 14 for every finite committee n ≥ 14, bypassing all intermediate sizes m ∈ {3, …, 13}; we certify C_(m) < 1089/320000 < 0.0036 for all m ≥ 18 via a universal AM–GM cost envelope (together with exact rational brackets for m = 16, 17, giving C_(m) < 0.0036 for all m ≥ 16) and characterize the single-jump ceiling map through k = 25. Second, let s^(*) be the unique real root of 3s³ − 5s² + s − 7 = 0 and set λ^(*) = s^(*)(s^(*) − 1)/2 ≈ 1.0861323552; then Q⁽²⁾ > Q⁽¹⁾ holds if and only if λ > λ^(*), extending the Q⁽²⁾ > Q⁽¹⁾ comparison of Auer’s Corollary 2 from [3/2, 2] to (λ^(*), ∞) while reversing to Q⁽²⁾ < Q⁽¹⁾ for 1 < λ < λ^(*) (witnessed at λ = 20301/20000 = 1.01505). Third, as the one- and two-investigator probabilities coalesce at λ^(*), the crossing index M(λ):= min {m ≥ 3: Q^((m)) > Q⁽²⁾} does not diverge: exact rational interval arithmetic proves M(λ^(*)) = 16 at λ^(*) itself and M(λ) ≡ 16 uniformly across (λ^(*), 1.087417] (up to the Q⁽¹⁵⁾ = Q⁽²⁾ crossing λ₁₅^(×) ∈ (1.0874170478, 1.0874170479)), after which M(λ) steps down through 15, 14, 11, 3 across certified stakes samples; on (λ^(*), 1.086133] and every finite n ≥ 16, the unique optimum switches directly from m^(*) = 2 (at c/G = 0.0034) to m^(*) = 16 (at c/G = 0.0033) across c/G = C₁₆(λ), establishing 2 → 16 as the maximal near-critical single-step jump. Fourth, Auer’s cost ordering c⁽²⁾ < c⁽¹⁾ reverses completely at high stakes: C₂ > C₁ already at λ = 459/200 = 2.295 and universally for all λ ≥ 3 with C₂/C₁ → 4; across general m, the peak of C_(m)(s) shifts off the free-riding kink s = 3 at m = 6, and C_m/C_1 > (1)/(2)(9/4)^m-1 at λ = 3^(m − 1). All results apply strictly within Auer’s symmetric strong-pressure neglecting-audience model; heterogeneous stakes and Bayesian audiences remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| seven-fold-protected-scrutiny-reversal-cost-reproduction-1.0.2.zip | 171,898 | `a975ef44390c0feb457fbcd3141150021e8d1eb5ca7c365950d492b87f2bfdd0` | [Zenodo](https://zenodo.org/records/25487897/files/seven-fold-protected-scrutiny-reversal-cost-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_seven-fold-protected-scrutiny-reversal-cost.pdf](Jung_2026_seven-fold-protected-scrutiny-reversal-cost.pdf) | 147,782 | `5ca29e51fed3f6b7be73b00e53af6e74e3d5063e027c581cfe161af1733295a0` | [Zenodo](https://zenodo.org/records/25487897/files/Jung_2026_seven-fold-protected-scrutiny-reversal-cost.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_critical_crossing_index.py` (-ISB, -ISBO): `CRITICAL_CROSSING_VERIFY_STATUS=PASS`
- `verify_crossing_staircase.py` (-ISB, -ISBO): `CROSSING_STAIRCASE_VERIFY_STATUS=PASS`
- `verify_protected_scrutiny_reversal.py` (-ISB, -ISBO): `PROTECTED_SCRUTINY_REVERSAL_VERIFY_STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-21 | [10.5281/zenodo.25487897](https://doi.org/10.5281/zenodo.25487897) |
| 1.0.1 | 2026-12-18 | [10.5281/zenodo.25338420](https://doi.org/10.5281/zenodo.25338420) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25325479](https://doi.org/10.5281/zenodo.25325479) |

## Cite

```bibtex
@misc{jung25325478,
  author = {Jung, Henry Chan},
  title = {A Seven-Fold Protected-Scrutiny Reversal and Cost-Sustainability Thresholds in Consensus Bandwagons},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25487897}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
