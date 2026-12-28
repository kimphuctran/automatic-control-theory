"""Reconstruct a filtered reading using a one-sided Z-transform (chapter 31)."""
from pathlib import Path
import os
import numpy as np
from scipy.signal import lfilter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def tr(en, vi):
    return vi if os.environ.get("BOOK_LANG") == "vi" else en


def stage(u, x0, y0):
    """Update both registers from their old values. y[k] displays the stored reading."""
    x, y = np.zeros_like(u, dtype=float), np.zeros_like(u, dtype=float)
    x[0], y[0] = x0, y0
    for i in range(len(u)-1):
        x[i+1] = .8*x[i]+.2*u[i]
        y[i+1] = .5*y[i]+.5*x[i]
    return x, y


def main():
    k = np.arange(33)
    u = (k < 8).astype(float)
    x, y = stage(u, .4, .1)
    g = np.zeros_like(y)
    g[1:] = (.8**(k[1:]-1)-.5**(k[1:]-1))/3
    free = 2/3*.8**k - (17/30)*.5**k
    forced = np.convolve(g, u)[:len(u)]
    step = 1 - 5/3*.8**k + 2/3*.5**k
    via_step = step.copy()
    via_step[8:] -= step[:-8]
    via_filter = lfilter([0, 0, .1], [1, -1.3, .4], u)
    _, impulse = stage((k == 0).astype(float), 0., 0.)
    for test, ref in [(g, impulse), (forced, via_step), (forced, via_filter),
                      (forced+free, y), (np.cumsum(g), step)]:
        np.testing.assert_allclose(test, ref, rtol=0, atol=4e-15)
    np.testing.assert_allclose(y[:3], [.1, .25, .385])
    print("first three readings:", y[:3])
    print("power goes off at k=8; peaks of stage and display:", x.argmax(), y.argmax())
    print("peak display:", y.max(), "maximum reconstruction error:", max(abs(y-forced-free)))
    print("partial impulse sum, exact DC gain:", sum(g), 1.)
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.3, 3.2), layout='constrained')
    a.step(k, u, where="post", label=tr("Command", "Lệnh"), c="#798998", ls="--")
    a.plot(k, x, "o-", c="#006c77", ms=3, label=tr("Stage", "Bàn gia nhiệt"))
    a.plot(k, y, "s-", c="#af4724", ms=3, label=tr("Display", "Số chỉ"))
    a.set_ylabel(tr("Normalised value", "Giá trị chuẩn hóa"))
    b.plot(k, free, "--", c="#304f81", label=tr("Initial state", "Trạng thái đầu"))
    b.plot(k, forced, "-.", c="#006c77", label=tr("Input alone", "Do đầu vào"))
    b.plot(k, forced+free, c="#af4724", label=tr("Sum", "Tổng"))
    b.plot(k[::2], y[::2], "o", ms=4.5, mfc="white", mec="#af4724",
           label=tr("Recurrence", "Truy hồi"))
    b.set_ylabel(tr("Display contribution", "Thành phần số chỉ"))
    for ax in (a,b):
        ax.axvline(8, lw=.7, color="#788790", alpha=.55)
        ax.set_xlim(0,k[-1])
        ax.set_ylim(-.03,1.08)
        ax.set_xlabel(tr("Sample k","Mẫu k"))
        ax.legend(frameon=False, loc='upper right', fontsize=8)
        ax.grid(axis='y', alpha=.2)
    Path("figures").mkdir(exist_ok=True)
    fig.savefig("figures/lab31.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
