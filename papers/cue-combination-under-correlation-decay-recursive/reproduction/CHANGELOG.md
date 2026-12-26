# Changelog

## 1.0.1 (2026-12-22)

Revision following post-release review of public version 1.0.0 (`doi:10.5281/zenodo.25522480`).

- **Reference `[4]` corrected:** Replaced the placeholder DOI in the bibliography entry for *Averaging Two Estimators Under Correlated Errors* with its published DOI `10.5281/zenodo.25522270`. Kept the placeholder DOI only on this manuscript's own version line and explicitly labelled the previous public version (`1.0.0: doi:10.5281/zenodo.25522480`).
- **Section 5 rewritten (`Known Results and Next Step`):** Removed the claim that the branching-tree BSC majority-vote threshold is open and replaced items 2–3 with the established Kesten–Stigum threshold `b(1 - 2\varepsilon)^2 = 1` (`\varepsilon_c = (1 - b^{-1/2})/2`), citing Kesten and Stigum (1966), Evans, Kenyon, Peres, and Schulman (2000), and Mossel and Peres (2003). Deleted the superseded "Decisive step" item.
- **Minor precision edits:** Clarified in the Abstract, Section 1, Section 2, and Section 5 that variance-reduction gain vanishes on the entire boundary `c >= min(a, b)` (not only at `a = b = c`), changed "a convex combination" to "some convex combination" in Section 2, and clarified in Section 5 item 3 that `b = 3` is ternary (avoiding the ties of `b = 2`) with `2^{1+3+9}` configurations at depth 2.
- **Verification unchanged:** `verify_cue_bsc.py` is unchanged from version 1.0.0 and passes identically under `python3 -I -B` and `python3 -I -B -O`.

## 1.0.0 (2026-12-22)

Initial public release (`doi:10.5281/zenodo.25522480`).
