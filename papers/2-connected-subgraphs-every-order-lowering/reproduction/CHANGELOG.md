# Changelog

## 1.0.2 (2026-12-26)

- Post-release review revision of v1.0.1 (`10.5281/zenodo.25628825`, Concept DOI `10.5281/zenodo.25618244`):
  1. **Must-Fix 1 (CRITICAL):** Retitled manuscript and `pdftitle` to *Toward Minimum-Degree Constant 2 for 2-Connected Subgraphs of Every Order: A Proof Strategy with Machine-Checked Arithmetic*; changed Abstract `This lowers` to `If completed, this would lower`; reframed Section 2 intro as strategy targets/sketches; appended `(target; proof sketch)` to Theorems 2 and 3.
  2. **Must-Fix 2 (CRITICAL):** Weakened Theorem 1(3) from `|W_m| >= L - 7` for every chain to the proved `|W| >= (d-3) floor((L-6)/3) - (n-2)` (marking chain-prefix `|W_{t*}|` and gap-4 closure as open); explicitly noted `X U Y subseteq V(P_1) U V(P_2)` in the partition count; unified `e(S_1^o, P_2) <= s_1 + p_2 - 1` by acyclicity of the non-crossing bipartite graph.
  3. **Must-Fix 3 (CRITICAL):** Fixed Open Questions (a) attribution to `Kashima's conjectured sqrt(3n) (Conjecture 2 of Ozeki and Ueoro)`.
  4. **Must-Fix 4:** Removed organizational labels (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `pdfkeywords`, added `www.transoperability.org` alongside `.com` on page 1, removed the own-version DOI line from page 1 (pointing to Concept DOI and previous v1.0.1 `10.5281/zenodo.25628825`), cleaned `README.md` archive links, bumped `CITATION.cff` to `1.0.2`, and distinguished deposited v1.0.1 PDF facts from historical and v1.0.2 candidate builds in `RUN_RECORD.md`.
  5. **Must-Fix 5:** Removed the undefined first clause of Theorem 1(1), keeping the exact uniqueness statement.
  6. **Recommended 1:** Added the 3-line all-$n \ge 18$ proof of `ceil(n/r_max(n,d)) <= sqrt(n)` in Theorem 3 while preserving the `r <= r_max` direction caveat (`(133, 72)` counterexample).

## 1.0.1 — 2026-12-25 (post-release review of v1.0.0)
- **Must-Fix 1 (CRITICAL — honest scope):** Reframed the Abstract and Open Questions (option B) so that Theorems 1–3 are clearly presented as proof sketches and the constant `2` as a target supported by machine-checked integer inequalities and finite instances, not as an established theorem.
- **Must-Fix 2 (CRITICAL — Theorem 1(3) constant):** Corrected the degree-sum bound from `(d-3)(s_1+s_2)+(|X|+|Y|) <= n+4+|W|` to `(d-3)(s_1+s_2) <= n-2+|W|` using the exact partition `V = P_1 U P_2 U R`; tightened Theorem 1(1) shortcut wording; defined `j(w), k(w)`. Noted that closing the 4-vertex gap from `L-7` to `L-3` remains open.
- **Must-Fix 3 (CRITICAL — Theorem 3 depth bound):** Qualified the recursion-depth bound `ceil(n/r_max) <= sqrt(n)` as verified only for `18 <= n <= 2500` and made the `O(n^3)` claim conditional.
- **Must-Fix 4 (attribution & bibliography):** Properly attributed the `sqrt(3n)` conjecture to Kashima (Conjecture 2 of Ozeki–Ueoro) and corrected bibliography titles for Tian–Ye, Ozeki–Ueoro, and Liu–Ning (`arXiv:2603.11662`).
- **Must-Fix 5 (Remark on Tian–Ye):** Qualified the `sqrt(|Q|)` remark to note that `(c - 1/c)sqrt(|Q|) + 1 >= ceil(sqrt(n))` still needs checking.
- **Must-Fix 6 (CLI validation):** Updated `scripts/check_independent_tianye.py` to reject unsupported flags with exit code `2` and a usage message.
- **Metadata hygiene (Optional 1–2):** Fixed duplicated `.com` URL in page-1 author header (now `.com · .org`), removed organizational labels from `pdfkeywords`, and refreshed `RUN_RECORD.md`.

## 1.0.0 — 2026-12-25
- Initial preprint lowering the minimum-degree constant for 2-connected subgraphs of every order from $1+\sqrt{7}$ (Tian–Ye, `arXiv:2612.39670v1`) to $2$ ($\delta(G) \ge 2\sqrt{n}+8$) in $O(n^3)$ time.
- Extends Ozeki–Ueoro Lemma 5 (`arXiv:2608.17478v2`, p. 3) counting to a prefix-bridge chain without using their global path-length bound.
- Documents the grouped insertion order reordering one step in the proof of Tian–Ye Lemma 2.1 (with a 10-vertex example outside the hypothesis, $\delta=2$).
- Uses $r_{\max} = d - 2 - \lfloor (n-1)/d \rfloor$ for the $\lceil n/r_{\max} \rceil \le \sqrt{n}$ depth bound, noting $(133, 72)$ fails for the smaller $r$.
- Records Kashima's construction (private communication via Ozeki–Ueoro) as a remark only.
- Separates Pure `Init` Lean 4.35.0 integer-inequality proofs (16 theorems, zero `sorry`) from hand-proved Theorems 1–3.
