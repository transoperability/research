# Version 1.0.3 (2027-01-01)

- **Section 1 $h$-range qualification (post-release review):** Restricted the statement defining $c_*^{(i)}(h)$ as the unique real root of $r_h^{(i)}(c)$ in $(h+2,\infty)$ and $c_+^{(i)}(h)$ as the least integer strictly greater than $c_*^{(i)}(h)$ to $h \ge 11$ (for $h=3..7$, $r_h^{(i)}(c)>0$ for all $c>h$; for $h=8,9,10$, there are two sign changes beyond $h+2$).
- **Section 4 Open Question 1 (post-release review):** Explicitly defined $P_i^{(h,c)}(u) := (R_i^{(h,c)}(a+1)-R_i^{(h,c)}(a)) W(c,a) W(c,a+1)$ with $a=u+3$, and restricted $h$ from $h \ge 3$ to $h \ge 11$ where $c_+^{(i)}(h)$ is uniquely defined.

# Changelog

## v1.0.2 (2027-01-01)
- Corrected reference title for Zenodo 10.5281/zenodo.25459019 to "Puiseux Expansion and Global Uniqueness for the Quartic Switching Gap".
- Added Crossref DOIs to classical references: Stanley (1989, doi:10.1111/j.1749-6632.1989.tb16434.x) and Su & Wang (2008, doi:10.37236/837).
- Added a concise unifying reason sentence at the end of the Theorem 2 proof summarizing why the entire family is strictly log-concave on Z>=3.
- Verifier verify_h127.py unchanged (22/22 checks PASSED, dual-mode byte-identical).

## v1.0.1 (2027-01-01)
- Defined r_h^(1)(c), r_h^(2)(c), c_*^(i)(h), c_+^(i)(h), unified h-ranges, proved a=2 sharpness for all k>=8, added Proposition 3 extending strict convexity and strict unimodality to Z>=2 (resolving Open Question 2), added global minimizer existence and Table 2 leading coefficient formula, and upgraded verify_h127.py to 22/22 checks with fail-closed CLI and negative controls.

## v1.0.0 (2026-12-21)
- Initial release (doi:10.5281/zenodo.25459547).
