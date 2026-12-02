"""Draws every figure used in the Quiz 4 study guide into images/."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent / "images"
OUT.mkdir(exist_ok=True)
GREY, RED, BLUE, GOLD, GREEN, PURPLE = "#7f7f7f", "#d95f4e", "#4393c3", "#d4a017", "#4daf4a", "#984ea3"
R = 0.32


def save(fig, name):
    fig.savefig(OUT / name, dpi=110, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- DAG helpers
def draw_dag(ax, nodes, edges, xlim, ylim, title=None):
    for e in edges:
        s, t = e[0], e[1]
        style = e[2] if len(e) > 2 else {}
        (x1, y1), (x2, y2) = nodes[s][:2], nodes[t][:2]
        ax.add_patch(FancyArrowPatch(
            (x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=20,
            lw=style.get("lw", 2.5), color=style.get("color", "black"), linestyle=style.get("ls", "-"),
            connectionstyle=f"arc3,rad={style.get('rad', 0)}", shrinkA=24, shrinkB=26))
        if "label" in style:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(mx + style.get("ldx", 0), my + style.get("ldy", 0.25), style["label"], ha="center",
                    fontsize=11, color=style.get("color", "black"), weight="bold")
    for x, y, letter, cap, pos, col in nodes.values():
        ax.add_patch(Circle((x, y), R, facecolor=col, edgecolor="black", lw=2, zorder=3))
        ax.text(x, y, letter, ha="center", va="center", color="white", fontsize=15, weight="bold", zorder=4)
        off = {"above": (0, 0.6), "below": (0, -0.62)}[pos]
        ax.text(x + off[0], y + off[1], cap, ha="center", va="center", fontsize=11)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=12, weight="bold")


def iv_nodes(z="Instrument", a="Treatment", y="Outcome", u="Unmeasured\nconfounder"):
    return {"z": (0, 0, "Z", z, "below", GOLD), "a": (2, 0, "A", a, "below", RED),
            "y": (4, 0, "Y", y, "below", BLUE), "u": (3, 1.6, "U", u, "above", GREY)}


IV_EDGES = [("z", "a"), ("a", "y"), ("u", "a"), ("u", "y")]

fig, ax = plt.subplots(figsize=(6.5, 3.6))
draw_dag(ax, iv_nodes("Randomized\nassignment", "Treatment\nactually taken", "Outcome", "Unmeasured\nconfounder"),
         IV_EDGES, (-1, 5), (-1.4, 2.7))
save(fig, "iv_dag.png")

fig, axes = plt.subplots(1, 3, figsize=(15, 3.9))
n = iv_nodes()
n1 = dict(n, c=(0, 1.6, "C", "Common cause\nof Z and Y", "above", PURPLE))
draw_dag(axes[0], n1, IV_EDGES + [("c", "z", {"color": PURPLE}), ("c", "y", {"color": PURPLE, "rad": -0.25})],
         (-1.2, 5), (-1.4, 2.8), "Instrument exchangeability fails\n(Z and Y share a cause)")
draw_dag(axes[1], n, IV_EDGES + [("z", "y", {"color": RED, "rad": 0.5, "label": "direct effect", "ldy": -1.55})],
         (-1.2, 5), (-1.9, 2.8), "No direct effect fails\n(Z reaches Y without going through A)")
draw_dag(axes[2], n, [("z", "a", {"lw": 0.8, "ls": "--", "color": GREY, "label": "tiny", "ldy": 0.2}),
                      ("a", "y"), ("u", "a"), ("u", "y")],
         (-1.2, 5), (-1.4, 2.8), "Relevance fails\n(Z barely moves A)")
save(fig, "iv_violations.png")

# ------------------------------------------------------- principal strata grid
fig, ax = plt.subplots(figsize=(8.2, 4.6))
ax.axis("off")
cells = {(0, 1): ("Z = 1, A = 1", "Compliers\n+ Always-takers", "#fde0dd"),
         (1, 1): ("Z = 1, A = 0", "Never-takers\n+ Defiers", "#e0ecf4"),
         (0, 0): ("Z = 0, A = 1", "Always-takers\n+ Defiers", "#fde0dd"),
         (1, 0): ("Z = 0, A = 0", "Compliers\n+ Never-takers", "#e0ecf4")}
for (c, r), (head, body, col) in cells.items():
    x, y = 1 + c * 3.2, r * 2.0
    ax.add_patch(FancyBboxPatch((x, y), 3, 1.8, boxstyle="round,pad=0.02", facecolor=col, edgecolor="black"))
    ax.text(x + 1.5, y + 1.4, head, ha="center", fontsize=12, weight="bold")
    ax.text(x + 1.5, y + 0.6, body, ha="center", va="center", fontsize=12)
ax.text(2.5, 4.15, "Took the treatment (A = 1)", ha="center", fontsize=11, style="italic")
ax.text(5.7, 4.15, "Did not take it (A = 0)", ha="center", fontsize=11, style="italic")
ax.text(0.8, 2.9, "Assigned\nZ = 1", ha="right", va="center", fontsize=11, style="italic")
ax.text(0.8, 0.9, "Assigned\nZ = 0", ha="right", va="center", fontsize=11, style="italic")
ax.text(4.2, -0.55, "Every observed cell is a MIXTURE of two strata, so we can never label an individual.\n"
        "Assuming no defiers (monotonicity) makes the two corner cells pure.", ha="center", fontsize=10.5)
ax.set_xlim(-1, 8.5)
ax.set_ylim(-1, 4.5)
save(fig, "principal_strata.png")

# ------------------------------------------------------------- IV wald visual
fig, axes = plt.subplots(1, 3, figsize=(13, 3.6))
vals = [("E(A | Z)", [0.2, 0.6], "proportion who take A", "Step 2: Z → A\n= 0.6 − 0.2 = 0.4  (share of compliers)"),
        ("E(Y | Z)", [132, 128], "mean outcome", "Step 1: Z → Y (ITT)\n= 128 − 132 = −4"),
        (None, None, None, None)]
for ax, (lab, v, yl, ttl) in zip(axes[:2], vals[:2]):
    ax.bar(["Z = 0", "Z = 1"], v, color=[GREY, GOLD], edgecolor="black")
    for i, val in enumerate(v):
        ax.text(i, val, f"{val:g}", ha="center", va="bottom", fontsize=12, weight="bold")
    ax.set_title(ttl, fontsize=11)
    ax.set_ylabel(yl)
    if lab == "E(Y | Z)":
        ax.set_ylim(120, 135)
    else:
        ax.set_ylim(0, 0.8)
axes[2].axis("off")
axes[2].text(0.5, 0.55, "Step 3: divide\n\n"
             r"$\mathrm{LATE}=\dfrac{-4}{0.4}=-10$" "\n\nAmong compliers, the treatment\nlowers the outcome by 10.",
             ha="center", va="center", fontsize=13)
save(fig, "iv_wald_steps.png")


# ----------------------------------------------------------------- DiD helpers
def did_panel(ax, treated, control, y0, y1, title, ylim=(-1, 6.2), show_pt=True, show_labels=True):
    t = [0, 1, 2]
    ax.axvspan(1.5, 2.6, color="#ebebeb", zorder=0)
    ax.plot(t[:2], treated, "-o", color=RED, lw=2, ms=6, label="Treated group")
    ax.plot([1, 2], [treated[1], y1], "-o", color=RED, lw=2, ms=6)
    ax.plot(t, control, "-o", color=BLUE, lw=2, ms=6, label="Control group")
    ax.plot([2], [y0], "o", mfc="white", mec=RED, mew=2, ms=8, zorder=5)
    if show_pt:
        pt = treated[1] + (control[2] - control[1])
        ax.plot([1, 2], [treated[1], pt], ":", color="black", lw=1.5)
        ax.plot([2], [pt], "x", color="black", ms=9, mew=2)
    if show_labels:
        ax.text(2.07, y1, r"$Y^1_{\mathrm{Treated},2}$", va="center", fontsize=11)
        ax.text(2.07, y0, r"$Y^0_{\mathrm{Treated},2}$", va="center", fontsize=11, color=RED)
        ax.text(2.07, control[2] - 0.05, r"$Y^0_{\mathrm{Control},2}$", va="top", fontsize=11, color=BLUE)
    ax.set_xticks(t, ["t = 0", "t = 1", "t = 2"])
    ax.set_xlim(-0.3, 2.65)
    ax.set_ylim(*ylim)
    ax.set_ylabel("Outcome")
    ax.set_title(title, fontsize=11.5, weight="bold")
    ax.text(0.5, ylim[1] - 0.35, "Pre-treatment", ha="center", fontsize=9.5, color="#555")
    ax.text(2.05, ylim[1] - 0.35, "Post", ha="center", fontsize=9.5, color="#555")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# Card & Krueger style basic picture
fig, ax = plt.subplots(figsize=(7.4, 4.6))
pa, nj = (23.33, 21.17), (20.44, 21.03)
cf = nj[0] + (pa[1] - pa[0])
ax.plot([0, 1], pa, "-o", color=BLUE, lw=2.5, label="PA (never treated)")
ax.plot([0, 1], nj, "-o", color=RED, lw=2.5, label="NJ (becomes treated)")
ax.plot([0, 1], [nj[0], cf], "--", color=RED, lw=2, alpha=0.7, label="NJ counterfactual (parallel trends)")
ax.plot([1], [cf], "o", mfc="white", mec=RED, mew=2, ms=8)
ax.annotate("", xy=(1.03, nj[1]), xytext=(1.03, cf), arrowprops=dict(arrowstyle="<->", lw=2, color="black"))
ax.text(1.06, (nj[1] + cf) / 2, f"estimated effect\n= {nj[1] - cf:.2f} employees\nper store", va="center", fontsize=10.5)
ax.annotate("", xy=(0.5, (pa[0] + pa[1]) / 2 - 0.15), xytext=(0.5, (nj[0] + cf) / 2 + 0.15),
            arrowprops=dict(arrowstyle="-", color=GREY, lw=1, ls=":"))
ax.text(0.52, 20.0, "same slope\n(−2.16)", color=GREY, fontsize=10)
ax.set_xticks([0, 1], ["Feb–Mar 1992\n(before)", "Nov–Dec 1992\n(after)"])
ax.set_xlim(-0.2, 1.55)
ax.set_ylabel("Full-time-equivalent employees per store")
ax.legend(loc="upper right", fontsize=9.5, frameon=False)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "did_basic.png")

# Four combinations of the two assumptions
fig, axes = plt.subplots(2, 2, figsize=(11, 8.4))
cases = [((4, 3), (2, 1, 0), 2, 3.5, "Extended PT holds,  PT holds"),
         ((4, 3), (2, 1, 0), 0.5, 3, "Extended PT holds,  PT FAILS"),
         ((2, 3), (1, 1, 1), 3, 5, "Extended PT FAILS,  PT holds"),
         ((1, 2), (2, 2.5, 3), 4, 5.5, "Extended PT FAILS,  PT FAILS")]
for ax, (tr, co, y0, y1, ttl) in zip(axes.flat, cases):
    did_panel(ax, tr, co, y0, y1, ttl)
fig.legend(handles=[plt.Line2D([], [], color=RED, marker="o", label="Treated group (observed)"),
                    plt.Line2D([], [], color=BLUE, marker="o", label="Control group (observed)"),
                    plt.Line2D([], [], ls="", marker="o", mfc="white", mec=RED, mew=2,
                               label=r"$Y^0_{\mathrm{Treated},2}$ (true, never observed)"),
                    plt.Line2D([], [], ls=":", color="black", marker="x",
                               label="where it would be IF parallel trends held")],
           loc="lower center", ncol=2, frameon=False, fontsize=10)
fig.tight_layout(rect=(0, 0.07, 1, 1))
save(fig, "did_four_cases.png")

# Regression picture
a, g, l, d = 2, 1.5, 1, 2
fig, ax = plt.subplots(figsize=(7.4, 4.8))
ax.plot([0, 1], [a, a + l], "-o", color=BLUE, lw=2.5, label="Control")
ax.plot([0, 1], [a + g, a + g + l + d], "-o", color=RED, lw=2.5, label="Treated")
ax.plot([0, 1], [a + g, a + g + l], "--", color=RED, alpha=0.6, lw=2, label="Treated counterfactual")
for (x, y, txt, dy) in [(0, a, r"$\alpha$", -0.35), (1, a + l, r"$\alpha+\lambda$", -0.35),
                        (0, a + g, r"$\alpha+\gamma$", 0.25), (1, a + g + l + d, r"$\alpha+\gamma+\lambda+\delta$", 0.25),
                        (1, a + g + l, r"$\alpha+\gamma+\lambda$", -0.4)]:
    ax.text(x + (0.04 if x == 1 else -0.04), y + dy, txt, fontsize=12, ha="left" if x == 1 else "right")
ax.annotate("", xy=(1.0, a + g + l + d), xytext=(1.0, a + g + l), arrowprops=dict(arrowstyle="<->", lw=2))
ax.text(0.93, a + g + l + d / 2 - 0.35, r"$\delta$" "\n(DiD effect)", fontsize=12, ha="right", va="center")
ax.annotate("", xy=(-0.12, a + g), xytext=(-0.12, a), arrowprops=dict(arrowstyle="<->", lw=1.5, color=GREY))
ax.text(-0.15, a + g / 2, r"$\gamma$: baseline gap", fontsize=10, ha="right", va="center", color=GREY)
ax.set_xticks([0, 1], ["Time = 0 (pre)", "Time = 1 (post)"])
ax.set_xlim(-0.75, 1.55)
ax.set_ylim(1, 7.4)
ax.set_ylabel("Outcome")
ax.legend(loc="upper left", frameon=False)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
save(fig, "did_regression.png")

# ------------------------------------------------------------ Synthetic control
rng = np.random.default_rng(7)
T = np.arange(-25, 26)
f1 = 8 + 0.35 * T + 2 * np.sin(T / 4)
f2 = 12 + 0.10 * T + 1.5 * np.cos(T / 3)
f3 = 4 + 0.50 * T + 1.0 * np.sin(T / 2.5)
f4 = 15 - 0.05 * T + 2.5 * np.sin(T / 5)
donors = np.vstack([f + rng.normal(0, 0.4, T.size) for f in (f1, f2, f3, f4)])
w = np.array([0.5, 0.25, 0.25, 0.0])
y0 = w @ donors + rng.normal(0, 0.3, T.size)
effect = np.where(T >= 0, 0.35 * T, 0)
obs = y0 + effect
synth = w @ donors

fig, axes = plt.subplots(1, 2, figsize=(13, 4.5))
for i, dn in enumerate(donors):
    axes[0].plot(T, dn, color=GREY, lw=1.2, alpha=0.8, label="Donor units (never treated)" if i == 0 else None)
axes[0].plot(T, obs, color="black", lw=2.5, label="Treated unit (observed)")
axes[0].axvline(0, color="black", lw=1)
axes[0].set_title("No single donor looks like the treated unit", fontsize=11.5, weight="bold")
axes[0].legend(frameon=False, fontsize=9.5, loc="upper left")
axes[1].plot(T, obs, color="black", lw=2.5, label="Treated unit (observed)")
axes[1].plot(T, synth, "--", color=RED, lw=2.2, label="Synthetic = .50·D1 + .25·D2 + .25·D3 + 0·D4")
axes[1].axvline(0, color="black", lw=1)
axes[1].annotate("", xy=(20, obs[T == 20][0]), xytext=(20, synth[T == 20][0]), arrowprops=dict(arrowstyle="<->", lw=2))
axes[1].text(20.7, (obs[T == 20][0] + synth[T == 20][0]) / 2, r"$\hat\tau_{20}$", fontsize=13, va="center")
axes[1].text(-24, axes[1].get_ylim()[1] * 0.97, "pre-treatment: weights chosen\nso the dashed line hugs the solid one",
             fontsize=9.5, va="top")
axes[1].set_title("…but a weighted average of donors does", fontsize=11.5, weight="bold")
axes[1].legend(frameon=False, fontsize=9.5, loc="lower right")
for ax in axes:
    ax.set_xlabel("Time (treatment at 0)")
    ax.set_ylabel("Outcome")
save(fig, "synth_donors.png")

# Placebo-in-space and backdating
fig, axes = plt.subplots(1, 2, figsize=(13, 4.3))
for k in range(12):
    gap = rng.normal(0, 0.9, T.size).cumsum() * 0.25
    gap -= gap[T < 0].mean()
    axes[0].plot(T, gap, color=GREY, lw=1, alpha=0.8, label="Placebo: a donor pretending to be treated" if k == 0 else None)
axes[0].plot(T, obs - synth, color="black", lw=2.5, label="Real treated unit")
axes[0].axhline(0, color="black", lw=0.8)
axes[0].axvline(0, color="black", lw=1)
axes[0].set_title("Placebo-in-space test: is the real gap unusually big?", fontsize=11.5, weight="bold")
axes[0].set_ylabel("Observed − synthetic (gap)")
axes[0].legend(frameon=False, fontsize=9.5, loc="upper left")
axes[1].plot(T, obs, color="black", lw=2.5, label="Treated unit (observed)")
mask = T < -8
fake = synth + rng.normal(0, 0.35, T.size)
axes[1].plot(T[T < 0], fake[T < 0], "--", color=PURPLE, lw=2, label="Synthetic fit only on t < −8")
axes[1].axvspan(-8, 0, color="#f2e6f7")
axes[1].axvline(-8, color=PURPLE, lw=1.5, ls=":")
axes[1].axvline(0, color="black", lw=1)
axes[1].text(-7.6, axes[1].get_ylim()[0] + 1, "fake\ntreatment\ntime", color=PURPLE, fontsize=9.5)
axes[1].set_title("Backdating: pretend treatment happened earlier", fontsize=11.5, weight="bold")
axes[1].legend(frameon=False, fontsize=9.5, loc="upper left")
for ax in axes:
    ax.set_xlabel("Time (real treatment at 0)")
save(fig, "synth_checks.png")


# --------------------------------------------------------- Practice-quiz recreations
def interp(points, t):
    ks = sorted(points)
    return np.interp(t, ks, [points[k] for k in ks])


tq = np.arange(-24, 26)
jit = np.random.default_rng(3)
obs_q = interp({-24: 0.6, -22: 0, -20: 3, -18: 5, -17: 7, -16: 7.5, -15: 6, -13: 5.5, -11: 6.5, -10: 7.8, -8: 8,
                -7: 8, -5: 11, -4: 10.6, -2: 15.6, 0: 16.5, 3: 19, 5: 18.3, 8: 20.6, 10: 21, 11: 19.5, 13: 23, 15: 22,
                18: 23.6, 20: 25.6, 22: 27, 25: 28.5}, tq)
s1_q = np.where(tq < 0, obs_q + jit.normal(0, 0.4, tq.size),
                interp({0: 11.5, 2: 11, 4: 14, 6: 11.5, 8: 15, 10: 14.5, 12: 12, 15: 15.5, 18: 16, 20: 16, 22: 16,
                        25: 18}, tq) + jit.normal(0, 0.4, tq.size))
s2_q = interp({-24: 10, -23: 10.3, -21: 5, -20: 10, -18: 9, -16: 15.5, -14: 13.5, -12: 10, -10: 11, -8: 9, -7: 14,
               -5: 16.5, -4: 10, -2: 19, 0: 20, 3: 20.5, 6: 21, 8: 24.5, 10: 24, 12: 25, 15: 26.5, 18: 28, 20: 29,
               25: 30}, tq) + jit.normal(0, 0.3, tq.size)
for arr, v in ((obs_q, 21), (s1_q, 14.5), (s2_q, 24)):
    arr[tq == 10] = v

fig, ax = plt.subplots(figsize=(8.6, 5.2))
ax.plot(tq, obs_q, "-", color="black", lw=2, label="Observed")
ax.plot(tq, s1_q, "--", color=RED, lw=2, label="Synthetic1")
ax.plot(tq, s2_q, ":", color=BLUE, lw=2.4, label="Synthetic2")
ax.axvline(0, color="black", lw=1)
ax.annotate("", xy=(9.6, 21), xytext=(9.6, 14.5), arrowprops=dict(arrowstyle="<->", color=RED, lw=2.2))
ax.text(10.8, 16.6, "Synthetic1 effect\n≈ 21 − 14.5 = +6.5", color=RED, fontsize=9.5, weight="bold")
ax.annotate("", xy=(10.4, 21), xytext=(10.4, 24), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=2.2))
ax.text(0.8, 25.5, "Synthetic2 effect\n≈ 21 − 24 = −3", color=BLUE, fontsize=10.5, weight="bold")
ax.axvspan(-24, 0, color="#f4f4f4", zorder=0)
ax.text(-23, 26.5, "Pre-treatment: Synthetic1 hugs Observed;\nSynthetic2 is off by up to ~8 units", fontsize=9.5)
ax.set_xlabel("Time")
ax.set_ylabel("Outcome")
ax.set_ylim(-1, 31)
ax.legend(loc="lower right", frameon=False)
save(fig, "quiz_q4_annotated.png")

fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
did_panel(axes[0], (4, 3), (2, 1, 0), 0.5, 3, "Setting A: extended PT holds, PT FAILS")
did_panel(axes[1], (4, 3), (2, 1, 0), 2, 3, "Setting B: both hold")
for ax, y0 in zip(axes, (0.5, 2)):
    ax.text(0.5, 3.7, "slope −1", color=RED, fontsize=9.5, ha="center")
    ax.text(0.5, 1.7, "slope −1", color=BLUE, fontsize=9.5, ha="center")
    ax.text(1.5, 0.5 * (1 + 0) + 0.15, "−1", color=BLUE, fontsize=9.5)
    ax.text(1.47, (3 + y0) / 2 - 0.1, f"{y0 - 3:+g}", color=RED, fontsize=9.5, ha="right")
save(fig, "quiz_q2_annotated.png")

# RDD (practice-quiz question 5, not on quiz 4)
rng = np.random.default_rng(11)
rl = np.sort(rng.uniform(-4.9, 0, 55))
rr = np.sort(rng.uniform(0, 4.9, 55))
f_left = lambda r: 5 * np.log(r + 5.1) - 10.1
f_right = lambda r: 2 + 2.8 * np.log1p(r)
yl = f_left(rl) + rng.normal(0, 0.3, rl.size)
yr = f_right(rr) + rng.normal(0, 0.3, rr.size)
jump = f_right(0) - f_left(0)

fig, axes = plt.subplots(1, 2, figsize=(13, 4.6))
for ax in axes:
    ax.scatter(rl, yl, s=18, facecolor="none", edgecolor="#444")
    ax.scatter(rr, yr, s=18, facecolor="none", edgecolor="#444")
    ax.axvline(0, color="black", lw=1)
    ax.set_xlabel("R (running variable)")
    ax.set_ylabel("Y")
gl, gr = np.linspace(-4.9, 0, 100), np.linspace(0, 4.9, 100)
axes[0].plot(gl, f_left(gl), color=BLUE, lw=2.5, label=r"$E(Y^{a=0}\mid R=r)$, $r<0$")
axes[0].plot(gr, f_right(gr), color=RED, lw=2.5, label=r"$E(Y^{a=1}\mid R=r)$, $r>0$")
axes[0].annotate("", xy=(0.15, f_right(0)), xytext=(0.15, f_left(0)), arrowprops=dict(arrowstyle="<->", lw=2))
axes[0].text(0.35, 0, f"effect at cutoff\n≈ {jump:.1f}", fontsize=10.5, va="center")
axes[0].set_title("Flexible curves on each side", fontsize=11.5, weight="bold")
axes[0].legend(loc="lower right", frameon=False)
inl, inr = (rl >= -1), (rr <= 1)
bl = np.polyfit(rl[inl], yl[inl], 1)
br = np.polyfit(rr[inr], yr[inr], 1)
axes[1].axvspan(-1, 1, color="#f2f2f2", zorder=0)
axes[1].plot([-1, 0], np.polyval(bl, [-1, 0]), color=BLUE, lw=3, label="line fit on −1 < R < 0")
axes[1].plot([0, 1], np.polyval(br, [0, 1]), color=RED, lw=3, label="line fit on 0 < R < 1")
lin_jump = np.polyval(br, 0) - np.polyval(bl, 0)
axes[1].annotate("", xy=(0.15, np.polyval(br, 0)), xytext=(0.15, np.polyval(bl, 0)), arrowprops=dict(arrowstyle="<->", lw=2))
axes[1].text(0.35, 0, f"effect at cutoff\n≈ {lin_jump:.1f}", fontsize=10.5, va="center")
axes[1].set_title("Straight lines, bandwidth = 1", fontsize=11.5, weight="bold")
axes[1].legend(loc="lower right", frameon=False)
save(fig, "quiz_q5_rdd.png")
print(f"RDD true jump {jump:.2f}, linear bw=1 jump {lin_jump:.2f}")

# ------------------------------------------------------------ Decision flowchart
fig, ax = plt.subplots(figsize=(11, 7.4))
ax.axis("off")


def box(x, y, txt, col, w=3.6, h=1.0):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.08", facecolor=col,
                                edgecolor="black", lw=1.5))
    ax.text(x, y, txt, ha="center", va="center", fontsize=10.5)


def arrow(p, q, label=None):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=18, lw=1.8, color="black"))
    if label:
        horizontal = p[1] == q[1]
        ax.text((p[0] + q[0]) / 2 + (0 if horizontal else 0.15), (p[1] + q[1]) / 2 + (0.15 if horizontal else 0),
                label, fontsize=10, weight="bold", ha="center" if horizontal else "left",
                va="bottom" if horizontal else "center")


Q, A_ = "#fff7d6", "#dff0d8"
box(4, 9, "Can you measure every confounder\nof A → Y (conditional exchangeability)?", Q, w=4.4)
box(9.2, 9, "Quiz 3 tools:\ng-formula, IPW, AIPW, matching", A_)
box(4, 7, "Is there a Z that (1) is as-good-as random,\n(2) affects Y only through A, (3) moves A?", Q, w=4.6)
box(9.2, 7, "Instrumental variables\n→ LATE (effect among compliers)", A_)
box(4, 5, "Do you see outcomes BEFORE and AFTER\ntreatment, for treated and untreated units?", Q, w=4.6)
box(9.2, 5, "Stuck: no design identifies the\neffect without new assumptions", "#f2dede")
box(4, 3, "One (or few) unique treated unit,\nlots of pre-periods, big donor pool?", Q, w=4.4)
box(9.2, 3, "Synthetic control\n(weights chosen from pre-period fit)", A_)
box(4, 1.1, "Difference in differences\n(assume parallel trends)", A_)
arrow((6.3, 9), (7.3, 9), "yes")
arrow((4, 8.4), (4, 7.6), "no")
arrow((6.4, 7), (7.3, 7), "yes")
arrow((4, 6.4), (4, 5.6), "no")
arrow((6.4, 5), (7.3, 5), "no")
arrow((4, 4.4), (4, 3.6), "yes")
arrow((6.3, 3), (7.3, 3), "yes")
arrow((4, 2.4), (4, 1.7), "no: a natural comparison group")
ax.set_xlim(1, 11.5)
ax.set_ylim(0.3, 9.8)
save(fig, "method_decision.png")
print("done")
