# Lower-Support Stability in the Top Residue Class for Pseudoshattering Pairs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25617438](https://doi.org/10.5281/zenodo.25617438) · [All versions: 10.5281/zenodo.25617437](https://doi.org/10.5281/zenodo.25617437) · [Zenodo record](https://zenodo.org/records/25617438)

**Keywords:** pseudoshattering pairs, cyclic cliques, extremal combinatorics, stability argument, alphabet size, top residue class, block rotation, rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Alon and Sivashankar (Pseudoshattering Pairs, arXiv:2606.25055v1, 2026) introduced the maximum size m_(b)(k) of a cyclic clique in [b]^(k), established the canonical lower bound m_(b)(k) ≥ N_(b)(k), proved full-support sharpness of their circular bound in the residue classes k ≡ 0, −1 (mod b), and removed the additive lower-support terms in the top residue class k ≡ −1 (mod b) for b = 3 and q ≥ 5 (Theorem 4.3, p. 11). Here we extend their lower-support stability argument across the top residue class k = bq + b − 1 (residue r = b − 1) for every alphabet size b ≥ 4 and all q ≥ q₀(b), where q₀(b) denotes the threshold of this stability method rather than a sharp value of m_(b). Using the automorphism ψ(e) = be mod k, we prove exact sub-block rigidity (), a universal bad-order lower bound p(z)/max (4, t − 1) covering all lower-support sizes 2 ≤ t ≤ b − 1 (), and an explicit logarithmic method threshold q ≥ 5⌈log₂b⌉ + 5 together with tightened thresholds q₀(b) for b = 3, …, 12 (). For even b, a simultaneous block-rotation pairing forces at least 1/2 of the C_(b − 1) interval cyclic orders to be bad (the “if” direction; machine-checked at b = 4 for q ≤ 20 and b = 6 for q = 2, 3). Combined with a complete case analysis of the C₂ subcases at b = 4 (machine-checked for q ≤ 16), exact rational base values, and a polynomial decrease certificate under q ↦ q + 3, this lowers the method’s threshold at b = 4, r = 3 from q = 7 to q₀(4) = 6, adding k = 27. Small-k computations give m₃(5) = 4 > N₃(5) = 3 and m₄(7) = 24 > N₄(7) = 15, showing that equality already fails at q = 1. Intermediate residues 1 ≤ r ≤ b − 2 remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_lower-support-stability-pseudoshattering.pdf](Jung_2026_lower-support-stability-pseudoshattering.pdf) | 155,679 | `81098d1acebbd68261250aae60d830263240c3e0e0b80d866fd88626efc0fe8f` | [Zenodo](https://zenodo.org/records/25617438/files/Jung_2026_lower-support-stability-pseudoshattering.pdf?download=1) |
| lower-support-stability-pseudoshattering-reproduction-1.0.0.zip | 217,706 | `c9993b2effc5d7e6fa839c2e5488f606afa4bd277be43b16092db654d681f386` | [Zenodo](https://zenodo.org/records/25617438/files/lower-support-stability-pseudoshattering-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `figures`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `ALON_SIVASHANKAR_2606_25055_PSEUDOSHATTERING_THEOREMS.lean`: `'AlonSivashankarAllB.thm12_exact_small_b_thresholds' does not depend on any axioms`
- `alon_sivashankar_2606_25055_pseudoshattering.lean`: `'AlonSivashankar2606.thm16_final_clique_bound' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_alon_sivashankar_2606_25055_all_b.c` (-O0, -O3): `ALL_5_CHECKS_PASS`
- `check_independent_pseudoshattering.py` (-ISB, -ISBO): `RESULT PASS failed=0`
- `check_independent_pseudoshattering_top_residue.py` (-ISB, -ISBO): `ALL INDEPENDENT CHECKS PASS`
- `verify_alon_sivashankar_2606_25055.py` (-ISB, -ISBO): `FNV1A_64=ea70fc9a3312745b`
- `verify_alon_sivashankar_2606_25055_all_b.py` (-ISB, -ISBO): `ALL_5_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617438](https://doi.org/10.5281/zenodo.25617438) |

## Cite

```bibtex
@misc{jung25617437,
  author = {Jung, Henry Chan},
  title = {Lower-Support Stability in the Top Residue Class for Pseudoshattering Pairs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617438}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
