"""Minimum variance, regularised moves, and a constrained prediction horizon."""
from pathlib import Path
import os
import numpy as np
from scipy.optimize import minimize, LinearConstraint
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a,b=.8,.5
vi=os.environ.get('BOOK_LANG')=='vi'
def tr(a,b): return b if vi else a
def model(n,m):
    assert 1<=m<=n
    i,j=np.indices((n,m))
    return np.where(i>=j,b*(1-a**(i-j+1))/(1-a),0.)
def predict(y,last,d,n):
    h=a**np.arange(1,n+1)
    return h*y+(b*last+d)*(1-h)/(1-a)

def plan(y,last,d,r,n=5,m=2,penalty=.25,bounded=True):
    G=model(n,m)
    free=predict(y,last,d,n)
    H=G.T@G+penalty*np.eye(m)
    rhs=G.T@(r-free)
    moves=np.linalg.solve(H,rhs)
    if bounded:
        S=np.tril(np.ones((m,m)))
        res=minimize(lambda x:x@H@x-2*rhs@x, np.zeros(m),
                     jac=lambda x:2*(H@x-rhs),
                     method='SLSQP',bounds=[(-.25,.25)]*m,
                     constraints=LinearConstraint(S,-.8-last,.8-last),
                     options={'ftol':1e-12})
        if not res.success: raise RuntimeError(res.message)
        moves=res.x
        assert np.all(abs(last+S@moves)<=.80000001)
    check=[]; x=y;u=last
    for i in range(n):
        u += moves[i] if i<m else 0
        x=a*x+b*u+d
        check.append(x)
    assert np.allclose(check,free+G@moves,atol=1e-9)
    return moves,np.asarray(check)
def main():
    for bounded in (False,True):
        du,p=plan(0.,0.,0.,1.,n=3,m=2,bounded=bounded)
        print("bounded",bounded,"moves",du,"forecasts",p)
    assert np.allclose(plan(0.,0.,0.,1.,3,2,bounded=True)[0],[.25,.25])
    N=64
    eps=np.random.default_rng(413).normal(size=N)*.04
    fig,ax=plt.subplots(2,1,figsize=(7.3,4.6),sharex=True,layout='constrained')
    for mode,color in enumerate(['#a14026','#2d507e','#00766e']):
        data=[];y=u=0.
        for k,w in enumerate(eps):
            r=1. if k<30 else -.3
            if mode==0: u=(r-a*y)/b
            elif mode==1: u+=b*(r-a*y-b*u)/(b*b+.25)
            else: u+=plan(y,u,0.,r)[0][0]
            y=a*y+b*u+w
            data.append([r,y,u])
        r,y,u=np.array(data).T
        if mode==0: assert np.allclose(y-r,eps)
        rates=np.diff(np.r_[0.,u])
        print(mode,'RMSE, peak input, peak change',np.sqrt(np.mean((y-r)**2)),max(abs(u)),max(abs(rates)))
        label=['MVC',tr('One-step penalty','Phạt một bước'),tr('Constrained MPC','MPC có ràng buộc')][mode]
        ax[0].plot(y,color=color,label=label)
        ax[1].step(range(N),u,where='post',color=color)
    ax[0].step(range(N),r,color='#666',ls=':',where='post')
    ax[0].set_ylabel(tr('Next output','Đầu ra bước sau'))
    ax[0].legend(ncol=3,fontsize=8,frameon=False)
    ax[1].set(xlabel=tr('Decision sample','Mẫu ra quyết định'),ylabel=tr('Input','Đầu vào'))
    for q in ax:q.grid(alpha=.2)
    out=Path('figures');out.mkdir(exist_ok=True)
    fig.savefig(out/'lab34.pdf');plt.close(fig)
if __name__=='__main__':main()
