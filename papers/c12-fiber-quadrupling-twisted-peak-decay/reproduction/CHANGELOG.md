# Changelog

## 1.0.1 (2026-12-21)
- Corrected `C_9` to `C_12` fiber-length terminology from "quadrupling" to "lengthening" / "extension" (`L_z = 9 -> 12`, factor `4/3`) per post-release review of `10.5281/zenodo.25460444`.
- Updated `pdftitle`, `pdfsubject`, title, abstract, Section 1, Section 2 heading, `thm:c12-ext`, `tab:c12-ext`, TeX/PDF/ZIP filenames, and `verify.py` module docstring.
- Replaced the asymptotic `O(L_z^{-2})` and `O(L_z^{-1})` wording in the mechanism paragraph with the exact factor `(9/12)^2 = 9/16` and measured untwisted rate `11/581 -> 11/776` (`1.89% -> 1.42%`).
- Clarified the even--odd `m` contrast wording and renamed "sharpness criteria" to "consistency checks".
- All mathematical results, 34 witnesses, and executable code in `verify.py` are unchanged from v1.0.0.
