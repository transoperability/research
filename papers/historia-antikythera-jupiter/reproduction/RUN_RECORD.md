# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `historia-antikythera-jupiter-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 verification/AntikytheraJupiterUnique.lean | PASS | 0.6 s | 'jupiter_1162_1269_disjoint_mars_year_gear' depends on axioms: [propext, Quot.sound] |
| C2 verification/AntikytheraC2_kernel.lean | PASS | 4.9 s | 'AntikytheraC2.jupiter_winner_shares_at_all_common_gears' does not depend on any axioms |
| C2 verification/verify_historia_antikythera_v1.py | PASS | 0.0 s | ALL_VERIFIED tables_s5s6=17+17+14+15+19 cands_lt5000=42 unique_shared_mars=(315,344) common_gf=11 |
| tectonic main.tex | PASS |  | 0 warnings, 13 pages |
