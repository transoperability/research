# Changelog

## [1.0.1] - December 2026
- Added primary foundational references for perpetual points (Prasad 2015; Dudkowski, Prasad, and Kapitaniak 2015), hidden attractors (Leonov and Kuznetsov 2013; Dudkowski et al. 2016), and Sprott's 2020 time-reversible system (Sprott 2020).
- Clarified in Section 5 the distinction between the universal analytic/Lean 4 proof of global completeness for a >= 1/4 and the finite-grid Python spot-checks (`sos_grid=150`) and IVT root brackets.
- Added a k -> infinity scaling observation in Section 6 (Open Questions).
- Updated Page-1 header metadata, standardized `Use of AI tools`, removed placeholder DOI phrasing from `README.md`, and standardized checksum manifest to `SHA256SUMS.txt`.
- All mathematical results, proofs, tables, and verification files (`verify_kopp6d_perpetual_points.py`, `Kopp6DPerpetualPoints.lean`) are unchanged from Version 1.0.0.

## [1.0.0] - December 2026
- Initial archival release (`doi:10.5281/zenodo.25554940`): exact three-class reduction of perpetual points for Kopp's 6D hyperchaotic system (`arXiv:2612.10619v1`), unconditional global completeness for `a >= 1/4` via an explicit rational sum-of-squares floor (`416 P_1(v, 1/4 + d) >= 17`) with pure-`Init` Lean 4 formalization, global asymptotics and strict half-line asymmetry, and exact rational Taylor-interval IVT certificates for small-`a` off-axis perpetual points (`3/20 < a_c^-(20) < 1/4`).
