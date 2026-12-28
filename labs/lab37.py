"""Discrete Takagi-Sugeno feedback with shared and mismatched weights."""
from pathlib import Path
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def tr(en, vi):
    return vi if os.environ.get('BOOK_LANG') == 'vi' else en


def vertices(k2):
    return np.array([3.8, .6])[:, None]-np.outer([2., .5],[1.6,k2])


def blend(F, p, q):
    """p and q are the plant and controller weights of rule one."""
    return (p*(q*F[0,0]+(1-q)*F[0,1])
            +(1-p)*(q*F[1,0]+(1-q)*F[1,1]))


def residuals(A, B, K, P, rho):
    """Minimum eigenvalue of each symmetric decay residual."""
    return np.array([[np.linalg.eigvalsh(rho**2*P-(a-b@k).T@P@(a-b@k))[0]
                      for k in K] for a,b in zip(A,B)])


def main():
    p = np.linspace(0.,1.,501)
    old, new = vertices(0.), vertices(1.5)
    assert np.allclose(blend(old,p,p),.6+2.4*p*(1-p))
    assert np.allclose(blend(old,.5,.5),1.2)
    assert np.allclose(new,[[.6,.8],[-.2,-.15]])
    assert np.max(abs(new))<=.8+1e-12
    assert np.allclose(blend(vertices(1.),.5,.5),.575)
    print('Cross terms with k2=0 and k2=1.5:\n',old,'\n',new)
    print('Matched with k2=1, largest gain from grid:',
          np.max(abs(blend(vertices(1.),p,p))))
    P=np.diag([1.,4.])
    A=[np.array([[a,.4],[0.,.5]]) for a in [3.8,.6]]
    B=[np.array([[b],[0.]]) for b in [2.,.5]]
    K=[np.array([[k,0.]]) for k in [1.6,1.5]]
    res=residuals(A,B,K,P,.9)
    print('Minimum eigenvalues of 0.81P-F.T P F:\n',res)
    assert np.min(res)>0
    S=np.diag([1.,2.])
    norms=np.array([[np.linalg.norm(S@(a-b@k)@np.linalg.inv(S),2)
                     for k in K] for a,b in zip(A,B)])
    print('Largest transformed norm:',norms.max())
    assert norms.max()<.9
    fig,(left,right)=plt.subplots(1,2,figsize=(8.5,3.55),layout='constrained')
    for k2,color in [(0.,'#b54728'),(1.,'#215078'),(1.5,'#00756a')]:
        F=vertices(k2)
        left.plot(p,blend(F,p,p),color=color,label=rf'$K_2={k2:g}$')
        right.plot(p,blend(F,1.,p),color=color,label=rf'$K_2={k2:g}$')
    left.set_xlabel(tr('Shared weight p = q','Trọng số chung p = q'))
    right.set_xlabel(tr('Controller weight q, plant p = 1','Trọng số điều khiển q, đối tượng p = 1'))
    for a in (left,right):
        a.set_ylabel(tr('Closed-loop gain','Hệ số khuếch đại vòng kín'))
        a.grid(alpha=.18)
        a.axhline(1.,ls='--',color='#45566a',lw=1)
        a.legend(frameon=False, fontsize=8, loc='lower left' if a==left else 'upper right')
        a.tick_params(labelsize=8)
    path=Path('figures')
    path.mkdir(exist_ok=True)
    fig.savefig(path/'lab37.pdf',bbox_inches='tight')
    plt.close(fig)


if __name__=='__main__':
    main()
