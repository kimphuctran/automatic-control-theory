"""Ch. 26. Which first move preserves a five-sample recovery deadline?

Run from the course directory. Set BOOK_LANG=vi to use Vietnamese figure labels.
All examples are dimensionless classroom simulations.
"""
import os
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def radii(n, beta_min=0.5):
    """Return pairs of positive distances to the dry and wet boundaries."""
    if not (0.25 <= beta_min <= 1):
        raise ValueError("This derivation assumes a robust terminal interval.")
    bounds = [(0.5, 0.5)]
    for _ in range(n):
        L, R = bounds[-1]
        bounds.append((min(1.5, (L + 0.5) / 1.1),
                       min(1.5, (R + 0.6 * beta_min - 0.1) / 1.1)))
    return np.asarray(bounds)


def lp_limits(L, R, beta_min=0.5):
    """Independently recover the predecessor by optimizing over (x,v,h)."""
    rows, rhs = [], []
    for beta in (beta_min, 1.0):
        for w in (-0.1, 0.1):
            rows.extend([[1.1, 1, -beta], [-1.1, -1, beta]])
            rhs.extend([R-w, L+w])
    out = []
    for sign in (1, -1):
        res = linprog([sign, 0, 0], A_ub=rows, b_ub=rhs,
                      bounds=[(-1.5, 1.5), (0, 0.6), (0, 0.6)])
        if not res.success:
            raise RuntimeError(res.message)
        out.append(-res.fun)
    return np.array(out)


def successor(x, v, h):
    """Exact worst endpoints under the original disturbance and gain bounds."""
    return np.array([1.1*x + v - h - 0.1, 1.1*x + v - 0.5*h + 0.1])


def main():
    bounds = radii(5)
    for b in (0.25, 0.4, 0.5, 0.8, 1.0):
        sweep = radii(5, b)
        for old, new in zip(sweep[:-1], sweep[1:]):
            np.testing.assert_allclose(lp_limits(*old, b), new, atol=1e-10, rtol=0)
    print("Backward sets (moves remaining, left endpoint, right endpoint)")
    for j, (L, R) in enumerate(bounds):
        print(f"{j:2d} {-L: .7f} {R: .7f}")
    # Project onto the active half-space at x=1, checking every other bound.
    L4, R4 = bounds[4]
    d = 1.2 - R4
    z = np.array([.04, .46])
    normal = np.array([1., -.5])
    displacement = max(0., normal @ z + d) / (normal @ normal)
    action = z - displacement*normal
    low, high = successor(1., *action)
    assert np.all((action >= 0) & (action <= .6))
    assert low >= -L4 and abs(high - R4) < 1e-12
    assert successor(1., *z)[1] > R4
    print("Projection (spray, drying) and extreme successors:", action, low, high)
    # Exact first-gain requirement from the unsaturated five-step recursion.
    a = 1.1
    critical = (.1 + (a-1)*(a**5-.5)/(a**5-1))/.6
    np.testing.assert_allclose(radii(5, critical)[-1, 1], 1., atol=1e-12)
    print(f"Smallest admissible lower gain bound: {critical:.9f}")
    # Along the upper boundary, a minimum drying command uses the available time.
    deadline, rolling = [1.], [1.]
    for j in range(5, 0, -1):
        x = deadline[-1]
        h_min = max(0., 2*(1.1*x+.1-bounds[j-1, 1]))
        assert h_min <= .6+1e-12
        h = min(.6, h_min)
        low, high = successor(x, 0., h)
        assert low >= -bounds[j-1, 0]-1e-12
        assert high <= bounds[j-1, 1]+1e-12
        deadline.append(high)
        rolling.append(successor(rolling[-1], 0., .4)[1])
    np.testing.assert_allclose(deadline[1:], bounds[-2::-1, 1], atol=1e-12)
    np.testing.assert_allclose(rolling, 1., atol=1e-12)
    print("Worst wet-side path with deadline:", np.round(deadline, 7))

    vi = os.getenv("BOOK_LANG", "en").lower() == "vi"
    def label(en, vn):
        return vn if vi else en
    ink, sea, rust = "#10283c", "#006c77", "#af4724"
    plt.rcParams.update({"pdf.fonttype": 42, "font.size": 9,
                        "axes.spines.right": False, "axes.spines.top": False})
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.1, 3.2), layout="constrained")
    v = np.linspace(0, .3-d, 150)
    left.fill_between(v, 2*(d+v), .6, color="#a6e2d6")
    left.plot(v, 2*(d+v), color=sea, lw=1.5)
    left.axhline(.6, color=ink, linestyle="--", linewidth=1)
    left.scatter(*z, color=rust, s=35, zorder=5, label=label("Request", "Đề xuất"))
    left.scatter(*action, color=ink, s=32, marker="D", zorder=5,
                 label=label("Projection", "Hình chiếu"))
    left.annotate("", xy=action, xytext=z,
                  arrowprops={"arrowstyle": "->", "color": ink, "lw": 1.1})
    left.set(xlim=(0, .1), ylim=(.32, .62), xticks=[0, .025, .05, .075, .1],
             xlabel=label("Spray command", "Lệnh phun ẩm")+" $v$",
             ylabel=label("Drying command", "Lệnh sấy")+" $h$")
    left.legend(loc="lower right", frameon=False, fontsize=8)
    steps = np.arange(6)
    right.fill_between(steps, .43, bounds[::-1, 1], color="#a6e2d6")
    right.plot(steps, bounds[::-1, 1], color=sea, lw=1.2, ls=":",
               label=label("Deadline bound", "Biên theo hạn định"))
    right.plot(steps, rolling, marker="s", lw=1.5, color=rust,
               label=label("Repeated $h=0.4$", "Lặp lại $h=0.4$"))
    right.plot(steps, deadline, color=ink, marker="o", ms=4, lw=1.2,
               label=label("Minimum drying", "Sấy tối thiểu"))
    right.set(xlim=(-.08, 5.08), xticks=steps, ylim=(.43, 1.12),
              ylabel=label("Moisture error", "Sai lệch độ ẩm")+" $x$",
              xlabel=label("Elapsed samples", "Số chu kỳ đã qua"))
    right.legend(loc="lower left", frameon=False, fontsize=8)
    out = Path("figures")
    out.mkdir(exist_ok=True)
    fig.savefig(out / "lab26.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
