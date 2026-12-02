"""Generate clean textbook figures for Unit 4 (Part III: Motif Compression, Spectral Lens, Diagonalization)."""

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


def fig_4_1_six_party_motif():
    fig, axes = plt.subplots(1, 3, figsize=(10.8, 3.8))

    # Panel 1: 6-party supply graph
    ax = axes[0]
    pts = {
        "A": (-1.4, 0.15), "B": (1.4, 0.15), "C": (0.0, 1.05),
        "M": (-0.68, -0.45), "N": (0.68, -0.45), "D": (0.0, -1.25),
    }
    G1 = [("A", "C"), ("A", "M"), ("C", "M"), ("D", "N")]
    G2 = [("B", "C"), ("B", "N"), ("C", "N"), ("D", "M")]
    for u, v in G1:
        ax.plot([pts[u][0], pts[v][0]], [pts[u][1], pts[v][1]], color=SEA, lw=2.4, zorder=2)
    for u, v in G2:
        ax.plot([pts[u][0], pts[v][0]], [pts[u][1], pts[v][1]], color=CORAL, lw=2.4, ls="--", zorder=2)
    for k, (x, y) in pts.items():
        ax.scatter([x], [y], s=220, facecolor="white", edgecolor=INK, lw=1.8, zorder=5)
        ax.text(x, y, f"${k}$", ha="center", va="center", fontsize=10, fontweight="bold", color=INK, zorder=6)
    ax.set_xlim(-1.9, 1.9)
    ax.set_ylim(-1.7, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Supply Graph\n(Solid $G_1$, Dashed $G_2$)", fontsize=10.5, fontweight="bold", color=INK)

    # Panel 2: Layout 1 (contract G1, keep G2)
    ax = axes[1]
    t, l, r = (0.0, 0.95), (-1.2, -0.65), (1.2, -0.65)
    ax.plot([t[0], l[0]], [t[1], l[1]], color=CORAL, lw=2.4, ls="--")
    ax.plot([t[0], r[0]], [t[1], r[1]], color=CORAL, lw=2.4, ls="--")
    # Two curved parallel edges between l and r
    xs = np.linspace(l[0], r[0], 60)
    ax.plot(xs, -0.65 + 0.18 * np.sin(np.pi * (xs - l[0]) / (r[0] - l[0])), color=CORAL, lw=2.2, ls="--")
    ax.plot(xs, -0.65 - 0.18 * np.sin(np.pi * (xs - l[0]) / (r[0] - l[0])), color=CORAL, lw=2.2, ls="--")
    ax.text(-0.78, 0.25, "$BC$", color=CORAL, fontsize=9.5, fontweight="bold")
    ax.text(0.68, 0.25, "$BN$", color=CORAL, fontsize=9.5, fontweight="bold")
    ax.text(0.0, -1.12, "$CN, DM$", ha="center", color=CORAL, fontsize=9.5, fontweight="bold")

    for pos, lab in [(t, "$B$"), (l, "$ACM$"), (r, "$DN$")]:
        ax.text(pos[0], pos[1], lab, ha="center", va="center", fontsize=10, fontweight="bold", color=INK,
                bbox=dict(boxstyle="round,pad=0.28", facecolor=LIGHT_BG, edgecolor=INK, lw=1.6), zorder=6)
    ax.set_xlim(-1.9, 1.9)
    ax.set_ylim(-1.7, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Layout 1: Contract $G_1$\n(Retains only $G_2$)", fontsize=10.5, fontweight="bold", color=CORAL)

    # Panel 3: Layout 2 (contract G2, keep G1)
    ax = axes[2]
    ax.plot([t[0], l[0]], [t[1], l[1]], color=SEA, lw=2.4)
    ax.plot([t[0], r[0]], [t[1], r[1]], color=SEA, lw=2.4)
    ax.plot(xs, -0.65 + 0.18 * np.sin(np.pi * (xs - l[0]) / (r[0] - l[0])), color=SEA, lw=2.2)
    ax.plot(xs, -0.65 - 0.18 * np.sin(np.pi * (xs - l[0]) / (r[0] - l[0])), color=SEA, lw=2.2)
    ax.text(-0.78, 0.25, "$AC$", color=SEA, fontsize=9.5, fontweight="bold")
    ax.text(0.68, 0.25, "$AM$", color=SEA, fontsize=9.5, fontweight="bold")
    ax.text(0.0, -1.12, "$CM, DN$", ha="center", color=SEA, fontsize=9.5, fontweight="bold")

    for pos, lab in [(t, "$A$"), (l, "$BCN$"), (r, "$DM$")]:
        ax.text(pos[0], pos[1], lab, ha="center", va="center", fontsize=10, fontweight="bold", color=INK,
                bbox=dict(boxstyle="round,pad=0.28", facecolor=LIGHT_BLUE, edgecolor=INK, lw=1.6), zorder=6)
    ax.set_xlim(-1.9, 1.9)
    ax.set_ylim(-1.7, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Layout 2: Contract $G_2$\n(Retains only $G_1$)", fontsize=10.5, fontweight="bold", color=SEA)

    fig.suptitle(r"Six-Party Energy-Saving Motif: Factor $31/16 < 2 \Rightarrow$ Best Layout Pays $< 1$!",
                 fontsize=11.8, fontweight="bold", color=INK, y=0.99)
    fig.tight_layout()
    save(fig, "fig_4_1_six_party_motif.png")


def fig_4_3_spectral_lens():
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4), gridspec_kw={"width_ratios": [1.35, 1.0]})

    # Left: 2D grid + far foci +-Re1, +-Re2
    ax = axes[0]
    ax.set_xlim(-4.3, 4.3)
    ax.set_ylim(-4.0, 4.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Spectral Lens: $g \\times g$ Grid with Far Foci $\\pm R e_j$", fontsize=11, fontweight="bold", color=INK)

    # Coordinate axes
    ax.plot([-3.6, 3.6], [0, 0], color="#CBD5E1", ls="--", lw=1.2)
    ax.plot([0, 0], [-3.6, 3.6], color="#CBD5E1", ls="--", lw=1.2)

    # 3x3 grid in first quadrant
    grid_vals = [0.55, 1.15, 1.75]
    for v in grid_vals:
        ax.plot([grid_vals[0], grid_vals[-1]], [v, v], color="#CBD5E1", lw=1.1)
        ax.plot([v, v], [grid_vals[0], grid_vals[-1]], color="#CBD5E1", lw=1.1)

    # Horizontal rail (direction 1) through y = 1.15
    ax.plot([-3.6, 0.55, 1.75, 3.6], [0, 1.15, 1.15, 0], color=SEA, lw=2.6, zorder=4)
    # Vertical rail (direction 2) through x = 1.15
    ax.plot([0, 1.15, 1.15, 0], [-3.6, 0.55, 1.75, 3.6], color=CORAL, lw=2.6, ls="--", zorder=4)

    # Perpendicular offset ||u|| and longitudinal a
    ax.plot([1.75, 1.75], [0, 1.15], color=SEA, ls=":", lw=1.6)
    ax.text(1.92, 0.58, r"$\|u\|$", fontsize=9.5, color=SEA, fontweight="bold")
    ax.text(2.68, -0.32, "$a$", ha="center", fontsize=9.5, color=INK, fontweight="bold")

    # Grid cells
    for x in grid_vals:
        for y in grid_vals:
            ax.scatter([x], [y], s=40, color=INK, zorder=5)
    # Highlight center cell (1.15, 1.15)
    ax.scatter([1.15], [1.15], s=110, facecolor="white", edgecolor=INK, lw=2.0, zorder=6)

    # Foci
    for x, y, lab, col, ox, oy in [
        (-3.6, 0, "$-Re_1$", SEA, -0.1, -0.45),
        (3.6, 0, "$+Re_1$", SEA, 0.1, -0.45),
        (0, -3.6, "$-Re_2$", CORAL, 0.55, 0),
        (0, 3.6, "$+Re_2$", CORAL, 0.55, 0),
    ]:
        ax.scatter([x], [y], s=90, color=col, zorder=7)
        ax.text(x + ox, y + oy, lab, ha="center", va="center", fontsize=10, fontweight="bold", color=col)

    ax.text(0, -3.95, r"End-link excess: $\sqrt{a^2 + \|u\|^2} - a \leq \frac{\|u\|^2}{2a} = O(g^2/R)$",
            ha="center", fontsize=9.5, color=INK,
            bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_BG, edgecolor=SEA, lw=1.1))

    # Right: Zoomed-in cell frame
    ax = axes[1]
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.1, 2.1)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Zoomed Cell $x$: Local Frame", fontsize=11, fontweight="bold", color=INK)

    ax.add_patch(FancyBboxPatch((-1.85, -1.45), 3.7, 2.9, boxstyle="round,pad=0.12",
                                facecolor=LIGHT_BG, edgecolor=SLATE, lw=1.4))
    ax.plot([-1.1, 1.1], [0, 0], color=SEA, lw=2.8)
    ax.plot([0, 0], [-1.0, 1.0], color=CORAL, lw=2.8, ls="--")
    ax.scatter([-1.1, 1.1], [0, 0], s=80, color=SEA, zorder=5)
    ax.scatter([0, 0], [-1.0, 1.0], s=80, color=CORAL, zorder=5)
    ax.scatter([0], [0], s=110, facecolor="white", edgecolor=INK, lw=2.0, zorder=6)

    ax.text(-1.15, -0.32, "$x - e_1$", ha="center", fontsize=9.5, color=SEA, fontweight="bold")
    ax.text(1.15, -0.32, "$x + e_1$", ha="center", fontsize=9.5, color=SEA, fontweight="bold")
    ax.text(0, 1.18, "$x + e_2$", ha="center", fontsize=9.5, color=CORAL, fontweight="bold")
    ax.text(0, -1.24, "$x - e_2$", ha="center", fontsize=9.5, color=CORAL, fontweight="bold")
    ax.text(0.28, 0.25, "$x$", fontsize=10.5, fontweight="bold", color=INK)
    ax.text(0, -1.85, r"$H(X - f \otimes I_X) \leq 2(b_1 + b_2) - D$", ha="center", fontsize=9.5, color=INK, fontweight="bold")

    fig.tight_layout()
    save(fig, "fig_4_3_spectral_lens.png")


