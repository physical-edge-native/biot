#!/usr/bin/env python3
"""Slide-size figures of the room twin from published records (dyne#204).

Each figure is 16:9 with large fonts, made only from a record or check that is already in the repository, and its
title says what it shows and whether it is from hardware or the simulator.

  python scripts/report_figures.py [--out docs-site/img/report]

Figures:
  room-completion-2026-11-21.png  coverage of the room's visible surfaces over time, hardware run of 2026-11-21
                                  (scripts/room_shape_completion.py on measured/2026-11-21-siteA-shape)
  boundary.png                    interfaces and boundary of the tutorial room, with and without four regions
                                  (scripts/boundary_figure.py)
  twin-growth-2026-11-21.png      the room twin at four moments (5, 40, 160, 320 s) of the hardware run of 2026-11-21: estimated surfaces
                                  against the measured room (measured/2026-11-21-siteA-shape, 5 s exports; dyne#161)

From dyne's scripts/report_figures.py at 60671f25, without its two figures that are not about the room.
Needs numpy and matplotlib. Written by an AI assistant (Claude Code).
"""
import argparse
import csv
import os
import subprocess
import sys
import tempfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

SIZE = (13.333, 7.5)  # 16:9 in inches; 150 dpi gives 2000 x 1125 pixels
DPI = 150
INK, MUTED, GRID = "#1d1d1b", "#5b5b57", "#e4e3df"
C1, C2 = "#2a78d6", "#eb6834"


def style(plt):
    plt.rcParams.update({
        "font.size": 20, "axes.titlesize": 24, "axes.labelsize": 20, "xtick.labelsize": 18, "ytick.labelsize": 18,
        "legend.fontsize": 18, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#8a8984",
        "axes.grid": True, "grid.color": GRID, "axes.titlelocation": "left", "axes.titlepad": 18,
    })


def completion(plt, out):
    """Coverage over time of the 2026-11-21 run, with the time to complete by the criterion fixed before measuring."""
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "completion.csv")
        subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "room_shape_completion.py"), "--csv", path,
                        "--quiet"], check=True, capture_output=True)
        rows = list(csv.DictReader(open(path, encoding="utf-8")))
    t = [float(r["t_s"]) for r in rows]
    c = [float(r["coverage_pct"]) for r in rows]
    final = c[-1]
    band = 0.01 * final
    fig, ax = plt.subplots(figsize=SIZE)
    ax.axhspan(final - band, final + band, color=C1, alpha=0.12, lw=0, label=f"final coverage ±1 % ({final:.2f} %)")
    ax.plot(t, c, color=C1, lw=3, marker="o", ms=5)
    ax.axvline(320, color=C2, lw=2.5, ls="--")
    ax.text(314, min(c) + 0.5, "complete by the criterion\nfixed before measuring: 320 s", color=C2, va="bottom",
            ha="right", bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="none", alpha=0.9))
    ax.set_xlabel("time from the start of the run [s]")
    ax.set_ylabel("visible surfaces covered [%]")
    ax.set_xlim(0, max(t) + 10)
    ax.set_title("Room shape from six devices: coverage over time (hardware, 2026-11-21)")
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(out, dpi=DPI)
    plt.close(fig)


def boundary(out):
    import boundary_figure as B
    B.draw(B.geometry(), out, font_scale=2.0, figsize=SIZE)


def twin_growth(plt, np, out, times=(5, 40, 160, 320)):
    """The hardware room twin at a few moments: the 5 s exports nearest to `times` (seconds from the start)."""
    import room_shape_completion as RC
    from twin_demo import marching_squares, read_shape, truth_samples
    run = os.path.join(ROOT, "measured", "2026-11-21-siteA-shape")
    rows, k, _ = RC.analyse(run)
    sc = RC.parse_scene(os.path.join(run, "scene", "room1120_meas.txt"))
    fig, axes = plt.subplots(2, 2, figsize=SIZE)
    for ax, want in zip(axes.flat, times):
        r = min(rows, key=lambda r: abs(r["t_s"] - want))
        g = read_shape(os.path.join(run, "frames", r["export"], "shape.csv"))
        tsegs, _, _ = truth_samples(sc, g["h"])
        for (a, b) in tsegs:
            ax.plot([a[0], b[0]], [a[1], b[1]], color="#b9b8b3", lw=5, solid_capstyle="round", zorder=1)
        for (p, q, _, _) in marching_squares(g, 3 * g["h"]):
            ax.plot([p[0], q[0]], [p[1], q[1]], color=C1, lw=3, solid_capstyle="round", zorder=2)
        sx = [s["x"] for s in sc["sensors"]]
        sy = [s["y"] for s in sc["sensors"]]
        ax.scatter(sx, sy, s=60, color=C2, zorder=3)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.grid(False)
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.set_title(f"{r['t_s']:.0f} s after the start: {r['coverage_pct']:.0f} % covered", loc="center", fontsize=20, pad=8)
    fig.suptitle("The room twin from six devices over the run (hardware, 2026-11-21)", x=0.02, ha="left", fontsize=24)
    fig.text(0.02, 0.04, "grey: measured room   blue: surfaces the devices estimated   orange: devices   "
             "%: visible surfaces covered", color=MUTED, fontsize=16)
    fig.tight_layout(rect=(0, 0.08, 1, 0.92))
    fig.savefig(out, dpi=DPI)
    plt.close(fig)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=os.path.join(ROOT, "docs-site", "img", "report"))
    a = ap.parse_args(argv)
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(a.out, exist_ok=True)
    style(plt)
    made = []
    for name, fn in [("room-completion-2026-11-21.png", lambda p: completion(plt, p)),
                     ("twin-growth-2026-11-21.png", lambda p: twin_growth(plt, np, p))]:
        fn(os.path.join(a.out, name))
        made.append(name)
    boundary(os.path.join(a.out, "boundary.png"))
    made.append("boundary.png")
    print("report figures: " + ", ".join(made))
    return 0


if __name__ == "__main__":
    sys.exit(main())
