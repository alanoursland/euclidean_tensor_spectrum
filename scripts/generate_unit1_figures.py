"""Generate clean textbook figures for Unit 1 (Spectral Geometry & CAT(0) Curvature)."""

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


def fig_1_2_interval_and_star():
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.6))

    # Left: Interval subdivision
    ax = axes[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")
    ax.set_title("(a) Interval Extension: Insert $p$ between $a$ and $b$", fontsize=11, fontweight="bold", color=INK)

    ax.plot([1.2, 8.8], [2.1, 2.1], color=SLATE, lw=2.0, ls=":")
    ax.plot([1.2, 4.2], [2.1, 2.1], color=SEA, lw=3.0)
    ax.plot([4.2, 8.8], [2.1, 2.1], color=TEAL, lw=3.0)
    ax.scatter([1.2, 8.8], [2.1, 2.1], s=110, color=INK, zorder=5)
    ax.scatter([4.2], [2.1], s=150, facecolor="white", edgecolor=CORAL, lw=2.5, zorder=6)

    ax.text(1.2, 1.55, "$a$", ha="center", fontsize=12, fontweight="bold", color=INK)
    ax.text(8.8, 1.55, "$b$", ha="center", fontsize=12, fontweight="bold", color=INK)
    ax.text(4.2, 1.5, "$p$ (new site)", ha="center", fontsize=10.5, fontweight="bold", color=CORAL)

    ax.text(2.7, 2.45, r"$\lambda_a = d_{F'}(a, p)$", ha="center", fontsize=10, color=SEA, fontweight="bold")
    ax.text(6.5, 2.45, r"$\lambda_b = d_{F'}(p, b)$", ha="center", fontsize=10, color=TEAL, fontweight="bold")
    ax.text(5.0, 0.7, r"$\lambda_a + \lambda_b = d_F(a, b)$, all old prices $F'(\iota T) = F(T)$ preserved",
            ha="center", fontsize=9.5, color=INK,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=LIGHT_BG, edgecolor=SLATE, lw=1.0))

    # Right: Star duality
    ax = axes[1]
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-2.3, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("(b) Star Duality: Optimal Center $p$", fontsize=11, fontweight="bold", color=INK)

    angles = np.deg2rad([20, 105, 195, 290])
    radii = [1.85, 1.65, 1.8, 1.7]
    weights = ["$w_1$", "$w_2$", "$w_3$", "$w_4$"]
    sites = ["$s_1$", "$s_2$", "$s_3$", "$s_4$"]
    center = np.array([0.05, -0.05])

    for ang, r, w, s in zip(angles, radii, weights, sites):
        pt = np.array([r * np.cos(ang), r * np.sin(ang)])
        ax.plot([center[0], pt[0]], [center[1], pt[1]], color=SEA, lw=2.3, zorder=3)
        mid = 0.52 * pt + 0.48 * center
        perp = np.array([-np.sin(ang), np.cos(ang)]) * 0.24
        ax.text(mid[0] + perp[0], mid[1] + perp[1], w, ha="center", va="center", fontsize=9.5, color=SEA, fontweight="bold")
        ax.scatter([pt[0]], [pt[1]], s=90, color=INK, zorder=5)
        ax.text(pt[0] * 1.18, pt[1] * 1.18, s, ha="center", va="center", fontsize=10.5, color=INK, fontweight="bold")

    ax.scatter([center[0]], [center[1]], s=150, facecolor="white", edgecolor=CORAL, lw=2.5, zorder=6)
    ax.text(center[0] + 0.28, center[1] - 0.28, "$p$", fontsize=11, fontweight="bold", color=CORAL)
    ax.text(0, -2.05, r"$g_F(w) = \min_{F' \supseteq F} \sum_i w_i d_{F'}(p, i)$", ha="center", fontsize=9.8, color=INK,
            bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_BG, edgecolor=SEA, lw=1.0))

    fig.tight_layout()
    save(fig, "fig_1_2_interval_and_star.png")


