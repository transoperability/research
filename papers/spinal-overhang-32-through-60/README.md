# Exact spinal overhangs for 32 through 60 blocks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25725552](https://doi.org/10.5281/zenodo.25725552) · [All versions: 10.5281/zenodo.25069794](https://doi.org/10.5281/zenodo.25069794) · [Zenodo record](https://zenodo.org/records/25725552)

**Keywords:** block stacking, spinal overhang, ordinary-block realization, interval arithmetic, Farkas certificate, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How far can a stack overhang a table when the blocks supporting its outermost block form a single chain? Paterson and Zwick gave an upper bound by allowing arbitrary weights on the chain, and asked when ordinary blocks can attain it. We give exact ordinary-block realizations for every size from 32 to 60. Each certificate compares the upper bound at all candidate chain heights and verifies a stack at the unique winning height. The constructed stacks use one counterweight tower through 51 blocks and two towers from 52 through 60. Moreover, we prove that no single-tower realization in this bridge-shield-spine architecture exists for any size from 52 through 60, combining the Prefix Mass Floor Law for shields m ≥ 4 with 200-bit outward-rounded Farkas dual certificates for m ∈ {1, 2, 3}, establish the universal upper-shield support bound ∑_j=1^3 v_j ≥ 1 across 32 through 60, and extend the Prefix Mass Floor Law to higher shields (t₅ > 11.86, t₆ > 15.73 across 32–60; t₅ > 12.08, t₆ > 16.11 across 52–60), forcing ∑_j=1^4 v_j ≥ 3 and ∑_j=1^5 v_j ≥ 5 for 52 ≤ N ≤ 60, hence v_(m₁) ≥ 3 for any two-tower realization in that range with m₂ ≥ 5, and extending through t₇ and t₈ (∑_j=1^6 v_j ≥ 7 and ∑_j=1^7 v_j ≥ 9 across 32–60; ∑_j=1^7 v_j ≥ 10 across 52–60), together with the universal bottom-shield tower ceiling v_(k − 1) ≤ 6 across 32–60. All geometric inequalities are checked by outward-rounded rational arithmetic at the exact algebraic loads.

Open question. Two natural questions remain open. First, does the two-tower necessity proved here for 52 ≤ N ≤ 60 extend to every size N ≥ 52 in the canonical bridge-shield-spine architecture, and at what size is a third counterweight tower first forced? Second, can the Prefix Mass Floor Law be sharpened into a closed-form asymptotic lower bound on the upper-shield counterweight sum as N → ∞?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| spinal-overhang-32-through-60-reproduction-1.0.6.zip |  | `a77f73f5db2345d530ef2bbd74de06df002ac6c586c4b19edbdb717b95951458` | [Zenodo](https://zenodo.org/records/25725552/files/spinal-overhang-32-through-60-reproduction-1.0.6.zip?download=1) |
| Jung_2026_spinal-overhang-32-through-60.pdf |  | `21a2bcff760a7dffadb91adcec34dc2fffb952c64724636bc052e7f5749433e8` | [Zenodo](https://zenodo.org/records/25725552/files/Jung_2026_spinal-overhang-32-through-60.pdf?download=1) |

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SPINAL_REALIZATION_PASS sizes=29/29 single=20 two=9 single_tower_excluded=9/9(prefix=76,farkas=27) invalid_input=4/4`
- `verify_transition_structure.py` (-ISB, -ISBO): `TRANSITION_STRUCTURE_VERIFIED: N=32..60 | t2<4, t3<6, t4>8.45, t5>11.86, t6>15.73, t7>20.01, t8>24.67 (N=32..60); t4>8.5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25725552](https://doi.org/10.5281/zenodo.25725552) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25672950](https://doi.org/10.5281/zenodo.25672950) |
| 1.0.1 | 2026-12-11 | [10.5281/zenodo.25078492](https://doi.org/10.5281/zenodo.25078492) |

## Cite

```bibtex
@misc{jung25069794,
  author = {Jung, Henry Chan},
  title = {Exact spinal overhangs for 32 through 60 blocks},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25725552}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
