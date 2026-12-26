"""Independently check the known VT_0(12) lower bound."""
def deletion_shadow(x):
    return {x[:i] + x[i+1:] for i in range(len(x))}
code = []
for w in range(4096):
    x = f"{w:012b}"
    if sum(i for i, bit in enumerate(x, 1) if bit == "1") % 13 == 0:
        code.append(x)
assert len(code) == 316
seen = set()
for x in code:
    d = deletion_shadow(x)
    assert seen.isdisjoint(d)
    seen.update(d)
assert len(seen) == 2048
print(f"VT_0(12) PASS: {len(code)} codewords, {len(seen)} distinct covered deletion outputs")
