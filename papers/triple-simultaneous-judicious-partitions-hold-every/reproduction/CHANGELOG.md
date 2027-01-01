# Changelog

## 1.0.3 — January 1, 2027
- Revised Lemma 1 remark and abstract wording to clarify that Lemma 1 is a two-vertex variant of Lin's Lemma 4.4 (weaker degree bound $D=\lfloor t\rfloor$, guaranteeing two distinct low-degree vertices to retain $P\ge q/2$), not a strict strengthening.
- Updated `README.md` prior public DOI from `25831415` to `10.5281/zenodo.25835440` (concept `10.5281/zenodo.25828911`) and removed top-level `doi:` from `CITATION.cff` for the release candidate (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
- Fixed bibliography entries for Kuang and Wang (`P. Kuang and Y. Wang`, *Tight bounds for judicious $3$-partitions of graphs*, `arXiv:2509.20994v2`) and Wu and Yang (`Q. Wu and J. Yang`), and added an author-spelling footnote on `Y. Lin`.
- Expanded Subcase 2A derivations: explicit $\varepsilon < \gamma_k/k$ bound, three-step Lemma 2.5 derivation of $e(A,V_j)\ge 2w+1$, $\delta=d_A(u^*)\ge 1 \implies a\le\tau-1$, weighted margin cancellation against $2m'/q$, and Lemma 4.5 premises.
- Defined Subcase 2B/2C symbols $r:=w-\tau>7/8$ and $z$ (internal edges of the deleted subset) and added the one-line $1/q$-Lipschitz margin origin.
- Completed base-case zero-range citation (Theorem 1.1), restated $M\le f_k(m)$ and $S\le b_k(m)$ in the $\theta\ge\gamma_k/k$ branch, and cited Lin §2 eq. (2.3) and §3 eq. (3.1) for $b_q$ monotonicity, $1/q$-Lipschitzness, and $L$'s active range.
- Added the one-line equivalence $\gamma_k = \lfloor(k-2)^2/4\rfloor/(2k)$, clarified "independent of Wu and Yang's argument, building on Lin's induction" in the abstract, and noted that `COMPLETE_GRAPH_KN_TRIPLE_CHECKS` tests one balanced partition only.

## 1.0.2-rc1 — December 31, 2026
- Reframed title, abstract, Key idea, and Open Questions around Wu and Yang (*Hexagon* `2612.10810v1`, December 29, 2026), who proved Theorems 1.1–1.2 (all-$i$ weighted bound, $m-1$ strengthening except $K_{kd+1}$, extremal classification, and deterministic polynomial-time algorithm); withdrawn "complete resolution" and polynomial-time-open claims.
- Replaced all internal LaTeX labels from Lin (`arXiv:2612.46745v1`) with published numbers (`Theorem 1.1`, `Lemma 2.1`, `Lemma 2.3`, `Lemma 2.4`, `Lemma 2.5`, `Lemma 4.2`, `Lemma 4.3`, `Lemma 4.4`, `Lemma 4.5`), added explicit definitions of $M(\mathcal{P})$, $S(\mathcal{P})$, $\Phi_k(\mathcal{P})$, $e(X)$, and added a full bibliography (Bollobás–Scott 1999/2002, Kuang–Wang 2025, Lin 2026, Wu–Yang 2026).
- Replaced reliance on the finite $m \le 2000$ check for $2 \le k \le 6$ with an analytic proof via $\gamma_k \le \gcd(2,k)/k$ together with Lin Theorem 1.1 and Lemma 4.2.
- Added the one-line equivalence proof (eq. 1), direct 3-line derivation of $\Xi(A) \ge q$, explicit Subcase 2B/2C total-edge margins, and separated $\Delta = 2d-1$ (Subcase 2C) from $\delta = d_A(u^*)$ (Subcase 2A).
- Documented exact verifier token meanings and explicit scope limitation ("the inductive step and the imported lemmas are not machine-checked"); fixed usage string filename typo and updated the slack-lemma comment/message in `verify_lin_2612_46745_triple.py` to cite Lin Lemma 2.5.
- Moved topic keywords before house keywords consistently across `paper.tex`, PDF metadata, `CITATION.cff`, and `README.md`; removed the third-party AI-use remark from the abstract.

## 1.0.1 — December 31, 2026
- Public Zenodo release (`10.5281/zenodo.25831415`).

## 1.0.0-rc2 — December 31, 2026
- Formatted the verifier output tokens in Section 3 (Computational Verification) as an itemized list to eliminate page 2 `Overfull \hbox` warnings.
- Rebuilt PDF and refreshed `SHA256SUMS`.

## 1.0.0-rc1 — December 31, 2026
- Initial release candidate manuscript (3 pages, A4) and standalone exact-integer Python verifier `verify_lin_2612_46745_triple.py`.
