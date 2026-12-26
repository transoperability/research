# Changelog

## 1.0.1 (2026-12-23)

Revisions addressing five post-release review findings on version 1.0.0 (doi:10.5281/zenodo.25315009):

1. **Theorem 3(2) general-bound saturation:** Replaced the incorrect claim that general Mean--MAD and MMV bounds saturate at 1 for beta > 1 - p_1 with the correct containment/strictness proof and upper bound d/(2(1-mu)) on general mass at 1 (1/8 for Mean--MAD and 61/1033 for MMV at the witness point).
2. **Abstract threshold formula:** Corrected sigma_{crit,R,uni}^2(mu,d) from 2d(1-mu)^2/(3(1-mu-d)) to d(1-mu)^2/(3(1-mu-d)) to match eq. (5).
3. **Section 4 text and Table 1 general MMV expectile:** Corrected 302/305 to 125774/128873.
4. **Abstract and Remark (untreated range):** Restricted the three-regime statement to 3*sigma^2 >= 2d - mu(1-mu) and explicitly noted that sigma_{min,uni}^2 < sigma^2 < (2d - mu(1-mu))/3 is not treated here.
5. **Section 2 boundary condition:** Corrected the nonemptiness condition from 2d < 1-mu to 2d < 1-mu and d < mu(1-mu).

Also added the four-part Open Questions section, standardized Acknowledgments and Use of AI tools. statements, removed revision-candidate markers, and updated metadata for version 1.0.1.
