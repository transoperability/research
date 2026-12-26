
from fractions import Fraction as F
from itertools import combinations, product


def check(valid):
    if not valid:
        raise ValueError("exact check failed")


def xor_convolution(p, q):
    return [sum(p[a]*q[a^b] for a in range(4)) for b in range(4)]


def energy(p):
    return sum((x-F(1,4))**2 for x in p)


def spectral_bound(p):
    return max(
        abs(sum((-1)**((a & b).bit_count())*x for a,x in enumerate(p))) for b in range(1,4))


p,q,r=[list(map(F,t)) for t in (('1/2','1/4','1/8','1/8'),('3/8','1/8','1/4','1/4'),('1/2','0','1/4','1/4'))]
for f,g,h in ((p,p,p),(p,q,r),(q,r,p),(r,p,q)):
    convolved=xor_convolution(xor_convolution(f,g),h)
    l1=sum(abs(x-F(1,4)) for x in convolved)
    linf=max(abs(x-F(1,4)) for x in convolved)
    check((l1/2)**2 <= energy(f)*spectral_bound(g)**2*spectral_bound(h)**2)
    check(linf**2 <= energy(f)*energy(g)*spectral_bound(h)**2)

m,u = F(3,8),F(1,5)
c3=m*m+2*m*u+3*u*u
c2=-2*u*(m+u)**2
c1=m*m*u*u+2*m*u**3
for i in range(17):
    x=m*i/16
    residual=x**5-(c3*x**3+c2*x**2+c1*x)
    check(residual == (x-m)*(x-u)**2*(x*x+(m+2*u)*x) <= 0)
sampler=[F(1,16),F(1,4),F(3,8),F(1,4),F(1,16)]
power=lambda d: sum(x**d for x in sampler)
check(power(2)==F(35,128) and power(2)>=F(1,5))
check(power(5) <= c3*power(3)+c2/5+c1*power(1))

supports=list(combinations(range(6),3))
parities=[]
for a,b in product(supports,repeat=2):
    counts=[0]*6
    for i,j in product(a,b):
        counts[(i+j)%6]^=1
    parities.append(counts)
weights=[sum(row) for row in parities]
mean=F(sum(weights),len(weights))
variance=sum((w-mean)**2 for w in weights)/len(weights)
biases=tuple(F(sum((-1)**(row[0]+row[j]) for row in parities),len(parities)) for j in range(1,6))
check(mean==3 and variance/F(3,2)==F(24,25))
check(biases==(F(-1,25),F(7,25),F(-13,25),F(7,25),F(-1,25)))
print('RELEASE_REPLAY_PASS')
