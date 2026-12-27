"""Two-stage signalling with Gaussian noise. Run from the course root."""
import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import ndtr, softmax

K, SIGMA = 0.2, 5.0

def affine(a):
    s = SIGMA**2 * a**2
    return (K * SIGMA * (a - 1))**2 + s / (1 + s)

def costs(d, n=16):
    """Price of moving to the lattice and of a decoding error, respectively."""
    if d <= 0 or n < 1:
        raise ValueError("Require positive spacing and series length")
    j = np.arange(1, n + 1)
    w = np.exp(-2 * (np.pi * SIGMA * j / d)**2)
    move = K**2 * d**2 * (1/12 + np.sum((-1.)**j*w/j**2)/np.pi**2)
    miss = 2*d**2 * np.sum((2*j - 1)*ndtr(-(j - .5)*d))
    return move, miss

def check_by_cells(d):
    """Integrate over the cells directly, as an independent numerical check."""
    normal = lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)
    move, miss = 0., 0.
    for j in range(-20, 21):
        c = d*j
        lo, hi = c - d/2, c + d/2
        move += quad(lambda x: (x-c)**2*normal(x/SIGMA)/SIGMA, lo, hi)[0]
        miss += c**2*quad(normal, lo, hi)[0]
    return np.array([K**2*move, miss])

def posterior(y, d):
    """Display the posterior mean with lattice indices -10 to 10."""
    levels = d*np.arange(-10, 11)
    r = np.abs(levels)
    # Symmetry lets us subtract lower-tail probabilities at positive centres.
    p = ndtr((d/2-r)/SIGMA) - ndtr((-d/2-r)/SIGMA)
    logw = np.log(p) - .5*(y[:, None] - levels)**2
    return softmax(logw, axis=1) @ levels

def run():
    roots = (1 + np.array([-1, 1])*np.sqrt(.84))/2
    np.testing.assert_allclose(affine(roots), .96, rtol=1e-13)
    for d in (4., 6., 7., 8.):
        np.testing.assert_allclose(costs(d), check_by_cells(d), atol=1e-12, rtol=0)
        print(f"d={d:.1f}  move={costs(d)[0]:.8f}  "
              f"miss={costs(d)[1]:.8f}  J={sum(costs(d)):.8f}")
    bound = .12 + 24*np.exp(-4.5)/(np.sqrt(2*np.pi)*(1-np.exp(-36)))
    assert sum(costs(6.)) < bound < .227
    trial = np.arange(4., 9.01, .5)
    grid = min(trial, key=lambda d: sum(costs(d)))
    fit = minimize_scalar(lambda d: sum(costs(d)), bounds=(4,9), method="bounded")
    assert fit.success and fit.fun <= sum(costs(grid)) + 1e-10
    print(f"Grid d={grid:.1f}, J={sum(costs(grid)):.8f}")
    print(f"Bounded search d={fit.x:.6f}, J={fit.fun:.8f}")
    vi = os.getenv("BOOK_LANG") == "vi"
    labels = (["Lượng tử hóa", "Trung bình hậu nghiệm", "Giá trị đầu vào",
               "Giá trị đầu ra", "Dịch chuyển", "Sai số cuối", "Tổng",
               "Tối ưu afin", "Bước lượng tử", "Chi phí kỳ vọng"] if vi else
              ["Rounding", "Posterior mean", "Input value", "Output value",
               "Movement", "Final error", "Sum", "Best affine", "Spacing",
               "Expected cost"])
    c, r, b = "#006C77", "#C64F27", "#10283C"
    fig, (a, h) = plt.subplots(1, 2, figsize=(7.1, 3.1), layout="constrained")
    y = np.linspace(-13, 13, 1201)
    a.step(y, 6*np.floor(y/6+.5), where="mid", color=c, label=labels[0])
    a.plot(y, posterior(y, 6.), color=r, label=labels[1])
    a.set(xlabel=labels[2], ylabel=labels[3], yticks=[-12, -6, 0, 6, 12],
          xticks=[-12, -6, 0, 6, 12], ylim=(-14, 21))
    a.legend(frameon=False, loc="upper left", fontsize=8)
    ds = np.linspace(4, 9, 301)
    m, e = np.transpose([costs(d) for d in ds])
    h.plot(ds, m, color=c, label=labels[4])
    h.plot(ds, e, color=r, label=labels[5])
    h.plot(ds, m + e, color=b, label=labels[6])
    h.axhline(.96, ls="--", lw=1., color=b, label=labels[7])
    h.scatter([fit.x], [fit.fun], c=b, s=22)
    h.set(xlabel=labels[8], ylabel=labels[9], ylim=(-.03,1.04))
    h.legend(frameon=False, loc="upper right", bbox_to_anchor=(1,.92), fontsize=8)
    for panel in [a, h]:
        panel.grid(alpha=.21)
        panel.tick_params(labelsize=8)
    out = Path("figures")
    out.mkdir(exist_ok=True)
    fig.savefig(out / "lab28.pdf")
    plt.close(fig)

if __name__ == "__main__":
    run()
