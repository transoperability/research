# Changelog

## Version 1.0.1 (2026-12-22)

Following post-release review, the manuscript text and tables were corrected as follows (with `verification/verify_multihub_avg_eq.py` unchanged from v1.0.0):

- **Theorem 2 scope (Abstract, Section 3, Theorem 2):** Narrowed the mutual neighbor veto statement from a universal claim about any two non-adjacent hubs sharing common neighbors to the specific clusters analyzed ($P_3+P_4$ with $p_{v_0}=p_{v_2}=p$, verified across $p \in [1,29]$, and $P_3+C_4$ with $p_{v_2}=10$), and explicitly noted that common neighbors alone do not guarantee a veto (citing $C_6$ with hubs $0,2$, which blocks with all-strict gains at $p=4$).
- **$C_8$ blocking threshold (Abstract, Theorem 2 part 2, Proof, Table 1):** Corrected the $SC(G)$ blocking threshold for $C_8$ ($p_0=p_4=p$) from $p=4$ to $p=3$ (where hub $0$ has gain $0$ and neighbors $1,7$ gain $+14$), distinguishing it from all-strict blocking at $p=4$ (minimum gain $+13/7$).
- **$P_3+C_4$ veto endpoint (Abstract, Theorem 2 part 1, Proof, Table 1):** Clarified that the neighbor veto window ends at $p_{v_0}=47$ (first block, all-strict, minimum gain $+17/12$), with $p_{v_0}=50$ (minimum gain $+83/28$) identified as a sample point.
- **Metadata & formatting:** Updated author initials in the bibliography entry, corrected $N$ ranges in Table 1 ($42\text{--}72$ for $P_3+C_4$, $14\text{--}70$ for $P_3+P_4$/$C_8$), aligned section structure with standard `Open Questions`, `Acknowledgments.`, `Use of AI tools.`, and `References`, and added `CITATION.cff`, `README.md`, and `CHANGELOG.md`.
