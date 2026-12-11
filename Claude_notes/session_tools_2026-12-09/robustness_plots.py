"""Example figures for the QICAS robustness showcase, from data already on disk.
Usage: python robustness_plots.py <calc_result dir> <out dir>"""
import csv, os, sys
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

EV = 27.211386
KCAL_EV = 0.0433641
ROOT, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
O2 = os.path.join(ROOT, "Implementation_data_27Nov2026", "O2")
CU = os.path.join(ROOT, "Implementation_data_08Dec2026", "CopperOx", "analysis", "ANO-RCC-VTZP", "D2h")

# ---- style: recessive axes, text in text inks ----
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
    "ytick.color": INK2, "text.color": INK, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titleweight": "bold", "legend.frameon": False,
    "savefig.dpi": 200, "savefig.bbox": "tight",
})
# ordinal blue ramp for bond dimension (one hue, light -> dark = small -> large m)
M_COL = {4: "#6aabf1", 8: "#257de0", 16: "#1757ac", 32: "#0e3d7e"}
# categorical, fixed order
CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]
TOL_MK = {"1e-8": "o", "1e-4": "^", "1e-2": "s"}


def load(scan):
    d = {}
    conv = {}
    for r in csv.DictReader(open(os.path.join(O2, scan, "analysis", "o2_scan.csv"))):
        k = (r["spin"], float(r["r_A"]))
        if r["energy"]:
            d[(k, r["step"])] = float(r["energy"])
        if r["step"] == "QICAS":
            conv[k] = r["qicas_converged"] == "True"
    return d, conv


BEST = "scan_12e8o_ref12e32o_m32_BESTQICASvsCASSCF_DMRGmuchlower"
best, _ = load(BEST)
SCANS = [  # (folder, m, tol)
    ("scan_12e8o_ref12e32o_m32_tol1e-2", 32, "1e-2"),
    ("scan_12e8o_ref12e32o_m16", 16, "1e-8"),
    ("scan_12e8o_ref12e32o_m8", 8, "1e-8"),
    ("scan_12e8o_ref12e32o_m8_tol1e-4", 8, "1e-4"),
    ("scan_12e8o_ref12e32o_m4", 4, "1e-8"),
    ("scan_12e8o_ref12e32o_m4_tol1e-4", 4, "1e-4"),
]
data = {s: load(s) for s, _, _ in SCANS}

# =====================================================================
# Fig 1: the money plot  |dE QICAS-CASCI|  vs  dE reference
# =====================================================================
FLOOR = 1e-4
fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.6), sharey=True)
for ax, spin in zip(axes, ("singlet", "triplet")):
    for s, m, tol in SCANS:
        d, conv = data[s]
        xs, ys, hollow = [], [], []
        for (k, step), e in d.items():
            if k[0] != spin or step != "DMRG-CI reference":
                continue
            dq = d.get((k, "QICAS CASCI"))
            if dq is None:
                continue
            xs.append((e - best[(k, step)]) * EV)
            ys.append(max(abs(dq - best[(k, "QICAS CASCI")]) * EV, FLOOR))
            hollow.append(not conv.get(k, True))
        filled = [(x, y) for x, y, h in zip(xs, ys, hollow) if not h]
        empty = [(x, y) for x, y, h in zip(xs, ys, hollow) if h]
        kw = dict(marker=TOL_MK[tol], s=34, linewidths=1.2, zorder=3)
        if filled:
            ax.scatter(*zip(*filled), c=M_COL[m], edgecolors="white", **kw)
        if empty:
            ax.scatter(*zip(*empty), facecolors="white", edgecolors=M_COL[m], **kw)
    lim = (0.02, 8)
    ax.plot(lim, lim, color=INK2, lw=1, ls="--", zorder=1)
    ax.text(0.9, 1.25, "y = x: reference error\npassed through 1:1", color=INK2, fontsize=8.5, ha="right", va="bottom")
    ax.axhspan(FLOOR, KCAL_EV, color="#cce3fd", alpha=0.45, lw=0, zorder=0)
    ax.text(7.5, 0.032, "< 1 kcal/mol", color=INK2, fontsize=8.5, va="center", ha="right")
    ax.axhline(FLOOR * 1.0, color=GRID, lw=0.8)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(*lim); ax.set_ylim(FLOOR * 0.8, 20)
    ax.set_title(f"O$_2$ {spin}, 30 bond lengths")
    ax.set_xlabel("Reference DMRG-CI error, E$_{ref}$ − E$_{ref}$(m=32, 1e-8)  (eV)")
