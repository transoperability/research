# Changelog

## 1.0.1

Post-release review updates to the manuscript, proof details, and standalone pure-integer verifier:

- **Open Question 2 (theta graphs):** Corrected the question on general theta graphs $\Theta(p, q, r)$ to note that the cut-parity upper bound is not always attained, exhibiting the counterexample $\Theta(2, 2, 2) \cong K_{2,3}$ ($S = 15 < 16$) and reporting exact DP results across all $46$ simple theta graphs with $1 \le p \le q \le r \le 6$ and $n \le 14$.
- **Theorem 5.1 (Dumbbell Step 2):** Made the universal optimal labeling $\sigma^\star(a, b, L)$ self-contained in the manuscript text, specifying the deleted odd-cycle edges, bipartite parts $X \sqcup Y$, independent outer blocks $\mathcal{L}, \mathcal{R}$, transition block $\mathcal{M}$, exact block sizes, hub positions, and forced cut profiles across all five parity classes.
- **Theorem 4.1 (One-odd-cycle proof):** Added the explicit optimal ordering for odd cycles $C_{2r+1}$, the reversal step for the paw graph $C_3 + e$, and the explicit definition of the random fixed-endpoint block arrangement used in the necessity proof.
- **Theorem 2.3(c), Theorem 3.1, and Key idea:** Expanded the $n \le 10$ biregular parameter enumeration, refined the Key idea wording ("first fails at $n = 10$, uniquely via $\mathrm{Cluster}_2(2)$"), clarified the scope of exact DP verification for $\mathrm{Cluster}_2(k)$ ($k = 2, 3, 4, 5$) and primitive-degree scaling in Check 2, and added explanatory notes to Definition 2.2, Figure 1, and the abstract.
- **Pure-integer verifier and metadata:** Added exact DP checks for $\mathrm{Cluster}_2(5)$ ($238$), $\mathrm{sub}(K_5)$ ($158$), $\mathrm{sub}(K_{3,3})$ ($139$), $\mathrm{sub}(\mathrm{Prism})$ ($144$), $\Theta(2, 2, 2)$ ($15 < 16$), all $46$ small theta graphs, and negative control `--negative 5`; standardized `CITATION.cff`, `README.md`, and `RUN_RECORD.md`.

## 1.0.0

Initial public release (DOI `10.5281/zenodo.25857427`).
