"""Cu2O2 F00, (16e,14o) target: energies against reference space and reference bond dimension.
Two knobs only: every point is ANO-RCC-VTZP D2h, conv_thresh 1e-2, HF-determinant start.
In the style of the paper figure qicas_energies_8e8o_F00.pdf.

    python fig5_cu2o2_16e14o_refspace_m.py <calc_result dir> <out dir>
"""
import glob
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "robgrid_kit"))
import robgrid_collect as rc  # noqa: E402  (log parser)

EV = 27.211386
ROOT, OUT = sys.argv[1], sys.argv[2]
B = os.path.join(ROOT, "Implementation_data_27Nov2026", "CopperOx", "qicas_runs", "ANO-RCC-VTZP", "16e14o", "D2h")
REFS = [("(28e,29o)", "28e29o", "Cu2O2_16e14o_F00_29o_m*_tol2_*"),
        ("(28e,36o)", "28e36o", "Cu2O2_F00_36o_m*_tol2_*"),
        ("(36e,42o)", "36e42o", "Cu2O2_F00_42o_m*_tol2_*")]
MS = (8, 16, 32, 64)
TARGET_RAS = 14

INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
COL = ["#e8643a", "#1aa37a", "#e9a100"]
plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.grid": True, "grid.color": GRID, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False, "savefig.dpi": 200,
                     "savefig.bbox": "tight"})


def read(run_dir):
    log = [l for l in glob.glob(os.path.join(run_dir, "*.log")) if "QCMaquis" not in l][0]
    mods, _ = rc.parse_log(log)
    di = [i for i, m in enumerate(mods) if m["mod"] == "dmrgscf"][0]
    out = {"ref": mods[di]["E"]}
    for m in mods[:di]:
        if m["mod"] == "rasscf" and m["ras"] == TARGET_RAS:
            out["base_ci" if m["ci"] else "base_scf"] = m["E"]
    q = None
    for m in mods[di + 1:]:
        if m["mod"] == "qicas":
            q = m
        elif m["mod"] == "rasscf" and m["ras"] == TARGET_RAS and q is not None:
            out["qc_ci" if m["ci"] else "qc_scf"] = m["E"]
            out["conv"] = q["conv"]
            out["nact"] = q["nact_el"]
    return out


data = {}
for label, sub, pat in REFS:
    for d in glob.glob(os.path.join(B, sub, pat)):
        data[(label, int(re.search(r"_m(\d+)_", d).group(1)))] = read(d)
base = next(v for v in data.values() if "base_ci" in v)
E0, ECI = base["base_scf"], base["base_ci"]
rel = lambda e: (e - E0) * EV

fig, ax = plt.subplots(figsize=(9.0, 4.6))
x = 0
ticks, labels = [], []
for gi, (label, _, _) in enumerate(REFS):
    x0 = x
    refs, qcs = [], []
    for m in MS:
        d = data.get((label, m))
        if d is None:
            ax.text(x, 0.35, "not run", rotation=90, ha="center", va="bottom", fontsize=8, color=INK2)
        else:
            hollow = not d["conv"]
            ax.scatter(x, rel(d["ref"]), marker="D", s=46, c=COL[gi], edgecolors="white", zorder=3)
            ax.scatter(x, rel(d["qc_ci"]), marker="o", s=56, zorder=4,
                       c="white" if hollow else COL[gi], edgecolors=COL[gi], linewidths=1.5)
            ax.scatter(x, rel(d["qc_scf"]), marker="s", s=22, c=COL[gi], alpha=0.45, zorder=2)
            refs.append(rel(d["ref"]))
            qcs.append(rel(d["qc_ci"]))
        ticks.append(x)
        labels.append(f"m = {m}")
        x += 1
    ax.text((x0 + x - 1) / 2, 4.75, f"{label} reference", ha="center", color=COL[gi], fontsize=10)
    if len(refs) > 1:
        ax.text((x0 + x - 1) / 2, 4.4,
                f"reference spans {max(refs) - min(refs):.2f} eV,\nQICAS CASCI {max(qcs) - min(qcs):.2f} eV",
                ha="center", va="top", color=INK2, fontsize=8)
    if gi < len(REFS) - 1:
        ax.axvline(x - 0.5, color=GRID, lw=1.2, zorder=0)
    x += 0  # groups are contiguous; the vertical rule separates them

ax.axhline(0, color=INK, lw=1)
ax.axhline(rel(ECI), color=INK2, lw=1, ls="--")
ax.text(x - 0.45, rel(ECI) + 0.05, f"CASCI (no QICAS)  +{rel(ECI):.2f} eV", ha="right", va="bottom",
        fontsize=8, color=INK2)
ax.text(x - 0.45, 0.05, "CASSCF (no QICAS)  0", ha="right", va="bottom", fontsize=8, color=INK2)
ax.set_xticks(ticks)
ax.set_xticklabels(labels, rotation=45, ha="right")
ax.set_xlim(-0.6, x - 0.4)
ax.set_ylim(-0.4, 5.1)
ax.set_xlabel("Reference DMRG-CI bond dimension")
ax.set_ylabel("Energy relative to CASSCF (no QICAS) (eV)")
ax.set_title("QICAS (16e,14o) at F00: reference space and bond dimension "
             "(ANO-RCC-VTZP, D2h, conv_thresh 1e-2)", loc="left", fontsize=10)
h = [Line2D([], [], ls="", marker="o", color=INK2, ms=7, label="QICAS CASCI"),
     Line2D([], [], ls="", marker="s", color=INK2, alpha=0.45, ms=5, label="QICAS CASSCF"),
     Line2D([], [], ls="", marker="D", color=INK2, ms=6, label="reference DMRG-CI"),
     Line2D([], [], ls="", marker="o", mfc="white", mec=INK2, ms=7, label="QICAS hit 1000 iterations")]
ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=4, fontsize=8)
os.makedirs(OUT, exist_ok=True)
for ext in ("png", "pdf"):
    fig.savefig(os.path.join(OUT, f"fig5_cu2o2_16e14o_refspace_m.{ext}"))
for k in sorted(data, key=lambda k: (k[0], k[1])):
    d = data[k]
    print(f"{k[0]} m={k[1]:3d}  ref {rel(d['ref']):+.3f}  QICAS CASCI {rel(d['qc_ci']):+.3f}  "
          f"CASSCF {rel(d['qc_scf']):+.3f}  conv={d['conv']}  N_ActEl={d['nact']:.3f}")
