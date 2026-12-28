"""Chapter 32. Compare RST designs under a full-sample delay, using exact tests."""
from pathlib import Path
from fractions import Fraction
import os
import numpy as np
from numpy.polynomial.polynomial import polymul, polyadd
from scipy.signal import lfilter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def tr(en, vi):
    return vi if os.environ.get("BOOK_LANG") == "vi" else en


def schur(coeff):
    """Strict real Schur recursion, with decimal inputs read as rational numbers."""
    a = [Fraction(str(x)) for x in coeff]
    if not a or not a[0]:
        raise ValueError("Leading coefficient must be nonzero.")
    while len(a)>1:
        if abs(a[-1]) >= abs(a[0]):
            return False
        a = [a[0]*x-a[-1]*y for x,y in zip(a,a[::-1])][:-1]
    return True


def simulate(N,s,r,t,delay):
    """s[0]=1, R(q)=r[0]+r[1]q, T(q)=t. Unit reference from k=0."""
    y = np.zeros(N); u = np.zeros(N)
    for k in range(N-1):
        u[k] = t-r[0]*y[k]-(r[1]*y[k-1] if k else 0.)
        u[k] -= sum(s[j]*u[k-j] for j in range(1,min(k+1,len(s))))
        held = u[k-delay] if k>=delay else 0.
        y[k+1] = .8*y[k]+.2*held
    return y


def main():
    # name, S, R, T, additional delay, expected characteristic coefficients
    plans=[
        ("nominal", [1,-1], [5.5,-3.4], 2.1, 0, [1,-.7,.12]),
        ("moderate", [1,-1], [4.5,-3], 1.5, 1, [1,-1.8,1.7,-.6]),
        ("fast", [1,-1], [5.5,-3.4], 2.1, 1, [1,-1.8,1.9,-.68]),
        ("redesigned", [1,-.4,-.6], [3.75,-2.7], 1.05, 1, [1,-1.2,.47,-.06])]
    N=30
    Y={}
    for name,s,r,t,lag,P in plans:
        B=[0.]*(1+lag)+[.2]
        D=polyadd(polymul([1,-.8],s),polymul(B,r))
        np.testing.assert_allclose(D,P,atol=1.e-14)
        poles=np.roots(P)
        rho=max(abs(poles))
        stable=schur(P)
        assert stable==bool(rho<1)==(name!="fast")
        Y[name]=simulate(N,s,r,t,lag)
        np.testing.assert_allclose(Y[name],lfilter(t*np.array(B),D,np.ones(N)),atol=1.e-10)
        print(name, "D =",D, "stable =",stable,"rho =",round(rho,7))
    np.testing.assert_allclose(simulate(8,[1,-1],[9,-4],5,0)[1:],1.)
    assert not schur([1,-1]) and not schur([1,0,1])
    fig,(a,b)=plt.subplots(1,2,figsize=(8.6,3.55),layout='constrained')
    colors=['#293a64','#8e6e13','#af4724','#006c77']
    labels=[tr("Fast, on time","Nhanh, đúng hạn"),tr("Moderate, late","Vừa, trễ"),
            tr("Fast, late","Nhanh, trễ"),tr("Redesigned, late","Thiết kế lại, trễ")]
    theta=np.linspace(0,2*np.pi,401)
    a.plot(np.cos(theta),np.sin(theta),'--',color="#788790",lw=1)
    for i,(name,s,r,t,lag,P) in enumerate(plans):
        z=np.roots(P)
        a.scatter(z.real,z.imag,marker=['o','s','x','+'][i],s=39,color=colors[i],zorder=4)
        b.plot(np.arange(N),Y[name],label=labels[i],c=colors[i],
               marker=['o','s','x','+'][i],ms=3,lw=1.25)
    a.axhline(0,color='#bbbbbb',lw=.6)
    a.set_aspect('equal')
    a.set(xlim=(-1.17,1.17),ylim=(-1.17,1.17),xlabel=tr('Real part','Phần thực'),
          ylabel=tr('Imaginary part','Phần ảo'))
    b.axhline(1,color='#788790',lw=.8,ls='--')
    b.set(xlabel=tr('Sample k','Mẫu k'),ylabel=tr('Stage output','Đầu ra'),xlim=(0,N-1))
    b.legend(fontsize=7.8,frameon=False,ncol=2,loc="lower center",
             bbox_to_anchor=(.5,1.01),columnspacing=.8,handlelength=1.4)
    for ax in (a,b):ax.grid(alpha=.2)
    Path("figures").mkdir(exist_ok=True)
    fig.savefig("figures/lab32.pdf",bbox_inches="tight")
    plt.close(fig)


if __name__=="__main__":
    main()
