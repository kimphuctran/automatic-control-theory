"""Ch. 29. A two-parameter update, finite-step tests and closed-loop poles."""
import os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

VI = os.environ.get('BOOK_LANG') == 'vi'
def tr(en, vi):
    return vi if VI else en

def metrics(t):
    k, b = np.asarray(t).T
    return .5*(k-1)**2, .5*np.log1p(k*k+b*b), .5*(b-.6)**2

def projector(J, M):
    q = np.linalg.solve(M, J.T)
    return q @ np.linalg.pinv(J @ q) @ J

def delayed_radius(k):
    return max(abs(np.roots([1., -1.2, k])))

def main():
    theta = np.array([.8, .6])
    g, h = np.array([-.2, 0.]), theta / (1 + theta @ theta)
    for J, rank in [(np.array([[1., 0.]]), 1), (np.eye(2), 2)]:
        M = np.diag([2., 1.])
        P = projector(J,M)
        assert np.allclose(P@P,P) and np.allclose(P.T@M,M@P)
        assert np.allclose(J@P,J) and np.linalg.matrix_rank(P)==rank
    A = np.stack((g,h))
    rates = np.array([.02,.02])
    v = np.linalg.solve(A, -rates)
    # Primal and dual witnesses of the minimum-norm problem.
    lam = np.linalg.solve(A.T, -v)
    assert np.allclose(v,[.1,-.2]) and np.all(lam>=0)
    print("velocity, multipliers:", v, lam)
    for eta in [0,.5,1,2,2.5]:
        t = theta + eta*v
        print(f"eta={eta:.2f} k,b={t} L,H,R={np.round(metrics(t),7)} "
              f"rho0={abs(1.2-t[0]):.5f} rho1={delayed_radius(t[0]):.5f}")
    assert np.isclose(metrics(theta+.5*v)[2],.005)
    assert metrics(theta+v)[2]>.005
    assert delayed_radius(1.05)>1 and abs(1.2-1.05)<1
    e = np.linspace(0,2.6,261)
    K = theta[0]+e*v[0]
    L,H,R = metrics(theta+e[:,None]*v)
    f, ax = plt.subplots(1,2,figsize=(8,3.55),layout='constrained')
    ax[0].plot(e,L,label='L',color='#00746f')
    ax[0].plot(e,H[0]-H,label=tr('Decrease in H','Mức giảm H'),color='#304f81')
    ax[0].plot(e,R,label='R',color='#b34322')
    ax[0].axhline(.005,color='#647583',ls=':',label=tr('Risk limit','Ngưỡng rủi ro'))
    ax[0].set_ylabel(tr('Dimensionless value','Giá trị không thứ nguyên'))
    ax[1].plot(e,abs(1.2-K),color='#00746f',label=tr('No delay','Không trễ'))
    ax[1].plot(e,[delayed_radius(k) for k in K],color='#b34322',label=tr('One sample late','Trễ một mẫu'))
    ax[1].axhline(1,color='#647583',ls=':')
    ax[1].set_ylabel(tr('Spectral radius','Bán kính phổ'))
    for a in ax:
        a.axvspan(0,.5,alpha=.12,color='#00746f')
        a.set(xlim=(0,e[-1]),xlabel=tr('Step size','Độ dài bước')+r' $\eta$')
        a.legend(frameon=False,fontsize=8,loc='upper left' if a==ax[0] else 'center right')
        a.grid(alpha=.18)
    out=Path('figures'); out.mkdir(exist_ok=True)
    f.savefig(out/'lab29.pdf',bbox_inches='tight')
    plt.close(f)
if __name__=='__main__':
    main()
