# Run record — version 1.0.1, 27 November 2026

Freshly unpacked archive with 42 listed files and matching SHA-256 values. The manuscript, computational evidence and verification code match the checked candidate. The remaining scientific checks retain their published evidence and scope.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| replay.py quick | PASS | 0.2 s | PASS: all possible component profiles of a 13-word local identifying code excluded. |
| replay.py anchors | PASS | 42.5 s | PASS: all possible component profiles of a 13-word local identifying code excluded. |
| replay.py lean | PASS | 8.5 s | 'CoverExtension.extension_counts' depends on axioms: [propext] |
| replay.py encoding | PASS | 0.1 s | q6_lid_k13_branchB_edge01.opb: 257 base rows and 6 symmetry rows match |
| replay.py pb | SKIPPED |  | no VeriPB on this host; OPB inputs and proofs unchanged since the VeriPB 2.3.0 PASS |

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25637464
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
