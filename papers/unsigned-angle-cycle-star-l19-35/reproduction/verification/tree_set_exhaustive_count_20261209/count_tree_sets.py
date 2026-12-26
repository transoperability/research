# Independent recheck — h74_g10 exhaustive WITHOUT the GAR early break.
# Replays the paper's own predicate (w37_angle.Frame.angle_tree) over every 8-subset of T_G.
import os, sys, itertools, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "H74_W37_UNSIGNED_ANGLE_EXACT"))
from fractions import Fraction as F
from h74_laman import laman, P_ALL, all_angles
from w37_angle import Frame

G = laman(6)
edges = list(list(G[6].values())[10])
print("edges", edges, "deg", [sum(v in e for e in edges) for v in range(6)], flush=True)
fr = Frame(6, edges, P_ALL[:6]); TG = all_angles(6, edges)
print("|TG|", len(TG), flush=True)

# independent Kirchhoff check: tau(L(G))
def tau_line(edges, n):
    m = len(edges); A = [[0]*m for _ in range(m)]
    for k,(a,b) in enumerate(edges):
        for l,(c,d) in enumerate(edges):
            if k!=l and len({a,b}&{c,d})==1: A[k][l]=-1; A[k][k]+=1
    # cofactor
    M=[[F(A[i][j]) for j in range(1,m)] for i in range(1,m)]
    det=F(1)
    for i in range(m-1):
        p=next((r for r in range(i,m-1) if M[r][i]),None)
        if p is None: return 0
        if p!=i: M[i],M[p]=M[p],M[i]; det=-det
        det*=M[i][i]
        for r in range(i+1,m-1):
            f=M[r][i]/M[i][i]
            for c in range(i,m-1): M[r][c]-=f*M[i][c]
    return det
print("tau(L(G)) =", tau_line(edges,6), flush=True)

t0=time.time(); tree=0; gar=0; garsets=[]
for T in itertools.combinations(TG, 8):
    if fr.angle_tree(list(T)) is None: continue
    tree += 1
    v = fr.gar(list(T))["verdict"]
    if v == "GAR":
        gar += 1; garsets.append(T)
print("TREE_TOTAL", tree, "GAR_TOTAL", gar, "elapsed %.1fs" % (time.time()-t0), flush=True)
for T in garsets: print("GAR_SET", T, flush=True)
