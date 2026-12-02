"""Generate clean textbook figures for Unit 2 (Mean Width & Hilbert Space)."""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
os.makedirs(OUT_DIR, exist_ok=True)

INK = "#1E293B"
SEA = "#0F62FE"
CORAL = "#D9463E"
TEAL = "#0E8A74"
GOLD = "#D97706"
SLATE = "#64748B"
LIGHT_BG = "#F8FAFC"
LIGHT_BLUE = "#EFF6FF"
LIGHT_CORAL = "#FEF2F2"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.5,
    "figure.facecolor": "white",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
})


def save(fig, name):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {path}")


def fig_2_1_behrend_triangle():
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    ax.set_xlim(-1.2, 7.6)
    ax.set_ylim(-1.1, 3.1)
    ax.set_aspect("equal")
    ax.axis("off")

    pts = np.array([[0.0, 0.0], [3.4, 0.0], [1.4, 2.2]])
    # Edges
    ax.plot([pts[0, 0], pts[1, 0]], [pts[0, 1], pts[1, 1]], color=SEA, lw=3.0)
    ax.plot([pts[1, 0], pts[2, 0]], [pts[1, 1], pts[2, 1]], color=TEAL, lw=3.0)
    ax.plot([pts[2, 0], pts[0, 0]], [pts[2, 1], pts[0, 1]], color=CORAL, lw=3.0)

    ax.text(1.7, -0.28, "wire $i \\in [n]$", ha="center", fontsize=10, color=SEA, fontweight="bold")
    ax.text(2.75, 1.25, "wire $j \\in [n]$", ha="left", fontsize=10, color=TEAL, fontweight="bold")
    ax.text(0.45, 1.25, "wire $k \\in [n]$", ha="right", fontsize=10, color=CORAL, fontweight="bold")

    # Vertices + local Behrend filters
    filters = [
        (pts[0], "$a$", (-0.35, -0.35), "Keep $k - i \\in 2B$", (-0.15, -0.78)),
        (pts[1], "$b$", (0.35, -0.35), "Keep $j - i \\in B$", (3.4, -0.78)),
        (pts[2], "$z$", (0.0, 0.35), "Keep $k - j \\in B$", (1.4, 2.75)),
    ]
    for p, lab, loff, flab, fpos in filters:
        ax.scatter([p[0]], [p[1]], s=130, facecolor="white", edgecolor=INK, lw=2.2, zorder=5)
        ax.text(p[0] + loff[0], p[1] + loff[1], lab, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK)
        ax.text(fpos[0], fpos[1], flab, ha="center", va="center", fontsize=9.3, color=INK,
                bbox=dict(boxstyle="round,pad=0.28", facecolor=LIGHT_BG, edgecolor=SLATE, lw=1.0))

    # Right summary box
    summary = (
        "Behrend 3-AP-free set $B \\subseteq [n/3]$:\n"
        r"  $|B| = n^{1 - o(1)}$, no nonconstant $u, v, w \in B$" "\n"
        r"  with $u + v = 2w$." "\n\n"
        "Surviving triples $(i, j, k)$ satisfy:\n"
        r"  $(j - i) + (k - j) = k - i \in 2B$" "\n"
        r"  $\Rightarrow\; j - i = k - j \in B$!" "\n\n"
        "Result: diagonal of size\n"
        r"  $\lfloor n/3 \rfloor |B| = n^{2 - o(1)}$" "\n"
        r"$\Rightarrow\; 2\delta(\{a,b,z\}) \leq \mathrm{per}(\triangle abz)$"
    )
    ax.text(4.3, 1.0, summary, ha="left", va="center", fontsize=9.4, color=INK,
            bbox=dict(boxstyle="round,pad=0.5", facecolor=LIGHT_BLUE, edgecolor=SEA, lw=1.3))

    ax.set_title("Behrend's 3-AP-Free Restriction on a Triangle of $n$-Wires", fontsize=12, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_2_1_behrend_triangle.png")


def fig_2_2_mean_width_projections():
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.2))
    poly = np.array([[-1.1, -0.7], [0.9, -0.9], [1.4, 0.2], [0.4, 1.2], [-0.9, 0.8]])

    # Left: Projection onto direction u
    ax = axes[0]
    ax.add_patch(patches.Polygon(poly, closed=True, facecolor=LIGHT_BLUE, edgecolor=INK, lw=2.0, zorder=3))
    theta = np.deg2rad(28)
    u = np.array([np.cos(theta), np.sin(theta)])
    line_t = np.linspace(-2.1, 2.2, 50)
    ax.plot(line_t * u[0], line_t * u[1], color=SLATE, ls="--", lw=1.3)

    projs = poly @ u
    imax, imin = np.argmax(projs), np.argmin(projs)
    pmin, pmax = projs[imin], projs[imax]

    # Highlight upper and lower chains
    for idx in range(len(poly)):
        p1, p2 = poly[idx], poly[(idx + 1) % len(poly)]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=INK, lw=2.0, zorder=4)

    for idx in (imin, imax):
        v = poly[idx]
        proj_pt = (v @ u) * u
        ax.plot([v[0], proj_pt[0]], [v[1], proj_pt[1]], color=CORAL, ls=":", lw=1.8)
        ax.scatter([v[0]], [v[1]], s=80, color=CORAL, zorder=6)

    ax.plot([pmin * u[0], pmax * u[0]], [pmin * u[1], pmax * u[1]], color=CORAL, lw=4.2, zorder=5)
    ax.annotate("", xy=(1.95 * u[0], 1.95 * u[1]), xytext=(1.35 * u[0], 1.35 * u[1]),
                arrowprops=dict(arrowstyle="-|>", color=SEA, lw=2.2))
    ax.text(2.02 * u[0], 2.02 * u[1] + 0.12, "$u$", color=SEA, fontsize=11, fontweight="bold")
    ax.text(0.1, -1.55, r"Projected width $= s_K(u) + s_K(-u) = \frac{1}{2}\sum_e |\langle u, e \rangle|$",
            ha="center", fontsize=9.8, color=CORAL, fontweight="bold")
    ax.set_title("1. Two Monotone Chains Between Extreme Vertices", fontsize=10.5, fontweight="bold", color=INK)
    ax.set_xlim(-2.1, 2.2)
    ax.set_ylim(-1.85, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")

    # Right: Averaging over angles -> half perimeter
    ax = axes[1]
    angles = np.linspace(0, 2 * np.pi, 360)
    widths = []
    for a in angles:
        uu = np.array([np.cos(a), np.sin(a)])
        pr = poly @ uu
        widths.append(pr.max() - pr.min())
    widths = np.array(widths)
    perim = sum(np.linalg.norm(poly[(i + 1) % len(poly)] - poly[i]) for i in range(len(poly)))
    # Normalized width: (pi/2) * width(u) averages to perim/2!
    norm_w = (np.pi / 4.0) * widths

    ax.plot(np.rad2deg(angles), norm_w, color=SEA, lw=2.2, label=r"$\frac{\pi}{4}(s_K(u)+s_K(-u))$")
    ax.axhline(perim / 2.0, color=CORAL, ls="--", lw=2.0, label=f"Mean = $P/2 = {perim/2:.2f}$")
    ax.set_xlabel("Direction angle $\\theta$ (degrees)")
    ax.set_ylabel("Normalized projected width")
    ax.set_title("2. Average Over All Directions = Half Perimeter $P/2$", fontsize=10.5, fontweight="bold", color=INK)
    ax.legend(loc="lower right", frameon=True, fontsize=9.2)
    ax.grid(alpha=0.25)

    fig.tight_layout()
    save(fig, "fig_2_2_mean_width_projections.png")


def fig_2_2_triangle_minkowski():
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6))
    T = np.array([[0.0, 0.0], [1.6, 0.2], [0.5, 1.35]])
    negT = -T

    # Edges of T
    e1 = T[1] - T[0]
    e2 = T[2] - T[1]
    e3 = T[0] - T[2]

    # Panel 1: T and -T
    ax = axes[0]
    ax.add_patch(patches.Polygon(T, closed=True, facecolor=LIGHT_BLUE, edgecolor=SEA, lw=2.2))
    ax.add_patch(patches.Polygon(negT, closed=True, facecolor=LIGHT_CORAL, edgecolor=CORAL, lw=2.2))
    ax.text(0.7, 0.5, "$T$", ha="center", va="center", fontsize=13, fontweight="bold", color=SEA)
    ax.text(-0.7, -0.5, "$-T$", ha="center", va="center", fontsize=13, fontweight="bold", color=CORAL)
    ax.scatter([0], [0], s=40, color=INK, zorder=5)
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.7, 1.7)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(a) Triangle $T$ and $-T$", fontsize=10.5, fontweight="bold", color=INK)

    # Panel 2: T + (-T) hexagon
    ax = axes[1]
    # Vertices of T + (-T) are pairwise differences T[i] - T[j]
    diffs = np.array([T[i] - T[j] for i in range(3) for j in range(3) if i != j])
    ang = np.arctan2(diffs[:, 1], diffs[:, 0])
    hex_pts = diffs[np.argsort(ang)]
    ax.add_patch(patches.Polygon(hex_pts, closed=True, facecolor="#ECFDF5", edgecolor=TEAL, lw=2.2))
    ax.text(0, 0, "$T + (-T)$", ha="center", va="center", fontsize=12, fontweight="bold", color=TEAL)
    ax.scatter(hex_pts[:, 0], hex_pts[:, 1], s=45, color=INK, zorder=5)
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.7, 1.7)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(b) Minkowski Sum $T + (-T)$", fontsize=10.5, fontweight="bold", color=TEAL)

    # Panel 3: Sum of the 3 edge segments
    ax = axes[2]
    ax.add_patch(patches.Polygon(hex_pts, closed=True, facecolor="#FFFBEB", edgecolor=SLATE, lw=1.4, ls="--"))
    colors = [SEA, CORAL, GOLD]
    elabs = ["$e_1$", "$e_2$", "$e_3$"]
    # Draw edges of hexagon colored by which edge vector they match
    for k in range(6):
        p1, p2 = hex_pts[k], hex_pts[(k + 1) % 6]
        vec = p2 - p1
        # Match to +/- e1, e2, e3
        for idx, ev in enumerate([e1, e2, e3]):
            if np.allclose(vec, ev) or np.allclose(vec, -ev):
                ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=colors[idx], lw=3.2)
                mid = 0.5 * (p1 + p2)
                out = mid / (np.linalg.norm(mid) + 1e-9) * 0.25
                ax.text(mid[0] + out[0], mid[1] + out[1], elabs[idx], ha="center", va="center",
                        fontsize=10, fontweight="bold", color=colors[idx])
                break
    ax.text(0, 0, "$[0,e_1]+[0,e_2]+[0,e_3]$", ha="center", va="center", fontsize=9.8, fontweight="bold", color=INK)
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.7, 1.7)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(c) Equal to Sum of 3 Edge Segments!", fontsize=10.5, fontweight="bold", color=INK)

    fig.suptitle(r"The Key Geometric Identity: $T + (-T) = [0, e_1] + [0, e_2] + [0, e_3]$ (up to translation)",
                 fontsize=11.5, fontweight="bold", color=INK, y=0.99)
    fig.tight_layout()
    save(fig, "fig_2_2_triangle_minkowski.png")


