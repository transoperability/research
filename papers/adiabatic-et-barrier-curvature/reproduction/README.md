# Exact Barrier-Curvature Impossibility, Astroid Spinodal Crossover, and Pythagorean Rational Parametrization of Adiabatic Two-Level Electron Transfer

Exact rational (`fractions.Fraction`) verification package accompanying the manuscript *"Exact Barrier--Curvature Impossibility, Astroid Spinodal Crossover, and Pythagorean Rational Parametrization of Adiabatic Two-Level Electron Transfer"*.

## Contents

- `verify_adiabatic_et.py`: Self-contained exact rational verification script checking:
  1. Barrier-curvature impossibility ratio $R(h) = \lambda_{\mathrm{curv}} / \lambda_{\mathrm{bar}} = (1+h)^2/(1+h+h^2)$, exact identities $R - 1 = h/(1+h+h^2)$ and $4/3 - R = (1-h)^2/[3(1+h+h^2)]$, strict bounds $1 < R(h) < 4/3$, and boundary approach orders ($O(h)$ as $h \to 0^+$, $O((1-h)^2)$ as $h \to 1^-$).
  2. Astroid spinodal $|\varepsilon_c(h)|^{2/3} + h^{2/3} = 1$ crossover against $(1-h)^2$ at $h = 27/125, 64/125, 729/1000$.
  3. Pythagorean rational asymmetric witness at $(h, \varepsilon) = (44/65, 4/39)$ yielding $\Delta G^\ddagger/\lambda = 3773/50700$ vs.\ effective-Marcus $6880129/67076100$.
  4. Envelope transfer coefficient $\alpha(\Delta E) = 77/130 \in (0, 1)$ and strict convexity at the asymmetric witness.
- `expected.txt`: Expected stdout from `verify_adiabatic_et.py`.
- `paper/main.tex`: LaTeX manuscript source.
- `paper/main.pdf`: Compiled PDF manuscript.
- `SHA256SUMS`: SHA-256 checksums for all files except the manifest itself.

## Verification

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_adiabatic_et.py | diff -u expected.txt -
python3 -I -B -O verify_adiabatic_et.py | diff -u expected.txt -
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25188551
