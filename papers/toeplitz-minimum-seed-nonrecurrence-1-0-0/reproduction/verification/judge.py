import sys, subprocess
def rem(a,m):
    dm=m.bit_length()-1
    while a and a.bit_length()-1>=dm: a^=m<<(a.bit_length()-1-dm)
    return a
def min_factor_deg(f):
    d=f.bit_length()-1
    for k in range(1,d//2+1):
        for g in range(1<<k,2<<k):
            if rem(f,g)==0: return k
    return d
def predicted(d0,h): return {f for f in range(1<<d0,2<<d0) if min_factor_deg(f)>=h}
bad=0
checked = 0
for line in sys.stdin:
    checked += 1
    n,m=map(int,line.split()); d0,h=max(n,m),min(n,m)
    out=subprocess.run(['./rect',str(n),str(m)],capture_output=True,text=True,check=True).stdout.split('\n')
    rows=[l.split() for l in out if l.startswith('W ')]
    gens=[int(r[1],16) for r in rows]; nonrec=sum(int(r[2]) for r in rows)
    P=predicted(d0,h); ok= nonrec==0 and len(gens)==len(set(gens)) and set(gens)==P
    bad+= not ok
    print(f"n={n} m={m} d0={d0} h={h} found={len(rows)} nonrec={nonrec} predicted={len(P)} {'PASS' if ok else 'FAIL'}",flush=True)
print("ALL PASS" if bad==0 else f"FAILED {bad}")
if checked == 0:
    sys.exit("No comparison cases supplied on standard input")
sys.exit(1 if bad else 0)
