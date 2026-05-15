import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update(
    {
        "figure.dpi": 120,
        "savefig.dpi": 150,
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.labelsize": 11,
        "axes.edgecolor": "#4b5563",
        "axes.linewidth": 0.9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": "#374151",
        "ytick.color": "#374151",
        "text.color": "#1f2937",
        "axes.titlepad": 10,
        "legend.frameon": True,
        "legend.framealpha": 0.95,
        "legend.edgecolor": "#e5e7eb",
    }
)

ages_x = [36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46]
x_indexes = np.arange(len(ages_x))
width = 0.25

dev_y = [38496, 42000, 46752, 49320, 53200, 56000, 62316, 64928, 67317, 68748, 73752]
py_dev_y = [45372, 48876, 53850, 57287, 63016, 65998, 70003, 70000, 71496, 75370, 83640]
js_dev_y = [16446, 16791, 18942, 21780, 25704, 29000, 34372, 37810, 43515, 46823, 49293]

# Muted, print-friendly hues (instead of saturated "crayon" b/g/k)
colors = {"all": "#374151", "py": "#2563eb", "js": "#059669"}

fig, ax = plt.subplots(figsize=(9, 5))
fig.patch.set_facecolor("#fafafa")
ax.set_facecolor("#fafafa")

ax.bar(
    x_indexes - width,
    dev_y,
    width=width,
    label="All Devs",
    color=colors["all"],
    edgecolor="none",
    linewidth=0,
)
ax.bar(
    x_indexes,
    py_dev_y,
    width=width,
    label="Python",
    color=colors["py"],
    edgecolor="none",
    linewidth=0,
)
ax.bar(
    x_indexes + width,
    js_dev_y,
    width=width,
    label="JavaScript",
    color=colors["js"],
    edgecolor="none",
    linewidth=0,
)

ax.set_xlabel("Age")
ax.set_ylabel("Median salary (USD)")
ax.set_title("Median salary by age")
ax.legend(loc="upper left")
ax.set_xticks(x_indexes)
ax.set_xticklabels(ages_x)

ax.yaxis.grid(True, linestyle="-", color="#94a3b8", linewidth=0.8, alpha=0.35)
ax.set_axisbelow(True)
ax.tick_params(axis="both", colors="#374151")

plt.tight_layout()
plt.show()
