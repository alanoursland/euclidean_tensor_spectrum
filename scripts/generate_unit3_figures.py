"""Generate clean textbook figures for Unit 3 (Part II: Cube Exclusion, Ports, Catalysts, Routing, Width)."""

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


def fig_3_1_cube_exclusion():
    fig, axes = plt.subplots(1, 3, figsize=(10.6, 3.5))

    # Project 3D cube vertices cleanly
    verts3d = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], dtype=float) - 0.5
    P = np.array([[1.0, 0.45, 0.0], [0.0, 0.32, 1.0]])  # 2x3 isometric-like projection
    pts = (verts3d @ P.T)
    edges = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(verts3d[i] - verts3d[j])) == 1]

    # Panel 1: Corners only
    ax = axes[0]
    ax.scatter(pts[:, 0], pts[:, 1], s=85, color=CORAL, zorder=5)
    for i, j in edges:
        ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]], color="#CBD5E1", ls=":", lw=1.2)
    ax.set_title("1. Approximate $Q_{k+1}$ Corners\n(Ultralimit $\\Rightarrow$ exact corners)", fontsize=10, fontweight="bold", color=INK)
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.0, 1.0)
    ax.set_aspect("equal")
    ax.axis("off")

    # Panel 2: Filled solid cube via CAT(0)
    ax = axes[1]
    # Shade front/top/side faces
    hull_order = [0, 4, 6, 7, 3, 1]
    ax.add_patch(patches.Polygon(pts[hull_order], closed=True, facecolor=LIGHT_BLUE, edgecolor="none", alpha=0.85))
    for i, j in edges:
        ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]], color=SEA, lw=2.0)
    ax.scatter(pts[:, 0], pts[:, 1], s=60, color=INK, zorder=5)
    ax.scatter([0], [0], s=80, color=CORAL, zorder=6)
    ax.text(0.12, -0.14, "center", fontsize=9, color=CORAL, fontweight="bold")
    ax.set_title("2. Cube Filling (Ch. 1.4)\n(Solid isometric cube $[0,1]^{k+1}$)", fontsize=10, fontweight="bold", color=SEA)
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.0, 1.0)
    ax.set_aspect("equal")
    ax.axis("off")

    # Panel 3: Blow up to R^{k+1}
    ax = axes[2]
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (0.65, 0.48), (-0.65, -0.48)]:
        ax.annotate("", xy=(0.95 * dx, 0.95 * dy), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.0))
    ax.add_patch(patches.Polygon(pts[hull_order] * 0.4, closed=True, facecolor=LIGHT_BLUE, edgecolor=SEA, lw=1.4, alpha=0.7))
    ax.text(0.0, -1.08, r"Contradicts maximality of $k$!", ha="center", fontsize=9.8, color=CORAL, fontweight="bold")
    ax.set_title("3. Rescale $\\to \\infty$ About Center\n(Full $(k+1)$-flat $\\mathbb{R}^{k+1}$!)", fontsize=10, fontweight="bold", color=TEAL)
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.1)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.suptitle(r"Why Maximal Flat Dimension $k$ Uniformly Excludes the $(k+1)$-Cube $Q_{k+1}$",
                 fontsize=11.8, fontweight="bold", color=INK, y=0.99)
    fig.tight_layout()
    save(fig, "fig_3_1_cube_exclusion.png")