def fig_2_3_crossing_sharpness():
    fig, ax = plt.subplots(figsize=(6.4, 5.0))
    t, u = 1.2, 0.8
    a = np.hypot(t, u)
    zp = np.array([t, u]) / a
    zm = np.array([t, -u]) / a
    eps = 0.42

    # Unit circle
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), color="#CBD5E1", ls="--", lw=1.4)

    # Terminals at +-e1, +-e2
    pts = {"xp": (1, 0), "xm": (-1, 0), "yp": (0, 1), "ym": (0, -1)}
    labs = {"xp": "$X_+ = +e_1$", "xm": "$X_- = -e_1$", "yp": "$Y_+ = +e_2$", "ym": "$Y_- = -e_2$"}
    offs = {"xp": (0.34, 0), "xm": (-0.36, 0), "yp": (0, 0.16), "ym": (0, -0.18)}

    # Draw T_+ centers +-eps z_+
    c1, c2 = eps * zp, -eps * zp
    for p in (pts["xp"], pts["yp"]):
        ax.plot([p[0], c1[0]], [p[1], c1[1]], color=SEA, lw=2.0)
    for p in (pts["xm"], pts["ym"]):
        ax.plot([p[0], c2[0]], [p[1], c2[1]], color=SEA, lw=2.0)
    ax.plot([c1[0], c2[0]], [c1[1], c2[1]], color=CORAL, lw=3.2, label=r"Internal wire along $z_+ = (te_1 + ue_2)/\sqrt{t^2+u^2}$")
    ax.scatter([c1[0], c2[0]], [c1[1], c2[1]], s=75, facecolor="white", edgecolor=CORAL, lw=2.2, zorder=6)
    ax.text(c1[0] + 0.15, c1[1] + 0.12, r"$+\varepsilon z_+$", color=CORAL, fontsize=10, fontweight="bold")
    ax.text(c2[0] - 0.18, c2[1] - 0.16, r"$-\varepsilon z_+$", color=CORAL, fontsize=10, fontweight="bold")

    # Show z_- direction faintly
    ax.plot([-eps * zm[0], eps * zm[0]], [-eps * zm[1], eps * zm[1]], color=TEAL, lw=2.0, ls=":",
            label=r"Second cut axis $z_- = (te_1 - ue_2)/\sqrt{t^2+u^2}$")

    for k, (x, y) in pts.items():
        ax.scatter([x], [y], s=85, color=INK, zorder=7)
        ax.text(x + offs[k][0], y + offs[k][1], labs[k], ha="center", va="center", fontsize=10, fontweight="bold", color=INK)

    ax.set_xlim(-1.65, 1.65)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.14), frameon=True, fontsize=9)
    ax.axis("off")
    ax.set_title(r"Sharpness of Crossing Exponent: $\lim \frac{\log_2 R_n}{n} = \sqrt{t^2 + u^2}$",
                 fontsize=11.5, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_2_3_crossing_sharpness.png")


if __name__ == "__main__":
    fig_2_1_behrend_triangle()
    fig_2_2_mean_width_projections()
    fig_2_2_triangle_minkowski()
    fig_2_3_crossing_sharpness()
    print("All Unit 2 figures generated successfully.")
