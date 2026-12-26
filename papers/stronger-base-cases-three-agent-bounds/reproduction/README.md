# Stronger Base Cases and Three-Agent Bounds for Ordinal Maximin Guarantees on Complete Graphs

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.3` (December 26, 2026)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25553996
- **Previous Versions:** v1.0.2 (`10.5281/zenodo.25621136`), v1.0.1 (`10.5281/zenodo.25555921`), v1.0.0 (`10.5281/zenodo.25553997`)

## Contents

- `ordinal_mms_complete_graphs_1.0.3.pdf` — Compiled manuscript.
- `paper/main.tex` — LaTeX source for the manuscript.
- `code/verify_k12_cover.py`, `code/verify_k12_cover.c` — Dual-mode verification of $K_4$, $K_5$ singleton refutation ($2{,}358$ nodes), $K_{12}$ four-partition cover ($11{,}880$ 4-tuples), lifted $K_{24}$ cover ($5{,}100{,}480$ 5-tuples), and dyadic comparison $m \in [9, 4096]$.
- `code/check_k12_orientation.py` — Independent exact `Fraction` orientation check on $K_{12}$ (lower-to-higher orientation: `0` disjoint 4-tuples; reversed: `177`).
- `code/verify_k5_three_agents.py`, `code/verify_k5_three_agents.c` — Verification of $\operatorname{MMSRank}(K_5, 3) \ge 5$ and finite-model enumeration gates ($K_{3,3}$ in $K_4$, $K_{3,4}$ in $K_5 - e$, collapse enumeration, singleton refutation).
- `code/verify_km_three_agents.py`, `code/verify_km_three_agents.c` — Independent finite corroboration for $\operatorname{MMSRank}(K_m, 3) \ge \lfloor 2m/3 \rfloor + 2$ ($m \ge 6$), $m^*(3) \le 6$, tight $K_6$--$K_9$ constructions, and vertex-only pigeonhole ceiling $m \in [4, 200]$.
- `code/verify_general_n_two_edge.py`, `code/verify_general_n_two_edge.c` — Dual-mode verifier for the general-$n$ two-edge flip theorem (`TOTAL_FNV1A_64=5a62bbc52aa9a1e2`, negative control exit `1`).
- `code/verify_sparse_phase_transition.py`, `code/verify_sparse_phase_transition.c` — Dual-mode verifier for the sparse-graph phase transition section (`TOTAL_FNV1A_64=281d95527055d349`; `--negative`, `--negative2`, `--negative3` exit `1`).
- `lean/CompleteGraphCover.lean`, `lean/K5ThreeAgents.lean`, `lean/KmThreeAgents.lean`, `lean/GeneralNTwoEdgeFlip.lean`, `lean/SparsePhaseTransition.lean` — Reference Lean 4 files. Note: `lean` is not installed in the build environment used for this release, so Lean proofs were not re-executed during packaging. In scope, the Lean 4 files formalize the finite gates and arithmetic steps only; they do not formalize the $K_5$ upper bound or Theorems 12--15 in full.
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproducing the Verification

```bash
python3 -I -S -B -W error code/verify_k12_cover.py
python3 -I -B -W error code/check_k12_orientation.py
python3 -I -S -B -W error code/verify_k5_three_agents.py
python3 -I -S -B -W error code/verify_km_three_agents.py
python3 -I -S -B -W error code/verify_general_n_two_edge.py
python3 -I -S -B -W error code/verify_sparse_phase_transition.py

gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_k12_cover.c -o /tmp/v12 && /tmp/v12
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_k5_three_agents.c -o /tmp/vk5 && /tmp/vk5
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_km_three_agents.c -o /tmp/vkm && /tmp/vkm
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_general_n_two_edge.c -o /tmp/vgen && /tmp/vgen
gcc -std=c99 -O3 -Wall -Wextra -Werror -pedantic code/verify_sparse_phase_transition.c -o /tmp/vsp && /tmp/vsp
```

Append `--negative` to any of the five main verifiers to confirm non-zero exit under mutated inputs (`verify_sparse_phase_transition` also accepts `--negative2` and `--negative3`). All Python and C verifiers (including `check_k12_orientation.py`) reject unknown CLI flags with non-zero exit status.

Optional undefined-behavior sanitizer check for C99 verifiers (e.g., replace `verify_k12_cover.c` with each verifier):
```bash
gcc -std=c99 -O2 -g -fsanitize=undefined -Wall -Wextra -Werror -pedantic code/verify_k12_cover.c -o /tmp/v12_ub && /tmp/v12_ub
```

## Key References

- X. Bei, H. Hummel, and W. Suksompong, *Ordinal Maximin Guarantees in Graphical Cake Cutting*, arXiv:2612.14111v1 (2026).
- E. Elkind, E. Segal-Halevi, and W. Suksompong, *Graphical Cake Cutting via Maximin Share*, Proceedings of the 30th International Joint Conference on Artificial Intelligence (IJCAI), pp. 161--167, 2021, arXiv:2105.04755.

Concept record (all versions): https://doi.org/10.5281/zenodo.25553996

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25635053
