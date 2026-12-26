from itertools import product


def member(value, mask):
    return bool(mask & (1 << value))


def validated(u, mask):
    # Labels 0..2 are canonical. Labels 3..5 decode to the same abstract
    # elements and must be refused by the canonical re-encoding check.
    element = u % 3
    return u == element and member(element, mask)


def subsets(superset):
    return [candidate for candidate in range(8) if candidate & superset == candidate]


cases = domain_errors = epoch_errors = encoding_rejects = 0
for a, b in product(range(8), repeat=2):
    for later_a, later_b in product(subsets(a), subsets(b)):
        policy = {(0, 0): a, (1, 0): b, (0, 1): later_a, (1, 1): later_b}
        cache = {(d, e, u) for (d, e), mask in policy.items() for u in range(6)
                 if validated(u, mask)}
        for (d, e), mask in policy.items():
            for u in range(6):
                expected = u < 3 and bool(mask & (1 << (u % 3)))
                if ((d, e, u) in cache) != expected:
                    raise RuntimeError("full-key validation mismatch")
                if not expected:
                    domain_errors += (1 - d, e, u) in cache
                    epoch_errors += e == 1 and (d, 0, u) in cache
                    encoding_rejects += u >= 3 and member(u % 3, mask)
                cases += 1
if not domain_errors or not epoch_errors or not encoding_rejects:
    raise RuntimeError("negative controls were never reached")
print(f"VALIDATION_BOUNDARY_PASS lookups={cases} domain={domain_errors} epoch={epoch_errors} aliases={encoding_rejects}")
