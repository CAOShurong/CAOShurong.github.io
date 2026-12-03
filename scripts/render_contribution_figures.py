"""Redraw the website's static WebP figures. Sources and examples are in ASSET_SOURCES.md.

Optional authoring dependencies: Matplotlib, NumPy and Pillow. The site build
serves the checked-in images and does not need any of these packages.
"""

from itertools import pairwise
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

ASSETS = Path(__file__).resolve().parents[1] / "assets"
INK, MUTED, RULE = "#243039", "#52606a", "#b7c1c5"
BLUE, COPPER, PLUM = "#205b75", "#964e2b", "#714464"


def canvas(paper="#f5f6f4"):
    fig = plt.figure(figsize=(6.25, 3.75), facecolor=paper)
    return fig


def page(fig):
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    return ax


def write(ax, x, y, label, size=12, color=INK, **kwargs):
    return ax.text(x, y, label, fontsize=size, color=color, va="center", **kwargs)


def save(fig, filename, featured=False):
    dpi = 176 if featured else 144
    fig.set_dpi(dpi)
    fig.canvas.draw()
    box = fig.get_tightbbox(fig.canvas.get_renderer())
    width, height = fig.get_size_inches()
    if box.x0 < -1 / dpi or box.y0 < -1 / dpi or box.x1 > width + 1 / dpi or box.y1 > height + 1 / dpi:
        raise ValueError(f"Labels extend past the figure boundary in {filename}")
    fig.savefig(
        ASSETS / filename,
        format="webp",
        dpi=dpi,
        pil_kwargs={"lossless": True, "method": 6},
    )
    plt.close(fig)


def clean_axes(ax):
    ax.set_facecolor("none")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color(RULE)
    ax.tick_params(color=RULE, labelcolor=MUTED, labelsize=9, length=3)


def mask_bytes():
    # Two non-palindromic bytes from FabIO's test_read_all_byte_values.
    fig = canvas("#f0f4f3")
    ax = page(fig)
    left, step = 0.095, 0.078
    write(ax, left, 0.83, "Pixel index", 13, weight="bold")
    write(ax, 0.805, 0.83, "Byte", 13, weight="bold")
    for x in range(8):
        write(ax, left + (x + 0.5) * step, 0.68, str(x), 10, MUTED, ha="center")
    for y, byte in ((0.49, 0x13), (0.31, 0xC4)):
        bits = np.unpackbits(np.uint8([byte]), bitorder="little")
        assert list(bits) == [(byte >> i) & 1 for i in range(8)]
        for i, bit in enumerate(bits):
            x = left + i * step
            ax.add_patch(
                Rectangle(
                    (x, y - 0.072),
                    step - 0.004,
                    0.144,
                    edgecolor="#a5b7b4",
                    facecolor=BLUE if bit else "#fcfdfb",
                    lw=0.75,
                )
            )
            write(ax, x + (step - 0.004) / 2, y, str(bit), 14, "white" if bit else MUTED, ha="center")
        write(ax, 0.805, y, f"0x{byte:02X}", 16, BLUE, family="monospace")
    ax.plot([left, 0.91], [0.18, 0.18], lw=0.7, color=RULE)
    write(ax, left, 0.105, "Least significant bit first", 11, MUTED)
    save(fig, "fabio-detector-cover.webp", True)


