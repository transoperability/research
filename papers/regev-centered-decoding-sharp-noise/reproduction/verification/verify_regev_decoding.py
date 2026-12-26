def center(value, q):
    return (value + q // 2) % q - q // 2


def correct(t, bit, error):
    q = 4*t+1
    return (abs(center(2*t*bit+error,q)) > t) == bool(bit)


for t in (*range(1,65), 1023):
    observed = [{e for e in range(-2*t,2*t+1) if correct(t,b,e)} for b in (0,1)]
    expected = [set(range(-t,t+1)),set(range(1-t,t+1))]
    if observed != expected:
        raise SystemExit(f"Decoding interval mismatch at t={t}")
    if observed[0] & observed[1] != set(range(1-t,t+1)):
        raise SystemExit(f"Joint interval mismatch at t={t}")
if any(not correct(1023,b,e) for b in (0,1) for e in range(-960,961)):
    raise SystemExit("Concrete 960 budget failed")
print("REGEV_DECODING_PASS q=4093 symmetric=1022 endpoints=-1022,1023")