def fig_3_2_port_graph_poincare():
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.9))
    n = 10
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    pts = np.column_stack([np.cos(ang), np.sin(ang)])

    # Left: All-pairs clique
    ax = axes[0]
    for i in range(n):
        for j in range(i + 1, n):
            ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]], color=CORAL, lw=0.85, alpha=0.45)
    ax.scatter(pts[:, 0], pts[:, 1], s=75, color=INK, zorder=5)
    ax.set_title("Dense All-Pairs Demands $\\mathcal{V}(x)$\n(Degree $N - 1$, blows up during compression)",
                 fontsize=10.2, fontweight="bold", color=CORAL)
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Right: Sparse 3-regular expander-like graph
    ax = axes[1]
    sparse_edges = [(i, (i + 1) % n) for i in range(n)] + [(i, (i + 3) % n) for i in range(0, n, 2)] + [(1, 6), (3, 8), (5, 0), (7, 2), (9, 4)]
    for i, j in sparse_edges:
        ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]], color=TEAL, lw=1.9, alpha=0.85)
    ax.scatter(pts[:, 0], pts[:, 1], s=75, color=INK, zorder=5)
    ax.set_title("Sparse Port Graph $\\mathcal{E}_G(x)$\n(Bounded degree $d_0$, uniform $\\mathcal{V}(x) \\leq \\gamma \\mathcal{E}_G(x)$!)",
                 fontsize=10.2, fontweight="bold", color=TEAL)
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.suptitle("Port Graphs: Replacing Dense Demands with Bounded-Degree Nonlinear Expanders",
                 fontsize=11.5, fontweight="bold", color=INK, y=0.99)
    fig.tight_layout()
    save(fig, "fig_3_2_port_graph_poincare.png")


