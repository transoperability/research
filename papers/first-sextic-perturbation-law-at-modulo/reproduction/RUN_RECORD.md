# Verification Run Record

- **Version:** 1.0.0
- **Date:** 2026-12-19
- **Status:** Archived
- **Verifier:** `verification/verify_mod3486784401_sextic.py`
- **Verifier SHA-256:** `94459f8ef752e6211ad4ce6bccb5c0f8e3023ad978be9d0474c0f4c71d57a971`
- **Stdout SHA-256:** `44037ef3c0eefa43feff92bf3892a0d6d1753873c1db82c00842d6f5a17ff50f`
- **Checks passed:** 57/57 (rc1=0, rc2=0, diff_rc=0)
- **Adversarial mutations:** 3/3 rejected with exit code 1 (`mut1_drop_sextic`, `mut2_flip_T20`, `mut3_wrong_m7_y`)
- **PDF output:** 3 pages A4 (`595.276 x 841.89 pts`), 0 overfull/underfull boxes

## Post-release review rebuild (2027-01-02)
- `paper/main.tex` SHA-256: `8baf252ed4e77d7b57c96e66b69f8f7921491a759bfbdf0286a1468dded0909c`
- `paper/main.pdf` SHA-256: `109e5cfe97913ace2ae9889d1adbc6dc10f0fe7b2891c7b5bccb6ab91a13a0a3` (148740 bytes, 4 pages A4)
- `verification/verify_mod3486784401_sextic.py` SHA-256: `94459f8ef752e6211ad4ce6bccb5c0f8e3023ad978be9d0474c0f4c71d57a971` (unchanged)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25876203
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 148740 bytes, SHA-256 109e5cfe97913ace2ae9889d1adbc6dc10f0fe7b2891c7b5bccb6ab91a13a0a3. SHA256SUMS lists the deposited bytes.
