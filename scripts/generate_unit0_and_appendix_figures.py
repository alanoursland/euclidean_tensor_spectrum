"""Generate clean textbook figures for Unit 0 and Appendices A, C, D."""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures")
os.makedirs(OUT_DIR, exist_ok=True)

# Consistent publication-style palette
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
    "axes.edgecolor": SLATE,
    "figure.facecolor": "white",
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
})


def save(fig, name):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {path}")


def fig_0_1_wire_teleport():
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.6))

    # Left panel: T at x + wire E_{xy}(2)
    ax = axes[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.5)
    ax.axis("off")
    ax.set_title("Before contraction: $T$ at $x$ + wire $E_{xy}(2)$", fontsize=11, fontweight="bold", color=INK, pad=8)

    # Site x region
    ax.add_patch(FancyBboxPatch((0.5, 0.7), 4.0, 3.1, boxstyle="round,pad=0.15",
                                facecolor=LIGHT_BG, edgecolor=SLATE, linestyle="--", lw=1.2))
    ax.text(2.5, 3.55, "Site $x$", ha="center", va="center", fontsize=10, color=SLATE, fontweight="bold")

    # Site y region
    ax.add_patch(FancyBboxPatch((6.7, 0.7), 2.8, 3.1, boxstyle="round,pad=0.15",
                                facecolor=LIGHT_BG, edgecolor=SLATE, linestyle="--", lw=1.2))
    ax.text(8.1, 3.55, "Site $y$", ha="center", va="center", fontsize=10, color=SLATE, fontweight="bold")

    # Tensor T box
    ax.add_patch(FancyBboxPatch((1.1, 1.65), 1.3, 1.1, boxstyle="round,pad=0.08",
                                facecolor=LIGHT_BLUE, edgecolor=INK, lw=1.8))
    ax.text(1.75, 2.2, "$T$", ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
    # Other legs of T
    ax.plot([0.2, 1.1], [2.45, 2.45], color=INK, lw=1.6)
    ax.plot([0.2, 1.1], [1.95, 1.95], color=INK, lw=1.6)
    # Leg i of T
    ax.plot([2.4, 3.65], [2.2, 2.2], color=INK, lw=2.0)
    ax.text(3.0, 2.52, "index $i$", ha="center", fontsize=9.5, color=INK)

    # Contraction node at x
    ax.scatter([3.75], [2.2], s=110, facecolor="white", edgecolor=CORAL, lw=2.2, zorder=5)
    ax.text(3.75, 1.45, "contract\n(sum over $i$)", ha="center", va="top", fontsize=8.8, color=CORAL)

    # Wire E_{xy}(2)
    ax.plot([3.85, 8.1], [2.2, 2.2], color=SEA, lw=3.0)
    ax.text(5.75, 2.55, r"wire $E_{xy}(2) = \sum_{i=0}^1 e_i \otimes e_i$", ha="center", fontsize=9.5, color=SEA, fontweight="bold")
    ax.scatter([8.1], [2.2], s=70, color=SEA, zorder=5)
    ax.text(8.1, 1.7, "new index $i$", ha="center", fontsize=9.5, color=SEA)

    # Right panel: Result
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.5)
    ax.axis("off")
    ax.set_title("After contraction: leg $i$ relocated to $y$", fontsize=11, fontweight="bold", color=INK, pad=8)

    ax.add_patch(FancyBboxPatch((0.5, 0.7), 3.3, 3.1, boxstyle="round,pad=0.15",
                                facecolor=LIGHT_BG, edgecolor=SLATE, linestyle="--", lw=1.2))
    ax.text(2.15, 3.55, "Site $x$", ha="center", va="center", fontsize=10, color=SLATE, fontweight="bold")

    ax.add_patch(FancyBboxPatch((6.5, 0.7), 3.0, 3.1, boxstyle="round,pad=0.15",
                                facecolor=LIGHT_BG, edgecolor=SLATE, linestyle="--", lw=1.2))
    ax.text(8.0, 3.55, "Site $y$", ha="center", va="center", fontsize=10, color=SLATE, fontweight="bold")

    ax.add_patch(FancyBboxPatch((1.5, 1.65), 1.3, 1.1, boxstyle="round,pad=0.08",
                                facecolor=LIGHT_BLUE, edgecolor=INK, lw=1.8))
    ax.text(2.15, 2.2, "$T'$", ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
    ax.plot([0.2, 1.5], [2.45, 2.45], color=INK, lw=1.6)
    ax.plot([0.2, 1.5], [1.95, 1.95], color=INK, lw=1.6)
    ax.plot([2.8, 8.0], [2.2, 2.2], color=TEAL, lw=2.6)
    ax.scatter([8.0], [2.2], s=70, color=TEAL, zorder=5)
    ax.text(5.3, 2.55, "same array, index $i$ now at $y$", ha="center", fontsize=9.5, color=TEAL, fontweight="bold")
    ax.text(5.0, 1.05, r"Price bound: $H(T') \leq H(T) + d(x, y)$", ha="center", fontsize=10, color=INK,
            bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_BG, edgecolor=TEAL, lw=1.2))

    fig.tight_layout()
    save(fig, "fig_0_1_wire_teleport.png")


