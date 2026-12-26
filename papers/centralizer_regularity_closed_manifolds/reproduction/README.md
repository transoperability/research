# Centralizer Regularity on Closed Manifolds

Henry Chan Jung · B2AGI · TRANSOPERABILITY

Build the manuscript with Tectonic: tectonic paper.tex

Verify this archive: shasum -a 256 -c SHA256SUMS

Run the finite defect-orbit checks: python3 -I -B -O verify_marked_orbits.py

In a Lean 4.35.0 project with Mathlib, run:
lake env lean /path/to/MarkerTranslation.lean

The Lean proof concerns translation of finite nonempty sets of integer times.
The graph-limit characterization and the geometric construction are hand proofs.
The numerical replay checks defect-orbit cardinalities and signed
symmetric differences. The geometric construction and the graph-limit
characterization are proved in the paper.

Version 1.1.1: adds the bibliography entry for the source of Question 5.4 (Nariman and Yazdi, arXiv:2503.18274v2, §5.3). Results unchanged.