def fig_3_3_catalyst_frame():
    fig, ax = plt.subplots(figsize=(7.0, 4.8))
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.85, 1.85)
    ax.set_aspect("equal")
    ax.axis("off")

    # Axes
    ax.plot([-1.4, 1.4], [0, 0], color=SEA, lw=3.0, zorder=2)
    ax.plot([0, 0], [-1.4, 1.4], color=CORAL, lw=3.0, zorder=2)

    # Catalyst ports
    for x, y, lab, col, ox, oy in [
        (-1.4, 0, "$-e_1$\n($b_1$ ports)", SEA, -0.45, 0),
        (1.4, 0, "$+e_1$\n($b_1$ ports)", SEA, 0.45, 0),
        (0, -1.4, "$-e_2$ ($b_2$ ports)", CORAL, 0, -0.26),
        (0, 1.4, "$+e_2$ ($b_2$ ports)", CORAL, 0, 0.26),
    ]:
        ax.scatter([x], [y], s=110, color=col, zorder=5)
        ax.text(x + ox, y + oy, lab, ha="center", va="center", fontsize=9.8, fontweight="bold", color=col)

    # Origin data box
    ax.add_patch(FancyBboxPatch((-0.42, -0.32), 0.84, 0.64, boxstyle="round,pad=0.08",
                                facecolor="white", edgecolor=INK, lw=2.2, zorder=6))
    ax.text(0, 0, "Data\n$f$ at $0$", ha="center", va="center", fontsize=10, fontweight="bold", color=INK, zorder=7)

    # Formula banner
    ax.text(0, -1.78, r"Gap $D$:  $H(X - f \otimes I_X) \leq h_X - D$,   where $h_X = 2(b_1 + \cdots + b_k)$",
            ha="center", fontsize=10, color=INK,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=LIGHT_BG, edgecolor=INK, lw=1.1))
    ax.set_title("Catalytic Approximation on an Ordered Euclidean Frame ($k = 2$)", fontsize=11.5, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_3_3_catalyst_frame.png")


def fig_3_4_catalyst_ruler():
    fig, ax = plt.subplots(figsize=(9.5, 4.0))
    ax.set_xlim(-0.8, 9.8)
    ax.set_ylim(-1.6, 2.8)
    ax.axis("off")

    # Chain of H short moves
    xs = np.linspace(0.8, 6.2, 6)
    ys = np.array([0.0, 0.25, 0.1, 0.4, 0.2, 0.5])
    ax.plot(xs, ys, color=INK, lw=2.4, zorder=4)
    ax.scatter(xs, ys, s=75, color=INK, zorder=5)
    ax.text(xs[0] - 0.15, ys[0] - 0.35, "$v_0$", fontsize=10.5, fontweight="bold", color=INK)
    ax.text(xs[-1] + 0.15, ys[-1] - 0.35, "$v_H$", fontsize=10.5, fontweight="bold", color=INK)
    ax.text(3.5, -0.45, r"Chain of $H$ moves (each measured displacement $> \tau$)", ha="center", fontsize=9.8, color=INK)

    # Far catalyst end at +M e_j
    far = np.array([8.8, 0.3])
    ax.scatter([far[0]], [far[1]], s=130, color=SEA, zorder=6)
    ax.text(far[0], far[1] + 0.42, "Far catalyst end\n$+M e_j$", ha="center", fontsize=9.8, color=SEA, fontweight="bold")
    for idx in (0, -1):
        ax.plot([xs[idx], far[0]], [ys[idx], far[1]], color=SEA, ls="--", lw=1.6, alpha=0.8)
    ax.text(7.5, -0.35, r"Long wires read $\langle u, e_j \rangle$", ha="center", fontsize=9.2, color=SEA)

    # Shortcut probe link
    ax.annotate("", xy=(xs[-1], ys[-1] + 0.12), xytext=(xs[0], ys[0] + 0.12),
                arrowprops=dict(arrowstyle="<->", color=CORAL, lw=2.8, connectionstyle="arc3,rad=-0.35"))
    ax.text(3.5, 1.75, "Shortcut Probe Link (length $1$)\nForces displacements to shrink $\\Rightarrow$ Bregman surplus $\\frac{s}{2}\\mathcal{D}_f(x', x) > P$!",
            ha="center", fontsize=9.6, color=CORAL, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.35", facecolor=LIGHT_CORAL, edgecolor=CORAL, lw=1.2))

    ax.set_title("Local Probing: Catalyst Rulers + Cube Exclusion Make Shortcut Probes Profitable",
                 fontsize=11.5, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_3_4_catalyst_ruler.png")


def fig_3_5_width_profile_trap():
    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    a = np.linspace(1.0, 4.5, 400)
    r_star = 0.60
    e0 = 0.04
    b0 = 0.72  # 1 - r_* = 0.40 < b0 < 1
    plateau = r_star / 3.0
    t = 0.45

    # Smooth barrier u(a): linear on [1, 1+t], smoothly flattening to plateau
    u = np.where(
        a <= 1 + t,
        r_star + e0 - b0 * (a - 1),
        plateau + (r_star + e0 - b0 * t - plateau) * np.exp(-2.8 * (a - (1 + t)))
    )

    ax.plot(a, u, color=SEA, lw=2.8, label=r"Barrier $u(a)$ (with $0 \leq -u'(a) < 1$)")
    ax.axhline(r_star, color=CORAL, ls="--", lw=1.8, label=r"Hypothetical $r_* = r(1) > 0$")
    ax.axhline(plateau, color=TEAL, ls=":", lw=1.8, label=r"Plateau $r_*/3 \geq r_\infty$")
    ax.axvline(1 + t, color=SLATE, ls=":", lw=1.4)
    ax.scatter([1 + t], [r_star + e0 - b0 * t], s=75, color=GOLD, zorder=6, label=r"Evaluation point $a = 1 + t$")

    # Annotation
    ax.annotate("Steep drop here beats $r_*$\nin radix packing bound!",
                xy=(1 + t, r_star + e0 - b0 * t), xytext=(2.05, 0.48),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5),
                fontsize=9.5, color=INK,
                bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_BG, edgecolor=GOLD, lw=1.2))

    ax.set_xlabel("Payload width exponent $a = \\log_h w$")
    ax.set_ylabel("Overhead exponent $r(a)$")
    ax.set_ylim(0, 0.78)
    ax.set_xlim(0.95, 4.5)
    ax.legend(loc="upper right", frameon=True, fontsize=8.8)
    ax.grid(alpha=0.25)
    ax.set_title(r"Closing the Induction Trap: If $r_* > 0$, Packing Gives $r_* < r_*$ $\Rightarrow$ $r_* = 0$!",
                 fontsize=11.2, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_3_5_width_profile_trap.png")


if __name__ == "__main__":
    fig_3_1_cube_exclusion()
    fig_3_2_port_graph_poincare()
    fig_3_3_catalyst_frame()
    fig_3_4_catalyst_ruler()
    fig_3_5_width_profile_trap()
    print("All Unit 3 figures generated successfully.")
