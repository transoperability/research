# Changelog

## 1.0.0 (2026-12-20)
- Lifted exact tetradecic closure from $3^{45}$ to $3^{46} = 8,862,938,119,652,501,095,929$ ($\mathrm{MOD}_D = 3^{43}$).
- Certified zero-activation first gap level ($v_3(C_{14}) = 2 \implies v_3(c_{15}) = 44 > 43$).
- Upgraded $Q$-polynomial to mod $81$: filled unique missing shift $s=52$ ($54$) and extended to $s=59$ ($27$), giving 32/32 contiguous support on $[28,59]$.
- Certified 0/120 tetradecic mismatches and 90/120 tridecic-only mismatches (exact 30/30/30 mod-3 balance).
- Certified base block $m=122$ and 16th twin repunit tower height $h=46$ at $m=33$ ($y_1=y_2=1\cdot 3^{45}$).
- Pure stdlib verifier passes 82/82 checks identically in `-I -B` and `-I -B -O` modes; 3/3 mutations rejected.