def root_choice():
    # The first frequency in scikit-rf's test_determine_line_across_phase_wrap.
    r = 0.4 * np.exp(1j * np.deg2rad(-179.9))
    estimate = 0.41 * np.exp(1j * np.deg2rad(179.8))
    other = 1 / r
    assert abs(r - estimate) < abs(other - estimate)
    fig = canvas("#f3f4f6")
    sheet = page(fig)
    ax = fig.add_axes([0.10, 0.28, 0.44, 0.51])
    clean_axes(ax)
    phase = np.linspace(0, 2 * np.pi, 240)
    ax.plot(np.cos(phase), np.sin(phase), color=RULE, lw=1, ls="--")
    ax.axhline(0, color=RULE, lw=0.7)
    ax.axvline(0, color=RULE, lw=0.7)
    ax.set(
        aspect="equal", xlim=(-2.83, 1.23), ylim=(-1.21, 1.21), xticks=[-2, -1, 0, 1], yticks=[-1, 0, 1]
    )
    for z, marker, color in ((other, "o", MUTED), (r, "o", BLUE), (estimate, "x", COPPER)):
        ax.plot(z.real, z.imag, marker, ms=6, color=color, mfc="none", mew=1.4)
    ax.annotate(
        r"$1/r$", (other.real, other.imag), xytext=(-3, 9), textcoords="offset points", fontsize=11
    )
    ax.annotate(r"$r$", (r.real, r.imag), xytext=(-4, -17), textcoords="offset points", fontsize=11)
    ax.set_xlabel("Real", fontsize=10, color=MUTED)
    ax.set_ylabel("Imag.", fontsize=10, color=MUTED, labelpad=1)
    write(sheet, 0.08, 0.86, "Transmission roots", 13, weight="bold")
    write(sheet, 0.65, 0.86, "Detail near r", 13, weight="bold")
    inset = fig.add_axes([0.65, 0.30, 0.245, 0.41])
    clean_axes(inset)
    inset.set(
        xlim=(-0.414, -0.396), ylim=(-0.003, 0.003), xticks=[-0.41, -0.40], yticks=[-0.002, 0, 0.002]
    )
    inset.yaxis.tick_right()
    inset.spines["right"].set_visible(True)
    inset.spines["right"].set_color(RULE)
    inset.spines["left"].set_visible(False)
    inset.tick_params(labelsize=7.5)
    inset.axhline(0, color=RULE, lw=0.7)
    inset.plot([r.real, estimate.real], [r.imag, estimate.imag], color=MUTED, lw=0.9, ls=":")
    inset.plot(r.real, r.imag, "o", ms=7, color=BLUE, mfc="none", mew=1.6)
    inset.plot(estimate.real, estimate.imag, "x", ms=7, color=COPPER, mew=1.6)
    inset.annotate(r"$r$", (r.real, r.imag), xytext=(3, -13), textcoords="offset points", fontsize=11)
    inset.annotate(
        r"$\hat z$",
        (estimate.real, estimate.imag),
        xytext=(6, 2),
        textcoords="offset points",
        fontsize=11,
    )
    write(
        sheet,
        0.50,
        0.09,
        rf"$|r-\hat z| = {abs(r - estimate):.4f}$     ·     $|1/r-\hat z| = {abs(other - estimate):.2f}$",
        12,
        ha="center",
    )
    save(fig, "scikit-rf-waveguide-cover.webp", True)


STRAIN = np.array([[0.02, 0.05], [0.05, 0.03]])


def shear():
    # Extend the reciprocal basis of pyxem's shear test to a finite lattice.
    stretch = np.linalg.inv(np.eye(2) + STRAIN)
    fig = canvas("#f6f4f5")
    ax = fig.add_axes([0.09, 0.13, 0.54, 0.74])
    clean_axes(ax)
    grid = np.stack(np.meshgrid(np.arange(-3, 4), np.arange(-3, 4)), axis=-1).reshape(-1, 2)
    fitted = grid @ stretch
    for i in range(-3, 4):
        for endpoints in ([(i, -3), (i, 3)], [(-3, i), (3, i)]):
            line = np.array(endpoints) @ stretch
            ax.plot(*line.T, color="#d0bdc9", lw=0.65, zorder=1)
    ax.scatter(*grid.T, s=27, edgecolors=MUTED, facecolors="none", linewidths=0.9)
    ax.scatter(*fitted.T, s=12, color=PLUM)
    ax.set(aspect="equal", xlim=(-3.5, 3.5), ylim=(-3.5, 3.5), xticks=[-3, 0, 3], yticks=[-3, 0, 3])
    ax.set_xlabel(r"$g_x$  (r.l.u.)", fontsize=10, labelpad=0)
    ax.set_ylabel(r"$g_y$  (r.l.u.)", fontsize=10, labelpad=0)
    side = fig.add_axes([0.65, 0.18, 0.32, 0.67])
    side.set(xlim=(0, 1), ylim=(0, 1))
    side.axis("off")
    side.scatter(0.05, 0.88, s=33, edgecolors=MUTED, facecolors="none", lw=1.1)
    side.scatter(0.05, 0.71, s=21, color=PLUM)
    write(side, 0.18, 0.88, "Reference", 12)
    write(side, 0.18, 0.71, "Deformed", 12)
    side.plot([0, 0.94], [0.55, 0.55], color=RULE, lw=0.75)
    for i, (key, val) in enumerate((("11", 0.02), ("22", 0.03), ("12", 0.05))):
        write(side, 0.03, 0.39 - 0.17 * i, rf"$\epsilon_{{{key}}} = {val:.2f}$", 13, PLUM)
    save(fig, "pyxem-lattice-cover.webp", True)