def fig_1_3_exterior_two_paths():
    fig, ax = plt.subplots(figsize=(10.0, 4.1))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.6)
    ax.axis("off")

    # Column headers for sites A, C, B
    xs = [1.6, 5.5, 9.4]
    names = ["Site $A$", "Site $C = [A,B]_u$", "Site $B$"]
    for x, name in zip(xs, names):
        ax.add_patch(FancyBboxPatch((x - 1.15, 0.4), 2.3, 3.6, boxstyle="round,pad=0.1",
                                    facecolor=LIGHT_BG, edgecolor="#CBD5E1", ls="--", lw=1.2))
        ax.text(x, 3.8, name, ha="center", va="center", fontsize=10.5, fontweight="bold", color=INK)

    # Row 1: D_j L_i (uses T_B^n at B)
    y1 = 2.85
    ax.text(0.15, y1, "Term 1\n($D_j L_i$)", ha="left", va="center", fontsize=9.5, fontweight="bold", color=SEA)
    ax.add_patch(FancyBboxPatch((1.05, y1 - 0.28), 1.1, 0.56, boxstyle="round,pad=0.06", facecolor="white", edgecolor=SEA, lw=1.6))
    ax.text(1.6, y1, r"$\alpha$ (in)", ha="center", va="center", fontsize=9.5, color=INK)
    ax.add_patch(FancyBboxPatch((4.9, y1 - 0.28), 1.2, 0.56, boxstyle="round,pad=0.06", facecolor=LIGHT_BLUE, edgecolor=SEA, lw=1.8))
    ax.text(5.5, y1, r"$L_i$ (new $i$)", ha="center", va="center", fontsize=9.5, fontweight="bold", color=SEA)
    ax.add_patch(FancyBboxPatch((8.65, y1 - 0.28), 1.5, 0.56, boxstyle="round,pad=0.06", facecolor=LIGHT_BLUE, edgecolor=INK, lw=1.8))
    ax.text(9.4, y1, r"$D_j$ + $T_B^n$", ha="center", va="center", fontsize=9.5, fontweight="bold", color=INK)

    ax.annotate("", xy=(4.88, y1), xytext=(2.18, y1), arrowprops=dict(arrowstyle="-|>", color=SEA, lw=2.2))
    ax.text(3.55, y1 + 0.22, r"wire $R = \binom{Q}{b}$", ha="center", fontsize=9.2, color=SEA)
    ax.annotate("", xy=(8.62, y1), xytext=(6.12, y1), arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=2.4))
    ax.text(7.38, y1 + 0.22, r"wire $R_+ = \binom{Q}{b+1}$", ha="center", fontsize=9.2, color=CORAL, fontweight="bold")

    # Row 2: L_i D_j (uses T_A^n at A)
    y2 = 1.35
    ax.text(0.15, y2, "Term 2\n($L_i D_j$)", ha="left", va="center", fontsize=9.5, fontweight="bold", color=TEAL)
    ax.add_patch(FancyBboxPatch((0.85, y2 - 0.28), 1.5, 0.56, boxstyle="round,pad=0.06", facecolor="#ECFDF5", edgecolor=INK, lw=1.8))
    ax.text(1.6, y2, r"$D_j$ + $T_A^n$", ha="center", va="center", fontsize=9.5, fontweight="bold", color=INK)
    ax.add_patch(FancyBboxPatch((4.9, y2 - 0.28), 1.2, 0.56, boxstyle="round,pad=0.06", facecolor="#ECFDF5", edgecolor=TEAL, lw=1.8))
    ax.text(5.5, y2, r"$L_i$ (new $i$)", ha="center", va="center", fontsize=9.5, fontweight="bold", color=TEAL)
    ax.add_patch(FancyBboxPatch((8.85, y2 - 0.28), 1.1, 0.56, boxstyle="round,pad=0.06", facecolor="white", edgecolor=TEAL, lw=1.6))
    ax.text(9.4, y2, r"$\beta$ (out)", ha="center", va="center", fontsize=9.5, color=INK)

    ax.annotate("", xy=(4.88, y2), xytext=(2.38, y2), arrowprops=dict(arrowstyle="-|>", color=GOLD, lw=2.4))
    ax.text(3.62, y2 + 0.22, r"wire $R_- = \binom{Q}{b-1}$", ha="center", fontsize=9.2, color=GOLD, fontweight="bold")
    ax.annotate("", xy=(8.82, y2), xytext=(6.12, y2), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.2))
    ax.text(7.45, y2 + 0.22, r"wire $R = \binom{Q}{b}$", ha="center", fontsize=9.2, color=TEAL)

    ax.set_title(r"Two-Path Exterior Implementation of $D_j L_i + L_i D_j = \delta_{ij} I$  $\Rightarrow$  Sum $= T_C^n \otimes E_{AB}(R)$",
                 fontsize=11.5, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_1_3_exterior_two_paths.png")


def fig_1_4_crossing_cuts():
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 3.8))
    titles = [
        r"$T_+$: Cut $X_+ Y_+ \mid X_- Y_-$, internal rank $r_+ \leq 2^{n\sqrt{S+\delta}+o(n)}$",
        r"$T_-$: Cut $X_+ Y_- \mid X_- Y_+$, internal rank $r_- \leq 2^{n\sqrt{S-\delta}+o(n)}$",
    ]
    for idx, ax in enumerate(axes):
        ax.set_xlim(-2.3, 2.3)
        ax.set_ylim(-1.6, 1.6)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(titles[idx], fontsize=10, fontweight="bold", color=INK)

        pts = {"xp": (-1.75, 0.85), "ym": (1.75, 0.85), "yp": (-1.75, -0.85), "xm": (1.75, -0.85)}
        labs = {"xp": "$X_+$", "ym": "$Y_-$", "yp": "$Y_+$", "xm": "$X_-$"}
        offsets = {"xp": (0, 0.26), "ym": (0, 0.26), "yp": (0, -0.30), "xm": (0, -0.30)}

        if idx == 0:
            c1, c2 = (-0.68, 0.0), (0.68, 0.0)
            pairs = [("xp", c1), ("yp", c1), ("ym", c2), ("xm", c2)]
            rlab, rpos = "$r_+$", (0, 0.24)
        else:
            c1, c2 = (0.0, 0.58), (0.0, -0.58)
            pairs = [("xp", c1), ("ym", c1), ("yp", c2), ("xm", c2)]
            rlab, rpos = "$r_-$", (0.28, 0.0)

        for k, c in pairs:
            ax.plot([pts[k][0], c[0]], [pts[k][1], c[1]], color=INK, lw=1.8, zorder=2)
        ax.plot([c1[0], c2[0]], [c1[1], c2[1]], color=SEA, lw=3.2, zorder=3)
        ax.text(rpos[0], rpos[1], rlab, ha="center", va="center", fontsize=11, fontweight="bold", color=SEA)

        for c in (c1, c2):
            ax.add_patch(patches.Rectangle((c[0] - 0.14, c[1] - 0.14), 0.28, 0.28,
                                           facecolor="white", edgecolor=INK, lw=1.8, zorder=5))
        for k, (x, y) in pts.items():
            ax.scatter([x], [y], s=70, color=INK, zorder=6)
            ax.text(x + offsets[k][0], y + offsets[k][1], labs[k], ha="center", va="center", fontsize=10.5, fontweight="bold", color=INK)

    fig.suptitle(r"Shifted Crossing Identity: $E_{X_+ X_-}(d_X) E_{Y_+ Y_-}(d_Y) = T_+ + T_-$",
                 fontsize=12, fontweight="bold", color=INK, y=0.99)
    fig.tight_layout()
    save(fig, "fig_1_4_crossing_cuts.png")


