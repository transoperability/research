# Mapping: Lean 4 <-> Python Verifier <-> Mathematical Theorem (SMALE6_NO5_NO80)

STATUS: COMPLETE


1. **`triangle_step1_elim_w`** (`Smale6TriangleCongruence.lean`)
   - Corresponds to eliminating `w_12, w_13, w_23` from `q_{ij}^2 z_{ij} w_{ij} = 1` and `z_23 = z_13 - z_12, w_23 = w_13 - w_12` (giving `q23^2 * (z13 - z12) * (q12^2 z12 - q13^2 z13) = q12^2 q13^2 z12 z13`).
   - Verified identically in `verify_smale6_no5_no80.py:check_step_equations_at_sample`.

2. **`triangle_step2_elim_q23`** (`Smale6TriangleCongruence.lean`)
   - Corresponds to cubing Step 1 and substituting force row 2 (`m_C (z_{13}-z_{12}) q_{23}^3 = m_A z_{12} q_{12}^3`) on `z_{23} != 0`, eliminating `q_{23}` to `E_2(u, v) = 0`.

3. **`circulant3_norm`** (`Smale6TriangleCongruence.lean`) + **`check_step_equations_at_sample`** (`verify_smale6_no5_no80.py`)
   - Eliminates `u = q_{12}` via the 3x3 circulant norm modulo `E_1 = m_B z_{12} u^3 + m_C z_{13} v^3 = 0`, producing the 30-term homogenized degree-6 polynomial `pHom(m_A, m_B, m_C, z_{13}, z_{12}) = 0`.

4. **`congruence_ratio_neg` / `congruence_ratio_pos` / `pHom_transfer_pos` / `pHom_transfer_neg`** (`Smale6TriangleCongruence.lean`)
   - Encodes the `O(epsilon)`-ratio transfer across the 3 vertex-disjoint `o(epsilon)` (`level <= 2`) bridge pairs for:
     - **NO. 80** (`1/1` Type-2 branch, `coord = z`, bridges `(1,6), (2,5), (3,4)`, sign `-1`),
     - **NO. 5** (`1/1` Type-2 branch, `coord = w`, bridges `(1,4), (2,5), (3,6)`, sign `+1`),
     - **NO. 79 branch 0** (`1/2` Type-2 branches, `coord = z`, bridges `(1,4), (2,6), (3,5)`, sign `+1`).
   - Independently verified against the pinned Type-1 matrices and complete Algorithm 2 Type-2 order bitmasks in `verify_smale6_no5_no80.py:check_congruence_branch`.

5. **`sylvester12_row_annihilates`** (`Smale6TriangleCongruence.lean`) + **`sylvester12_det`** (`verify_smale6_no5_no80.py`)
   - Proves that any common homogenized root `(z13, z12)` of `P_1` and `P_2` annihilates all 12 rows of the 12x12 Sylvester matrix.
   - `verify_smale6_no5_no80.py` computes the exact integer Bareiss determinant across 3 `POSITIVE_CONTROL` (`det = 0`) and 6 `NEGATIVE_CONTROL` (`det != 0`) mass tuples plus 4 adversarial mutation checks (`tamper=4/4`).
