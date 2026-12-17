"""Rational check of the continuum H2 corollary, using 3 < pi < 22/7."""
from fractions import Fraction as Q
p0,p1=Q(3),Q(22,7)
H=10000
C=Q(100,H**3)
assert max(Q(5,2),Q(9,4))*p1**2/H**3<C
k=Q(10,9)*p0**2*(1-p1**2/40)/H**3
assert k>Q(7,10**12)
assert 3*p1**2/4<8 and 4*8<6**2
assert 8+6+Q(5,7)+6*C<15
eta=Q(1,3)
A=2*(15+4*2*2**2+1)
Tstar=2*A/eta
b=min(Q(1,2),2/(32*Tstar))
t=min(Q(1,8),k*b*b/8)
gap=eta*t*k*b*b/4
assert A==96 and Tstar==576 and b>Q(1,10**4) and t>Q(8,10**21)
assert gap>Q(4,10**41)
print('rational lower estimate (hartree per molecule):',gap)
print('passes 4e-41:',float(gap))

