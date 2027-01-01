# Linear Bounds and Laminar Chords for Vertex-Deleted Perfect Matchings

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2027-01-02 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25874835](https://doi.org/10.5281/zenodo.25874835) · [All versions: 10.5281/zenodo.25732776](https://doi.org/10.5281/zenodo.25732776) · [Zenodo record](https://zenodo.org/records/25874835)

**Keywords:** perfect matchings, vertex-deleted subgraphs, uniquely restricted matchings, laminar chords, finite basis theorems, Lovasz-Plummer conjecture, B2AGI, Transoperability, Theory of Transoperability, ToT, Lov\'asz--Plummer conjecture

## Abstract

We study the class ℋ of edge-colored graphs used by Xiaoling He (arXiv:2612.41226v1) in proving Lovász’s finite-basis conjecture (1978) and disproving the Lovász–Plummer conjecture (1986, Conjecture 4.2.14; counterexample with r = 1, t = 3) on graphs minimal with respect to vertex-deleted perfect matchings. Under the exact hypotheses of He’s bipartite Lemma 2.4 (h₁(H) = 0, with p and s vertices of A missed by colors 2 and 3), we prove the exact linear bounds |V(H)| ≤ 2s for p = 1 and |V(H)| ≤ 6s − 2 for p = 2 (both attained for all s ≥ 1, with full membership proofs in ℋ via topological orderings), together with the general source–sink bound |V(H)| ≤ ps(p + s − 2) + 2. Crediting triangle contraction and the same-parity chord property to He’s Lemma 2.3 proof, we prove that for connected H ∈ ℋ with h₁ = 0 and h₂ = 2, even–even and odd–odd M₃-chords never cross on the spanning H₁₂-path and every triangle traps its middle vertex as M₃-unmatched (T ≤ h₃). Complete exhaustive search certifies the exact q = 3 maxima |V(H^(*))| ≤ 10 (triangle-free) and |V(H)| ≤ 14 (general, 8.14× below He’s 114) as well as |A| ≤ 13 for (a, b, c) = (0, 3, 3) and (under --deep) |A| ≤ 18 for (a, b, c) = (0, 3, 4); analytic child accounting then yields |V(H)| ≤ 238 for m = 2 (3.00× below 714). Finally, re-deriving Claims 3.1–3.2 at h = ⌈m/3⌉ for all m ≥ 2, we prove that two specific quadratic forms of Lemma 2.4, taken as hypotheses, conditionally reduce the cubic O(r³C(t, 3)) chain to (192r² − r)C(t, 3) (if |V(J)| ≤ 4ps − 2p − 2s + 2) or (220r² − r)C(t, 3) (if |V(J)| ≤ (p + s)²), with exact-minimal coefficients A = 48 and A = 55 for the pure form P(m) = Am² + 6; adding a linear term lowers the conditional threshold to r ≥ 139 (resp. r ≥ 144). All finite checks reproduce identically in pure Python (-I -B and -O) and float-free ISO C99, alongside Lean 4.35.0 certificate definitions.

Open question. Quadratic Lemma 2.4 (what would break the conditional bound). Prove or disprove (starting at p = s = 4, where 2ps − p − s + 1 = 25) that every bipartite H ∈ ℋ with h₁(H) = 0 satisfies |V(H)| ≤ 4ps − 2p − 2s + 2 or |V(H)| ≤ (p + s)². By Theorem (in the paper), any such proof yields the inequality of Conjecture 1.2 (disproved in general by He [cited in the paper]) for all r ≥ 192 (resp. r ≥ 220), and by Corollary (in the paper) for all r ≥ 139 (resp. r ≥ 144).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| low-parameter-collapses-laminar-chords-vertex-reproduction-1.0.5.zip | 180,210 | `068c53be155a45f772bbb8e2a22a504ba295b4698179d1629bd26725071b9eb4` | [Zenodo](https://zenodo.org/records/25874835/files/low-parameter-collapses-laminar-chords-vertex-reproduction-1.0.5.zip?download=1) |
| [Jung_2026_low-parameter-collapses-laminar-chords-vertex.pdf](Jung_2026_low-parameter-collapses-laminar-chords-vertex.pdf) | 144,431 | `cdfcb3e1180e1a55e34c2832861f2454d026159d81f9d3b5847a23e0f62ce5c0` | [Zenodo](https://zenodo.org/records/25874835/files/Jung_2026_low-parameter-collapses-laminar-chords-vertex.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `he_bounds_certificates.lean`, `paper`, `verify_he_bounds.c`, `verify_he_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `he_bounds_certificates.lean`: `'HeLovaszPlummer261241226.t16_near_miss_sharpness_A47_A54' does not depend on any axioms`
- `verify_he_bounds.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_he_bounds.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2027-01-02 | [10.5281/zenodo.25874835](https://doi.org/10.5281/zenodo.25874835) |
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25862066](https://doi.org/10.5281/zenodo.25862066) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25860665](https://doi.org/10.5281/zenodo.25860665) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25742030](https://doi.org/10.5281/zenodo.25742030) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25737966](https://doi.org/10.5281/zenodo.25737966) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25732777](https://doi.org/10.5281/zenodo.25732777) |

## Cite

```bibtex
@misc{jung25732776,
  author = {Jung, Henry Chan},
  title = {Linear Bounds and Laminar Chords for Vertex-Deleted Perfect Matchings},
  year = {2027},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25874835}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
