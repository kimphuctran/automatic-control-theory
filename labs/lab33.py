"""Clocked PID, tracking anti-windup and a finite-resolution drive."""
from pathlib import Path
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

vi = os.environ.get('BOOK_LANG') == 'vi'
def tr(a,b):
    return b if vi else a

def response(gamma, quantum, n=150):
    y = last = integral = derivative = 0.
    log = []
    for k in range(n):
        setpoint = 1.5 if k < 60 else .45
        error = setpoint-y
        derivative = .5*derivative-.5*(y-last)
        request = 1.5*error+integral+derivative
        u = np.clip(request,0.,1.)
        if quantum:
            u = quantum*np.rint(u/quantum)
        assert -1e-12 <= u <= 1.+1e-12
        log.append((k*.1,setpoint,y,request,u,integral))
        integral += .2*error+gamma*(u-request)
        last,y = y,.8*y+.2*u
    return np.array(log)

def main():
    F=np.array([[.4,.2,.1,.1],[-.2,1,0,0],[-.5,0,.5,.5],[1,0,0,0]])
    poles=np.linalg.eigvals(F)
    assert max(abs(poles))<1
    print("unsaturated poles",poles)
    runs=[response(0.,0.),response(.5,0.),response(.5,.05)]
    assert np.allclose(runs[1][1,2:], [.2,1.95-.325-.1,1.,-.325])
    labels=[tr('No tracking','Không hồi tiếp sai lệch'),
            tr('Tracking','Có hồi tiếp sai lệch'),
            tr('Tracking + grid','Có hồi tiếp và lượng tử hóa')]
    f,axs=plt.subplots(2,1,figsize=(7.1,4.35),sharex=True,layout='constrained')
    for j,(z,col,label) in enumerate(zip(runs,('#ad4925','#006b75','#364278'),labels)):
        t,r,y,v,u,I=z.T
        k=60+np.flatnonzero(u[60:]<1-1e-9)[0]
        print(j,'first below upper rail',k,'IAE after change',
              round(.1*sum(abs(r[60:]-y[60:])),6),'peak-to-peak last 30',np.ptp(y[-30:]))
        axs[0].plot(t,y,color=col,label=label,ls='--' if j==2 else '-')
        axs[1].step(t,u,color=col,where='post',ls='--' if j==2 else '-')
    axs[0].step(t,r,where='post',color='#666',ls=':',label=tr('Reference','Giá trị đặt'))
    axs[0].legend(fontsize=8,frameon=False,ncol=2,loc='upper right')
    axs[0].set_ylabel(tr('Output','Đầu ra'))
    axs[1].set(xlabel=tr('Time (s)','Thời gian (s)'),ylabel=tr('Applied command','Lệnh thực thi'))
    for ax in axs: ax.grid(alpha=.21)
    out=Path('figures');out.mkdir(exist_ok=True)
    f.savefig(out/'lab33.pdf')
    plt.close(f)
if __name__=='__main__':
    main()
