from itertools import combinations_with_replacement as choose
from fractions import Fraction as Q
R=range(4)
def powers(H):
 out=[[[int(i==j) for j in R] for i in R]]
 for _ in range(10):
  out.append([[sum(out[-1][i][k]*H[k][j] for k in R) for j in R] for i in R])
 return out
A=[[1,2],[2,1]]
P=powers([[3*A[i//2][j//2]*A[i%2][j%2] for j in R] for i in R])
M=powers([[9,6,6,6],[6,1,10,10],[6,10,1,10],[6,10,10,1]])
def theta(P,a,b,c):
 return sum(P[a][i][j]*P[b][i][j]*P[c][i][j] for i in R for j in R)
def pair(P,a,b,c):
 return sum(P[a][i][i]*P[b][j][j]*P[c][i][j] for i in R for j in R)
def h(i):return 3**i-(-9)**i
nt=np=0
for a,b,c in choose(range(1,11),3):
 if b==1:continue
 D=theta(M,a,b,c)-theta(P,a,b,c)
 E=Q(h(a)*h(b)*h(c),3)*(1+sum(Q((-9)**j,h(j)) for j in [a,b,c]))
 if D!=E or D*(-1)**(a+b+c)<=0:raise ArithmeticError()
 nt+=1
for a,b in choose(range(3,11),2):
 for c in range(11):
  D=pair(M,a,b,c)-pair(P,a,b,c)
  if 3*D!=h(a)*h(b)*3**c or D*(-1)**(a+b)<=0:raise ArithmeticError()
  np+=1
print(nt,np,theta(M,1,2,2)-theta(P,1,2,2),pair(M,3,3,0)-pair(P,3,3,0))