def summary_bars(filename, title, rows, values, xmax, ticks, unit, labels, accent):
    fig = canvas()
    sheet = page(fig)
    write(sheet, 0.08, 0.85, title, 15, weight="bold")
    ax = fig.add_axes([0.25, 0.28, 0.61, 0.39])
    clean_axes(ax)
    ax.barh([1, 0], values, height=0.39, color=[accent, accent], zorder=2)
    ax.set(xlim=(0, xmax), ylim=(-0.55, 1.55), yticks=[1, 0], yticklabels=rows, xticks=ticks)
    ax.tick_params(axis="y", labelsize=11, length=0, pad=8)
    ax.grid(axis="x", color="#d6dcd9", lw=0.65, zorder=0)
    for y, value, label in zip([1, 0], values, labels):
        ax.annotate(
            label,
            (value, y),
            xytext=(5, 0),
            textcoords="offset points",
            va="center",
            color=INK,
            fontsize=12,
            clip_on=False,
        )
    ax.set_xlabel(unit, labelpad=8, fontsize=11, color=MUTED)
    save(fig, filename)


def strain_components():
    original = np.eye(2) + STRAIN
    inverse = np.linalg.inv(original)
    assert np.allclose(np.linalg.inv(inverse) - np.eye(2), STRAIN)
    fig = canvas("#f6f4f5")
    ax = page(fig)
    for x, title, values in (
        (0.245, "Reciprocal stretch", inverse),
        (0.755, "Real-space strain", STRAIN),
    ):
        write(ax, x, 0.80, title, 14, ha="center", weight="bold")
        for i in range(2):
            for j in range(2):
                write(
                    ax,
                    x + (j - 0.5) * 0.16,
                    0.58 - i * 0.19,
                    f"{values[i, j]:.3f}",
                    15,
                    PLUM if i != j else INK,
                    ha="center",
                )
        for edge, d in ((x - 0.173, 0.015), (x + 0.173, -0.015)):
            ax.plot([edge + d, edge, edge, edge + d], [0.68, 0.68, 0.29, 0.29], color=MUTED, lw=1)
    write(ax, 0.50, 0.47, "→", 20, ha="center")
    write(ax, 0.50, 0.13, r"$\epsilon = S^{-1} - I$", 17, ha="center")
    save(fig, "upstream-strain.webp")


