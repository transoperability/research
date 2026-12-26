# Run record - version 1.0.3

| Command | Last line |
| --- | --- |
| `python3 -I -B verification/verify_gossip_c4free.py` | PASS: verify_gossip_c4free (-O immune): 25/25 protocols PASS, 17 exact BFS optima matched, 25/25 truncation rejections + negative-control shortcut PASS. |
| `python3 -I -B verification/verify_path_propagation.py` | PASS: verify_path_propagation (5-ZERO, -O immune): BFS states checked (67,197,3856,542,1079), 0 self-knowledge/propagation violations, unique P4/P5 edge-multiplicity patterns + P6 (2,3,3,3,2) + 3 boundary/control checks PASS. |
| `drat-trim certificates/P5_d2_L9.cnf certificates/P5_d2_L9.drat` | s VERIFIED |
| `drat-trim certificates/Spider7_d2_L16.cnf certificates/Spider7_d2_L16.drat` | s VERIFIED |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25639851
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
