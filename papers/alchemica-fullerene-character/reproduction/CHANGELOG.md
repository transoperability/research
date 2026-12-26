# Changelog

## 1.0.3 — 2026-12-24
- Post-release review revision: added explicit attribution and bibliography entry for T. Marena (*Beyond the fullerene character conjecture: an exact counterexample and curvature-based spectral reconstruction*, Zenodo record 24581020, 27 November 2026), clarifying prior-art precedence and distinctness of our signless Laplacian proof.
- Added bibliography entry for D. Cvetković (2005), *Signless Laplacians and line graphs*, and aligned metadata/keywords (`pdfkeywords`, `CITATION.cff`, concept DOI `10.5281/zenodo.24706019`).
- Tightened both Python verifiers (`verification/verify_fullerene_char_v1.py`, `verification/verify_line_graph_extension.py`) to reject CLI arguments (exit status 2) and renamed `c60_iso`/`diag_col`/`nondiag_col` output tokens to `c60_log_iso`/`c60_log_diag_col`/`c60_log_nondiag_col` to distinguish log-parsed values from independently re-verified computations.
- Updated `README.md` with the revised replay tokens, no-argument exit contract, and honest disclosure regarding Lean replay in environments without `lean`.

## 1.0.2 — 2026-12-16
- Replaced `assert`-based checks and the `__debug__` guard in `verification/verify_fullerene_char_v1.py` with explicit runtime failure handling (`check(...)`), so all checks execute identically in both standard (`-I -B`) and optimized (`-I -B -O`) Python modes; updated `README.md` and Appendix A accordingly.
- Added Corollary 2 (`cor:linegraph`) transferring signless Laplacian cospectrality of the 24-vertex, 66-edge $C_{44}$ duals $T_1, T_2$ to their 66-vertex line graphs $L(T_1), L(T_2)$ via the unsigned vertex--edge incidence matrix identities $B B^{\mathsf T} = A + D$ and $B^{\mathsf T} B = 2I + A(L)$, together with an independent proof of non-isomorphism ($9$ degree-8 vertices with $2$ versus $0$ degree-8 triangles).
- Added dual-mode exact-integer verifier `verification/verify_line_graph_extension.py` (with output token `distinct_control_pair=True`).
- Updated author affiliation/URL metadata, common keywords, and scope-accurate `Use of AI tools.` statement.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
