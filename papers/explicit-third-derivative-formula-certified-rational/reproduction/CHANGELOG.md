# Changelog

## 1.0.1
- Following post-release review, narrowed the inflection-point statement in the Abstract and Section 4 (Discussion) to remove the unproved uniqueness claim: the 16 certified rational nodes establish a sign change of L'' from positive to negative and therefore the existence of an inflection point in m in (70, 71), while uniqueness inside (70, 71) and behaviour beyond s = 22 remain open.
- Added the explicit previous public version DOI reference (doi:10.5281/zenodo.25493266), four-part Open Questions section (Settled, Open, Decisive step, Start here), and standardized Acknowledgments and AI-use disclosure wording.
- Updated README.md to reference the final PDF filename without a release-candidate suffix and re-ran strict dual-mode verification (`-I -S -B -W error` vs `-I -S -B -O -W error`).

## 1.0.0
- Initial release.
- Derived the exact closed-form partial-derivative system for f(m, theta) = m*theta^2 + (1-theta)^m*(1+m*theta) - 1 through third order, including the logarithm-free factored forms for f_{theta theta} and f_{theta theta theta}.
- Established the triangular formulas for theta''', c''', and L''(sqrt(m)).
- Added pure standard-library rational interval verifier (fractions.Fraction, zero floats, zero asserts) certifying L''(sqrt(m)) > 0 across m in {2,4,9,16,25,34,50,65,70} and L''(sqrt(m)) < 0 across m in {71,75,100,144,225,400,484}, trapping an inflection point in m in (70, 71).
- Added 300 DPI dual-panel Figure 1 and 60-digit asymptotic cross-check table for c'''(m).
