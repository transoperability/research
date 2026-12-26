# Changelog

## 1.0.1 (2026-12-26)

Revision addressing post-release review items from v1.0.0:

- Clarified transition-pair probe scope in the Abstract, Theorem 1, Table 1 caption, and Section 3 (explicitly separating certified jump pairs from intermediate non-jump orders in Conjecture 4).
- Added explicit definitions of `g_c(a)`, `f_{c-k,c}(a)`, and forward difference operator `Delta` before Eq. (1).
- Added citation to prior 191-transition work (`prior191`, Zenodo series `10.5281/zenodo.24763403`) and in-text citations to `knuth1997` and `graham1994`.
- Clarified Theorem 2 `L_res` indexing convention for Blocks 37–39 (opening jump through closing trough, matching Theorem 3).
- Updated `verify_h167.py` with `enclosure_128_hits`, `fallback_hits`, and `bs_hits` counters, `--quick` mode (`o = 192..201` + `m = 6` + Checks 3–5), `--negative` mode (`o = 200` shifted window, exit `1`), and strict CLI argument validation (exit `2`).
- Separated v1.0.1 `--quick` dual-mode stdout SHA-256 (`61bc32b79e1956a5d46a0937a7572bdf749d294112a77faa8e953d2de0316065`) from the v1.0.0 full-mode stdout SHA-256 (`df038dcbeca0b91288f8b3c466c07ddbfcd6d13525a0a6ebdf334197213fee2c`).
- Updated Page 1 author metadata (added `https://www.transoperability.org/`, clean Version 1.0.1 date, Concept DOI `10.5281/zenodo.25513850`), cleaned `pdfkeywords`, and updated `CITATION.cff` license to `CC-BY-4.0`.
