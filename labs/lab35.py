"""Offset-free MPC: estimated load, steady-state target and constrained moves."""
import os
from pathlib import Path
import numpy as np
from scipy.optimize import lsq_linear, minimize, LinearConstraint
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
vi=os.environ.get('BOOK_LANG')=='vi'
def tr(a,b): return b if vi else a
A=np.diag([.8,.7])
B=np.array([[.2,.1],[.1,.2]])
M=np.eye(2)-A
gain=np.linalg.solve(M,B)

def target(r,d):
    res=lsq_linear(gain,r-np.linalg.solve(M,d),bounds=(-.85,.85),tol=1e-13)
    if not res.success: raise RuntimeError(res.message)
    u=res.x
    return np.linalg.solve(M,B@u+d),u

def prediction(N):
    F=np.vstack([np.linalg.matrix_power(A,i+1) for i in range(N)])
    T=np.zeros((2*N,2*N))
    for i in range(N):
        for j in range(i+1):
            T[2*i:2*i+2,2*j:2*j+2]=np.linalg.matrix_power(A,i-j)@B
    D=np.eye(2*N)-np.eye(2*N,k=-2)
    return F,T,D

def simulate(alpha,N=6):
    F,T,D=prediction(N)
    H=T.T@T+.08*np.eye(2*N)
    y=np.zeros(2);u=np.zeros(2);est=np.zeros(2)
    r=np.array([.6,.5])
    record=[]
    for k in range(90):
        load=np.array([-.06,.03]) if k>=30 else np.zeros(2)
        xs,us=target(r,est)
        Uref=np.tile(us,N)
        const=F@(y-xs)-T@Uref
        linear=T.T@const-.08*Uref
        prev=np.r_[u,np.zeros(2*N-2)]
        qp=minimize(lambda U:U@H@U+2*linear@U, np.tile(u,N),
                    jac=lambda U:2*(H@U+linear), method='SLSQP',
                    constraints=LinearConstraint(D,prev-.16,prev+.16),
                    bounds=[(-.85,.85)]*(2*N), options={'ftol':1e-12})
        if not qp.success: raise RuntimeError(qp.message)
        assert np.max(abs(D@qp.x-prev))<.1600001
        u=qp.x[:2]
        assert np.allclose((const+T@qp.x)[:2]+xs,A@y+B@u+est)
        record.append(np.r_[y,u,est])
        new=A@y+B@u+load
        est=(1-alpha)*est+alpha*(new-A@y-B@u)
        y=new
    return np.array(record)
def main():
    r=np.array([.6,.5]);d=np.array([-.06,.03])
    for ref, disturbance in [(r,0*d),(r,d),(np.ones(2),d)]:
        print("target",target(ref,disturbance))
    assert np.allclose(target(r,d)[1],[.8,.2])
    f,axs=plt.subplots(2,1,figsize=(7.1,4.35),sharex=True,layout='constrained')
    for alpha,col,label in [(0,'#a44b2a',tr('Nominal','Danh định')),
                            (.4,'#006c77',tr('Estimated load','Ước lượng tải'))]:
        y=simulate(alpha)
        print(alpha,'last output, input and estimate:',y[-1])
        if alpha: assert np.max(abs(y[-1,:2]-r))<1e-4
        for i in range(2):
            axs[i].plot(y[:,i],color=col,label=label)
            axs[i].set_ylabel(tr('Output ','Đầu ra ')+str(i+1))
    for i,ax in enumerate(axs):
        ax.axhline(r[i],color='k',ls=':',label=tr('Target','Giá trị đặt'))
        ax.axvline(30,color='#555555',ls='--',lw=.8)
        ax.grid(alpha=.2)
    axs[0].legend(loc='lower right',ncol=3,fontsize=8,frameon=False)
    axs[1].set_xlabel(tr('Sample','Chỉ số mẫu'))
    out=Path('figures');out.mkdir(exist_ok=True)
    f.savefig(out/'lab35.pdf');plt.close(f)
if __name__=='__main__':main()