def fig_0_1_triangle_comparison():
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.8))
    pts = np.array([[0.0, 0.0], [3.2, 0.0], [1.15, 1.85]])
    labels = ["$a$", "$b$", "$c$"]

    # Left: One shared bit
    ax = axes[0]
    poly = patches.Polygon(pts, closed=True, facecolor=LIGHT_BLUE, edgecolor=SLATE, linestyle="--", lw=1.5)
    ax.add_patch(poly)
    for (x, y), lab, dx, dy in zip(pts, labels, [-0.28, 0.28, 0.0], [-0.22, -0.22, 0.28]):
        ax.scatter([x], [y], s=260, facecolor="white", edgecolor=INK, lw=2.0, zorder=5)
        ax.text(x, y, "$i$", ha="center", va="center", fontsize=11, fontweight="bold", color=INK, zorder=6)
        ax.text(x + dx, y + dy, lab, ha="center", va="center", fontsize=10, color=SLATE)
    ax.text(1.6, -0.68, r"Shared bit $\Delta_{\{a,b,c\}}(2)$:  cost $= P/2$", ha="center", fontsize=11, fontweight="bold", color=INK)
    ax.text(1.6, -1.05, r"Supported on triples $(i, i, i)$", ha="center", fontsize=9.5, color=SLATE)
    ax.set_xlim(-0.7, 3.9)
    ax.set_ylim(-1.3, 2.5)
    ax.set_aspect("equal")
    ax.axis("off")

    # Right: Three independent wires
    ax = axes[1]
    edges = [(0, 1, "$i$", 0.0, -0.24), (1, 2, "$j$", 0.22, 0.12), (2, 0, "$k$", -0.24, 0.12)]
    for u, v, elab, ox, oy in edges:
        ax.plot([pts[u, 0], pts[v, 0]], [pts[u, 1], pts[v, 1]], color=SEA, lw=2.8, zorder=3)
        mid = 0.5 * (pts[u] + pts[v])
        ax.text(mid[0] + ox, mid[1] + oy, elab, ha="center", va="center", fontsize=11, fontweight="bold", color=SEA)
    for (x, y), lab, dx, dy in zip(pts, labels, [-0.28, 0.28, 0.0], [-0.22, -0.22, 0.28]):
        ax.scatter([x], [y], s=70, color=INK, zorder=5)
        ax.text(x + dx, y + dy, lab, ha="center", va="center", fontsize=10, color=SLATE)
    ax.text(1.6, -0.68, r"Three independent wires:  cost $= P$", ha="center", fontsize=11, fontweight="bold", color=SEA)
    ax.text(1.6, -1.05, r"$E_{ab}(2) \otimes E_{bc}(2) \otimes E_{ca}(2)$ (matrix mult.!)", ha="center", fontsize=9.5, color=SLATE)
    ax.set_xlim(-0.7, 3.9)
    ax.set_ylim(-1.3, 2.5)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.suptitle("Two Tensors on a Triangle of Perimeter $P$", fontsize=12.5, fontweight="bold", color=INK, y=0.98)
    fig.tight_layout()
    save(fig, "fig_0_1_triangle_comparison.png")


