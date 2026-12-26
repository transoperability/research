"""Exact checks of the equal-width stop-loss redistribution."

"""

from fractions import Fraction


def require(condition, label):
    if not condition:
        raise ValueError(label)


def positive(value):
    return max(value, Fraction(0))


def test(number):
    h = Fraction(1,number)
    grid=[Fraction(i,2*number) for i in range(2*number+1)]
    profiles=[]
    for i in range(number):
        a=i*h
        b=a+h
        center=(a+b)/2
        values=[h*positive(center-t)
                -(positive(b-t)**2-positive(a-t)**2)/2 for t in grid]
        require(all(values[j] == 0 for j,t in enumerate(grid) if not a<t<b),
                ('support',number,i))
        require(max(map(abs,values)) == h*h/8, ('amplitude',number,i))
        require(sum(values[j]**2 for j in range(len(grid))) <= h**4/64,
                ('squared distance',number,i))
        profiles.append(values)
    for i,row in enumerate(profiles):
        for other in profiles[i+1:]:
            require(max(abs(a-b) for a,b in zip(row,other)) == h*h/8,
                    ('separation',number,i))
    require(len(profiles)*h*h/8 <= h/4, ('total amplitude',number))


for n in (2,3,4,8,16,31):
    test(n)
print('PASSIVE_PACKING_CHECK_PASS widths=6')
