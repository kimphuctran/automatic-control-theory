"""Automatic Control Theory | Kim Phuc Tran | Robotics extension to Labs 21 and 24.

Run with Python 3 and NumPy. Times are seconds. All results are simulations.
The torque and reach limits are model assumptions, not hardware settings.
"""
import math
import numpy as np


def joint_map(m=0.5, h=0.04, g=2.6, delay=False):
    """Return F, G, K and the *local* closed-loop matrix for zero or one tick of delay."""
    if not (math.isfinite(m) and m >= 0 and math.isfinite(h) and h > 0
            and math.isfinite(g) and delay in (0, 1)):
        raise ValueError("Require finite m >= 0, h > 0, finite g and delay of 0 or 1")
    J = 0.12 + 0.60**2 * m
    # b = 1. Integrate J dv/dt = -v + u exactly at constant u.
    s = -math.expm1(-h / J)
    F = np.array([[1., J*s], [0., 1.-s]])
    G = np.array([h-J*s, s])
    K = np.array([-80., g-5.])
    # With delay, the third state is the torque waiting in the drive.
    if delay:
        A = np.block([[F, G[:, None]], [K[None, :], np.zeros((1, 1))]])
    else:
        A = F + np.outer(G, K)
    return F, G, K, A


def arm(m=0.5, h=0.04, g=2.6, delay=False, limit=12., duration=2.):
    """Angle and velocity at N+1 instants. Torque arrays cover N hold intervals."""
    F, G, K, A = joint_map(m, h, g, delay)
    if not (limit > 0 and math.isfinite(duration) and duration >= 0):
        raise ValueError("Require positive limit and nonnegative finite duration")
    n = math.floor(duration/h + 1e-12)
    X = np.empty((n+1, 2))
    X[0] = [0.25, 0.]
    request, applied = np.empty(n), np.empty(n)
    pending = 0.
    for k in range(n):
        request[k] = K @ X[k]
        command = np.clip(request[k], -limit, limit)
        applied[k] = pending if delay else command
        pending = command
        X[k+1] = F @ X[k] + G * applied[k]
    q, v = X.T
    return dict(t=np.arange(n+1)*h, q=q, v=v, request=request, u=applied,
                rho=float(max(abs(np.linalg.eigvals(A)))),
                clipped=int(np.sum(abs(request) > limit)),
                peak=float(max(abs(q))), final=float(abs(q[-1])),
                chord=1.2*abs(np.sin(q/2)))


def balance(x=0.10, v=0.30, d=0., steps=12, reach=0.30, gain=3.1):
    """Divergent offset z relative to the stance foot. x is already stance-relative.

    d is extra swing time in seconds, either constant or one value per step.
    Stop after the first sample outside the plotting range of +/-0.45 m.
    """
    if not (isinstance(steps, int) and steps > 0 and reach > 0
            and np.isfinite([x, v, reach, gain]).all()):
        raise ValueError("Invalid state, reach, gain or step count")
    dt = np.broadcast_to(np.asarray(d, dtype=float), (steps,))
    if not np.isfinite(dt).all() or np.any(dt < 0):
        raise ValueError("Extra swing times must be finite and nonnegative")
    a = np.exp(3*(0.30 + dt))
    z = [x + v/3]
    foot = []
    for ak in a:
        if abs(z[-1]) > 0.45:
            break
        foot.append(float(np.clip(gain*z[-1], -reach, reach)))
        z.append(ak*z[-1] - foot[-1])
    # Bounds are for the entire supplied set of step durations.
    mu = float(max(abs(a-gain)))
    return dict(z=np.asarray(z), foot=np.asarray(foot), a=a,
                local_factor=mu, one_step=reach/max(a),
                basin=reach/(max(a)-1) if mu < 1 else None)


def report():
    print("Joint   g  delay    rho   peak|q|  final|q|  end chord(mm)  clips")
    for g in (0., 2.6, 4.5):
        for delay in (False, True):
            r = arm(g=g, delay=delay)
            print(f"     {g:4.1f}    {int(delay)}   {r['rho']:.5f}  {r['peak']:.5f}   "
                  f"{r['final']:.6f}    {1e3*r['chord'][-1]:10.5f}    {r['clipped']}")
    print("Balance  z0(m)  extra(ms)  radius(m)  steps  last z(m)")
    for v, d in ((0.30, 0.), (0.33, 0.), (0.30, 0.01)):
        r = balance(v=v, d=d)
        print(f"         {r['z'][0]:.3f}     {1e3*d:4.0f}      {r['basin']:.6f}"
              f"    {len(r['foot']):2}    {r['z'][-1]: .7f}")


if __name__ == "__main__":
    report()