def fig_0_2_square_counterexample():
    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    corners = np.array([[0, 0], [2, 0], [2, 2], [0, 2]])
    # Draw square outline
    sq = patches.Polygon(corners, closed=True, fill=False, edgecolor="#CBD5E1", lw=1.4)
    ax.add_patch(sq)

    # Vertical and horizontal midline cuts
    ax.plot([1, 1], [-0.45, 2.45], color=CORAL, ls="--", lw=1.8)
    ax.text(1.0, 2.55, "Vertical cut $C_V$", ha="center", fontsize=10, color=CORAL, fontweight="bold")
    ax.plot([-0.45, 2.45], [1, 1], color=GOLD, ls="--", lw=1.8)
    ax.text(2.55, 1.0, "Horizontal\ncut $C_H$", ha="left", va="center", fontsize=10, color=GOLD, fontweight="bold")

    # Horizontal wire U (top edge)
    ax.plot([0, 2], [2, 2], color=SEA, lw=3.5, zorder=4)
    ax.text(1.0, 2.13, "Wire $U$ (ranks: 2, 1)", ha="center", fontsize=9.5, color=SEA, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.9))

    # Vertical wire V (left edge)
    ax.plot([0, 0], [0, 2], color=TEAL, lw=3.5, zorder=4)
    ax.text(-0.18, 1.0, "Wire $V$\n(ranks: 1, 2)", ha="right", va="center", fontsize=9.5, color=TEAL, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.9))

    # Corners
    for x, y in corners:
        ax.scatter([x], [y], s=80, color=INK, zorder=5)

    # Summary box on the right
    summary = (
        "Geometric mean of cut ranks:\n"
        r"  $G(U) = \sqrt{2 \cdot 1} = \sqrt{2}$" "\n"
        r"  $G(V) = \sqrt{1 \cdot 2} = \sqrt{2}$" "\n\n"
        "On their direct sum $U \\oplus V$:\n"
        "  Cut ranks are $(2+1, 1+2) = (3, 3)$\n"
        r"  $G(U \oplus V) = \sqrt{3 \cdot 3} = 3$" "\n\n"
        r"Additivity requires $2\sqrt{2} \approx 2.83 \neq 3$!"
    )
    ax.text(3.75, 1.0, summary, ha="left", va="center", fontsize=9.8, color=INK,
            bbox=dict(boxstyle="round,pad=0.55", facecolor=LIGHT_CORAL, edgecolor=CORAL, lw=1.3))

    ax.set_xlim(-1.45, 7.6)
    ax.set_ylim(-0.65, 2.85)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Why Naive Cut-Rank Averaging Fails Direct-Sum Additivity", fontsize=12, fontweight="bold", color=INK, pad=10)
    save(fig, "fig_0_2_square_counterexample.png")


