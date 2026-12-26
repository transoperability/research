# Changelog

## 1.0.1 (2026-12-20)
- Released as 1.0.1: version 1.0.0 was already published (10.5281/zenodo.25431714); this is candidate 1.0.0-rc2 under the next version number.
- Initial release establishing closed-form rational phase boundaries `v_low = d - sM` and `v_high = M^2 d / (2M - d)` for asymmetric bounded fourth central moments with fixed mean absolute deviation and variance.
- Proved four exact linear factorizations showing `v_low < v_high < d/2`, regime (B) empty for `d <= s`, and regime (B) non-empty iff `s < d < 2sM`.
- Added O(1) cubic-free regime dispatcher and pure-rational verifier (`99/99` factorizations, `1,881/1,881` interior grid points).
