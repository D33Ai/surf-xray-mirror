"""Deterministic two-dimensional, inviscid streamfunction solve around a board planform.

This is a reduced flow visualization model, not a three-dimensional free-surface
surfboard CFD calculation or a measurement of the filmed ride.
"""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import binary_dilation

OUT = Path(__file__).resolve().parent


def halfwidth(x):
    x = np.asarray(x)
    # Rounded tail at x=-1; finer nose at x=+1. Max halfwidth ~0.30.
    return 0.296 * np.maximum(1-x, 0)**0.62 * np.maximum(1+x, 0)**0.45


def inside_board(x, y):
    return (np.abs(x) <= 1) & (np.abs(y) <= halfwidth(x))


def main():
    # Larger numerical domain makes outer boundary influence less conspicuous.
    x = np.linspace(-3., 3., 481)
    y = np.linspace(-1.7, 1.7, 273)
    dx, dy = x[1]-x[0], y[1]-y[0]
    xx, yy = np.meshgrid(x, y)
    solid = inside_board(xx, yy)
    fixed = solid.copy()
    fixed[[0, -1], :] = True
    fixed[:, [0, -1]] = True
    psi = -yy.copy()  # uniform incoming water toward -x
    psi[solid] = 0.0  # impermeable board: constant streamfunction
    free = ~fixed
    idx = np.full(free.shape, -1, dtype=np.int32)
    idx[free] = np.arange(free.sum(), dtype=np.int32)
    iy, ix = np.nonzero(free)
    rows = [idx[free]]
    cols = [idx[free]]
    vals = [np.full(free.sum(), 2/dx**2 + 2/dy**2)]
    rhs = np.zeros(free.sum())
    for oy, ox, c in [(0, -1, 1/dx**2), (0, 1, 1/dx**2), (-1, 0, 1/dy**2), (1, 0, 1/dy**2)]:
        niy, nix = iy+oy, ix+ox
        nidx = idx[niy, nix]
        nf = nidx >= 0
        rows.append(idx[iy[nf], ix[nf]])
        cols.append(nidx[nf])
        vals.append(np.full(nf.sum(), -c))
        rhs[~nf] += c * psi[niy[~nf], nix[~nf]]
    A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(free.sum(),)*2).tocsr()
    sol = spsolve(A, rhs)
    psi[free] = sol
    residual = A @ sol - rhs
    dpsidy, dpsidx = np.gradient(psi, dy, dx)
    u, v = dpsidy, -dpsidx
    u[solid] = 0; v[solid] = 0
    ru = RegularGridInterpolator((y, x), u, bounds_error=False, fill_value=0)
    rv = RegularGridInterpolator((y, x), v, bounds_error=False, fill_value=0)

    def vel(p):
        q = np.asarray(p)[..., ::-1]
        return np.column_stack([ru(q), rv(q)])

    # Integration runs in dimensionless time for U_infinity=1. The renderer can
    # scale its temporal rate independently; streamlines remain spatially fixed.
    offsets = np.array([0.018, 0.035, 0.060, 0.090, 0.130, 0.180, 0.240, 0.310, 0.390, 0.480, 0.600])
    seeds = np.concatenate([-offsets[::-1], offsets])
    lines, times, min_clearances = [], [], []
    for sy in seeds:
        p = np.array([1.80, sy], dtype=float)
        hist, thist = [p.copy()], [0.0]
        dt = 0.0035
        for it in range(2000):
            k1 = vel(p[None])[0]
            k2 = vel((p+dt*k1/2)[None])[0]
            k3 = vel((p+dt*k2/2)[None])[0]
            k4 = vel((p+dt*k3)[None])[0]
            p = p + dt*(k1 + 2*k2 + 2*k3 + k4)/6
            hist.append(p.copy()); thist.append((it+1)*dt)
            if p[0] <= -1.8:
                break
        hist = np.asarray(hist)
        thist = np.asarray(thist)
        dist = np.r_[0, np.cumsum(np.linalg.norm(np.diff(hist, axis=0), axis=1))]
        s = np.linspace(0, dist[-1], 512)
        line = np.column_stack([np.interp(s, dist, hist[:, 0]), np.interp(s, dist, hist[:, 1])])
        ts = np.interp(s, dist, thist)
        lines.append(line)
        times.append(ts)
        overlap = inside_board(line[:,0], line[:,1])
        if overlap.any():
            raise RuntimeError(f'Streamline at offset {sy} intersects the board.')
        near = np.abs(line[:,0]) < 1
        min_clearances.append(float(np.min(np.abs(line[near,1])-halfwidth(line[near,0]))))
    lines, times = np.asarray(lines), np.asarray(times)

    gx = np.linspace(-1.8, 1.8, 321)
    gy = np.linspace(-0.8, 0.8, 145)
    gxx, gyy = np.meshgrid(gx, gy)
    query = np.column_stack([gyy.ravel(), gxx.ravel()])
    gu, gv = ru(query).reshape(gxx.shape), rv(query).reshape(gxx.shape)
    gsolid = inside_board(gxx, gyy)
    theta = np.linspace(0, 2*np.pi, 301)
    bx = np.cos(theta)
    by = halfwidth(bx) * np.sign(np.sin(theta))
    outline = np.column_stack([bx, by])
    np.savez_compressed(OUT/'board_flow.npz', x=gx, y=gy, u=gu, v=gv,
                        solid=gsolid, streamline_xy=lines,
                        streamline_time=times, seed_offsets=seeds,
                        board_outline=outline,
                        incoming_velocity=np.array([-1.,0.]),
                        solver_psi=psi.astype(np.float32), solver_x=x, solver_y=y)
    dvdy, dvdx = np.gradient(v, dy, dx)
    dudy, dudx = np.gradient(u, dy, dx)
    valid = ~binary_dilation(solid, iterations=3)
    valid[[0,1,-2,-1],:] = False
    valid[:,[0,1,-2,-1]] = False
    stats = dict(model='2D inviscid incompressible streamfunction Laplace solve',
                 solver_shape=list(psi.shape), display_shape=list(gu.shape),
                 unknown_count=int(free.sum()),
                 residual_relative_l2=float(np.linalg.norm(residual)/np.linalg.norm(rhs)),
                 residual_max=float(np.max(np.abs(residual))),
                 divergence_max_away_from_body=float(np.max(np.abs(dudx[valid]+dvdy[valid]))),
                 streamline_count=len(seeds), points_per_streamline=512,
                 streamline_board_intersections=0,
                 minimum_streamline_clearance=float(min(min_clearances)),
                 incoming_velocity=[-1,0],
                 source_time_or_speed_calibration=False,
                 limits=['No viscosity or turbulent wake', 'No free-surface, spray, waves, or underside pressure', 'Not calibrated to real-world water speed or board pose'])
    (OUT/'validation.json').write_text(json.dumps(stats, indent=2)+'\n')
    print(json.dumps(stats, indent=2))

    # Diagnostic image only: parent will use a much fainter rendering.
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(12,5), dpi=130, facecolor='#102026')
    ax.set_facecolor('#102026')
    for line in lines:
        ax.plot(line[:,0], line[:,1], color='#557e87', lw=.8, alpha=.7)
    ax.fill(outline[:,0], outline[:,1], color='#20505b', edgecolor='#5e8d92', linewidth=.7)
    ax.set(xlim=(-1.8,1.8), ylim=(-.8,.8), aspect='equal')
    ax.axis('off')
    fig.tight_layout(pad=0)
    fig.savefig(OUT/'flow_diagnostic.png', facecolor=fig.get_facecolor())


if __name__ == '__main__':
    main()