axes[0].set_ylabel("|Shift of QICAS CASCI| vs m=32, 1e-8  (eV)")
axes[0].text(0.022, FLOOR * 1.12, "≤ 0.1 meV plotted on floor", color=INK2, fontsize=7.5)
leg = [Line2D([], [], ls="", marker="o", mfc=M_COL[m], mec="white", ms=8, label=f"m = {m}") for m in (32, 16, 8, 4)]
leg += [Line2D([], [], ls="", marker=TOL_MK[t], mfc=INK2, mec="white", ms=8, label=f"tol {t}") for t in ("1e-8", "1e-4", "1e-2")]
leg += [Line2D([], [], ls="", marker="o", mfc="white", mec=INK2, ms=8, label="QICAS hit iteration cap")]
fig.legend(handles=leg, loc="lower center", ncol=8, bbox_to_anchor=(0.5, -0.06), fontsize=8.5, handletextpad=0.3, columnspacing=1.2)
fig.suptitle("A reference off by eV moves the QICAS CASCI by meV  —  (12e,8o) target, (12e,32o) reference", fontsize=11.5, x=0.02, ha="left")
fig.savefig(os.path.join(OUT, "fig1_o2_error_suppression.png")); plt.close(fig)

# =====================================================================
# Fig 2: along the bond: reference error (top) vs QICAS CASCI - CASSCF (bottom)
# =====================================================================
LADDER = [("scan_12e8o_ref12e32o_m16", 16), ("scan_12e8o_ref12e32o_m8", 8), ("scan_12e8o_ref12e32o_m4", 4)]
fig, axes = plt.subplots(2, 2, figsize=(10.5, 6.2), sharex=True, sharey="row",
                         gridspec_kw=dict(height_ratios=[1, 1.15], hspace=0.12, wspace=0.06))
off = defaultdict(list)
for j, spin in enumerate(("singlet", "triplet")):
    rs = sorted(k[1] for (k, st) in best if k[0] == spin and st == "baseline CASSCF")
    top, bot = axes[0, j], axes[1, j]
    # yardsticks
    gap = [(best[((spin, r), "baseline CASCI")] - best[((spin, r), "baseline CASSCF")]) * EV for r in rs]
    bot.plot(rs, gap, color=INK2, lw=1.2, ls=":", zorder=1)
    bot.axhline(0, color=INK, lw=0.8)
    series = [(BEST, 32, best, None)] + [(s, m, data[s][0], data[s][1]) for s, m in LADDER]
    for s, m, d, conv in series:
        ref = [(d[((spin, r), "DMRG-CI reference")] - best[((spin, r), "DMRG-CI reference")]) * EV for r in rs]
        qc = [(d[((spin, r), "QICAS CASCI")] - best[((spin, r), "baseline CASSCF")]) * EV for r in rs]
        top.plot(rs, ref, color=M_COL[m], lw=2, marker="D", ms=3.5)
        # off-scale points: break the line, mark at the top edge
        qc_in = [v if v <= 3.0 else float("nan") for v in qc]
        bot.plot(rs, qc_in, color=M_COL[m], lw=2, marker="o", ms=3.5, zorder=3)
        for r, v in zip(rs, qc):
            if v > 3.0:
                bot.plot([r], [2.93], marker="^", color=M_COL[m], mec="white", ms=8, zorder=4)
                off[r].append((m, v))
    top.set_title(f"O$_2$ {spin}")
    bot.set_ylim(-0.1, 3.0)
    bot.set_xlabel("r(O–O)  (Å)")
    for i, (r, hits) in enumerate(sorted(off.items())):
        txt = "\n".join(f"+{v:.1f} eV (m={m})" for m, v in hits)
        bot.annotate(txt, (r, 2.93), xytext=(-8 if i == 0 else 8, -4), textcoords="offset points",
                     ha="right" if i == 0 else "left", va="top", fontsize=7.5, color=INK)
    off.clear()
axes[0, 0].set_ylabel("Reference DMRG-CI\nminus m = 32  (eV)")
axes[1, 0].set_ylabel("QICAS CASCI\nminus CASSCF  (eV)")
axes[1, 1].text(4.9, 2.2, "plain CASCI on\nHF orbitals", color=INK2, fontsize=8, ha="right")
axes[1, 1].text(4.9, 0.08, "CASSCF = 0", color=INK2, fontsize=8, ha="right")
leg = [Line2D([], [], color=M_COL[m], lw=2, label=f"reference m = {m}") for m in (32, 16, 8, 4)]
fig.legend(handles=leg, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 0.995), fontsize=9)
fig.suptitle("Reference error grows 0 → 5 eV; the QICAS CASCI stays near the CASSCF until m = 4",
             fontsize=11.5, x=0.02, ha="left", y=1.04)
fig.savefig(os.path.join(OUT, "fig2_o2_along_bond.png")); plt.close(fig)

