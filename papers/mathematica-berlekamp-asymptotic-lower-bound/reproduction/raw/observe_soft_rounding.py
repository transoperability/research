"""Numerical observations for the Gale-Berlekamp soft-rounding note (not part of the proof).
(1) psi(mu(t), sigma(t)) for several t by adaptive quadrature;
(2) Monte Carlo of the one-step soft rounding (t = 1.2618) and of one further column response on
    Sylvester-Hadamard boards, Sylvester cores of odd order, and uniformly random boards.
Run: python3 observe_soft_rounding.py  (numpy, scipy). Seeded; prints one line per item."""
import numpy as np
from math import sqrt, pi, exp
from scipy import integrate
phi = lambda z: exp(-z * z / 2) / sqrt(2 * pi)
def const(t):
    m = lambda g: max(-1.0, min(1.0, g / t))
    a = integrate.quad(lambda g: g * m(g) * phi(g), -12, 12, points=[-t, t], limit=200)[0]
    v = 1 - integrate.quad(lambda g: m(g) ** 2 * phi(g), -12, 12, points=[-t, t], limit=200)[0]
    s = sqrt(v)
    return a, s, integrate.quad(lambda g: abs(a + s * g) * phi(g), -12, 12, points=[-a / s], limit=200)[0]
for t in (0.5, 0.8, 1.0, 1.26, 1.2618, 1.5, 2.0):
    a, s, p = const(t)
    print(f"const t={t}: mu={a:.10f} sigma={s:.10f} psi={p:.10f}")
print(f"const sqrt(2/pi)={sqrt(2/pi):.10f}")
rng = np.random.default_rng(20261202); t = 1.2618
def sylv(k):
    H = np.array([[1]])
    for _ in range(k):
        H = np.block([[H, H], [H, -H]])
    return H
def mc(A, trials):
    n = A.shape[0]; one = []; two = []
    for _ in range(trials):
        x = rng.choice((-1, 1), n); m = np.clip(A.T @ x / np.sqrt(n) / t, -1, 1)
        y = np.where(rng.random(n) < (1 + m) / 2, 1, -1); Ay = A @ y
        one.append(np.abs(Ay).sum() / n ** 1.5)
        two.append(np.abs(A.T @ np.where(Ay >= 0, 1, -1)).sum() / n ** 1.5)
    return np.mean(one), np.std(one) / np.sqrt(trials), np.mean(two)
for name, A, tr in (("Sylvester 256", sylv(8), 200), ("Sylvester 1024", sylv(10), 60),
                    ("Sylvester core 255", sylv(8)[1:, 1:], 200), ("random 256", rng.choice((-1, 1), (256, 256)), 200)):
    o, se, tw = mc(A, tr)
    print(f"mc {name}: one-step {o:.4f} (se {se:.4f}) after one column response {tw:.4f}  trials={tr}")
