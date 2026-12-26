# Changelog

## 1.0.1 (2026-12-22)
Following post-release review:
- Corrected the residue-class count for the septic opening `m = 7` on `0 <= k < 120` from `17/0/16` to `18/0/15` (`v_3(c_7) = 19`, total `33`) in the Abstract, Section 3, Figure 1(a) and its caption, and Open Question 2.
- Replaced the term "zero-gap mirror" / "mirror" with "empty middle class" in the title, Abstract, Section 3, and Figure 1(a) and its caption.
- Added exact comparison counts on `0 <= k < 120` for `m = 4` (`19/0/16`, total `35`) and `m = 13` (`22/0/13`, total `35`) in Section 3 and Open Question 2.
- Corrected the modulus typo in Section 1 eq. (1) from `3^{k-3}` to `3^{28}`.
- Extended `verification/verify_mod617673396283947_decic.py` from 57 to 61 checks to verify `v_3(c_7) = 19` and exact `t_m` residue-class counts for `m = 4, 7, 13`.
- Regenerated `paper/fig_mod617673396283947_decic.pdf` via `raw/make_fig1.py` with updated panel (a) counts and label.
- Updated `CITATION.cff` (`type: article`, omitted `date-released`, removed bare abbreviation from keywords) and PDF metadata keywords.
- All main results (Theorem 1, Proposition 1, Table 1, Table 2, Corollary 1, and the Wolstenholme statement) remain unchanged.

## 1.0.0 (2026-12-20)
- Initial release.
