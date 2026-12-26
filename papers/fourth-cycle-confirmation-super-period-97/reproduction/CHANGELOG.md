# Changelog

## Version 1.0.2 (follow-up post-release review)

Concept DOI: `10.5281/zenodo.25535896`
Previous version (v1.0.0): `10.5281/zenodo.25535897`

1. **Definitions & search domain**: Defined `f_{d,c}(a) = W(d,a)/W(c,a)` and `g_c(a) = W(c+1,a)/W(c,a)` explicitly in Section 1 before eq. (1), and specified the search domain (`k >= 2`, `c >= k+3`) for `k*(m)`.
2. **Terminology & environment notes**: Qualified the 19/19 relation as an *observed* sign biconditional in Theorem 3 and Open Question 2, and added `"on the author's machine"` beside the v1.0.0 wall-clock timings in Section 4.
3. **CLI guard & negative controls (`verify_h141.py`)**: Added `--negative` checking 3/3 exact rejections at `(592, 1202)` (`c=1321`, `c=1328`, and `k+1=1203`, exit `2`) and unknown-argument rejection (exit `2`).
4. **Metadata**: Cleaned `pdfkeywords`; updated `CITATION.cff` (`version: "1.0.2"`, placeholder DOI `10.5281/zenodo.25616762`, `license: "CC-BY-4.0"`, omitted `date-released`); updated `README.md` and `CHANGELOG.md`.

## Version 1.0.1 (revision after post-release review of v1.0.0)

Concept DOI: `10.5281/zenodo.25535896`
Previous version (v1.0.0): `10.5281/zenodo.25535897`

All changes respond to post-release review of v1.0.0:

1. **Corollary 1 replaced by Remark 1 (`false-proof-step`)**: Removed the unproved prediction of a peak in `12--14` at `m_29=617` and replaced it with Remark 1 recording the exact continuation `m_29=616, m_30=641, m_31=665, m_32=689` (`(D_28..D_31)=(24,25,24,24)`, `L_res=(3,11,10,9)`, `L_pre=(57,59,60,60)`, sign biconditional holds on `o=28..31`). Added check 6 (`Rem1_continuation_29_to_32_sampled`) to `verify_h141.py` and verified all 4 continuation pairs live.
2. **Block-boundary wording fix (`front-overclaim-false-trough`)**: Updated the Title, Abstract, Theorem 3, Table 1 rows 27–28, Figure 1 caption, and Open Question 3 to report the block-boundary reset lengths `(4,1,2,4,6)` at `m_12, m_16, m_20, m_24, m_28` instead of calling `(1,2,4,6)` a rising trough sequence, noting that `L_res(28)=6` is not a local minimum (`L_res(29)=3`).
3. **Scope narrowing (`grid-to-all`)**: Narrowed Theorem 1, its proof, Abstract first sentence, Table 2 row 2, and `verify_h141.py` docstring/check-2 print label to the exact 57-order evaluation scope (`m=6` full `[8,16]` plus the 28 pre-jump and reset pairs at endpoints/midpoint and sampled `c`). Explicitly stated that orders between jumps, full window interiors, and maximality of `k*(m)` are not certified by this script.
4. **Metadata alignment**: Updated Page 1 author block URLs (`.com` and `.org`), added explicit Concept DOI and Previous version labels, adjusted vertical spacing above Abstract, and updated `CITATION.cff` to v1.0.1 with placeholder DOI pending deposit.