# =====================================================================
# Fig 3: Cu2O2 (28e,32o) on (28e,56o): m16 vs m64 reference
# =====================================================================
traj = defaultdict(dict)
for r in csv.DictReader(open(os.path.join(CU, "28e32o_trajectory.csv"))):
    traj[r["series"]][r["geometry"]] = float(r["energy_Eh"])
G = ["F00", "F20", "F40", "F60", "F80", "F100"]
d_ref = [(traj["ref_dmrgCI@ref16"][g] - traj["ref_dmrgCI"][g]) * EV for g in G]
d_fin = [(traj["28e32o_qicas_dmrgCI_m256@ref16"][g] - traj["28e32o_qicas_dmrgCI_m256"][g]) * EV for g in G]
d_hf = [(traj["28e32o_no_qicas_dmrgCI_m256"][g] - traj["28e32o_qicas_dmrgCI_m256"][g]) * EV for g in G]
fig, ax = plt.subplots(figsize=(8.2, 4.4))
x = range(len(G))
ax.axhline(0, color=INK, lw=0.8)
rows = [(d_hf, CAT[1], "s", "HF orbitals instead of QICAS orbitals\n(final DMRG-CI m = 256)"),
        (d_ref, CAT[0], "D", "reference (28e,56o) DMRG-CI:\nm = 16 minus m = 64"),
        (d_fin, CAT[2], "o", "final (28e,32o) DMRG-CI m = 256 on QICAS orbitals:\nfrom m = 16 reference minus from m = 64")]
for vals, c, mk, lab in rows:
    ax.plot(x, vals, ls="", marker=mk, ms=9, color=c, mec="white", mew=1.5, label=lab, zorder=3)
for i, v in enumerate(d_fin):
    ax.annotate(f"{v*1000:+.0f} meV", (i, v), xytext=(0, -14), textcoords="offset points", ha="center", fontsize=8, color=INK)
for i, v in enumerate(d_ref):
    ax.annotate(f"+{v:.2f}", (i, v), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=8, color=INK)
ax.set_xticks(list(x)); ax.set_xticklabels(G)
ax.set_xlabel("Cu$_2$O$_2^{2+}$ geometry  (F00 = bis-μ-oxo → F100 = μ-η²:η²-peroxo)")
ax.set_ylabel("Energy difference  (eV)")
ax.set_ylim(-0.7, 5.6)
ax.legend(loc="upper left", fontsize=8.5, bbox_to_anchor=(1.0, 1.0))
ax.set_title("Cu$_2$O$_2$: a 1.7 eV worse reference changes the final answer by < 0.07 eV", loc="left")
fig.savefig(os.path.join(OUT, "fig3_cu2o2_28e32o_ref16_vs_ref64.png")); plt.close(fig)

# =====================================================================
# Fig 4: iteration scans: how many QICAS steps does the CASCI need?
# =====================================================================
ITER = [("iterscan_triplet_12075", "triplet (12e,8o), ref m32"),
        ("iterscan_triplet_12075_8e6o", "triplet (8e,6o), ref m32"),
        ("iterscan_singlet_12075_8e6o", "singlet (8e,6o), ref m32"),
        ("iterscan_singlet_12075_m8", "singlet (12e,8o), ref m8"),
        ("iterscan_singlet_12075_m8_8e6o", "singlet (8e,6o), ref m8")]
fig, ax = plt.subplots(figsize=(8.2, 4.4))
for (s, lab), c in zip(ITER, CAT):
    rows = list(csv.DictReader(open(os.path.join(O2, "analysis", s, f"{s}.csv"))))
    it = [(int(r["steps_taken"]), float(r["casci_minus_casscf_eV"])) for r in rows if r["iter_requested"] != "ref"]
    it.sort()
    full = [r for r in rows if r["iter_requested"] == "ref"][0]
    ax.plot(*zip(*it), color=c, lw=2, label=lab)
    ax.plot([int(full["steps_taken"])], [float(full["casci_minus_casscf_eV"])], marker="*", ms=12, color=c, mec="white", ls="")
ax.set_xscale("log")
ax.axhline(0.3, color=INK2, lw=1, ls="--")
ax.text(1.05, 0.32, "0.3 eV", color=INK2, fontsize=8)
ax.set_xlabel("QICAS iterations taken")
ax.set_ylabel("QICAS CASCI minus CASSCF  (eV)")
ax.set_ylim(0, 1.1)
ax.legend(fontsize=8.5, loc="upper right", title="O$_2$ at 1.2075 Å", title_fontsize=8.5)
ax.text(0.99, 0.02, "★ = fully converged QICAS", transform=ax.transAxes, ha="right", fontsize=8, color=INK2)
ax.set_title("Three to six QICAS steps already put the CASCI within 0.3 eV of the CASSCF", loc="left")
fig.savefig(os.path.join(OUT, "fig4_o2_iterscan.png")); plt.close(fig)
print("written to", OUT)
