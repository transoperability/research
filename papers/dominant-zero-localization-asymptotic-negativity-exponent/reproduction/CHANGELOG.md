# Changelog

## Version 1.0.0

- Proved in two elementary lines that $h'(u) \le -u^2/(1-u)^2 - 1/(1+u)^2 < 0$ for all $u \in (0, 1)$, establishing uniqueness of the positive real zero $u_* \in (0, 1)$ of $h(u) = -(2/u)\ln(1-u) - 1/(1-u) - u/(1+u)$.
- Certified the exact rational enclosure $u_* \in (0.6455, 0.6456)$ (with 20-digit value $u_* \approx 0.64550046706338456939$, $1/u_* \approx 1.54918555605290606340$, $h'(u_*) \approx -4.564329$).
- Verified via argument-principle winding numbers on circles $|z| = R \in \{0.64, 0.65, \dots, 0.95\}$ that $u_*$ is the unique zero of $h(z)$ in $|z| \le 0.95$ (dominant simple pole of $h'(z)/h(z)$ with residue $+1$).
- Confirmed rapid geometric convergence of exact rational coefficients $c_n$ through $n = 20$ to $c_n \sim -u_*^{-(n-1)}$, reaching ratio $0.99998259$ at $n = 20$, and strict negativity $c_n < 0$ for all $4 \le n \le 20$.
- Added exact rational verifier `verify_dominant_zero.py` (pure `fractions.Fraction` and `sys`, dual-mode deterministic, `--negative` self-test).
- Added two-panel Figure 1 (`raw/fig1_dominant_zero.png`).
