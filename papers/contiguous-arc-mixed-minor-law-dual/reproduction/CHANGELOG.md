# Changelog

## Version 1.0.2 (2026-12-25)
- Fixed Cao and Stone citations (CRITICAL): replaced the erroneous `cao2020` bibliography entry with `cao2026` (Sen Cao, *On Stone's conjecture for fully semimonotone $Q_0$-matrices: signed Hamiltonian cycles, support restrictions, and the bound $m(A)\le n-3$*, arXiv:2611.38511 [math.OC], 2026), removed `stone1962` from Stone's 1981 conjecture and $P_0$-matrix citations, and added an explicit comparison sentence stating Cao's Jacobi support restriction ($c_{u,k}r_{k,i}=0$ for $u\notin\{i,i-1,i-2\}$).
- Replaced the unverified `62/80, 69/80, 75/80` counts in the Abstract with the exact, verified $m=4$ $2\times 2$ mixed-minor survivor counts across all 16 sign vectors ($62/80$ for a fixed-position entry $c_{j,k}\in\{\pm 1\}$, $76/80$ for $\det(B)=-1$, and $80/80$ for $\det(B)=+1$).
- Strengthened Theorems 2 and 3 from $m \ge 4$ to $m \ge 3$, added the $d_{kk}\det B[I] = 0$ and $(M^\alpha)_{k,k}\det B^{-1}[I] = 0$ cases to Theorem 1(1)'s proof, cited Tsatsomeros (2000, Thm. 3.1) for the complementary-minor PPT formula in Theorem 1(3), added the $\det(B) > 0$ qualifier for $M \in P_0 \iff M^\alpha \in P_0$, clarified `nonempty non-contiguous proper subset` in the Abstract, and defined $k_+$ in Theorem 3 and Table 1.
- Updated `verification/verify.py` with `m=3` exhaustive collapse ($240$ cases), `m=4` exact $2\times 2$ survivor counts ($62/76/80$), singleton-control uniqueness check ($\det M^\alpha[\alpha\cup\{k\}] = -1$, zero negative minors through $k$ in $M$), and CLI `--negative` mode exiting with code 1.
- Updated the Page 1 author block (removed trailing dot, added `https://www.transoperability.org/`, added Previous version and Concept DOI `10.5281/zenodo.25308907`, switched Zenodo DOI display to `\texttt`), added `Open Questions.` and `Acknowledgments.`, and bumped `CITATION.cff` to `1.0.2`.

## Version 1.0.1 (2026-12-23)
- Post-release review revision of Version 1.0.0 (`doi:10.5281/zenodo.25308908`).
- Refined Theorem 2 and the Abstract to state hypotheses strictly on the minors through $k$ (since $\det(B)=-1$ prevents $M$ and $M^\alpha$ from being $P_0$), distinguish $d_{kk}=0$ from $D=0$, and clarify the empty-row boundary case ($r_{k,\bullet}=0, d_{kk}=0$).
- Corrected the singleton control row in Table 1 from `(True, False)` to `(False, False)` with a clarifying caption note, and corrected the final sentence of the proof of Theorem 3 to report $(M^\alpha)_{k,k}=0$, $\det M[\alpha \cup \{k\}]=0$, and $\det M^\alpha[\alpha \cup \{k\}]=-1$.
- Clarified the Abstract description of $m=4$ surviving signed rows, narrowed `full-support` phrasing to row $r_{k,\bullet}$, and clarified the exact scope of the 1152-case collapse check in Section 4.
- Standardized the `Use of AI tools.` disclosure and updated `CITATION.cff` (`type: article`).

## Version 1.0.0
- Initial complete release of *Contiguous-Arc Mixed-Minor Law, Dual-Pivot Product Identity, and Jacobi-Free Column Collapse for Signed $m$-Cycles*.
- Proved non-contiguous mixed-minor vanishing and the exact contiguous-arc monomial formula in $M$ and $M^\alpha$ for arbitrary signed $m$-cycles ($m \ge 3$), yielding the Dual-Pivot Product Identity $\det M[A_{a \to j} \cup \{k\}] \cdot \det M^\alpha[A'_{j+1 \to a-1} \cup \{k\}] = \det(B)\,(c_{j,k} r_{k,a})^2$.
- Proved Jacobi-free total column collapse ($C = 0, D = 0$) whenever $\det(B) = -1$, eliminating all $80/80$ support-$\ge 2$ signed rows without Cao's Jacobi support restriction.
- Characterized $\det(B) = +1$ survival via the alternating-sign condition and constructed explicit full-support $P_0$-witnesses ($M, M^\alpha \in P_0$, $C \neq 0$) at $m=4$ and $m=5$.
