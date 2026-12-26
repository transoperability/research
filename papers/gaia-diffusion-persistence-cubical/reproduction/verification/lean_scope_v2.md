# LEAN SCOPE — GAIA_DIFFUSION_PERSISTENCE_CUBICAL (v2)

STATUS: COMPLETE

- Toolchain: Lean v4.35.0 (`Init`-only, `-DwarningAsError=true`, `0 sorryAx`)
- All 8 Named Declarations & Axiom Reports Verified:
  1. `CubicalDiffusion.mixed_mode_four_strict_extrema` (`[propext, Quot.sound]`)
  2. `CubicalDiffusion.degenerate_twin_corner_vanish` (`[propext, Quot.sound]`)
  3. `CubicalDiffusion.tensor_eigen_identity` (`[propext]`)
  4. `CubicalDiffusion.degenerate_even_even_twin_mode` (`[propext, Classical.choice, Quot.sound]`)
  5. `CubicalDiffusion.degenerate_3m_2k_twin_mode` (`[propext, Classical.choice, Quot.sound]`)
  6. `CubicalDiffusion.width_three_interior_peak_exists` (`[propext, Quot.sound]`)
  7. `CubicalDiffusion.width_two_always_unimodal` (`[propext, Quot.sound]`)
  8. `CubicalDiffusion.freudenthal_3x2_obstruction` (`no axioms`)