def fig_1_4_norm_rigidity():
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 4.2))

    # Left: Euclidean unit circle (tight!)
    ax = axes[0]
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), color=SLATE, lw=1.6, ls="--", label="Unit sphere")
    x, y = np.array([1.0, 0.0]), np.array([0.0, 1.0])
    z = np.array([1.0, 1.0]) / np.sqrt(2)
    eps = 0.35
    c1, c2 = eps * z, -eps * z

    for p, lab, ox, oy in [(x, "$+x$", 0.16, 0), (-x, "$-x$", -0.18, 0), (y, "$+y$", 0, 0.16), (-y, "$-y$", 0, -0.18)]:
        ax.scatter([p[0]], [p[1]], s=75, color=INK, zorder=5)
        ax.text(p[0] + ox, p[1] + oy, lab, ha="center", va="center", fontsize=10, fontweight="bold")
    for p in (x, y):
        ax.plot([p[0], c1[0]], [p[1], c1[1]], color=TEAL, lw=2.0)
    for p in (-x, -y):
        ax.plot([p[0], c2[0]], [p[1], c2[1]], color=TEAL, lw=2.0)
    ax.plot([c1[0], c2[0]], [c1[1], c2[1]], color=SEA, lw=3.0)
    ax.scatter([c1[0], c2[0]], [c1[1], c2[1]], s=65, facecolor="white", edgecolor=SEA, lw=2.0, zorder=6)
    ax.set_title("Euclidean $\\ell_2$ Plane (Balanced!)\nSaving $= \\sqrt{2}\\varepsilon$, internal cost $= \\sqrt{2}\\varepsilon$",
                 fontsize=10.5, fontweight="bold", color=TEAL)
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Right: L_infinity unit square (BROKEN! Strictly saves!)
    ax = axes[1]
    sq = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1], [-1, -1]])
    ax.plot(sq[:, 0], sq[:, 1], color=CORAL, lw=1.6, ls="--")
    z_inf = np.array([1.0, 1.0])  # unit vector in L_inf!
    c1, c2 = eps * z_inf, -eps * z_inf

    for p, lab, ox, oy in [(x, "$+x$", 0.18, 0), (-x, "$-x$", -0.20, 0), (y, "$+y$", 0, 0.18), (-y, "$-y$", 0, -0.18)]:
        ax.scatter([p[0]], [p[1]], s=75, color=INK, zorder=5)
        ax.text(p[0] + ox, p[1] + oy, lab, ha="center", va="center", fontsize=10, fontweight="bold")
    for p in (x, y):
        ax.plot([p[0], c1[0]], [p[1], c1[1]], color=CORAL, lw=2.0)
    for p in (-x, -y):
        ax.plot([p[0], c2[0]], [p[1], c2[1]], color=CORAL, lw=2.0)
    ax.plot([c1[0], c2[0]], [c1[1], c2[1]], color=SEA, lw=3.0)
    ax.scatter([c1[0], c2[0]], [c1[1], c2[1]], s=65, facecolor="white", edgecolor=CORAL, lw=2.0, zorder=6)
    ax.text(c1[0] + 0.18, c1[1] + 0.15, r"$+\varepsilon z_+$", fontsize=9.5, color=CORAL, fontweight="bold")
    ax.set_title("Non-Euclidean $\\ell_\\infty$ Plane (Contradiction!)\nSaving $= 2\\varepsilon > \\sqrt{2}\\varepsilon$ internal cost!",
                 fontsize=10.5, fontweight="bold", color=CORAL)
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.suptitle("Norm Rigidity: Why Only Euclidean Norms Survive the Crossing Identity", fontsize=12, fontweight="bold", color=INK, y=0.99)
    fig.tight_layout()
    save(fig, "fig_1_4_norm_rigidity.png")