def fig_0_3_proof_roadmap():
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7.8)
    ax.axis("off")

    def box(x, y, w, h, text, bg=LIGHT_BG, ec=INK, title_col=INK, fs=9.3):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                                    facecolor=bg, edgecolor=ec, lw=1.6))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=title_col)

    def arrow(x1, y1, x2, y2, col=INK):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, shrinkA=2, shrinkB=2))

    # Top banner: Part I
    ax.text(3.1, 7.45, "PART I: ALGEBRA $\\Rightarrow$ GEOMETRY (Units 1–2)", ha="center", fontsize=10.5, fontweight="bold", color=SEA)
    box(0.5, 6.1, 5.2, 1.0, "Strassen Spectral Prices & Geodesics\n(Ch. 1.1–1.3: Exterior algebra $\\Rightarrow$ joint convexity)", LIGHT_BLUE, SEA)
    box(0.5, 4.5, 5.2, 1.0, "Crossing Wires $\\Rightarrow$ CAT(0) Curvature\n(Ch. 1.4: Norm rigidity + cube filling)", LIGHT_BLUE, SEA)
    box(0.5, 2.9, 5.2, 1.0, "Mean-Width Law on Spectral Flats\n(Ch. 2.1–2.2: $\\delta(S) = W(S)$, half-perimeter)", LIGHT_BLUE, SEA)
    box(0.5, 1.2, 5.2, 1.1, "Hilbert Space Isometry Invariance\n(Ch. 2.3: Gaussian concentration $\\Rightarrow$ Thm 1.1)", "#ECFDF5", TEAL)

    arrow(3.1, 6.1, 3.1, 5.5, SEA)
    arrow(3.1, 4.5, 3.1, 3.9, SEA)
    arrow(3.1, 2.9, 3.1, 2.3, TEAL)

    # Right column: Parts II & III
    ax.text(9.0, 7.45, "PARTS II–III: EXISTENCE OF FLATS (Units 3–4)", ha="center", fontsize=10.5, fontweight="bold", color=CORAL)
    box(6.4, 6.1, 5.2, 1.0, "Assume Largest Flat Dimension $k$ over $\\mathbb{F}_p$\n(Ch. 3.1: Uniform $(k+1)$-cube exclusion)", LIGHT_CORAL, CORAL)

    box(6.4, 4.5, 2.45, 1.05, "Port Graphs\n(Ch. 3.2: Nonlinear\nexpanders)", LIGHT_BG, INK, fs=8.8)
    box(9.15, 4.5, 2.45, 1.05, "Adaptive Probing\n(Ch. 3.4: Catalyst\nrulers & routing)", LIGHT_BG, INK, fs=8.8)

    box(6.4, 2.9, 2.45, 1.05, "Network Compression\n(Ch. 4.1–4.2: Exact\nTag-gate descent)", LIGHT_BG, INK, fs=8.8)
    box(9.15, 2.9, 2.45, 1.05, "Cheap Tag Gates\n(Ch. 3.3, 3.5: Size\n$O(2^h h^{1+r})$)", LIGHT_BG, INK, fs=8.8)

    box(6.4, 1.45, 5.2, 0.9, "Spectral Lens + Amortized Simulation\n(Ch. 4.3: Batch size $qV / (\\log V)^A$)", "#FFFBEB", GOLD)
    box(6.4, 0.15, 5.2, 0.9, "Diagonal Contradiction $H(I) < H(I)$\n(Ch. 4.4: All finite flats exist $\\Rightarrow$ Thm 1.2!)", LIGHT_CORAL, CORAL)

    arrow(7.6, 6.1, 7.6, 5.55, CORAL)
    arrow(10.35, 6.1, 10.35, 5.55, CORAL)
    arrow(7.6, 4.5, 7.6, 3.95, INK)
    arrow(10.35, 4.5, 10.35, 3.95, INK)
    arrow(7.6, 2.9, 8.2, 2.35, GOLD)
    arrow(10.35, 2.9, 9.8, 2.35, GOLD)
    arrow(9.0, 1.45, 9.0, 1.05, CORAL)

    # Cross arrows connecting Part I and Parts II-III
    arrow(5.7, 5.0, 6.4, 6.5, SLATE)
    ax.text(6.05, 5.95, "cube\nfilling", ha="center", fontsize=8, color=SLATE)
    arrow(6.4, 0.6, 5.7, 1.6, TEAL)
    ax.text(6.05, 0.85, "all $d$-flats\nexist!", ha="center", fontsize=8.3, color=TEAL, fontweight="bold")

    fig.suptitle("Visual Roadmap of the Entire Textbook", fontsize=13, fontweight="bold", color=INK, y=0.98)
    save(fig, "fig_0_3_proof_roadmap.png")


