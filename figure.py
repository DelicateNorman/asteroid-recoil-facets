"""Display the reference pattern, planar deficit, and spherical estimates."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

navy, green, orange, gray = "#143555", "#007467", "#B34E1D", "#526678"
plt.rcParams.update(
    {
        "font.size": 10,
        "axes.titleweight": "bold",
        "axes.titlecolor": navy,
        "text.color": navy,
        "xtick.color": gray,
        "ytick.color": gray,
        "axes.labelcolor": gray,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#C6D1D6",
    }
)
fig = plt.figure(figsize=(7.1, 8), layout="constrained")
grid = fig.add_gridspec(3, 2, height_ratios=[1, 1.15, 1.17])
for i, D in enumerate([1.5, 1.91]):
    ax = fig.add_subplot(grid[0, i])
    b = np.sqrt(2 * D - D**2)
    P = np.array([[1, 0], [D - 1, b], [1 - D, b], [-1, 0], [1 - D, -b], [D - 1, -b]])
    for k in range(-2, 3):
        for j in range(-6, 7):
            z = np.array([k * D, (2 * j + k % 2) * b])
            ax.add_patch(
                Polygon(
                    P + z,
                    facecolor="#CEEAE3" if not (k or j) else "#F5F8FA",
                    edgecolor=gray,
                    lw=0.9,
                )
            )
            ax.plot(*z, ".", ms=4, c=navy)
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=orange, lw=1.3, ls="--"))
    ax.set(xlim=(-2.5, 2.5), ylim=(-1.4, 1.4), aspect="equal")
    ax.set_axis_off()
    ax.set_title(f"D = {D:g}    /    q = {1 / (2 * b * D):.3f}", loc="left")
ax = fig.add_subplot(grid[1, :])
D = np.linspace(1.5, 1.969, 401)
q = 1 / (2 * D * np.sqrt(2 * D - D**2))
F = (D - 1) * (2 * D - 3) / 6
U = 1 / 6 - 1 / (64 * q * q)
ax.fill_between(q, F, U, color="#F9E4D5")
ax.plot(q, U, c=orange, label="Universal upper bound")
ax.plot(q, F, c=green, lw=2, label="Staggered columns")
ax.set(
    xlabel="Sites per unit area q", ylabel="Directional moment J", xlim=(q[0], q[-1])
)
ax.legend(loc="lower right", frameon=False)
ax.set_title("Planar patch", loc="left")
ax = fig.add_subplot(grid[2, :])
data = np.array(
    [
        [int(line.split()[i]) for i in [1, -2, -1]]
        for line in Path("audit_output.txt").read_text().splitlines()
        if line.startswith("budget")
    ]
)
q = data[:, 0]
L, U = data[:, 1] / 1e8, data[:, 2] / 1e8
C = 2 * np.pi / 9
ax.axhline(9.231805257485, color=orange, ls="--", label="High-budget limit")
ax.vlines(q, q * q * (C - U), q * q * (C - L), color=navy, lw=2)
ax.scatter(q, q * q * (C - L), s=29, c=green, zorder=4, label="128-band construction")
ax.set(
    xlabel="Scaled face budget Q",
    ylabel=r"$Q^2(2\pi/9-M)$",
    xlim=(4, 54),
    ylim=(8.9, 14.3),
)
ax.legend(frameon=False, loc="upper right")
ax.set_title("Asteroid torque loss after the thin-shell limit", loc="left")
fig.savefig("facets.png", dpi=200)
