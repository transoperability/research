# Changelog

## Version 1.0.1 (December 2026)

- Tightened Abstract item (iii) from $\Theta(2^{2t}/t^{1/4}) \to \Theta(4^{2t}/\sqrt{t})$ to $\Omega(2^{2t}/t^{1/4}) \to \Omega(4^{2t}/\sqrt{t})$, explicitly noting that whether $\Omega(V_t)$ is the true order of the threshold remains open.
- Expanded the prior-literature note with a 25 December 2026 check of the companion AI-generated addendum linked from the author page of Cookson et al. (`balanced-ef1-addendum.pdf`), noting its scope on balanced 2-connected EF[1,1] and identical-valuation results.
- Added the explicit one-line bundle-recovery justification for disjointness of mixed $q$-subset collections across distinct pairs $\{i, j\}$ in the proof of Theorem 4(a).
- Added Remark 1 explaining the $1/e$ constant loss in symmetric Lopsided LLL and identifying Shearer's lemma / cluster-expansion on the line graph of $K_n$ as the natural route to sharpen the leading constant.
- Added the $0.60\times$ ratio to the $t = 1$ row of Table 2 and resolved the minor table hbox overfull (0 warnings, 0 overfull boxes).
- Kept all three verification artifacts (`verify_balanced_swapef.py`, `verify_balanced_swapef.c`, `BalancedSwapEF.lean`) byte-identical to Version 1.0.0.

## Version 1.0.0 (December 2026)

- Initial release (doi:10.5281/zenodo.25555350) proving universal $2$-agent $1$-swapEF existence for all $q \ge 1$, Johnson half-ball rigidity and equality-case closure ($n \le 5$ at $t=1, q=3$; $n \le 221$ at $t=4, q=9$), exact $J(8,4)$ certification ($n \le 4$ at $t=1, q=4$), Lopsided Lovász Local Lemma exponential existence scaling at $q = 2t + 1$, and pure-integer certified failure thresholds at $t=1, q=3$ ($n \ge 22{,}529$ elementary; $n \ge 19{,}729$ via Robbins' Stirling bound).
- Includes independent Python 3.9+ and ISO C99 pure-integer verifiers plus a companion pure-`Init` Lean 4 formalization.
