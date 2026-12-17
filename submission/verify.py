"""Independent finite-box checks for PC-7779. Run in this directory."""
from pathlib import Path
import math,csv
import numpy as np
from numpy.polynomial.legendre import leggauss
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
root=Path(__file__).resolve().parent
pi=math.pi
a=.2
p=pi
L=1.5*pi
Q=math.sqrt(L**2-p**2)
# In this test only H=g=1. Integrate the projected transverse tangential component.
r,w=leggauss(100)
theta=(r+1)*pi
def integ(R):
    q=(r[:,None]+1)*Q/2
    x=q*np.cos(theta)
    return (Q/2)*pi*2/(2*pi)**2*np.sum(w[:,None]*w[None,:]*q*(1-x*x/(q*q+p*p))*np.cos(x*R))
v=integ(a); d=integ(0)
bound=2*math.cos(Q*a)*(p/L)**2*Q**2/(4*pi)
assert v>bound and d>v
print('continuum xx: self, neighbor, lower estimate',d,v,bound)
rows=[]
for N in (16,32,64,128,256,512,1024,2048):
    step=2*pi/(N*a)
    m=int(L/step)
    x,y=np.meshgrid(np.arange(-m,m+1)*step,np.arange(-m,m+1)*step)
    q2=x*x+y*y
    sel=q2<Q**2
    # Test the two polarizations explicitly. Avoid dividing by zero at q=0.
    q=np.sqrt(np.where(q2>0,q2,1.))
    te=-y/q
    tm=x/q*p/np.sqrt(p*p+q2)
    B=np.where(q2>0,te**2+tm**2,1.)
    np.testing.assert_allclose(B,1-x*x/(p*p+q2),atol=2e-15)
    scale=2/(N*a)**2
    A=B[sel]*scale
    unif=A.sum()
    k=A@np.cos(x[sel]*a)
    # Normal branch is counted separately and cannot affect xx.
    nmode=2*int(sel.sum())+int(((q2<L**2)&(q2>0)).sum())
    assert k>=math.cos(Q*a)*unif-1e-14 and k>=bound/2
    rows.append([N,N*N,nmode,nmode/N**2,unif,k,abs(k-v)])
with (root/'box.csv').open('w',newline='') as h:
    writer=csv.writer(h);writer.writerow(['side','sites','modes','modes_per_site','Kxx_self','Kxx_pair','abs_err']);writer.writerows(rows)
print(rows[0],rows[-1])
assert rows[-1][-1]<.002
# Independent, asymmetric two-site wavefunction calculation.
# Individual densities proportional to exp[-(x/s)^2]*(1+c*x/s)^2.
x,w=leggauss(370);x*=9;w*=9
def site(s,c):
    q=x/s;g=np.exp(-q*q/2);psi=g*(1+c*q);der=g*(c-q*(1+c*q))/s
    z=math.sqrt(w@psi**2);psi/=z;der/=z
    m=w@(x*psi**2);f=np.tanh(x-m);df=1-f**2;f-=w@(psi**2*f)
    T=.5*w@der**2;cov=w@(x*psi**2*f)
    assert cov>=min(.5,1/(32*T))
    return psi,der,f,df,T,cov
u,du,f,df,Tu,cu=site(.65,.39)
z,dz,h,dh,Tz,cz=site(1.43,-.21)
for K in [v,-v]:
    for t in (1e-4,.02,.1):
        sign=np.sign(K)
        F=np.sqrt(1-t*sign*np.outer(f,h))
        trial=F*np.outer(u,z)
        err=max(abs(trial**2@w-u**2).max(),abs(w@trial**2-z**2).max())
        assert err<1e-12
        dx=F*np.outer(du,z)-.5*t*sign*np.outer(u*df,z*h)/F
        dy=F*np.outer(u,dz)-.5*t*sign*np.outer(u*f,z*dh)/F
        cost=.5*w@(dx**2+dy**2)@w-Tu-Tz
        gain=K*w@((np.outer(u,z)**2-trial**2)*np.outer(x,x))@w
        assert -1e-12<=cost<=2*t*t+1e-12 and abs(gain-t*abs(K)*cu*cz)<1e-12 and gain>cost
        print('K,t,marginal error,kinetic cost,interaction saving',K,t,err,cost,gain)
# Vector plot, dimensionless normalization.
c=Canvas(str(root/'box.pdf'),pagesize=(460,158),invariant=True)
c.setTitle('Nearest-neighbour coupling at fixed cutoff')
def line(x,y,X,Y,col='#C9D7DB',weight=.6):
    c.setStrokeColor(HexColor(col));c.setLineWidth(weight);c.line(x,y,X,Y)
def txt(x,y,s,b=False,col='#243E4B'):
    c.setFillColor(HexColor(col));c.setFont('Helvetica-Bold' if b else 'Helvetica',9);c.drawString(x,y,s)
txt(1,145,'A   One field mode',True);txt(232,145,'B   All allowed modes',True)
for j in range(2):
    x0=30+231*j;y0=28
    data=[2/(r[0]*a)**2 if not j else r[5] for r in rows]
    low,high=(-5,0) if not j else (1.40,1.60)
    def y(a1):return y0+104*(a1-low)/(high-low)
    for k in range(6 if j==0 else 5):
        t=low+k*(1 if not j else .05)
        line(x0,y(t),x0+184,y(t));txt(x0-27,y(t)-3,('1e%d'%round(t)) if not j else '%.2f'%t)
    if j:line(x0,y(v),x0+184,y(v),'#AD4927',1.25)
    for i,val in enumerate(data):
        X=x0+184*i/7;Y=y(val if j else math.log10(val))
        if i:line(X0,Y0,X,Y,'#006B65',1.25)
        c.setFillColor(HexColor('#006B65'));c.circle(X,Y,2,stroke=0,fill=1)
        if i in (0,2,4,6,7):txt(X-7,14,str(rows[i][0]))
        X0,Y0=X,Y
    txt(x0+53,1,'Sites per side')
c.save()

