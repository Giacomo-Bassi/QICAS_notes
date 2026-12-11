"""Collect the robustness grid (09_robustness_showcase_design.md) from its logs.

    python3 robgrid_collect.py <out_dir> <tree> [<tree> ...]

<tree> is any folder holding the grid runs (O2_robgrid/, CopperOx_robgrid/, or a copy);
every *.log whose name starts O2rg_ or Cu2O2rg_ is read, at any depth. Writes
  <out_dir>/robgrid.csv            one row per (run, target)
  <out_dir>/robgrid_money_plot.png |dE_QC| against dE_ref, log-log (figure 2 of the design)

Per row: the settings parsed from the job name, then from the log the reference DMRG-CI energy,
the plain CASCI/CASSCF, the CASCI/CASSCF on QICAS orbitals, QICAS steps and whether it converged
(no "Converged:" line = it hit ITER), the active electrons of the CASCI on QICAS orbitals, the
sweeps the reference actually did (highest "SWEEP NUMBER" + 1 in the QCMaquis log), and wall
seconds per step. Then, against the anchor of the same (system, geometry, spin, target):
  dE_ref_eV  = E_ref  - E_ref(anchor)
  dE_QC_eV   = E_QC-CASCI - E_QC-CASCI(anchor)
  gap_eV     = plain CASCI - plain CASSCF (the yardstick), frac_gap = |dE_QC| / gap
If a geometry/spin has several anchors (jobs re-run), the latest log wins, with a warning.
"""
import csv
import glob
import os
import re
import sys
from datetime import datetime

EV = 27.211386
NAME = re.compile(
    r"^(?P<sys>O2rg|Cu2O2rg)_(?:(?P<spin>singlet|triplet)_)?(?P<geom>\d{5}|F\d+)(?:_36o)?_"
    r"(?:(?P<anchor>anchor)|m(?P<m>\d+)_nsw(?P<nsw>\d+|inf))(?P<rnd>_rnd)?(?:_(?P<jobid>\d+))?$")
O2_TARGET = {8: "12e8o"}
CU_TARGET = {8: "8e8o", 14: "16e14o"}


def when(s):
    return datetime.strptime(" ".join(s.split()), "%a %b %d %H:%M:%S %Y")


def parse_log(path):
    t = open(path, errors="replace").read()
    mods = []
    for b in re.split(r"(?=--- Start Module: )", t)[1:]:
        hd = re.match(r"--- Start Module: (\S+) at (.*?) ---", b)
        stop = re.search(r"--- Stop Module: \S+ at (.*?) /rc=(\S+) ---", b)
        rec = {"mod": hd.group(1), "rc": stop.group(2) if stop else "NO_STOP",
               "sec": (when(stop.group(1)) - when(hd.group(2))).total_seconds() if stop else None}
        if rec["mod"] in ("rasscf", "dmrgscf"):
            ras = re.search(r"RAS2 orbitals\s+([\d ]+)\n", b)
            nel = re.search(r"Number of electrons in active shells\s+(\d+)", b)
            e = re.findall(r"RASSCF root number\s+1 Total energy:\s+(-?\d+\.\d+)", b)
            rec.update(ras=sum(map(int, ras.group(1).split())) if ras else None,
                       nel=int(nel.group(1)) if nel else None, E=float(e[-1]) if e else None,
                       ci=bool(re.search(r"CI only|CIONLY|CI-only", b, re.I)))
        elif rec["mod"] == "qicas":
            # the minimiser trace: the lines right after the "Step  FQI ..." header
            # ("QICAS: hybrid_reordering ..." lines interleave with it and are counted)
            steps, reorders = [], 0
            hdr = re.search(r"^\s*Step\s+FQI.*\n", b, re.M)
            if hdr:
                for ln in b[hdr.end():].splitlines():
                    if "hybrid_reordering" in ln:
                        reorders += 1
                        continue
                    s = re.match(r"\s+(\d+)\s+-?\d\.\d+E[+-]\d+", ln)
                    if not s:
                        break
                    steps.append(int(s.group(1)))
            nact = re.findall(r"Active El\.\s+\[= N_ActEl\]\s*:\s*(-?\d+\.\d+)", b)
            rec.update(steps=steps[-1] if steps else 0, conv="Converged:" in b, reorders=reorders,
                       nact_el=float(nact[-1]) if nact else None)
        mods.append(rec)
    return mods, "Happy landing" in t


def sweeps_done(log):
    stem = log[:-4]
    cand = [stem + ".QCMaquis.log"] + glob.glob(os.path.join(os.path.dirname(log), "**",
                                                             os.path.basename(stem) + "*QCMaquis*.log"),
                                                recursive=True)
    for c in cand:
        if os.path.isfile(c):
            n = re.findall(r"SWEEP NUMBER (\d+)", open(c, errors="replace").read())
            return max(map(int, n)) + 1 if n else 0
    return None


