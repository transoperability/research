# RUN_RECORD — 1.0.0 (2026-12-15)

- **Release Gate:** `EXTERNAL_RELEASE: HOLD`
- **Deterministic Verifier:** `python3 -I -B verification/verify_k15_split_reduction.py` and `-I -B -O` produced 0-byte diff (`VERIFICATION_OK`).
- **Deterministic PDF Build:** 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1` (`Pages: 2`, 0 warnings, 0 overfull hboxes).
- **Clean-Room Replay:** Verified in `/tmp` with `sha256sum -c SHA256SUMS`, dual-mode verifier, and `cmp -s` PDF byte-for-byte parity.
