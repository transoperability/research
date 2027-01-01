# Changelog

## 1.0.1 (January 1, 2027)

Revises v1.0.0 (`10.5281/zenodo.25818680`, Concept DOI `10.5281/zenodo.25818679`).

- **Proof notation (Theorem 1, Eq. (3)):** Redefined $s_a := |\bar{A} \setminus (K_z(a) \cup \{a\})|$ from the outset so the bound $s_a \le b_z - 2$ follows directly and symmetrically with $s_b \le b_y - 2$.
- **Cubic-time total construction (Proposition 3):** Added Proposition 3 showing that the three $O(n^4)$ searches in Wang and Wu Section 2 (path cover in Lemma 2.2, two disjoint edges in Lemma 2.3, and triple mergers in Section 2.2) each run within $O(n^3)$ time, so the whole construction runs in $O(n^3)$ time. Updated Key idea, Abstract, Theorem 2, and Open Questions accordingly (removing the resolved $O(n^3)$ question and leaving the fixed even $s \ge 4$ extremal characterization question with $\sum_{v\in S} d_T(v) = 2s-2$).
- **Optimality of $\mathcal{D} \le 6$:** Added exhaustive verification of zero admissible two-vertex extensions with $\mathcal{D}(T,T') \le 4$ on $W_{12}$ and $W_{18}$ (`d_le_4=0`) and stated optimality of the constant $6$ after Theorem 1.
- **Sharpness attribution (Proposition 4):** Attributed $H_n = K_2 \vee (K_{\lfloor(n-2)/2\rfloor} \sqcup K_{\lceil(n-2)/2\rceil})$ as the balanced member of Loevseth's sharpness family; clarified $\sum_{v\in S} d_T(v) = 2$ and the $a=1$ single-vertex case; added explicit cut-obstruction verification in `verify_ore_subcubic_trees.py` for $H_4$–$H_{12}$.
- **Section 2 audit framing:** Cited Wang and Wu Section 4.2 remark that Lemma 3.2(9) is the sole adjacent-pair use of $(D)$.
- **Verifier hardening & Table 2 scope:** Replaced all `assert` statements with explicit `require()` checks so `-O` executes every check identically; corrected Table 2 stress row (`n in {8,10,12,14,16}`, `S = V(G)`, Case 3 not exercised), marked `401` as summed over `n=2,3,4,5`, clarified negative controls 1, 2, 4 vs. mutation control 3, and updated column label to `Verified Output`.
- **House style & metadata:** Added `microtype`, switched DOI line to standard clickable hyperlink formatting, aligned keyword ordering, removed trailing slash on website URL, and omitted unminted version DOI from `CITATION.cff` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
