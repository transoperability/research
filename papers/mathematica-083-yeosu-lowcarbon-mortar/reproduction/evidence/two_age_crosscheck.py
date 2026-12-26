from fractions import Fraction as Q
t1, t2 = 7, 28
y1, y2 = Q("34.97"), Q("62.67")
den = t2*y1-t1*y2
asymptote = y1*y2*(t2-t1)/den
half_age = t1*t2*(y2-y1)/den
def fit(t):
    return asymptote*t/(t+half_age)
if fit(7)!=y1 or fit(28)!=y2:
    raise SystemExit("Two-point interpolation mismatch")
for age,text,expected in [(3,"19.70",Q(-1183019,10072300)),(14,"43.77",Q(77037,13261))]:
    residual = fit(age)-Q(text)
    if residual!=expected:
        raise SystemExit(f"Unexpected residual at day {age}")
    print(f"day={age} exact_prediction={fit(age)} prediction_minus_table_9={residual}")
