# Changelog

## 1.0.1 (2026-12-26)

Revision addressing post-release review items from v1.0.0:

- Narrowed certification-scope claims across the Abstract, Section 1, Theorem 1, Table 1 caption, and Section 3 to probe certification (outer positive brackets, interior probes, sampled next-gap clearance); separated window contiguity and gap maximality as Conjecture 5 (`conj:window`) alongside intermediate non-jump orders (`conj:inter`), and scoped all width/whiplash maxima to `o <= 141`.
- Fixed the Theorem 3.2 `+16` whiplash enumeration to include all four occurrences (`o = 81, 86, 122, 127`).
- Added explicit definitions of `g_c(a)`, `f_{c-k,c}(a)`, `Delta`, and `k*(m,c)` in Section 1; added in-text citations to `graham1994`, `knuth1997`, the 131-transition predecessor (`prior131`, series concept DOI `10.5281/zenodo.24763403`), and follow-on notes (`10.5281/zenodo.25536692`, `10.5281/zenodo.25547288`).
- Corrected README page count (`4-page A4 manuscript`), explained the `142`-regime / `140`-duration count, added head widths for Blocks 15 (`8`), 21 (`10`), and 26 (`11`), explained the `o = 9` feedback boundary, and noted `247/121 = (2*121+5)/121`.
- Hardened `verify_h161.py` with `--quick` (`o = 132..141` + `m = 6` + Checks 3–5), `--negative` (`o = 138` shifted window, exit `1`), and strict CLI validation (exit `2`).
- Updated Page 1 author metadata (`.org` added, `Version 1.0.1 · December 26, 2026`, Concept DOI `10.5281/zenodo.25512181`, previous v1.0.0 `doi:10.5281/zenodo.25512182`), cleaned `pdfkeywords`, and updated `CITATION.cff`.
