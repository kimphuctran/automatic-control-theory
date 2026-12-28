"""Mamdani inference for a sampled thermal loop. All data are synthetic."""
from pathlib import Path
import os
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def tr(en, vi):
    return vi if os.environ.get('BOOK_LANG') == 'vi' else en


def memberships(z):
    z = np.clip(np.asarray(z), -1., 1.)
    return np.array([np.maximum(-z, 0.), 1-abs(z), np.maximum(z, 0.)])


def levels(e, change):
    """Output clipping heights N, Z, P. Inputs are already normalised."""
    if not np.all(np.isfinite([e, change])):
        raise ValueError('Missing or invalid sensor input')
    a, b = memberships(e), memberships(change)
    w = np.minimum(a[:, None], b[None, :])
    return np.array([max(w[0, 0], w[0, 1], w[1, 0]),
                     max(w[0, 2], w[1, 1], w[2, 0]),
                     max(w[1, 2], w[2, 1], w[2, 2])])


def centroid(e, change, y, mf):
    height = levels(e, change)
    curve = np.minimum(height[:, None], mf).max(axis=0)
    area = np.trapezoid(curve, y)
    if area <= 0.:
        raise ValueError('No active consequent')
    return np.trapezoid(y*curve, y)/area, curve, area


def simulate(kind, y, mf, h=.2, end=50., scale=4.):
    """PD is absolute, PI is incremental with a linear integral term."""
    t = np.arange(0., end, h)
    x, previous_error, power = 6., 0., 12.
    a = np.exp(-h/5.)
    states, actions = [], []
    for time in t:
        error = 6.-x
        f = centroid(error/4., (error-previous_error)/(2*h), y, mf)[0]
        if kind == 'PD':
            request = 12.+12.*f
        elif kind == 'PI':
            request = power + h*(error+scale*f)
        else:
            raise ValueError(kind)
        power = np.clip(request, 0., 18.)
        states.append(x)
        actions.append(power)
        load = -4. if time >= 4. else 0.
        x = a*x+(1-a)*(power+load)/2.
        previous_error = error
    return t, np.asarray(states), np.asarray(actions)


def main():
    for points in [101, 1001, 4001]:
        y = np.linspace(-1., 1., points)
        mf = memberships(y)
        f, curve, area = centroid(.6, -.2, y, mf)
        print(f'n={points}, area={area:.7f}, centroid={f:.9f}')
    assert np.isclose(area, .84) and abs(f-47/315)<1e-7
    assert np.allclose(levels(.6, -.2), [.2, .4, .6])
    assert abs(centroid(1., 0., y, mf)[0]-2/3)<1e-7
    grid = np.linspace(-1., 1., 21)
    assert min(max(levels(e, d)) for e in grid for d in grid) >= .5-1e-12
    for e, d in zip(grid, np.cos(grid*8)):
        assert abs(centroid(e, d, y, mf)[0]+centroid(-e, -d, y, mf)[0]) < 1e-12
    def balance(e):
        return 2*e+12*centroid(e/4., 0., y, mf)[0]-4
    offset = brentq(balance, 0., 2.)
    print('PD equilibrium offset (K):', offset)
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 5.2), layout='constrained')
    ax, ag, at, ac = axes.flat
    for level, letter, color in zip(mf, 'NZP', ['#b54728','#215078','#00756a']):
        ax.plot(y, level, color=color, label=letter)
    ax.legend(ncol=3, loc='lower center', frameon=False, fontsize=8)
    ax.set(xlabel=tr('Normalised input','Đầu vào chuẩn hóa'),
           ylabel=tr('Membership','Độ thuộc'))
    ag.fill_between(y, curve, color='#aad9d6')
    ag.plot(y, curve, color='#006c77')
    ag.axvline(f, ls='--', color='#ae4624', label=f'F = {f:.4f}')
    ag.set(xlabel=tr('Normalised output','Đầu ra chuẩn hóa'),
           ylabel=tr('Aggregate','Độ thuộc tổng hợp'), ylim=(0, 1.03))
    ag.legend(frameon=False, fontsize=8)
    for k,color in [('PD','#b54728'),('PI','#00756a')]:
        t, x, u = simulate(k, y, mf)
        print(k, 'final error, final power, lowest rise:',6-x[-1],u[-1],x.min())
        assert abs(6-x[-1]-(offset if k=='PD' else 0.)) < .03
        at.plot(t, x, label=k, color=color)
        ac.step(t, u, where='post', label=k, color=color)
    at.set_ylabel(tr('Rise (K)','Độ tăng nhiệt (K)'))
    ac.set_ylabel(tr('Power (W)','Công suất (W)'))
    for a in [at, ac]:
        a.set_xlabel(tr('Time (s)','Thời gian (s)'))
        a.axvline(4,ls=':',lw=1,color='#333333')
        a.legend(frameon=False,fontsize=8,ncol=2)
    for a in axes.flat:
        a.grid(alpha=.15)
        a.tick_params(labelsize=8)
    path=Path('figures')
    path.mkdir(exist_ok=True)
    fig.savefig(path/'lab36.pdf', bbox_inches='tight')
    plt.close(fig)


if __name__ == '__main__':
    main()