def translated_array():
    fig = canvas("#f3f3f1")
    ax = fig.add_axes([0.15, 0.17, 0.72, 0.73])
    clean_axes(ax)
    base = np.array([(x, y) for y in [0, 30, 60] for x in [0, 20]])
    for offset, color, marker, label in (
        ([0, 0], MUTED, "s", r"$O_1$"),
        ([25, -35], BLUE, "o", r"$O_2$"),
    ):
        points = base + offset
        for row in points.reshape(3, 2, 2):
            ax.plot(*row.T, color=color, lw=0.8, ls=":")
        for col in points.reshape(3, 2, 2).transpose(1, 0, 2):
            ax.plot(*col.T, color=color, lw=0.8, ls=":")
        ax.scatter(*points.T, marker=marker, color=color, s=32)
        ax.annotate(label, offset, xytext=(-16, -12), textcoords="offset points", fontsize=12)
    ax.annotate("", (25, -35), (0, 0), arrowprops={"arrowstyle": "->", "color": COPPER, "lw": 1.3})
    ax.set(xlim=(-15, 55), ylim=(-49, 72), aspect="equal", xticks=[0, 20, 45], yticks=[-35, 0, 30, 60])
    ax.set_xlabel("x  (database units)", fontsize=10)
    ax.set_ylabel("y  (database units)", fontsize=10)
    ax.figure.text(0.67, 0.70, "2 columns\n3 rows", size=13, color=INK, linespacing=1.5)
    ax.figure.text(0.67, 0.37, "Δx = 25\nΔy = −35", size=12, color=BLUE, linespacing=1.5)
    save(fig, "upstream-layout.webp")


def acquisition():
    # Three schematic suggestions. Only the two actuator coordinates set the route.
    fig = canvas()
    ax = fig.add_axes([0.14, 0.18, 0.53, 0.68])
    clean_axes(ax)
    path = np.array([[0, 0], [1, 1], [3, 1], [4, 3]])
    for p, q in pairwise(path):
        ax.annotate(
            "",
            q,
            p,
            arrowprops={"arrowstyle": "->", "lw": 1.4, "color": BLUE, "shrinkA": 4, "shrinkB": 5},
        )
    ax.scatter(*path.T, color=BLUE, s=25)
    for p, label in zip(path, ["Start", "A", "B", "C"]):
        ax.annotate(label, p, xytext=(-4, 7), textcoords="offset points", fontsize=10)
    ax.set(xlim=(-0.5, 4.65), ylim=(-0.45, 3.8), xticks=[0, 2, 4], yticks=[0, 1, 2, 3], aspect="equal")
    ax.set_xlabel("Actuator x", fontsize=11)
    ax.set_ylabel("Actuator y", fontsize=11)
    fig.text(0.72, 0.72, "Setting", size=13, weight="bold", color=INK)
    for i, label in enumerate(("A    T₁", "B    T₂", "C    T₃")):
        fig.text(0.72, 0.55 - i * 0.13, label, size=13, color=MUTED)
    save(fig, "upstream-acquisition.webp")


def subspace():
    fig = canvas()
    ax = page(fig)
    basis = np.array([[1, 0], [0, 2**-0.5], [0, 2**-0.5]])
    y = np.array([2**-0.5, 2**-0.5])
    x = basis @ y
    assert np.isclose(np.linalg.norm(x), 1)
    for x0, values, label in (
        (0.12, basis, r"$V$"),
        (0.43, y[:, None], r"$y$"),
        (0.72, x[:, None], r"$x$"),
    ):
        w = 0.105
        for row in range(values.shape[0]):
            for col in range(values.shape[1]):
                val = values[row, col]
                y0 = 0.56 - 0.14 * row
                ax.add_patch(
                    Rectangle(
                        (x0 + w * col, y0),
                        w,
                        0.14,
                        facecolor=plt.cm.Blues(0.05 + 0.7 * val),
                        edgecolor="white",
                    )
                )
                write(
                    ax,
                    x0 + w * (col + 0.5),
                    y0 + 0.07,
                    f"{val:.2f}",
                    9,
                    "white" if val > 0.65 else INK,
                    ha="center",
                )
        write(ax, x0 + w * values.shape[1] / 2, 0.82, label, 18, ha="center")
    write(ax, 0.375, 0.50, "×", 18, ha="center")
    write(ax, 0.625, 0.50, "=", 18, ha="center")
    write(ax, 0.50, 0.13, "Reduced coefficients  →  original coordinates", 12, MUTED, ha="center")
    save(fig, "upstream-spectra.webp")