def fig_1_4_cat0_midpoint():
    fig, axes = plt.subplots(1, 2, figsize=(9.8, 3.8))

    # Left: Euclidean comparison triangle
    ax = axes[0]
    x, y, z = np.array([-1.6, 0.0]), np.array([1.6, 0.0]), np.array([0.3, 2.0])
    m = 0.5 * (x + y)
    ax.plot([x[0], y[0], z[0], x[0]], [x[1], y[1], z[1], x[1]], color=INK, lw=2.0)
    ax.plot([z[0], m[0]], [z[1], m[1]], color=SEA, lw=2.4, ls="--")
    for p, lab, ox, oy in [(x, "$\\bar{x}$", -0.18, -0.15), (y, "$\\bar{y}$", 0.18, -0.15),
                           (z, "$\\bar{z}$", 0, 0.2), (m, "$\\bar{m}$", 0, -0.22)]:
        ax.scatter([p[0]], [p[1]], s=75, color=INK, zorder=5)
        ax.text(p[0] + ox, p[1] + oy, lab, ha="center", va="center", fontsize=11, fontweight="bold")
    ax.text(0.0, -0.7, r"Euclidean equality: $d(\bar{z},\bar{x})^2 + d(\bar{z},\bar{y})^2 = 2d(\bar{z},\bar{m})^2 + \frac{1}{2}d(\bar{x},\bar{y})^2$",
            ha="center", fontsize=9.2, color=INK)
    ax.set_title("Euclidean Comparison Triangle $\\triangle \\bar{x}\\bar{y}\\bar{z}$", fontsize=10.5, fontweight="bold", color=INK)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.0, 2.5)
    ax.set_aspect("equal")
    ax.axis("off")

    # Right: CAT(0) "thinner" triangle
    ax = axes[1]
    t = np.linspace(0, 1, 100)
    # Curved inward geodesics
    xz = (1 - t)[:, None] * x + t[:, None] * z + 0.25 * (4 * t * (1 - t))[:, None] * np.array([0.45, -0.35])
    yz = (1 - t)[:, None] * y + t[:, None] * z + 0.25 * (4 * t * (1 - t))[:, None] * np.array([-0.45, -0.35])
    xy = (1 - t)[:, None] * x + t[:, None] * y + 0.25 * (4 * t * (1 - t))[:, None] * np.array([0.0, 0.45])
    m_cat = xy[50]
    ax.plot(xz[:, 0], xz[:, 1], color=INK, lw=2.0)
    ax.plot(yz[:, 0], yz[:, 1], color=INK, lw=2.0)
    ax.plot(xy[:, 0], xy[:, 1], color=INK, lw=2.0)
    ax.plot([z[0], m_cat[0]], [z[1], m_cat[1]], color=CORAL, lw=2.8)
    for p, lab, ox, oy in [(x, "$x$", -0.18, -0.15), (y, "$y$", 0.18, -0.15),
                           (z, "$z$", 0, 0.2), (m_cat, "$m$", 0, -0.22)]:
        ax.scatter([p[0]], [p[1]], s=75, color=INK, zorder=5)
        ax.text(p[0] + ox, p[1] + oy, lab, ha="center", va="center", fontsize=11, fontweight="bold")
    ax.text(0.0, -0.7, r"CAT(0) inequality: $d(z,m) \leq d(\bar{z},\bar{m})$ (triangles are thinner!)",
            ha="center", fontsize=9.4, color=CORAL, fontweight="bold")
    ax.set_title("CAT(0) Hadamard Spectral Space $X$", fontsize=10.5, fontweight="bold", color=CORAL)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.0, 2.5)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.tight_layout()
    save(fig, "fig_1_4_cat0_midpoint.png")


if __name__ == "__main__":
    fig_1_2_interval_and_star()
    fig_1_3_exterior_two_paths()
    fig_1_4_crossing_cuts()
    fig_1_4_norm_rigidity()
    fig_1_4_cat0_midpoint()
    print("All Unit 1 figures generated successfully.")