def fig_appA_flattening():
    fig, ax = plt.subplots(figsize=(9.2, 3.3))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 3.6)
    ax.axis("off")

    # 3-party tensor
    ax.add_patch(FancyBboxPatch((1.3, 1.2), 1.6, 1.2, boxstyle="round,pad=0.1",
                                facecolor=LIGHT_BLUE, edgecolor=INK, lw=1.8))
    ax.text(2.1, 1.8, "$T_{ijk}$", ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
    ax.plot([0.3, 1.3], [1.8, 1.8], color=SEA, lw=2.4)
    ax.text(0.5, 2.1, "site $a$\n(dim $d_a$)", ha="center", fontsize=9, color=SEA)
    ax.plot([2.9, 3.9], [2.15, 2.55], color=TEAL, lw=2.4)
    ax.text(4.2, 2.65, "site $b$ (dim $d_b$)", ha="left", fontsize=9, color=TEAL)
    ax.plot([2.9, 3.9], [1.45, 1.05], color=TEAL, lw=2.4)
    ax.text(4.2, 0.95, "site $c$ (dim $d_c$)", ha="left", fontsize=9, color=TEAL)

    # Cut line
    ax.plot([2.95, 2.95], [0.5, 3.1], color=CORAL, ls="--", lw=1.8)
    ax.text(2.95, 3.25, "Cut $a \\mid bc$", ha="center", fontsize=9.5, color=CORAL, fontweight="bold")

    # Arrow
    ax.annotate("", xy=(6.5, 1.8), xytext=(5.5, 1.8),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.0))
    ax.text(6.0, 2.1, "flatten", ha="center", fontsize=9.5, color=INK)

    # Matrix box
    ax.add_patch(patches.Rectangle((6.9, 0.9), 3.3, 1.8, facecolor=LIGHT_BG, edgecolor=INK, lw=1.8))
    ax.text(8.55, 1.8, "Matrix $M_{(i), (j,k)}$\nsize $d_a \\times (d_b d_c)$", ha="center", va="center", fontsize=11, color=INK)
    ax.text(6.7, 1.8, "$i \\in [d_a]$", ha="right", va="center", fontsize=9.5, color=SEA, rotation=90)
    ax.text(8.55, 2.95, "$(j, k) \\in [d_b] \\times [d_c]$", ha="center", fontsize=9.5, color=TEAL)
    ax.text(8.55, 0.45, r"Flattening rank $= \mathrm{rank}(M)$ (a spectral point!)", ha="center", fontsize=9.5, color=CORAL, fontweight="bold")

    ax.set_title("Flattening a 3-Party Tensor Across a Cut $a \\mid bc$", fontsize=12, fontweight="bold", color=INK, pad=8)
    save(fig, "fig_appA_flattening.png")


def fig_appC_gaussian_projection():
    rng = np.random.default_rng(42)
    fig, ax = plt.subplots(figsize=(6.4, 5.2))

    # Draw standard Gaussian cloud
    G = rng.normal(size=(350, 2))
    ax.scatter(G[:, 0], G[:, 1], s=14, color=SLATE, alpha=0.22, label=r"Samples $G \sim N(0, I_2)$")

    # Triangle K
    tri = np.array([[-0.9, -0.4], [1.4, -0.2], [0.2, 1.3]])
    ax.add_patch(patches.Polygon(tri, closed=True, facecolor=LIGHT_BLUE, edgecolor=INK, lw=2.0, zorder=4))
    ax.text(0.25, 0.25, "$K$", ha="center", va="center", fontsize=13, fontweight="bold", color=INK, zorder=5)

    # Highlight one direction u
    theta = np.deg2rad(32)
    u = np.array([np.cos(theta), np.sin(theta)])
    line_t = np.linspace(-2.5, 2.6, 50)
    ax.plot(line_t * u[0], line_t * u[1], color=SEA, lw=1.6, ls="--", zorder=2)
    ax.annotate("", xy=(1.8 * u[0], 1.8 * u[1]), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=SEA, lw=2.2))
    ax.text(1.9 * u[0], 1.9 * u[1] + 0.12, "$u$", color=SEA, fontsize=11, fontweight="bold")

    # Project vertices onto line u
    projs = tri @ u
    pmin, pmax = projs.min(), projs.max()
    for v, p in zip(tri, projs):
        pt_on_line = p * u
        ax.plot([v[0], pt_on_line[0]], [v[1], pt_on_line[1]], color=CORAL, ls=":", lw=1.4, zorder=3)
    ax.plot([pmin * u[0], pmax * u[0]], [pmin * u[1], pmax * u[1]], color=CORAL, lw=4.0, zorder=5,
            label=r"Projected width $s_K(u) + s_K(-u)$")

    ax.set_xlim(-2.6, 2.7)
    ax.set_ylim(-2.3, 2.5)
    ax.set_aspect("equal")
    ax.legend(loc="lower right", frameon=True, fontsize=9)
    ax.set_title(r"Gaussian Mean Width: $W(K) = \sqrt{2\pi}\,\mathbb{E}\max_{x \in K}\langle G, x\rangle$",
                 fontsize=11.5, fontweight="bold", color=INK, pad=10)
    ax.grid(alpha=0.2)
    save(fig, "fig_appC_gaussian_projection.png")