def fig_4_4_diagonal_contradiction():
    fig, ax = plt.subplots(figsize=(10.2, 4.4))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    def box(x, y, w, h, text, bg, ec, fs=9.5, tc=INK):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                                    facecolor=bg, edgecolor=ec, lw=1.8))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold")

    def arrow(x1, y1, x2, y2, col=INK, rad=0.0):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8,
                                    connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2))

    # Top: Exact Grid Z(a) and Accelerated Grid Z_hat(a)
    box(0.5, 3.4, 4.2, 1.2, "Exact Grid $Z(a)$\n($g^k$ cells $\\times q$ universal RAM ticks,\ntotal time capacity $T m$)", LIGHT_BLUE, SEA)
    box(7.3, 3.4, 4.2, 1.2, "Accelerated Grid $\\widehat{Z}(a)$\n(Replace each cell with compressed $X$,\nsize $O(qV / w^A)$, evaluator time $U \\ll Tm$)", "#FFFBEB", GOLD)

    # Lens bound between them
    ax.text(6.0, 4.15, "Spectral Lens Lemma:\n$H(Z(a) - \\widehat{Z}(a)) < 2RE = H(I)$",
            ha="center", va="center", fontsize=9.3, color=TEAL, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#ECFDF5", edgecolor=TEAL, lw=1.3))

    # Bottom left: Self-referential controller a
    box(0.5, 0.6, 5.4, 1.5, "Diagonal Controller $a$ (reads its own code!)\n"
        "• Branch 1 (1 selector): output identity wire $I$\n"
        "• Branch 2 (all other selectors): run compressed\n"
        "  distributed trace of $\\widehat{Z}(a)$ on the exact ticks!", LIGHT_BG, INK, fs=9.0)

    # Bottom right: Contradiction box
    box(7.3, 0.6, 4.2, 1.5, "CONTRADICTION!\n"
        "$Z(a) = \\widehat{Z}(a) + I$\n"
        "$\\Rightarrow H(Z(a) - \\widehat{Z}(a)) = H(I)$\n"
        "Collides with $H(Z(a)-\\widehat{Z}(a)) < H(I)$!", LIGHT_CORAL, CORAL, fs=9.5, tc=CORAL)

    arrow(9.4, 3.4, 4.8, 2.1, GOLD, rad=-0.12)
    ax.text(7.55, 2.65, "trace distribution\n($A > c_0 + c_1 + c_2$)", ha="center", fontsize=8.8, color=GOLD, fontweight="bold")
    arrow(2.6, 2.1, 2.6, 3.4, SEA)
    ax.text(1.45, 2.75, "programs $Z(a)$", ha="center", fontsize=8.8, color=SEA, fontweight="bold")
    arrow(5.9, 1.35, 7.3, 1.35, CORAL)

    ax.set_title("The Grand Finale: Self-Referential Diagonalization Kills Maximal Flat Dimension $k$",
                 fontsize=12, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_4_4_diagonal_contradiction.png")


if __name__ == "__main__":
    fig_4_1_six_party_motif()
    fig_4_3_spectral_lens()
    fig_4_4_diagonal_contradiction()
    print("All Unit 4 figures generated successfully.")
