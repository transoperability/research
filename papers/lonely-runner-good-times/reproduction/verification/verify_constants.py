"""Finite exact comparison for the endpoint sign and constant ratio."""

checked = 0
for dimension in range(2, 101):
    for support in range(2, dimension + 1, 2):
        endpoint = dimension**2 + (2 * support - dimension) * (dimension + 1)
        if endpoint != 2 * support * (dimension + 1) - dimension or endpoint < dimension + 2:
            raise SystemExit(f"endpoint mismatch: {dimension}, {support}")
        checked += 1

if not 375**2 > 2 * 256**2 or 362**2 > 2 * 256**2:
    raise SystemExit("constant comparison or negative control failed")

print(f"RUNNER_CONSTANTS_PASS endpoints={checked} negctrl=1")
