# Changelog

## Version 1.0.1 (2026-12-26)
- Attributed the zero-repeat criterion and heaviest-first even-odd fill construction to the classical multiset rearrangement problem (GeeksforGeeks *Distinct Adjacent Element*, LeetCode 767 *Reorganize String*) and scoped the contribution to axis-notation formulation, explicit minimum-repeat formula, simultaneous-optimality corollary, and classification of the eight optimal allocations from Section 3, Table 1 of SELF-W2-P01-OQ10.
- Scoped the non-periodic vs. periodic remark to state necessity of 2*H_max <= mu for mu >= 2; sufficiency is cited as the classical circular rearrangement statement rather than proved here.
- Added Corollary 2 (Simultaneous Axis and Plaquette Optimality) with exact proof and removed the resolved Open Question 2. Added a necessary-condition lower bound inside Open Question 1.
- Scoped "linear time" claims to linear in the output length mu after sorting the axes, and noted the simple O(P * max_p h_p) round-robin loop inside the verifier.
- Scoped "decoupling" in the abstract to 2*H_max <= mu + 1 and clarified that Theorem 1 is an unweighted count problem applied to weighted allocations.
- Fixed the Case 2 overlap wording ("first 2B entries", zero repeat at the junction) and updated the `even_odd_fill_witness` docstring.
- Updated `verification/verify_self_w2_p01_oq11.py` to reject unknown CLI arguments with exit code 2, verify the simultaneous-optimality corollary via exact lexicographic DP, and add three boundary cases (`mu=1`, single-axis `B=0`, `P=1`).
- Removed house/affiliation tags from PDF metadata and printed Keywords, added `www.transoperability.org` alongside `www.transoperability.com` on page 1, and displayed Concept DOI and previous version (1.0.0) DOI without an own-version DOI line.
- Kept self-citations OQ7-OQ10 without placeholder DOIs (verified Zenodo DOIs for those companion notes were not available during this build).

## Version 1.0.0 (2026-12-19)
- Initial release (`10.5281/zenodo.25623900`).
