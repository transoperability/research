# Claim and reproduction map

- The general lower bound is proved in the article and in `certificates/wdn_theorem_proof.md`.
- `witnesses/witnesses_wdn.json` contains the archived adjacency lists, relaxed-model placement data and Hanoi LRAT traces. The frozen graph inputs distinguish the AnyTown base and Exeter snapshots.
- `witnesses/verify_wdn_20261201.py` checks the directed five-state calibration from Eq. (14) of van Gemert et al. arXiv:2412.09965v1, the incidence ranks or connectivity of all six inputs, and the archived relaxed placings and their failures in the full rule. It reconstructs and verifies the Hanoi CNF refutations for at most three measurements.
- Deleting question-mark arcs preserves existing legal forces along star arcs. Thus unsatisfiability of the relaxed model certifies exclusion of the corresponding full-model placements, whereas a relaxed feasible placement need not carry over.
- The solver bounds shown for larger graphs refer to the archived relaxed encoding. The published spanning-tree counts are from Table I of van Gemert et al. arXiv:2508.13604v2 and should be read with each snapshot's graph size.
