# Signed cancellation in one-sided halting-postselection samples

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-24 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.25602577](https://doi.org/10.5281/zenodo.25602577) · [All versions: 10.5281/zenodo.24704672](https://doi.org/10.5281/zenodo.24704672) · [Zenodo record](https://zenodo.org/records/25602577)

**Keywords:** Halting postselection, sampled oracles, computability, signed cancellation, B2AGI, Transoperability, Theory of Transoperability, ToT, halting postselection

## Abstract

For the sampled halting-postselection oracles posed by Farhat and Didehvar in Section 6.1, a block rule for replies with two possible biases, one of them zero, gives the alternating signed sum (−1)^(c)/2^(c + 3) after c positions of positive bias and uses total initial weight below 5/8. A randomized sign flip cancels the signed weight that advances past a positive bias without counting a detection, and a rescaling recovers Farhat and Didehvar’s alternating weights. The Lean 4 kernel checks the finite algebra, and exact rational propagation checks the output difference on eleven finite supports. Three other rational examples exhibit separated conditional biases at parameters where Farhat and Didehvar’s Theorem 4.7 gives a zero-query bound for a single machine. Their Section 6 classifies stacks of every depth with deterministic membership replies. This paper does not settle the depth-two classification for sampled replies under strict majority. Replacing the growing block length T_(i) = i + 10 by a constant block length T yields convergent initial weights ∑_j=0^∞w_j=(1)/(8)+(3)/(8(1-4δ)) if and only if δ = (1 − a)^(T) < 1/4, with total weight ≤ 1 iff δ ≤ 1/7 (satisfied for all a ∈ (1/2, 1) at T = 3) and < 5/8 iff δ < 1/16 (satisfied for all a ∈ (1/2, 1) at T = 4), whereas shorter lengths fail already at a = 51/100.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_one-sided-halting-postselection.pdf](Jung_2026_one-sided-halting-postselection.pdf) | 163,959 | `091fee114bf6837a8eaaa8d4003ef6c7e8014138a526400f08e707b04b8f4a16` | [Zenodo](https://zenodo.org/records/25602577/files/Jung_2026_one-sided-halting-postselection.pdf?download=1) |
| one-sided-halting-postselection-reproduction-1.0.6.zip | 192,489 | `26c9b0348d70db7265f4905d5b352b865740ca331c762e8f3b98f6df92eefeb3` | [Zenodo](https://zenodo.org/records/25602577/files/one-sided-halting-postselection-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `PostselectionNesting.lean`: `'PostselectionNesting.strict_slack_halved_gap' depends on axioms: [propext, Quot.sound]`
- `verify_constant_block_v1.py` (-ISB, -ISBO): `AST_AUDIT: PASS floats=0 asserts=0 divs=0 eval_exec=0`
- `verify_postselection_v1.py` (-ISB, -ISBO): `VERIFIED_OK parity_cases=11 sec4_cases=3 slack_cases=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-24 | [10.5281/zenodo.25602577](https://doi.org/10.5281/zenodo.25602577) |
| 1.0.5 | 2026-12-23 | [10.5281/zenodo.25552011](https://doi.org/10.5281/zenodo.25552011) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25548140](https://doi.org/10.5281/zenodo.25548140) |
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25245887](https://doi.org/10.5281/zenodo.25245887) |

## Cite

```bibtex
@misc{jung24704672,
  author = {Jung, Henry Chan},
  title = {Signed cancellation in one-sided halting-postselection samples},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602577}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
