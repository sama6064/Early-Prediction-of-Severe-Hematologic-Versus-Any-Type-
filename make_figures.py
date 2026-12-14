import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams.update({"font.family": "serif", "font.size": 11})
R = "results"
flow = pd.read_csv(f"{R}/flow.csv", index_col=0).iloc[:, 0]
cohorts = [v for k, v in flow.items() if k.startswith("RQ3 cohort")]
ns = [int(c.split("/")[0]) for c in cohorts]
ev = [int(c.split("/")[1]) for c in cohorts]
sens = pd.read_csv(f"{R}/sensitivity.csv", index_col=0)


FS = 10


def box(ax, x, y, w, h, text, color="#eef1f6"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
                                fc=color, ec="#33334a", lw=1.4))
    ax.text(x, y, text, ha="center", va="center", fontsize=FS, family="sans-serif", linespacing=1.25)


def arrow(ax, x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="->", lw=1.4, color="#33334a"))


plt.rcParams["font.size"] = 10  # Fig. 1 arrow-head size follows the base font size
fig, ax = plt.subplots(figsize=(7.2, 7.4))
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
box(ax, 0.5, 0.94, 0.62, 0.075, f"CALGB 40603 patients with treatment data\nn = {flow['Patients in the dataset']}")
box(ax, 0.165, 0.70, 0.31, 0.22, "Excluded\n"
    f"No AE report: {flow['No AE report (excluded)']}\n"
    f"Grade ≥3 hematologic\nevent in the first\nreporting period: {flow['Grade >=3 hematologic event in the first period (excluded)']}\n"
    f"No AE report after the\nfirst period: {flow['No AE report after the first period (excluded)']}", "#f6eded")
box(ax, 0.50, 0.70, 0.25, 0.25, f"At risk at\nthe landmark\n(end of the first\nAE reporting period,\nmedian day\n{flow['Landmark day, median (IQR)']})\nn = {flow['At risk at the landmark']}")
box(ax, 0.845, 0.70, 0.28, 0.17, f"RQ3: one landmark\ncohort per outcome\nn = {min(ns)}–{max(ns)}\n({min(ev)}–{max(ev)} events)")
arrow(ax, 0.40, 0.90, 0.20, 0.815); arrow(ax, 0.50, 0.90, 0.50, 0.815); arrow(ax, 0.60, 0.90, 0.82, 0.79)
ev_rate = float(flow["Event rate"])
box(ax, 0.5, 0.40, 0.86, 0.11, f"Primary analysis (RQ1–RQ2): {flow['Events after the landmark']} events after the\n"
    f"landmark ({ev_rate:.1%}); {flow['Events in a period starting before day 84 (paclitaxel phase)']} in a reporting period\nstarting in the paclitaxel phase")
arrow(ax, 0.5, 0.585, 0.5, 0.455)
box(ax, 0.5, 0.14, 0.92, 0.20, "Sensitivity analyses (same 340 patients unless stated):\nperiods ended by day 28; baseline only;\nevents within 16 weeks;\n"
    f"completed treatment (n = {int(sens.loc['Completed treatment (end code 18)', 'n'])});\n"
    f"17 excluded patients added as non-events (n = {int(sens.loc['Patients without a later AE report counted as non-events', 'n'])})", "#f4f4f4")
arrow(ax, 0.5, 0.345, 0.5, 0.24)
plt.savefig(f"{R}/paper_fig1_flow.png", dpi=250, bbox_inches="tight"); plt.close()
plt.rcParams["font.size"] = 11

tiers = pd.read_csv(f"{R}/tiers_by_carboplatin.csv")
dca = pd.read_csv(f"{R}/dca.csv", index_col=0)
fig, ax = plt.subplots(2, 1, figsize=(7, 8.4))
order = ["1 low", "2 intermediate", "3 high"]
for j, (arm, col, lab) in enumerate([("no", "#9b9b9b", "No carboplatin"), ("yes", "#204e78", "Carboplatin")]):
    t = tiers[tiers.carboplatin == arm].set_index("tier").reindex(order)
    for i, (rate, n) in enumerate(zip(t["event rate"], t["mean patients"])):
        x = i + (j - 0.5) * 0.4
        small = n < 5
        ax[0].bar(x, 100 * rate, 0.4, color="white" if small else col, edgecolor=col, hatch="//" if small else None,
                  lw=1.5, label=lab if i == 0 else None)
        ax[0].text(x, 100 * rate + 1, f"n={n:.0f}", ha="center", va="bottom", fontsize=10)
ax[0].bar(0, 0, 0, color="white", edgecolor="#204e78", hatch="//", label="n < 5")
ax[0].set_xticks(range(3)); ax[0].set_xticklabels(["Low", "Intermediate", "High"])
ax[0].set_ylabel("Observed event rate (%)"); ax[0].set_ylim(0, 80); ax[0].legend(loc="upper left", frameon=False)
ax[0].set_title("a", loc="left", fontweight="bold")
styles = {"Model (Platt)": ("#c0392b", "-", "Model"), "Carboplatin arms": ("#204e78", "--", "Carboplatin arms"),
          "Early-cytopenia rule": ("#7d3c98", ":", "Early-cytopenia rule"), "Flag everyone": ("#8c8c8c", "-.", "Treat all")}
for c, (col, ls, lab) in styles.items():
    ax[1].plot(dca.index, dca[c], color=col, ls=ls, lw=2, label=lab)
ax[1].axhline(0, color="k", lw=1, label="Treat none")
ax[1].set_xlim(0.05, 0.7); ax[1].set_ylim(-0.03, 0.36)
ax[1].set_xlabel("Threshold probability"); ax[1].set_ylabel("Net benefit"); ax[1].legend(frameon=False)
ax[1].set_title("b", loc="left", fontweight="bold")
plt.tight_layout(); plt.savefig(f"{R}/paper_fig2_tiers_dca.png", dpi=200); plt.close()
print("saved paper_fig1_flow.png and paper_fig2_tiers_dca.png")
