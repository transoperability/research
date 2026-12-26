# Lean 4 Verification Scope (`lean_scope.md`)

- **File**: `CsidhVeluKernel.lean` (`Init`-only, zero `Mathlib`, zero `sorry`).
- **What IS formally proved in Lean 4**:
  - `csidh_419_params`: $4 \cdot 3 \cdot 5 \cdot 7 - 1 = 419 \equiv 3 \pmod 4$, $419 + 1 = 420$, $1728 \bmod 419 = 52$.
  - `csidh_419_cofactors`: exact divisibility of $420$ by $3, 5, 7$.
- **What is NOT formalized in Lean 4 (verified in `verify_csidh_velu_exact.py`)**:
  - Exhaustive point counting over $\mathbb{F}_{419}$, explicit Vélu odd-degree isogeny computations, CSIDH commutativity $j(E_{3\cdot 5}) = j(E_{5\cdot 3})$, and the 3 negative controls.
- **Compilation status**: Dispatched to independent (Lean 4.35.0) for `lean -DwarningAsError=true`.
