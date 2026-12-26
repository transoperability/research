# Changelog

## Version 1.0.1 (2026-12-25)

- **Zero-spurious Case 1 & port placement:** Explicitly fixed the edge ordering of $J_d$ (cycle edges first, then rungs) and placed the three port edges at $e_0=\{0,1\}$, $e_{dq+1}=\{dq+1,dq+2\}$, and $c_0=\{0,dq+1\}$ (no common vertex). Completed both the constant-$\beta$ and non-constant-$\beta$ (outer-triple exclusion) branches of Case 1 in Theorem~\ref{thm:nospurious}.
- **Locality proof:** Removed the erroneous printed algebraic identity in Section 3.4(2) and replaced it with the direct Vandermonde orthogonality proof (also applied to the right-filler leaf case).
- **Group-locality vector $h$ & port degree:** Strengthened the rung circulation bound to $\delta_i := |h(s_{c_i,i})| + |h(s_{c_i,i+r})| + 1 \ge 1$ in both Lemma~\ref{lem:h} and `verify_snkdm_all_arities.py`, and made the port degree $d-1$ explicit in the weighted filler sums for $h$ and $\sigma$.
- **Labeled/unlabeled bridge:** Added the $k$-regular bipartite multigraph edge-$k$-coloring transfer from unlabeled `SNkDM` to Chen and Hall's labeled class-transversal form (cf.\ Proposition 4.8), with Corollary~\ref{cor:apps} citing Theorem 3.13 and Corollary 3.14 (FPTAS parameter $\varepsilon = 1/(B+1)$).
- **Strong NP-completeness bound & padding inequality:** Added the unary-`N3DM` restriction, spanning-path bound $|\sigma| = O_k(\max|s_{i,r}|)$, mixed-radix log bound $\log|w_{\mathrm{raw}}| = O_k(\log m + \log U)$, and the exact padding inequality $L_{\mathrm{pad}} > 2u_{\max} + k - 2$ ($T_0 \ge 3$).
- **Scope & attribution alignment:** Aligned Suite B (`M_all` $\mathbb{F}_p$ nullspace RREF and fingerprint hash) and Suite C ($c_0 = \sigma$ coordinate catalogue only) descriptions in Section 4 and `README.md` with the verifier code; removed the unbundled exact-rational RREF rebuild claim; clarified that auxiliary Lean 4 arithmetic files are not bundled. Corrected Chen and Hall references (Theorems 3.4 and 3.11 together cover $\mathcal{K}$; Lemmas D.3 and D.4 composed in D.5; Corollary 3.14 for identical bags) and updated Kovalev--Chalamon--Collignon to 59(1), 95--101 (2021).
- **Table & metadata:** Added rows $d = 6, 8, 10$ to Table 1 to match Suite A ($d = 3\text{--}11$); added concept DOI `10.5281/zenodo.25560902` and dual website links.

## Version 1.0.0 (2026-12-23)

- Initial release extending Chen and Hall's Theorems 3.4 and 3.11 (arXiv:2612.24779v1) from $\mathcal{K} = \{3, 4, 6, 8, 12, 16, \dots\}$ to every fixed integer arity $k \ge 3$ via the universal circulant + M\"obius-ladder degree-$d$ gadget $\mathcal{H}_d$.
- Complete self-contained reduction proof from consistent N3DM to SN$k$DM using structural nullspace coordinates, two-moment locality coordinates, signed mixed-radix no-carry packing, and $(k-3)$-dummy padding.
- Pure-integer dual-mode verifier (`verify_snkdm_all_arities.py`) covering Suites A, B, and C plus three negative controls.
