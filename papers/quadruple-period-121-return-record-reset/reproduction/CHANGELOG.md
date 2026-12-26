# Changelog

## 1.0.1 (2026-12-26)
- **Verification scope & claim alignment (CRITICAL):** Narrowed claims in the abstract, Section 1, Table 1 caption, and Conjecture 4 from "contiguous window / maximum admissible gap / exact jump transition pairs" to "certified transition pairs (outer brackets, interior probes, sampled next-gap clearance)", explicitly placing interior contiguity, maximality of `k`, and intermediate orders into Conjecture 4.
- **Slope numerator statement:** Corrected Theorem 2 (removing the false claim that `gcd(orders, plateaus) = 1` forces numerator `-3`; noting `121*152 - 5*3679 = -3` here vs. `-1` on the `o <= 140` tail) and softened Open Question 2 accordingly.
- **Citations & origin definition:** Added references to the series-internal `o <= 151` predecessor, the series origin (`10.5281/zenodo.25535537`) defining `g_c` and `f_{c-k,c}`, Hausdorff (1921), and Gnedin–Pitman (2008), and cited Knuth (1997) and Graham–Knuth–Patashnik (1994) in Section 3.
- **Consistency:** Unified the manuscript title to include "Cycle-Head Trough 12" across `main.tex` (`pdftitle` and heading), `CITATION.cff`, and `README.md`; clarified `162` recorded regimes (`160` complete plateau durations `D_1..D_{160}`), defined a cycle-head trough as `D_o = 25`, and noted Block 30 closed vs. Block 31 in progress.
- **Verifier CLI guard & honest runtime note:** Added a strict `sys.argv` guard to `verify_h163.py` (exits `2` on unsupported arguments) and disclosed honestly in `main.tex` and `README.md` that a full single-core isolated run exceeds 240 s and was not re-executed to completion in v1.0.1.
- **Metadata & additions:** Added Concept DOI `10.5281/zenodo.25511740`, moved `10.5281/zenodo.25511742` to previous version (`v1.0.0`), omitted any unassigned self-DOI, added `www.transoperability.org` to Page 1, removed non-topical tokens from `pdfkeywords`, added the offset-law feedback equivalence (`+51` vs `+49`) to Theorem 3(4), added the ~13 single-core minute interior scan estimate to Open Question 3, and clarified the `o = 164` / `o = 163` condition in Open Question 2.

## 1.0.0 (2026-12-22)
- Initial release extending the transition-pair record from `m = 3568` (`o = 151`) to `m = 3810` (`o = 161`).
