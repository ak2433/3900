"""Draws the IV DAG, DiD settings, and synthetic control plot for each quiz variation into images/."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

OUT = Path(__file__).resolve().parent / "images"
OUT.mkdir(exist_ok=True)
GREY, RED, BLUE, GOLD = "#7f7f7f", "#d95f4e", "#4393c3", "#d4a017"
R = 0.32


def save(fig, name):
    fig.savefig(OUT / name, dpi=110, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def dag(name, z, a, y, u):
    nodes = {"z": (0, 0, "Z", z, "below", GOLD), "a": (2.6, 0, "A", a, "below", RED),
             "y": (5.2, 0, "Y", y, "below", BLUE), "u": (3.9, 1.6, "U", u, "above", GREY)}
    fig, ax = plt.subplots(figsize=(8, 3.4))
    for s, t in [("z", "a"), ("a", "y"), ("u", "a"), ("u", "y")]:
        (x1, y1), (x2, y2) = nodes[s][:2], nodes[t][:2]
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=20, lw=2.5,
                                     color="black", shrinkA=24, shrinkB=26))
    for x, yy, letter, cap, pos, col in nodes.values():
        ax.add_patch(Circle((x, yy), R, facecolor=col, edgecolor="black", lw=2, zorder=3))
        ax.text(x, yy, letter, ha="center", va="center", color="white", fontsize=15, weight="bold", zorder=4)
        ax.text(x, yy + (0.62 if pos == "above" else -0.72), cap, ha="center", va="center", fontsize=11)
    ax.set_xlim(-1.3, 6.5)
    ax.set_ylim(-1.5, 2.7)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, name)


def did_panel(ax, treated, control, y0, y1, title):
    ax.axvspan(1.5, 2.65, color="#ebebeb", zorder=0)
    ax.plot([0, 1], treated, "-o", color="black", lw=1.2, ms=4)
    ax.plot([1, 2], [treated[1], y1], "-o", color="black", lw=1.2, ms=4)
    ax.plot([0, 1, 2], control, "-o", color="black", lw=1.2, ms=4)
    ax.plot([2], [y0], "o", color="black", ms=4)
    ax.text(2.07, y1, r"$Y^1_{\mathrm{Treated},2}$", va="center", fontsize=10)
    ax.text(2.07, y0, r"$Y^0_{\mathrm{Treated},2}$", va="center", fontsize=10)
    ax.text(2.07, control[2], r"$Y^0_{\mathrm{Control},2}$", va="center", fontsize=10)
    ax.text(-0.12, treated[0], "Treated\nGroup", ha="right", va="center", fontsize=10)
    ax.text(-0.12, control[0], "Control\nGroup", ha="right", va="center", fontsize=10)
    ax.text(0.5, 6.25, "Pre-Treatment\nPeriod", ha="center", va="center", fontsize=10)
    ax.text(2.07, 6.25, "Post-Treatment\nPeriod", ha="center", va="center", fontsize=10)
    ax.set_xticks([0, 1, 2], ["t = 0", "t = 1", "t = 2"])
    ax.set_yticks(range(-1, 7))
    ax.set_xlim(-0.9, 2.65)
    ax.set_ylim(-1, 6.8)
    ax.set_xlabel("Time")
    ax.set_ylabel("Outcome")
    ax.set_title(title, loc="left", fontsize=12)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color="#dddddd", lw=0.6)
    ax.set_axisbelow(True)


def did(name, a, b):
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6))
    did_panel(axes[0], *a, "Setting A")
    did_panel(axes[1], *b, "Setting B")
    fig.tight_layout()
    save(fig, name)


T = np.arange(-25, 26)


def path(seed, base, slope, amp, period, noise):
    rng = np.random.default_rng(seed)
    return base + slope * T + amp * np.sin(T / period) + rng.normal(0, noise, T.size)


def synth(name, obs, s1, s2, t_eval, ylim):
    bump = np.exp(-(((T - t_eval) / 3.0) ** 2)) * (T >= 0)
    vals = []
    for arr in (obs, s1, s2):
        here = arr[T == t_eval][0]
        arr += (round(here * 2) / 2 - here) * bump
        vals.append(arr[T == t_eval][0])
    print(f"{name}: t={t_eval} observed={vals[0]:.1f} synthetic1={vals[1]:.1f} synthetic2={vals[2]:.1f}")
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.plot(T, obs, "-", color="black", lw=2, label="Observed")
    ax.plot(T, s1, "--", color="black", lw=1.8, label="Synthetic1")
    ax.plot(T, s2, ":", color="black", lw=2.2, label="Synthetic2")
    ax.axvline(0, color="black", lw=1)
    ax.set_xlabel("Time")
    ax.set_ylabel("Outcome")
    ax.set_ylim(*ylim)
    ax.set_yticks(np.arange(ylim[0], ylim[1] + 1, 5))
    ax.set_xticks(np.arange(-25, 26, 5))
    ax.grid(color="#e4e4e4", lw=0.6)
    ax.legend(loc="upper left", frameon=True)
    save(fig, name)


# ---------------------------------------------------------------- Variation 1
dag("v1_dag.png", "Randomized to receive\nfree gym voucher", "Goes to the gym\nweekly", "Blood pressure",
    "Health\nmotivation")
did("v1_did.png", ((2, 3), (1, 1, 1), 3, 5), ((5, 4), (3, 2, 1), 3, 4.5))
u = path(1, 12, 0.4, 1.8, 3.5, 0.35)
eff = np.where(T >= 0, 8 * np.minimum(T, 15) / 15, 0)
obs = u + eff
s2 = u + np.random.default_rng(2).normal(0, 0.4, T.size)
s1 = u + 4 + 3 * np.sin(T / 2.2 + 1) + np.random.default_rng(3).normal(0, 0.5, T.size)
synth("v1_synth.png", obs, s1, s2, 15, (0, 40))

# ---------------------------------------------------------------- Variation 2
dag("v2_dag.png", "Randomized to get\nflu-shot reminder text", "Gets a flu shot", "Sick days\nthis winter",
    "Health\nconsciousness")
did("v2_did.png", ((3, 4), (0, 1, 2), 5, 3.5), ((1, 3), (2, 2.5, 3), 5, 4))
u = path(4, 10, 0.3, 1.5, 4, 0.3)
eff = np.where(T >= 0, 8 * np.minimum(T, 10) / 10, 0)
obs = u + eff
s1 = u + np.random.default_rng(5).normal(0, 0.4, T.size)
s2 = u + 0.6 * eff + np.random.default_rng(6).normal(0, 0.4, T.size)
synth("v2_synth.png", obs, s1, s2, 10, (0, 35))

# ---------------------------------------------------------------- Variation 3
dag("v3_dag.png", "Lives within 10 miles\nof a 4-year college", "Attends college", "Earnings at 30",
    "Family\nbackground")
did("v3_did.png", ((2, 2.5), (1, 1.5, 2), 4.5, 6), ((5.5, 5), (1, 0.5, 0), 4.5, 3))
u = path(7, 15, 0.5, 2.0, 3, 0.35)
eff = np.where(T >= 0, 7 * np.minimum(T, 20) / 20, 0)
obs = u + eff
s2 = u + np.random.default_rng(8).normal(0, 0.4, T.size)
drift = np.where(T < -5, (-5 - T) * 0.55, 0)
s1 = u + drift - np.where(T >= 0, 5 * np.minimum(T, 20) / 20, 0) + np.random.default_rng(9).normal(0, 0.4, T.size)
synth("v3_synth.png", obs, s1, s2, 20, (0, 45))

# ---------------------------------------------------------------- Variation 4
dag("v4_dag.png", "Randomly sent a free\nstudy-app access code", "Uses the app\nweekly", "Exam score",
    "Motivation")
did("v4_did.png", ((1, 2), (3, 3.5, 4.5), 2.5, 5.5), ((2, 2.5), (0, 0.5, 1.5), 3.5, 5))
u = path(10, 14, 0.35, 1.6, 3.2, 0.35)
eff = np.where(T >= 0, 6 * np.minimum(T, 10) / 10, 0)
obs = u + eff
s1 = u + np.random.default_rng(11).normal(0, 0.6, T.size)
s2 = np.where(T < 0, obs + np.random.default_rng(12).normal(0, 0.05, T.size),
              u + 5 * np.sin(T / 1.3) + 0.25 * T + np.random.default_rng(13).normal(0, 0.8, T.size))
synth("v4_synth.png", obs, s1, s2, 10, (0, 45))
print("done")


