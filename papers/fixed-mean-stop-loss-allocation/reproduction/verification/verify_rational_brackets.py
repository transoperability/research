"""Independent rational logarithm brackets and cell-mass counterexamples."""

from fractions import Fraction as F


def require(condition, case):
    if not condition:
        raise ValueError(case)


def log_near_one(value):
    u=(value-1)/(value+1)
    lo=sum(2*u**(2*j+1)/(2*j+1) for j in range(16))
    return lo, lo+2*u**33/(33*(1-u*u))


def log_one_plus(t):
    value=1+t
    exponent=0
    while value>=2:
        value/=2
        exponent+=1
    a,b=log_near_one(value)
    c,d=log_near_one(F(2))
    return a+exponent*c,b+exponent*d


rows=[('1/9','9805859/500000','19636109/1000000','0.12258914','0.12266634'),
      ('1/5','6760889/1000000','676089/100000','0.17822508','0.17822510'),
      ('1/4','205783/50000','4115661/1000000','0.20117130','0.20117134'),
      ('1/3','5678/3125','1816961/1000000','0.22880362','0.22880364')]
for m,a,b,lower,upper in (map(F,row) for row in rows):
    ya=log_one_plus(a)[0]
    yb=log_one_plus(b)[1]
    require(((1+a)*ya-a)/a**2>m>((1+b)*yb-b)/b**2,('mean',m))
    low=(1+b)*(log_one_plus(b)[0]/b)**2/4
    high=(1+a)*(log_one_plus(a)[1]/a)**2/4
    require(lower<low<=high<upper,('constant',m))

for n in (3,4,8):
    h,mass=F(1),F(1,2)
    a,b=h/n,2*h/n
    mid=(a+b)/2
    for j in range(n+1):
        strike=F(j,n)
        require(mass*max(mid-strike,0)==mass/2*(max(a-strike,0)+max(b-strike,0)),
                ('equal queries',n,j))
    half_gap=mass*(b-mid)/4
    require(half_gap==mass*h/(8*n)>mass*h/(4*n*n),('radius',n))

print('VERIFIED_WEIGHTED_BRACKETS_AND_MASS_COUNTEREXAMPLE')
