# Changelog

## 1.0.3 (2026-12-26)
Delta revision of v1.0.2 (`10.5281/zenodo.25629368`, Concept DOI `10.5281/zenodo.25526355`):
- **Must-Fix 1 (Header & pdfkeywords consistency):** Confirmed both `www.transoperability.com` and `www.transoperability.org` appear on page 1 (`December 26, 2026 · Version 1.0.3`), added `pdfauthor={Henry Chan Jung}`, kept `pdfkeywords` strictly topical (no brand/framework terms), and updated previous version DOI to `10.5281/zenodo.25629368`.
- **Must-Fix 2 (Abstract strict tree boundary):** Updated the Abstract strict-majority tree formula to hold for all finite trees (explicitly noting that the formula holds verbatim for `n <= 2`, while full takeover iff `K_{1,n-1}` hub applies for `n >= 3`).
- **Recommended 1 (Literature):** Added Berger (1999, `arXiv:math/9911125`) and Balogh–Bollobás–Morris (2007, `arXiv:math/0702373`) citations to the Introduction and bibliography.
- **Recommended 2 (Verifier coverage):** Added exact enumerations for `n=1,2` trees, the triangular prism (`6/15` pairs), `Q_3` (`0/28` pairs, `32/56` triples), `Q_4` (`0/120` pairs, `144/560` triples), and the `K_{1,3}` two-leaf weak pincer (`(4,2)`) directly into `verify_majority_cascades.py`.
- **Recommended 3 (Wording & Table):** Qualified the Introduction ring failure to strict majority, and updated the final regular-graph row of Table `tab:summary` from `1/n` to `1 (each)`.
- **Upgrades (Gifts 1 & 2):** Added verified `Q_4` weak min monopoly (`3`, `144/560`, e.g., `{0,3,12}` in `4` steps) and `K_{1,3}` two-leaf pincer counterexample to Section 7(4).

## 1.0.2 (2026-12-25)
- Closed edge cases for finite trees (`n <= 2`) and disconnected `2`-regular graphs under weak majority, recorded the `d(v)=0` isolated-vertex convention, corrected Ledyard (1995) DOI to `10.1515/9780691213255-004`, narrowed Abstract verification coverage wording, added Ohtsuki pair-approximation caveat, and tightened the proof of Theorem 1(2).

## 1.0.1 (2026-12-25)
- Clarified update-rule scope of Ohtsuki et al. (2006), closed `d=0,1` cases, added `Q_3` vs. triangular prism contrast in Section 7, and hardened CLI argument parsing in `verify_majority_cascades.py`.

## 1.0.0 (2026-12-22)
- Initial release (`doi:10.5281/zenodo.25526356`).
