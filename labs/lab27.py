"""When should a feedback loop raise a statistical alarm? Chapter 27.

Run from the course directory. Set BOOK_LANG=vi to use Vietnamese labels.
The physical example and all observations are simulated.
"""
from functools import lru_cache
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq
from scipy.special import ndtr, roots_legendre

PHI = 0.90
SIGMA = 0.20
SHIFT = 0.10
TARGET = 1 / (2 * ndtr(-3.0))


@lru_cache(maxsize=None)
def rule(n):
    return roots_legendre(n)


def normal_pdf(t):
    return np.exp(-0.5 * t**2) / np.sqrt(2 * np.pi)


def run_length(kernel, start):
    """Mean time to exit and chance of an exit in the next 100 samples."""
    n = len(kernel)
    v = np.linalg.solve(np.eye(n) - kernel, np.ones(n))
    survivor = np.ones(n)
    for _ in range(99):
        survivor = kernel @ survivor
    return 1 + start @ v, 1 - start @ survivor


def raw(c, delta=0, phi=PHI, n=96):
    """Shewhart rule on y divided by its in-control stationary SD."""
    u, w = rule(n)
    t = c * u
    s = np.sqrt(1 - phi**2)

    def rows(z):
        d = (t[None, :] - phi * z[:, None]) / s - delta
        return (c * w / s) * normal_pdf(d)

    return run_length(rows(t), rows(np.zeros(1))[0])


def innovations(c=3, delta=0):
    p = ndtr(delta - c) + ndtr(-c - delta)
    return 1 / p, -np.expm1(100 * np.log1p(-p))


def cusum(h, delta=0, design=SHIFT, n=96):
    """Upper CUSUM on standardized innovations, including the reset atom."""
    u, w = rule(n)
    t = h * (1 + u) / 2
    z = np.r_[0, t]
    means = z + delta - design / 2
    reset = ndtr(-means)
    continuous = (h * w / 2) * normal_pdf(t[None, :] - means[:, None])
    kernel = np.column_stack((reset, continuous))
    return run_length(kernel, kernel[0])


def limits(n=96):
    c = brentq(lambda x: raw(x, n=n)[0] - TARGET, 2, 3.2)
    h = brentq(lambda x: cusum(x, n=n)[0] - TARGET, 2, 25)
    return c, h


def matched_histories(steps=50):
    """Exactly indistinguishable histories with a 1 K physical difference."""
    y0 = 0.0
    a, b, gain = 0.98, 0.01, 8.0
    x = np.empty((steps + 1, 2))
    bias = np.array([0.0, 1.0])
    load = np.array([2.0, 0.0])
    x[0] = y0 - bias
    rng = np.random.default_rng(2026)
    for k in range(steps):
        u = -gain * (x[k] + bias)
        x[k + 1] = a * x[k] + b * (u + load) + SIGMA * rng.normal()
    y = x + bias
    np.testing.assert_allclose(y[:, 0], y[:, 1], atol=1e-12)
    return x, y


def main():
    c, h = limits()
    print(f"ARL0 target {TARGET:.4f}, raw c={c:.6f}, CUSUM h={h:.6f}")
    print("raw chart, c=3, phi=0.9", raw(3))
    np.testing.assert_allclose(raw(3, phi=0), innovations(), atol=1e-6)
    np.testing.assert_allclose(limits(64), [c, h], atol=1e-6)
    for delta in (-SHIFT, 0, SHIFT, 0.5):
        print(f"delta={delta:.2f}      ARL, P(T<=100)")
        for name, result in [
            ("raw", raw(c, delta)), ("innovation", innovations(3, delta)),
            ("CUSUM+", cusum(h, delta))]:
            print(f"{name:12s} {result[0]:10.4f}   {result[1]:.6f}")

    vi = os.environ.get("BOOK_LANG", "en").lower() == "vi"
    def tr(en, vn):
        return vn if vi else en
    matplotlib.rcParams.update({"pdf.fonttype": 42, "font.size": 9})
    teal, rust, navy = "#00756f", "#b74719", "#10283c"
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.8, 4.65), layout="constrained")
    x, y = matched_histories()
    a.plot(x[:, 0], color=teal, lw=1.8,
           label=tr("True, 2 W load", "Nhiệt độ thực, tải 2 W"))
    a.plot(x[:, 1], color=rust, lw=1.5,
           label=tr("True, 1 K bias", "Nhiệt độ thực, chệch 1 K"))
    a.plot(y[:, 1], linestyle="none", marker="o", markerfacecolor="white",
           markeredgecolor=navy, markersize=3.5, markevery=2,
           label=tr("Both readings", "Số đo ở cả hai trường hợp"))
    a.set(xlim=(0, len(x)-1), ylim=(-2.0, 2.45),
          xlabel=tr("Sample", "Số thứ tự mẫu"),
          ylabel=tr("Deviation (K)", "Độ lệch (K)"))
    a.legend(fontsize=8, loc="upper center", ncol=3, frameon=False,
             columnspacing=1.0, handlelength=1.45)
    grid = np.linspace(-0.12, 0.32, 45)
    for calc, label, colour, style in [
        (lambda d: raw(c, d), tr("Reading", "Số đo"), teal, "-"),
        (lambda d: innovations(3, d), tr("Innovation", "Sai số dự báo"), navy, "--"),
        (lambda d: cusum(h, d), "CUSUM+", rust, "-.")]:
        b.semilogy(grid, [calc(d)[0] for d in grid], style, color=colour,
                   lw=1.65, label=label)
    b.scatter([0], [TARGET], s=20, c=navy, zorder=5)
    b.axvline(SHIFT, color="#8b9094", lw=1, ls=":")
    b.set(xlim=(grid[0], grid[-1]), ylabel=tr("Mean run length", "Độ dài loạt trung bình"),
          xlabel=tr(r"Mean shift in innovations ($\delta$)",
                    r"Độ dịch trung bình của sai số dự báo chuẩn hóa ($\delta$)"))
    b.legend(fontsize=8, loc="upper right", ncol=3, frameon=False)
    for ax in a, b:
        ax.grid(alpha=0.2)
        ax.spines[["right", "top"]].set_visible(False)
    folder = Path("figures")
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / "lab27.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
