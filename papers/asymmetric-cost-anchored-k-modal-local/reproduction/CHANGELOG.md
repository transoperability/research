# Changelog

## 1.0.2 (2026-12-24)

Revisions addressing post-release review:

- **Proof of Theorem 2(3) (Fibonacci recovery):** Added a self-contained upper- and lower-bound induction proof yielding $M_{1,1}(B)=F_{B+3}-1$ and $L_{1,1}(B)=R_{1,1}(B)=F_{B+2}$ (matching the baseline).
- **Proof of Theorem 1 (downward closure):** Replaced the pruning sentence with an explicit induction on $B$ directly from the arm-transfer recurrence (handling $\ell'=1$, $k\le\ell'-1$, and $k\ge\ell'$).
- **Model scope, Kiefer offset, and prior literature:** Clarified that Theorem 3 holds for any function satisfying the sentinel inequalities (with the $k$-modal baseline as the motivating case), explained the index offset from Kiefer's $F_{B+2}-1$ due to the pre-evaluated anchor, and added Efraimidis (2010) and Altenkamp--Mehlhorn (1980) to distinguish directional anchored minimax costs from outcome-dependent and letter-cost models.
- **Proof details and example placement:** Added the $(2,1)\in S_{a,b}(a)$ justification in Theorem 2(2), explicit downward-closure references in Theorem 2(3), the $r\ge 2\Rightarrow B\ge b$ lemma before $B=b$ strictness, and the $B=b=2$ example $M_{1,2}(2)=3<4$ alongside $M_{1,2}(6)=14<16$.
- **Table 1, Section 3, and verifier comments:** Renamed the $N=10$ witness label to "4 local minima" (positions 2, 5, 7, 9), clarified that `T1` and `T2` count $(a,b,B)$ triples plus the $B=6$ witness, printed the exact success token `ASYMMETRIC_COST_BRACKETING_PASS total=85 T1=36 T2=45 T3=2 boundary=2`, noted that the script ignores CLI arguments, and fixed two stale comments in `verify_asymmetric_cost_bracketing_20261215.py`.
- **Front matter and metadata:** Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1, aligned `CITATION.cff` (`license`, `doi` placeholder, keywords), and replaced non-topic PDF/manuscript keywords with topic-only keywords.

## 1.0.1 (2026-12-23)

- Fixed Theorem 3 witness probe, Theorem 2(2) least-budget argument, and Theorem 2(3) $B=b$ strictness wording (`10.5281/zenodo.25548115`).

## 1.0.0 (2026-12-15)

- Initial release (`10.5281/zenodo.25314011`).
