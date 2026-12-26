# Mapping between the mathematical argument and the checks

The shear of a triple point-mass lens has three double poles and four finite zeros counted with multiplicity. The analytic winding and maximum-modulus arguments give the integer hypotheses of the signed nesting tree. `TripleLensSoundness.lean` checks the consequences of those integer hypotheses, the distinctness of the 24 listed tags, and the inclusion of the 11 labels read from Daněk–Heyrovský Figure 9. `check_tree_catalog.py` regenerates the catalog by enumerating the integer budgets.

The Python quadtree uses ordinary floating-point arithmetic for local Taylor bounds and approximate polynomial roots. It checks the listed numerical configurations and controls, with unresolved cells subject to a refinement cutoff. Validated enclosures and outward-rounded arithmetic would be needed for interval certification. Grid occurrence estimates do not exclude unsampled topologies.
