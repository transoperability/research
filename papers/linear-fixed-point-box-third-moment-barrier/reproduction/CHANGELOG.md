# Changelog

## Version 1.0.2 (December 2026)

- **Self-contained moment derivation**: Added a concise 5-line derivation of the Pless power-moment identities (2)--(4) in Section 1, removing any external dependency on unpublished notes.
- **Boundary tightening ($n \ge 2^{r-1}+w-1$)**: Added a self-contained proof in Section 2 covering both $n \ge 2^{r-1}+w$ ($A_w = 0$) and the tight boundary $n = 2^{r-1}+w-1$, noting the $(r,n,w)=(3,6,3)$ example ($A_3=4<6$) and proving $A_w \le 2^{r-1} < n$ generally and $A_w \le 1$ when $w < 2^{r-2}$.
- **Standalone Open Questions**: Separated open problems into a dedicated Section 5 (*Open Questions*) covering higher-moment generalizations, non-binary extensions, and sharpest analytic exclusions beyond $[14,7,\ge 3]$.
- **Literature & DOI hygiene**: Added classical references (Pless 1963; MacWilliams--Sloane 1977) and verified Zenodo concept DOIs for companion papers (`10.5281/zenodo.25310846`, `10.5281/zenodo.25421618`).
- **Editorial & metadata polish**: Standardized front-matter version/date/DOI block, house `Use of AI Tools` disclosure, clean `Acknowledgments`, and reproducible `SHA256SUMS.txt` packaging.
- **Verifier**: `verify_box_third_moment.py` remains byte-identical to Version 1.0.1 (`ALL_CHECKS_PASSED`, dual-mode identical, negative-control 3/3 traps detected).

## Version 1.0.1 (December 2026)

- Published Zenodo record `10.5281/zenodo.25547970` (previous version).

## Version 1.0.0 (December 2026)

- Initial release (`10.5281/zenodo.25314023`, concept DOI `10.5281/zenodo.25314022`).
