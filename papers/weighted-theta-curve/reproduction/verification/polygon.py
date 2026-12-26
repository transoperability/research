"""Exact planar checks only. The analytic argument supplies attainability."""
from fractions import Fraction as F
from itertools import combinations
constraints=[(-1,0,0),(0,-1,0),(3,0,7),(2,1,5),(1,1,4)]
U=(F(7,3),F(1,3))
V=(1,3)
W=(0,4)
vertices=set()
for (a,b,c),(d,e,f) in combinations(constraints,2):
    det=a*e-d*b
    if not det:continue
    x,y=F(c*e-f*b,det),F(a*f-d*c,det)
    if all(h*x+k*y<=z for h,k,z in constraints):vertices.add((x,y))
if vertices!={(0,0),(F(7,3),0),U,V,W}:raise ArithmeticError(vertices)
for weight,face in [(0,{(F(7,3),0),U}),(F(1,4),{U}),(F(1,2),{U,V}),(F(3,4),{V}),(1,{V,W}),(2,{W})]:
    best=max(a+weight*b for a,b in vertices)
    actual={(a,b) for a,b in vertices if a+weight*b==best}
    if actual!=face:raise ArithmeticError(actual)
print("PASS 5 vertices, 6 supporting directions")
