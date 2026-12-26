from fractions import Fraction as Q
errors = [Q(1, 2)]
for _ in range(3):
    errors.append(Q(3, 5) * errors[-1] + Q(1, 25))
expected = [Q(1, 2), Q(17, 50), Q(61, 250), Q(233, 1250)]
if errors != expected or not errors[-1] < Q(1, 5) <= errors[-2]:
    raise SystemExit("Affine example or crossing index mismatch")
print("Affine example exact replay:", ", ".join(map(str, errors)))
