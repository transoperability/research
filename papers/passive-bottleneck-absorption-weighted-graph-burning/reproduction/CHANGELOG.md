# Changelog

## 1.0.0 (2026-12-26)
- Revised Theorem 1 hypothesis to define $R_{\mathrm{p}}$ as any number of rounds in which the path components can be burned ($R_{\mathrm{p}} := 0$ if $c_{\mathrm{p}} = 0$), making the proof self-contained.
- Replaced the final sentence of Corollary 2's proof with a direct contradiction establishing $b_w(G) \ge k + W'$.
- Added References section citing Abdoli Masinan et al. (arXiv:2612.02839, 2026) and Jung (doi:10.5281/zenodo.25064290, 2026), and updated Attribution in Abstract and Introduction.
- Updated Acknowledgments section with standard AI-tool disclosure sentence.
- Made `verification/verify.py` strictly read-only by removing `os` and `json` imports and all file writes (`ast=(0, 0, 0, 0, 0, 0, 0)`).

## 1.0.0 (2026-12-16)
- Initial draft proving Theorem 1 and Corollary 2 with pure-integer verifier (15 checks).