def fig_appD_ram_trace_sort():
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.6))

    # Left: Chronological trace
    ax = axes[0]
    ax.axis("off")
    ax.set_title("1. Chronological RAM Trace (sorted by time $t$)", fontsize=10.5, fontweight="bold", color=INK)
    rows_chrono = [
        ("t=1", "addr=4", "WRITE 1", LIGHT_BLUE),
        ("t=2", "addr=2", "WRITE 0", "#ECFDF5"),
        ("t=3", "addr=4", "READ  1", LIGHT_BLUE),
        ("t=4", "addr=2", "WRITE 1", "#ECFDF5"),
        ("t=5", "addr=2", "READ  1", "#ECFDF5"),
    ]
    for idx, (t, a, op, bg) in enumerate(rows_chrono):
        y = 4.0 - idx * 0.8
        ax.add_patch(FancyBboxPatch((0.2, y), 4.4, 0.62, boxstyle="round,pad=0.05", facecolor=bg, edgecolor=SLATE, lw=1.0))
        ax.text(0.45, y + 0.31, f"{t}   |   {a}   |   {op}", va="center", fontsize=9.8, family="monospace", color=INK)
    ax.set_xlim(0, 5)
    ax.set_ylim(0.3, 4.9)

    # Right: Sorted by (address, time)
    ax = axes[1]
    ax.axis("off")
    ax.set_title("2. Sorted by (addr, $t$): Local Scan Checks Consistency!", fontsize=10.5, fontweight="bold", color=TEAL)
    rows_sorted = [
        ("t=2", "addr=2", "WRITE 0", "#ECFDF5", ""),
        ("t=4", "addr=2", "WRITE 1", "#ECFDF5", ""),
        ("t=5", "addr=2", "READ  1", "#ECFDF5", "✓ matches t=4"),
        ("t=1", "addr=4", "WRITE 1", LIGHT_BLUE, ""),
        ("t=3", "addr=4", "READ  1", LIGHT_BLUE, "✓ matches t=1"),
    ]
    for idx, (t, a, op, bg, note) in enumerate(rows_sorted):
        y = 4.0 - idx * 0.8
        ax.add_patch(FancyBboxPatch((0.1, y), 4.3, 0.62, boxstyle="round,pad=0.05", facecolor=bg, edgecolor=SLATE, lw=1.0))
        ax.text(0.3, y + 0.31, f"{a}   |   {t}   |   {op}", va="center", fontsize=9.8, family="monospace", color=INK)
        if note:
            ax.text(4.55, y + 0.31, note, va="center", fontsize=9.2, color=TEAL, fontweight="bold")
    ax.set_xlim(0, 6.2)
    ax.set_ylim(0.3, 4.9)

    fig.tight_layout()
    save(fig, "fig_appD_ram_trace_sort.png")


if __name__ == "__main__":
    fig_0_1_wire_teleport()
    fig_0_1_triangle_comparison()
    fig_0_2_square_counterexample()
    fig_0_3_proof_roadmap()
    fig_appA_flattening()
    fig_appC_gaussian_projection()
    fig_appD_ram_trace_sort()
    print("All Unit 0 & Appendix figures generated successfully.")