def process_rows(filename, title, steps, accent):
    fig = canvas()
    ax = page(fig)
    write(ax, 0.08, 0.86, title, 15, weight="bold")
    for i, (label, detail) in enumerate(steps):
        y = 0.65 - i * 0.19
        ax.scatter(0.11, y, s=32, facecolors="white", edgecolors=accent, lw=1.4, zorder=2)
        if i < len(steps) - 1:
            ax.plot([0.11, 0.11], [y - 0.008, y - 0.18], color=accent, lw=0.9)
        write(ax, 0.17, y, label, 12, accent, weight="bold")
        write(ax, 0.47, y, detail, 12)
    save(fig, filename)


def return_lifetime():
    fig = canvas("#f6f4f5")
    ax = page(fig)
    write(ax, 0.08, 0.86, "Return by value", 15, weight="bold")
    left, middle, right = 0.32, 0.61, 0.91
    for x, label in [(left, "Convert"), (middle, "Copy / move"), (right, "Return")]:
        ax.plot([x, x], [0.25, 0.66], ls=":", color=RULE, lw=0.85)
        write(ax, x, 0.69, label, 11, MUTED, ha="center")
    for y, start, end, label, color in (
        (0.49, left, middle, "Temporary", PLUM),
        (0.32, middle, right, "C++ value", BLUE),
    ):
        write(ax, 0.08, y, label, 12)
        ax.plot([start, end], [y, y], lw=5, color=color, solid_capstyle="butt")
        ax.scatter(start, y, s=20, color=color)
    ax.annotate(
        "", (0.96, 0.32), (right, 0.32), arrowprops={"arrowstyle": "->", "lw": 1.25, "color": BLUE}
    )
    write(ax, 0.08, 0.12, "The value is transferred while the temporary is alive.", 11, MUTED)
    save(fig, "upstream-pybind.webp")


def binding_lookup():
    fig = canvas()
    ax = page(fig)
    write(ax, 0.08, 0.85, "Which binding supplies the command?", 14, weight="bold")
    for i, (head, y) in enumerate((("Build edge", 0.66), ("Rule", 0.47), ("File", 0.28))):
        ax.plot([0.09, 0.91], [y - 0.083, y - 0.083], color=RULE, lw=0.65)
        write(ax, 0.09, y, head, 12, COPPER if i == 1 else MUTED)
    write(ax, 0.43, 0.66, "No command binding", 12)
    write(ax, 0.43, 0.47, "command", 13, COPPER, weight="bold")
    write(ax, 0.68, 0.47, "← selected", 11, COPPER)
    write(ax, 0.43, 0.28, "command", 13, MUTED)
    save(fig, "upstream-ninja.webp")


def main():
    with plt.rc_context(
        {"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans", "text.color": INK}
    ):
        mask_bytes()
        root_choice()
        shear()
        summary_bars(
            "upstream-detector.webp",
            "2048 × 2048 detector mask",
            ["Read", "Write"],
            [10, 3.3],
            11.5,
            [0, 2, 4, 6, 8, 10],
            "Speedup over per-bit loops",
            ["≈10×", "≈3.3×"],
            BLUE,
        )
        summary_bars(
            "upstream-rf.webp",
            "WR-10 calibration simulation",
            ["Original", "Corrected"],
            [3, 32],
            36,
            [0, 8, 16, 24, 32],
            "Successful recoveries out of 32",
            ["3", "32"],
            COPPER,
        )
        strain_components()
        translated_array()
        acquisition()
        subspace()
        process_rows(
            "upstream-jax.webp",
            "JAX model evaluation",
            [
                ("Setup", "Wrap the primal function"),
                ("First call", "Compile and evaluate"),
                ("Later calls", "Reuse for matching inputs"),
            ],
            BLUE,
        )
        return_lifetime()
        binding_lookup()
        process_rows(
            "upstream-mcp.webp",
            "Feature flag selection",
            [
                ("Header", "Use it when present"),
                ("URL query", "Read if header is absent"),
                ("Resolver", "Select approved features"),
            ],
            BLUE,
        )


if __name__ == "__main__":
    main()
