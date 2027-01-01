# Characteristic-Two Obstructions for Three-Qubit 14-CNOT Patterns

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25867894](https://doi.org/10.5281/zenodo.25867894) · [All versions: 10.5281/zenodo.25867893](https://doi.org/10.5281/zenodo.25867893) · [Zenodo record](https://zenodo.org/records/25867894)

**Keywords:** three-qubit synthesis, CNOT patterns, characteristic-two obstruction, localization graph, Sylvester resultant, linear topology, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Yang, Zhang, Liu, and Xie (arXiv:2612.49110v1) study fixed-pattern 14-CNOT circuits for three-qubit unitary synthesis and leave 957,096 patterns unclassified, all of which vanish under every mod-two degree pairing. That vanishing, including for every xxx-free pattern with at least three repetitions, as well as the counts 42,600 open two-repetition patterns and 110 of 132 universal linear two-repetition patterns, is established in their Section 3.4. This note does not resolve their third open problem. It gives an independent pure-Python recomputation over 𝔽₆₄ on their 6,720-state localization graph and makes local mechanisms explicit: annihilation of the unweighted repeated-label operator, M_(xx)(1) = 0, which yields a short pigeonhole explanation of the vanishing for r ≥ 3; swap symmetries, a closed-form diagonal (e₂(A) + e₂(B))/Res(A, B) and a degree-2 relation; the five-step relations M_(xx)(z_(1a))M_(y)M_(xx)(z_(1b)) = 0 for y = bc and M_(xx)(z_(1b))M_(z)M_(xx)(z_(1a)) = 0 for z = ac (x = ab), verified exhaustively across all 6,720 states; and the explicit list of the 11 x-start pairs (22 patterns) that remain open on the linear chain. Vanishing modulo 2 does not certify non-universality.

Open question. In On the Problem of Three-Qubit Unitary Synthesis with CNOT Gates [cited in the paper], Zhaohui Yang, Ruiyun Zhang, and Yuan Xie (The Hong Kong University of Science and Technology, Hong Kong) and Yingjian Liu (Instituut-Lorentz for Theoretical Physics, Leiden University, 2300 RA Leiden, The Netherlands) study fixed-topology 14-CNOT circuits for three-qubit unitaries, providing numerical synthesis scripts and datasets in their public repository (yang2026su8syncnot). Their Open Problem 3 asks …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| characteristic-two-obstructions-three-qubit-14-cnot-reproduction-1.0.0.zip | 107,168 | `c1c9b3fd7f44bb4bc55578ff1fdb7d8ced39b2cacbd20e01f82c682ab202fd06` | [Zenodo](https://zenodo.org/records/25867894/files/characteristic-two-obstructions-three-qubit-14-cnot-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_characteristic-two-obstructions-three-qubit-14-cnot.pdf](Jung_2026_characteristic-two-obstructions-three-qubit-14-cnot.pdf) | 95,845 | `a052c8784b1b027cf678afd572b7e62642ecde0559f8a86bff8956c9a9a85acd` | [Zenodo](https://zenodo.org/records/25867894/files/Jung_2026_characteristic-two-obstructions-three-qubit-14-cnot.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cnot3q_mod2_obstruction.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: Yang-Zhang-Liu-Xie arXiv:2612.49110v1 mod-2 obstruction verified`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25867894](https://doi.org/10.5281/zenodo.25867894) |

## Cite

```bibtex
@misc{jung25867893,
  author = {Jung, Henry Chan},
  title = {Characteristic-Two Obstructions for Three-Qubit 14-CNOT Patterns},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25867894}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