def rows_for(log):
    stem = os.path.basename(log)[:-4]
    mt = NAME.match(stem)
    if not mt:
        return []
    g = mt.groupdict()
    mods, happy = parse_log(log)
    tmap = O2_TARGET if g["sys"] == "O2rg" else CU_TARGET
    common = {"system": "O2" if g["sys"] == "O2rg" else "Cu2O2", "geom": g["geom"],
              "spin": g["spin"] or "singlet", "anchor": bool(g["anchor"]),
              "m": None, "nsw": "anchor" if g["anchor"] else g["nsw"],
              "init": "rnd" if g["rnd"] else "hf", "run": stem, "happy": happy,
              "mtime": os.path.getmtime(log)}
    dm = [r for r in mods if r["mod"] == "dmrgscf"]
    if not dm:
        return []
    di = mods.index(dm[0])
    m_in = re.search(r"max_bond_dimension\s*=\s*(\d+)", open(log, errors="replace").read())
    common.update(m=int(m_in.group(1)) if m_in else g["m"], E_ref=dm[0].get("E"),
                  sweeps=sweeps_done(log), t_dmrg_s=dm[0]["sec"])
    out = {}
    for r in mods[:di]:                                   # plain baselines, CI then SCF per target
        if r["mod"] == "rasscf" and r["ras"] in tmap:
            out.setdefault(tmap[r["ras"]], {})["E_casci" if r["ci"] else "E_casscf"] = r["E"]
    cur = None
    for r in mods[di + 1:]:                               # qicas, then CASCI, CASSCF on its orbitals
        if r["mod"] == "qicas":
            cur = {"qicas_steps": r["steps"], "qicas_conv": r["conv"], "qicas_reorders": r["reorders"],
                   "qicas_nact_el": r["nact_el"], "t_qicas_s": r["sec"]}
        elif r["mod"] == "rasscf" and cur is not None and r["ras"] in tmap:
            d = out.setdefault(tmap[r["ras"]], {})
            d.update(cur)
            if r["ci"]:
                d.update(E_qc_casci=r["E"], qc_nel=r["nel"], t_qc_casci_s=r["sec"])
            else:
                d.update(E_qc_casscf=r["E"])
    return [{**common, "target": k, **v} for k, v in out.items()]


