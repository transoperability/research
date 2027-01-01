# A Three-Coordinate Section of the Qubit Stabilizer Polytope and the Exact White-Noise Entrance of the Three-Qubit Flag State

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25668935](https://doi.org/10.5281/zenodo.25668935) · [All versions: 10.5281/zenodo.25668934](https://doi.org/10.5281/zenodo.25668934) · [Zenodo record](https://zenodo.org/records/25668935)

**Keywords:** stabilizer polytope, bound magic, flag state, B2AGI, Transoperability, Theory of Transoperability, ToT, flag Pauli channel, $\GL(n, 2)$ invariance

## Abstract

For n ≥ 2 qubits we project the stabilizer polytope STAB_(n) onto three real coordinates: the weight on |0^(n)⟩, the weight on |+^(n)⟩, and the real part of the coherence between them. The image is the convex hull of exactly 2n + 3 explicit vertices (). This polytope is affinely isomorphic to the section of STAB_(n) by real symmetric states invariant under the computational-basis permutations in GL(n, 2), so for such states the three-coordinate test decides membership in STAB_(n) exactly. We apply the theorem to the three-qubit flag state ρ_(B) of Kitzinger, Eisert, and Kunjwal. Eriksson proved that the depolarized family ρ(p) = (1 − p)ρ_(B) + p I/8 is excluded from STAB₃ by their witness for p < p_0 = (16 - 10√(2))/21. We prove that this bound is exact: ρ(p₀) is a convex combination of 35 explicit pure stabilizer states, so ρ(p) ∈ STAB₃ if and only if p ≥ p₀ ().

Open question. Is Eriksson’s witness threshold p_(depol)(n) in (in the paper) the exact white-noise entrance of the odd-n flag state ρ_(B)^((n)) into STAB_(n) for every odd n ≥ 5? At n = 5, a floating-point probe gives ρ_(B)⁽⁵⁾ real, invariant under 30 random elements of GL(5, 2), and entering 𝒫₅ through the single active facet 8x + 8y − 3z ≥ 0 (through O, P₂, P₃) at p ≈ 0.0694719866300, matching (80 - 52√(2))/93 ≈ 0.0694719866301. Start here. Run python3 -I checks/n5_threshold_probe.py for the n = 5 floating-point probe and python3 -I checks/n5_projection_facets.py to inspect the 17 exact facets of 𝒫₅ stored in checks/data/facets_n5.json.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_three-coordinate-section-qubit-stabilizer-polytope.pdf |  | `456657b3368fcfc8904e0e256922d7d859fb89412d13a10a81c245001347bc3b` | [Zenodo](https://zenodo.org/records/25668935/files/Jung_2026_three-coordinate-section-qubit-stabilizer-polytope.pdf?download=1) |
| three-coordinate-section-qubit-stabilizer-polytope-reproduction-1.0.0.zip |  | `bffd8000b5b5cce74c3b45583ce82d7f7bc846916d3c37ab821f2e58cc7a2437` | [Zenodo](https://zenodo.org/records/25668935/files/three-coordinate-section-qubit-stabilizer-polytope-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `check_note_exact.py` (-IB, -IBO): `PASS`
- `check_note_hull.py` (-IB, -IBO): `PASS`
- `flag_state_threshold_exact.py` (-IB, -IBO): `PASS`
- `invariant_section_lp.py` (-IB, -IBO): `PASS`
- `lp_around_threshold.py` (-IB, -IBO): `PASS`
- `n5_projection_facets.py` (-IB, -IBO): `PASS`
- `n5_threshold_probe.py` (-IB, -IBO): `PASS (floating point; not a proof)`
- `stabilizer_bfs_hull.py` (-IB, -IBO): `PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-27 | [10.5281/zenodo.25668935](https://doi.org/10.5281/zenodo.25668935) |

## Cite

```bibtex
@misc{jung25668934,
  author = {Jung, Henry Chan},
  title = {A Three-Coordinate Section of the Qubit Stabilizer Polytope and the Exact White-Noise Entrance of the Three-Qubit Flag State},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25668935}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
