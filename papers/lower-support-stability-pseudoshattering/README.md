# Lower-Support Stability in the Top Residue Class for Pseudoshattering Pairs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25779279](https://doi.org/10.5281/zenodo.25779279) · [All versions: 10.5281/zenodo.25617437](https://doi.org/10.5281/zenodo.25617437) · [Zenodo record](https://zenodo.org/records/25779279)

**Keywords:** pseudoshattering pairs, cyclic cliques, extremal combinatorics, stability argument, alphabet size, top residue class, block rotation, rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Alon and Sivashankar (Pseudoshattering Pairs, arXiv:2606.25055v1, 2026) introduced the maximum size m_(b)(k) of a cyclic clique in [b]^(k), established the canonical lower bound m_(b)(k) ≥ N_(b)(k), proved full-support sharpness of their circular bound in the residue classes k ≡ 0, −1 (mod b), and removed the additive lower-support terms in the top residue class k ≡ −1 (mod b) for b = 3 and q ≥ 5 (Theorem 4.3, p. 11). Here we extend their lower-support stability argument across the top residue class k = bq + b − 1 (residue r = b − 1) for every alphabet size b ≥ 4 and all q ≥ q₀(b), where q₀(b) denotes the threshold of this stability method rather than a sharp value of m_(b). Using the automorphism ψ(e) = be mod k, we prove exact sub-block rigidity (), a universal bad-order lower bound p(z)/max (4, t − 1) covering all lower-support sizes 2 ≤ t ≤ b − 1 (), and an explicit logarithmic method threshold q ≥ 5⌈log₂b⌉ + 5 together with tightened thresholds q₀(b) for b = 3, …, 12 (). For even b, we formulate a simultaneous block-rotation pairing aimed at forcing at least 1/2 of the C_(b − 1) interval cyclic orders to be bad (machine-checked at b = 4 for q ≤ 20 and b = 6 for q = 2, 3; general block-by-block proof not completed here). For b = 4, r = 3, combining (q ≥ 7) with the finite exhaustive certificate at the single point q = 6 (k = 27: all 28 C₃ compositions and a₁ ∈ {7, …, 13} for C₂, yielding c₃(6) + c₂(6) = 3934/4719 < 1) establishes m₄(4q + 3) = N₄(4q + 3) unconditionally (computer-assisted at k = 27) for all q ≥ 6, lowering the method threshold to q₀(4) = 6; the general-q forest proofs of the even-b rotation pairing and b = 4 C₂ subcases (machine-checked for q ≤ 20 and q ≤ 16) remain open for analytic completeness and even b ≥ 6. At q = 1, equality already fails for b = 3: m₃(5) ≥ 4 > N₃(5) = 3 (explicit four-word witness in the Remark in §6); the value of m₄(7) is not determined here. Intermediate residues 1 ≤ r ≤ b − 2 remain open.

Open question. First, all intermediate residue classes k = bq + r with 1 ≤ r ≤ b − 2 remain open, starting with b = 3, k ≡ 1 (mod 3). Second, the finite gap 2 ≤ q < q₀(b) (e.g. q ∈ {2, 3, 4, 5} at b = 4) is unresolved by this inequality. Third, uniqueness of balanced full-support extremal cliques at k = bq + b − 1 (q ≥ q₀(b)) is open. Start here. Reproduce Table (in the paper) and the finite b = 4, q = 6 certificate with python3 -I -S -B -W error verification/check_independent_pseudoshattering.py. The analytic prize is a single alternating-chain lemma covering Case A, Proposition …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_lower-support-stability-pseudoshattering.pdf |  | `14e1d01a73cf06a1759b7228b0d8c622a58261b872e6205d6eb42e3c7bbeb8fe` | [Zenodo](https://zenodo.org/records/25779279/files/Jung_2026_lower-support-stability-pseudoshattering.pdf?download=1) |
| lower-support-stability-pseudoshattering-reproduction-1.0.2.zip |  | `559a6f5083ac588358face7e4fc487f7290901b41c6cb64f0046580b48f21f85` | [Zenodo](https://zenodo.org/records/25779279/files/lower-support-stability-pseudoshattering-reproduction-1.0.2.zip?download=1) |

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
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25779279](https://doi.org/10.5281/zenodo.25779279) |
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25776680](https://doi.org/10.5281/zenodo.25776680) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617438](https://doi.org/10.5281/zenodo.25617438) |

## Cite

```bibtex
@misc{jung25617437,
  author = {Jung, Henry Chan},
  title = {Lower-Support Stability in the Top Residue Class for Pseudoshattering Pairs},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25779279}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