def nominal_nel(system, target):
    return int(target.split("e")[0])


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out_dir, trees = sys.argv[1], sys.argv[2:]
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for tr in trees:
        for log in sorted(glob.glob(os.path.join(tr, "**", "*.log"), recursive=True)):
            if "QCMaquis" in log or "Analysis_plots" in log:
                continue
            rows += rows_for(log)
    if not rows:
        sys.exit("no grid logs found")
    key = lambda r: (r["system"], r["geom"], r["spin"], r["target"])
    anchors = {}
    for r in sorted((r for r in rows if r["anchor"] and r["init"] == "hf"), key=lambda r: r["mtime"]):
        if key(r) in anchors:
            print(f"warning: second anchor for {key(r)}: {r['run']} replaces {anchors[key(r)]['run']}")
        anchors[key(r)] = r
    # the plain baselines do not depend on the grid point: take them from any run that has them
    base = {}
    for r in rows:
        if r.get("E_casci") and r.get("E_casscf"):
            base.setdefault(key(r), (r["E_casci"], r["E_casscf"]))
    for r in rows:
        a = anchors.get(key(r))
        if key(r) in base and not (r.get("E_casci") and r.get("E_casscf")):
            r["E_casci"], r["E_casscf"] = base[key(r)]
        r["gap_eV"] = (r["E_casci"] - r["E_casscf"]) * EV if r.get("E_casci") and r.get("E_casscf") else None
        # The x marker: the window QICAS chose does not hold the target's electrons. Either the
        # CASCI ran with another NACTEL, or QICAS ended with N_ActEl off by > 0.5 while the CASCI
        # still forces the nominal count. The second is the O2 9-11 eV spike (09_..._design.md).
        nom = nominal_nel(r["system"], r["target"])
        r["nactel_changed"] = ((r.get("qc_nel") is not None and r["qc_nel"] != nom) or
                               (r.get("qicas_nact_el") is not None and abs(r["qicas_nact_el"] - nom) > 0.5))
        if a and r.get("E_ref") and a.get("E_ref") and r.get("E_qc_casci") and a.get("E_qc_casci"):
            r["dE_ref_eV"] = (r["E_ref"] - a["E_ref"]) * EV
            r["dE_QC_eV"] = (r["E_qc_casci"] - a["E_qc_casci"]) * EV
            if r.get("E_qc_casscf") and a.get("E_qc_casscf"):
                r["dE_QCSCF_eV"] = (r["E_qc_casscf"] - a["E_qc_casscf"]) * EV
            if r["gap_eV"]:
                r["frac_gap"] = abs(r["dE_QC_eV"]) / r["gap_eV"]
        elif not r["anchor"]:
            r["note"] = "no anchor"
    cols = ["system", "geom", "spin", "target", "m", "nsw", "init", "anchor", "sweeps", "happy",
            "E_ref", "E_casci", "E_casscf", "E_qc_casci", "E_qc_casscf", "gap_eV",
            "dE_ref_eV", "dE_QC_eV", "dE_QCSCF_eV", "frac_gap", "qicas_steps", "qicas_conv",
            "qicas_reorders", "qicas_nact_el",
            "qc_nel", "nactel_changed", "t_dmrg_s", "t_qicas_s", "t_qc_casci_s", "run", "note"]
    rows.sort(key=lambda r: (*key(r), r["init"], r["m"] or 0, str(r["nsw"])))
    with open(os.path.join(out_dir, "robgrid.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    n_ok = sum("dE_QC_eV" in r for r in rows)
    print(f"{len(rows)} rows ({n_ok} with deltas, {len(anchors)} anchors) -> {out_dir}/robgrid.csv")
    money_plot(rows, os.path.join(out_dir, "robgrid_money_plot.png"))


def money_plot(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    pts = [r for r in rows if "dE_QC_eV" in r and r["dE_ref_eV"] > 0]
    if not pts:
        print("money plot skipped: no points with a positive reference error")
        return
    INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
    plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                         "axes.grid": True, "grid.color": GRID, "axes.spines.top": False,
                         "axes.spines.right": False, "legend.frameon": False, "savefig.dpi": 200,
                         "savefig.bbox": "tight"})
    mcol = {4: "#9cc6f5", 8: "#6aabf1", 16: "#257de0", 32: "#1757ac", 64: "#0e3d7e"}
    nmk = {"1": "v", "2": "<", "4": "s", "8": "D", "16": "p", "inf": "o"}
    floor = 1e-4
    systems = sorted({r["system"] for r in pts})
    fig, axes = plt.subplots(1, len(systems), figsize=(5.4 * len(systems), 4.8), squeeze=False, sharey=True)
    for ax, sysname in zip(axes[0], systems):
        sp = [r for r in pts if r["system"] == sysname]
        for r in sp:
            x, y = r["dE_ref_eV"], max(abs(r["dE_QC_eV"]), floor)
            hollow = not r.get("qicas_conv", True)
            c = mcol.get(r["m"], "#888888")
            ax.scatter(x, y, marker=nmk.get(str(r["nsw"]), "o"), s=36, zorder=3,
                       c="none" if hollow else c, edgecolors=c if hollow else "white",
                       linewidths=1.2, alpha=0.6 if r["init"] == "rnd" else 1.0)
            if r.get("nactel_changed"):
                ax.scatter(x, y, marker="x", s=60, c=INK, linewidths=1.0, zorder=4)
        lo = min(r["dE_ref_eV"] for r in sp) / 2
        hi = max(r["dE_ref_eV"] for r in sp) * 2
        ax.plot([lo, hi], [lo, hi], color=INK2, lw=1, ls="--", zorder=1)
        ax.text(hi, hi, "  error passed through", color=INK2, fontsize=8, va="bottom", ha="right")
        ax.axhspan(floor, 0.0434, color="#00b894", alpha=0.10, zorder=0)
        ax.text(lo * 1.1, 0.0434, "1 kcal/mol", color=INK2, fontsize=8, va="bottom")
        gaps = [r["gap_eV"] for r in sp if r.get("gap_eV")]
        if gaps:
            g = 0.1 * min(gaps)
            ax.axhline(g, color=INK2, lw=0.8, ls=":")
            ax.text(lo * 1.1, g, "10 % of smallest gap", color=INK2, fontsize=8, va="bottom")
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlim(lo, hi)
        ax.set_title(sysname, loc="left")
        ax.set_xlabel("reference error  ΔE_ref  (eV)")
    axes[0][0].set_ylabel("|ΔE| of the CASCI on QICAS orbitals  (eV)")
    hm = [Line2D([], [], ls="", marker="o", color=c, label=f"m = {m}") for m, c in mcol.items()]
    hn = [Line2D([], [], ls="", marker=mk, color=INK2, label=f"{n} sweeps" if n != "inf" else "uncapped")
          for n, mk in nmk.items()]
    hx = [Line2D([], [], ls="", marker="o", mfc="none", color=INK2, label="QICAS hit ITER"),
          Line2D([], [], ls="", marker="x", color=INK, label="window lost an electron")]
    fig.legend(handles=hm + hn + hx, loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=8)
    fig.savefig(path)
    print(f"-> {path}")


if __name__ == "__main__":
    main()
