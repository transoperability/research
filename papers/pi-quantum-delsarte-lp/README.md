# Delsarte-Type Linear-Programming Certificates and Barrier Ordering for Permutation-Invariant Qubit Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25745149](https://doi.org/10.5281/zenodo.25745149) · [All versions: 10.5281/zenodo.25579294](https://doi.org/10.5281/zenodo.25579294) · [Zenodo record](https://zenodo.org/records/25745149)

**Keywords:** permutation-invariant codes, Delsarte linear programming, Racah transform, quantum codes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We record exact Delsarte-type linear-programming (LP) certificates for K-dimensional permutation-invariant (PI) qubit codes correcting t errors (distance d = 2t + 1), relative to Barg’s bound liminf_(t → ∞)n_(min)(K, t)/t² ≥ K (arXiv:2612.37222v1), Zhang–Chen (arXiv:2612.00683v1), and van Meer et al. (arXiv:2612.19024v1). We also record the earlier preprint by C. Xiang (Discrete Harmonic Oscillator Duality, Exact Minimum Lengths, and Linear Logical-Dimension Scaling for Permutation-Invariant Quantum Codes, Zenodo 25005424, December 2026), which claims 11d(d + 1) < 20n (liminf n/t² ≥ 2.2 at K = 2), bounds for K ∈ {2, 3, 4}, exact minimum length 37 at t = 3, and 3t² + 3t + 1 constructions for t ≤ 7; we do not verify or refute those claims here and instead present self-contained, exactly checkable rational/integer certificates. Asymptotic Bernstein-positivity certificates (uninterpreted positivity record). Using fixed integer exponent lists and integer Bernstein polynomials verified over 24 subintervals (8 per certificate, 768 positive integer entries), we record exact Bernstein-positivity certificates (P_(K) > 0 on [0, 1] and −Q_(K) > 0 on [0, z₀]) for the parameters c₂ = 2.19, c₃ = 3.18, and c₄ = 4.20 (K ∈ {2, 3, 4}). Exact rational bracketing verifies that each c_(K) lies strictly below the hexagonal-lattice A₂ barrier constant (2√(3)/π)K (99.31%, 96.13%, and 95.22% of the barrier for K = 2, 3, 4, respectively). The scaling theorem linking this Bernstein positivity to liminf_(t → ∞)n_(min)(K, t)/t² ≥ c_(K) is not proved in this version. The proved asymptotic gap [2, 4] for K = 2 (Barg below, Ouyang and Aydin–Alekseyev–Barg above); whether the certificate parameter c₂ = 2.19 is a valid lower end is the open scaling question above. More generally, Ouyang’s construction n = (2t + 1)²(K − 1) gives limsup_(t → ∞)n_(min)(K, t)/t² ≤ 4(K − 1), and finding a uniform lower-bound constant strictly above K for all K ≥ 5 remains open. Finite-length single-length certificates. At individual blocklengths, seven explicit integer dual vectors h = (h₁, …, h_(n)) certify that no PI qubit code exists for (K, t, n) ∈ {(2, 2, 16), (2, 2, 17), (2, 3, 29), (2, 3, 30), (2, 3, 31), (3, 1, 11), (3, 2, 26)} under the exact Racah–Farkas criterion (with the h_(r) shadow term verified across all 128 active modes). These explicit integer vectors provide self-contained re-certifications over intervals overlapping prior LP and tabular records (Kubischta–Teixeira, Okada, Xiang, Zhang). Because PI-code existence is not assumed monotone in n, each certificate rules out only its stated single length n. An explicit non-negative dual witness y further shows that cannot exclude n = 18 for (K, t) = (2, 2).

Open question. (1) Proving the asymptotic scaling connection from Bernstein positivity of (P_(K), −Q_(K)) to liminf_(t → ∞)n_(min)(K, t)/t² ≥ c_(K) with uniform error control. (2) Reconciling or independently checking C. Xiang’s preprint claim liminf n_(min)(2, t)/t² ≥ 2.2 and t = 3 claims [cited in the paper]. (3) Closing the proved asymptotic gap [2, 4] for K = 2 (Barg below, Ouyang and Aydin–Alekseyev–Barg above; whether c₂ = 2.19 is a valid lower end is open question (1); an unverified working paper by Y. … Start here. Run the Python verifier (verification/verify_pi_quantum_delsarte.py) and check the aggregate digest in RUN_RECORD.md.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_pi-quantum-delsarte-lp.pdf |  | `bec5b8795a0ccd239453a975346f29070f6b1cd9c7b30fea7874e1de683e26c4` | [Zenodo](https://zenodo.org/records/25745149/files/Jung_2026_pi-quantum-delsarte-lp.pdf?download=1) |
| pi-quantum-delsarte-lp-reproduction-1.0.4.zip |  | `069508d94937445e22743282531ae9674e96602794b16be9fde7c009f4bebdff` | [Zenodo](https://zenodo.org/records/25745149/files/pi-quantum-delsarte-lp-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `pi_quantum_delsarte_proof.lean`: `'BargPIQuantumDelsarte.thm12_hexagonal_lattice_A2_ceiling_ordering' does not depend on any axioms`
- `verify_pi_quantum_delsarte_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `verify_pi_quantum_delsarte.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25745149](https://doi.org/10.5281/zenodo.25745149) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25735039](https://doi.org/10.5281/zenodo.25735039) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25727441](https://doi.org/10.5281/zenodo.25727441) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607879](https://doi.org/10.5281/zenodo.25607879) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25579295](https://doi.org/10.5281/zenodo.25579295) |

## Cite

```bibtex
@misc{jung25579294,
  author = {Jung, Henry Chan},
  title = {Delsarte-Type Linear-Programming Certificates and Barrier Ordering for Permutation-Invariant Qubit Codes},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25745149}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
