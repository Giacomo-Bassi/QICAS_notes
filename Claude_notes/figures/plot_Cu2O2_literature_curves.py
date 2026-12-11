"""Literature energies of Cu2O2(2+) along the isomerization path.

Data: ../Cu2O2_lit_review_selected.md (kcal/mol, relative to the peroxo, F = 100 %).
Tags in [] are the source labels of that file.
Filled markers: BS1 basis. Open markers: another basis.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.size": 8, "axes.labelsize": 9, "axes.titlesize": 9,
                     "axes.titlelocation": "left", "legend.fontsize": 7,
                     "xtick.labelsize": 7, "ytick.labelsize": 7,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "legend.frameon": False})
F = [0, 20, 40, 60, 80, 100]
# fp-AFQMC in BS1: from the absolute energies in SI Table 4 of [M21-fp]; statistical error 0.6
fp_bs1 = [24.1, 16.5, 9.6, 4.3, -0.6, 0]
# label, energies, colour, marker, filled (= BS1)
curves = [("DMRG-SCF (28,32), large ANO [Y10-CT]", [26.4, 17.9, 11.0, 5.1, 1.1, 0], "#009E73", "s", False),
          ("CASSCF (16,14), BS1 [C06]", [0.2, -7.2, -12.7, -16.3, -14.0, 0], "#D55E00", "^", True),
          ("DMRG-CI (28,32), large ANO, orbitals not optimised [Y10-CT]",
           [-12.8, -20.9, -21.5, -16.7, -10.0, 0], "#7B4FA3", "D", False)]

fig, ax = plt.subplots(figsize=(4.8, 4.7))
ax.axhline(0, color="0.75", lw=0.8, zorder=0)
ax.errorbar([0], [29], yerr=[1], fmt="*", ms=7.5, mfc="white", mec="k", ecolor="k",
            capsize=2, lw=1, label="fp-AFQMC, ANO-RCC TZ, X2C [M21-fp]", zorder=5)
ax.errorbar(F, fp_bs1, yerr=[0.6] * 5 + [0], fmt="-*", ms=7.5, color="k",
            capsize=2, lw=1.5, elinewidth=1, label="fp-AFQMC, BS1 [M21-fp]", zorder=5)
ax.plot([0], [21.8], ls="none", marker="P", ms=5.5, mfc="white", mec="#B8860B", mew=1.2, zorder=6,
        label="DMRG-SCF (32,28), entropy-selected, Cu ECP / O ANO-S\n[S16-autoCAS]")
for lab, y, c, m, filled in curves:
    ax.plot(F, y, color=c, marker=m, ms=4.5, lw=1.5, mfc=c if filled else "white", label=lab)
ax.set_xlim(-4, 104)
ax.set_ylim(-25, 54)
ax.set_xticks(F)
ax.set_xlabel("Isomerization coordinate F (%)\n0 = bis(µ-oxo), 100 = peroxo")
ax.set_ylabel("Energy relative to peroxo (kcal mol⁻¹)")
h, l = ax.get_legend_handles_labels()
first = ("fp-AFQMC, ANO", "fp-AFQMC, BS1", "DMRG-SCF (28", "DMRG-SCF (32", "CASSCF", "DMRG-CI")
order = [i for k in first for i, x in enumerate(l) if x.startswith(k)]
ax.legend([h[i] for i in order], [l[i] for i in order], loc="upper right",
          handlelength=2.0, labelspacing=0.35)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("Cu2O2_literature_curves.png"), dpi=400, bbox_inches="tight")
