import sys
d=int(sys.argv[1]); rows=[l.split() for f in sys.argv[2:] for l in open(f) if l.startswith('W ')]
def rem(a,m):
    dm=m.bit_length()-1
    while a and a.bit_length()-1>=dm: a^=m<<(a.bit_length()-1-dm)
    return a
irr={f for f in range(1<<d,2<<d) if all(rem(f,g) for g in range(2,1<<(d//2+1)))}
gens=[int(r[1],16) for r in rows]; nonrec=sum(int(r[2]) for r in rows)
print(f"d={d} found={len(rows)} nonrec={nonrec} irreducibles={len(irr)} gens_distinct={len(set(gens))} set_equal={set(gens)==irr}")
