# Mapping: `AntikytheraJupiterUnique.lean` <-> Freeth et al. (2021) Supplementary S3/S4 (`HISTORIA`)

STATUS: COMPLETE

## Source Definitions (Primary Texts: `PMC7955085_main.txt` + `PMC7955085_supp.txt`)
- **Tony Freeth et al. (2021), *A Model of the Cosmos in the ancient Greek Antikythera Mechanism*, *Scientific Reports* 11:5821 (`PMC7955085`, `MOESM4_ESM.pdf` Supplementary Discussion S3 pp. 14–23 & Tables S5–S6):**
  - Epicyclic 4-gear train equation for period relation $(\Pi, Y)$ ($\Pi$ synodic cycles in $Y$ years): $\frac{g_f \cdot g_s}{g_1 \cdot g_2} = \frac{\Pi}{Y}$, i.e., $g_f \cdot g_s \cdot Y = \Pi \cdot g_1 \cdot g_2$, where every gear tooth count satisfies $0 < g < 100$ (physical limit `< 100` teeth from periphery $65.0\text{ mm}$ minus output tube $8.8\text{ mm}$ at $0.5\text{ mm}$ module, `L907–913`).
  - Saturn FCI fixed inscription `(427, 442)` and Mars `(133, 284)` share a common fixed prime `7` (`gcd(427, 133) = 7`), forcing shared fixed gear `g_f` for Mars, Jupiter, and Saturn (`L1065–1077`), plus Mars's second-stage year gear (`64` in Freeth's `g_f = 56` layout, `L1085`, `L2315`).
  - Freeth left `(1162, 1269)` dismissed qualitatively at `g_f = 56` as *"theoretically possible... very unlikely"* (`L1081–1094`) and `(847, 925)` dismissed via `g_f = 77` prose (`L1074–1080`).

## Formal Symbol Mapping (`scratch/AntikytheraJupiterUnique.lean`)
1. `superior_inferior_gcd_anchors`:
   - Certifies `Nat.gcd 427 133 = 7` (Saturn–Mars–Jupiter fixed prime) and `Nat.gcd 289 1513 = 17` (Venus–Mercury fixed prime).
2. `jupiter_847_925_saturn_impossible`:
   - Variables `gf, gs, g1, g2, sgs, sg1, sg2` (`0 < g < 100`) satisfy `gf * gs * 925 = 847 * g1 * g2` and `gf * sgs * 442 = 427 * sg1 * sg2`; derives `False` universally across all `gf < 100`.
3. `jupiter_1162_1269_disjoint_mars_year_gear`:
   - Variables `gf, gs, g1, g2, mgs, mg1, mg2` (`0 < g < 100`) satisfy `gf * gs * 1269 = 1162 * g1 * g2` and `gf * mgs * 284 = 133 * mg1 * mg2`; proves `g1 ≠ mg1 ∧ g1 ≠ mg2 ∧ g2 ≠ mg1 ∧ g2 ≠ mg2` across **every** `gf ∈ [1..99]` (turning Freeth's qualitative *"very unlikely"* at `gf=56` into an unconditional Diophantine theorem).
4. `freeth_315_344_witness_gf56`:
   - Certifies the simultaneous `gf = 56`, shared `64`-tooth year-gear realization of Jupiter `(315, 344)`, Mars `(133, 284)`, and Saturn `(427, 442)`.

## Kernel Formalization Mapping for `C2` (`verification/AntikytheraC2_kernel.lean`)
- `primes_below_100_checked`, `mercury_table_checked`, `venus_table_checked`, `mars_table_checked`, `jupiter_table_checked`, `saturn_table_checked`: exhaustive `< 1600`, `|eps_y| < 0.01`, primes `< 100` enumeration (17, 17, 14, 15, 19).
- `common_fixed_gears_checked`, `mars_year_gear_sets_checked`: all 11 common Saturn–Mars fixed gears in `12..99` and Mars second-stage year gears.
- `jupiter_candidate_list_checked`, `other_jupiter_candidates_excluded`, `jupiter_winner_shares_at_all_common_gears`: all 42 coprime Jupiter candidates `< 5000` and uniqueness of `(315, 344)` across all 11 common fixed gears (`[]` zero axioms).
