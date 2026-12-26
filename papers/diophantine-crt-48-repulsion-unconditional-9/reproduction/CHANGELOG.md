# Changelog

## Version 1.0.5 (2026-12-26)
- **Archive & Metadata Parity:** Updated `verification/verify_diophantine_crt48_even_wall.py` docstring to Version 1.0.5; regenerated `manifest.json`, `RUN_RECORD.txt`, `README.md`, `REPRODUCE.md`, and single inner `SHA256SUMS.txt` directly from the final deterministic `pdflatex` artifacts with machine-verified byte-size and SHA-256 parity.
- **Keyword & Author URL Hygiene:** Removed house tokens from `pdfkeywords`, page-1 Keywords, and `CITATION.cff` so all three share the exact 7 topical keywords; unified author URLs across `main.tex`, `README.md`, and `CITATION.cff` to `b2agi.com`, `www.transoperability.com`, and `www.transoperability.org`; listed all superseded DOIs v1.0.4--v1.0.0 in `CITATION.cff`.
- **Definition Order & Strengthening:** Defined $\Delta_K := N_m / 2$ in Lemma 2.1 prior to first table appearance; generalized $n_0(r)$ for arbitrary $r \ge 1$ in Section 1; strengthened Theorem 2.2 to prove $8f_0(D)|_{w=0} \ge 96n^2 + 480n + 2880 > 0$ across the full range $\Delta_K \ge 22$ ($n \ge 3$); added exact verifier checks for Case 1 shifted constant terms (`673,920`, `797,472`), Case 3 $\iota = 1$ $w = 0$ slice (`27n^3 - 156n^2 + 204n + 3552`), and $m \in \{2, \dots, 500\}$ residue counts (`129, 121, 122, 127`) (93 total checks).
- **Citation & Open Questions Polish:** Added `codetables.de` provenance for Czerwinski--Pott Table 2 and Open Question (1), included $m \in \{2, \dots, 500\}$ residue counts in Open Question (2), and labeled `[jung2026shifted]` explicitly as an unpublished note.

## Version 1.0.4 (2026-12-26, doi:10.5281/zenodo.25644364)
- Corrected $m = 7$ attribution of the $[86, 72, 6]$ construction to Grauman and Sobolev (arXiv:2612.18678) and separated Czerwinski and Pott's Table 2 $82$-element Sidon set; proved rank-free Lemma 1.1; distinguished refuted vs. retracted-as-unproved cases.

## Version 1.0.3 (2026-12-26, doi:10.5281/zenodo.25643114)
- Updated Grauman and Grauman-Sobolev bibliography titles and author initials; added $m = 4$ worked example, Open Questions, and Acknowledgments.

## Version 1.0.2 (2026-12-26, doi:10.5281/zenodo.25642356)
- Initial formal retraction of the $+9$ coding bound using the explicit $192$-point Sidon set of Czerwinski and Pott; isolated the unconditional CRT-48 Lemma and conditional sieve certificates.

## Version 1.0.1 (2026-12-23, doi:10.5281/zenodo.25489198) & Version 1.0.0 (2026-12-16, doi:10.5281/zenodo.25397160)
- Original submissions claiming $n_0(2m) \le k_m + 9$ for $k_m \equiv 1, 2 \pmod 4$; formally retracted.
