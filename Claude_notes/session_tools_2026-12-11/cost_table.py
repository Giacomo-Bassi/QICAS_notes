"""Per-step wall times of every O2 and Cu2O2 run, read from the OpenMolcas logs.

Usage: python cost_table.py OUT_PREFIX DIR...
Writes OUT_PREFIX_runs.csv (one row per run and target) and
OUT_PREFIX_summary.csv (grouped by system, basis, symmetry, reference, m, tol, target).

Each Start/Stop Module pair is attributed to the step it produced through the
`>>> COPY` line that follows it (as qicas_report.workflow_times does); 1 s resolution.
Logs are deduplicated by file name (the O2 archive keeps one copy per step folder).
"""
import csv, glob, os, re, statistics, sys
from collections import defaultdict
from datetime import datetime

TS = "%a %b %d %H:%M:%S %Y"
MOD = re.compile(r"--- Start Module: (\S+) at (.+?) ---(.*?)--- Stop Module: \S+ at (.+?) /rc=(\S+) ---", re.S)


def ts(s):
    return datetime.strptime(" ".join(s.split()), TS)


def space(body):
    ne = re.search(r"Number of electrons in active shells\s+(\d+)", body)
    no = re.search(r"Number of active orbitals\s+(\d+)", body)
    return (int(ne.group(1)), int(no.group(1))) if ne and no else None


def parse(log):
    t = open(log, errors="replace").read()
    steps = []
    for mm in MOD.finditer(t):
        mod, start, body, stop, rc = mm.groups()
        tail = t[mm.end(): mm.end() + 4000]
        cp = re.search(r">>> COPY \S+ \S+?\.(\S+)\.h5", tail.split("--- Start Module")[0])
        st = {"mod": mod, "dt": (ts(stop) - ts(start)).total_seconds(), "rc": rc,
              "label": cp.group(1) if cp else "", "space": space(body)}
        if mod == "dmrgscf":
            m = re.search(r"Number of renormalized states\s+(\d+)", body)
            tol = re.search(r"Convergence threshold \(sweep tolerance\)\s+(\S+)", body)
            st["m"] = int(m.group(1)) if m else None
            st["tol"] = tol.group(1) if tol else None
            st["nsw_max"] = re.search(r"\(Max\) number of sweeps\s+(\d+)", body)
            st["nsw_max"] = st["nsw_max"].group(1) if st["nsw_max"] else None
        if mod == "qicas":
            st["capped"] = "minimizer reached the maximum" in body
            it = re.findall(r"^\s+(\d+)\s+(?:-?\d\.\d+E[+-]\d+\s+){4}\(\s*\d+,\s*\d+\)", body, re.M)
            st["iters"] = int(it[-1]) if it else None
        if mod == "rasscf":
            it = re.search(r"Convergence after\s+(\d+)\s+iterations", body)
            st["iters"] = int(it.group(1)) if it else None
            pre = re.search(r"Nr of preliminary CI iterations:\s+(\d+)", body)
            tab = re.findall(r"^\s+\d+\s+(\d+)\s+\d+\s+\d+\s+-?\d+\.\d+\s+-?\d\.\d+E[+-]\d+", body, re.M)
            det = re.search(r"Number of determinants\s+(\d+)", body)
            st["dav"] = (int(pre.group(1)) if pre else 0) + sum(int(v) for v in tab)
            st["ndet"] = int(det.group(1)) if det else None
        steps.append(st)
    wall = re.findall(r"Timing: Wall=([\d.]+)", t)
    basis = re.search(r"^\s*basis\s*=\s*(.+)$", t, re.I | re.M)
    nb = re.search(r"Number of basis functions((?:\s+\d+)+)\s*$", t, re.M)
    group = ("D2h" if len(nb.group(1).split()) == 8 else "C1") if nb else ""
    nbas = sum(int(v) for v in nb.group(1).split()) if nb else None
    return steps, float(wall[-1]) if wall else None, basis.group(1).strip() if basis else "", \
        group, nbas


def fmt_sp(sp):
    return f"({sp[0]}e,{sp[1]}o)" if sp else ""


def runs(dirs):
    seen = {}
    for d in dirs:
        for log in glob.glob(os.path.join(d, "**", "*.log"), recursive=True):
            b = os.path.basename(log)
            low = log.lower()
            if b.endswith("QCMaquis.log") or b.startswith("run_scripts") or "analysis_plots" in low \
                    or "old_testing" in low or "nicl2" in low or "slurm" in b.lower():
                continue
            if "copperox" in low:
                system = "Cu2O2"
            elif os.sep + "o2" + os.sep in low or "/o2/" in low.replace("\\", "/"):
                system = "O2"
            else:
                continue
            seen.setdefault(b[:-4], (system, log))
    return seen


def main(out, dirs):
    rows = []
    for run, (system, log) in sorted(runs(dirs).items()):
        steps, wall, basis, group, nbas = parse(log)
        if not steps or not all(s["rc"] == "_RC_ALL_IS_WELL_" for s in steps):
            continue
        basis = "VTZP" if "VTZP" in basis.upper() else ("VQZP" if "VQZP" in basis.upper() else
                ("VDZP" if "VDZP" in basis.upper() else ("large" if basis else "")))
        geo = re.search(r"_(F\d+)_", run)
        geo = geo.group(1) if geo else ""
        if system == "O2":
            r = re.search(r"_(\d{5})_", run)
            geo = f"{int(r.group(1)) / 1e4:.4g}" if r else ""
        spin = ("triplet" if "triplet" in run.lower() else "singlet") if system == "O2" else ""
        setup = sum(s["dt"] for s in steps if s["mod"] in ("gateway", "seward", "scf"))
        ref = next((s for s in steps if s["mod"] == "dmrgscf" and "ref" in s["label"]), None)
        # baselines in this run, keyed by target space
        base = defaultdict(dict)
        for s in steps:
            if "no_qicas" in s["label"] and s["space"]:
                kind = "SCF" if "SCF" in s["label"] else "CI"
                base[s["space"]][kind] = base[s["space"]].get(kind, 0) + s["dt"]
                if kind == "SCF" and s.get("iters"):
                    base[s["space"]]["SCF_it"] = s["iters"]
                if kind == "SCF":
                    base[s["space"]]["SCF_dav"] = s.get("dav")
                    base[s["space"]]["ndet"] = s.get("ndet")
        # QICAS blocks: qicas step then the steps that follow until the next qicas
        qidx = [i for i, s in enumerate(steps) if s["mod"] == "qicas"]
        targets = {}
        for k, i in enumerate(qidx):
            end = qidx[k + 1] if k + 1 < len(qidx) else len(steps)
            post = [s for s in steps[i + 1:end] if "qicas" in s["label"] and "no_qicas" not in s["label"]]
            ci = next((s for s in post if "CI" in s["label"]), None)
            scf = next((s for s in post if "SCF" in s["label"]), None)
            sp = (ci or scf or {}).get("space")
            targets[sp] = dict(qicas=steps[i]["dt"], capped=steps[i]["capped"], q_it=steps[i]["iters"],
                               scf_it=scf.get("iters") if scf else None,
                               ci_dav=ci.get("dav") if ci else None, ci_ndet=ci.get("ndet") if ci else None,
                               ci=ci["dt"] if ci else None, ci_mod=ci["mod"] if ci else "",
                               scf=scf["dt"] if scf else None, scf_label=scf["label"] if scf else "")
        for sp in set(targets) | set(base):
            if sp is None:
                continue
            q = targets.get(sp, {})
            rows.append(dict(
                system=system, run=run, geom=geo, spin=spin, basis=basis, group=group,
                ref=fmt_sp(ref["space"]) if ref else "", m=ref["m"] if ref else "",
                tol=ref["tol"] if ref else "", target=fmt_sp(sp),
                t_setup=setup, t_dmrg=ref["dt"] if ref else "",
                t_qicas=q.get("qicas", ""), qicas_capped=q.get("capped", ""),
                t_ci_on_qicas=q.get("ci", "") if q.get("ci") is not None else "",
                ci_kind=q.get("ci_mod", ""),
                t_scf_on_qicas=q.get("scf", "") if q.get("scf") is not None else "",
                t_casci_base=base[sp].get("CI", ""), t_casscf_base=base[sp].get("SCF", ""),
                nbas=nbas, qicas_iters=q.get("q_it") or "", casscf_base_iters=base[sp].get("SCF_it", ""),
                casscf_on_qicas_iters=q.get("scf_it") or "",
                casscf_base_davidson=base[sp].get("SCF_dav") or "", casci_davidson=q.get("ci_dav") or "",
                ndet=base[sp].get("ndet") or q.get("ci_ndet") or "",
                wall=wall, log=os.path.relpath(log)))
    keys = list(rows[0])
    with open(out + "_runs.csv", "w", newline="") as f:
        w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(rows)
    print(len(rows), "rows")
    summary(out, rows)


# Runs the notes call broken or mis-specified: kept in _runs.csv, left out of the summary.
EXCLUDE_TARGETS = {"(6e,8o)", "(8e,14o)"}          # 220393's second target; the old 14o16e inputs
def excluded(x):
    if x["target"] in EXCLUDE_TARGETS:
        return "target space not the one asked for"
    if x["m"] == "512":
        return "m = 512: reference stopped after 1-4 sweeps (findings 3, 9, 10)"
    if "dmrg512" in x["run"]:
        return "(28e,32o) m512 target DMRG-CI broken (02_copperox_runs)"
    if x["target"] == "(28e,32o)" and "m128" in x["run"]:
        return "(28e,32o) m128 baselines: table compares at target m = 256"
    return ""


def f(v):
    return float(v) if v not in ("", None) else None


def summary(out, rows):
    # baseline pool: plain CASSCF (or DMRG-SCF) time at the same system/basis/symmetry/target/geometry/spin
    pool = defaultdict(list)
    for x in rows:
        if f(x["t_casscf_base"]) and not excluded(x):
            pool[(x["system"], x["basis"], x["group"], x["target"], x["geom"], x["spin"])].append(f(x["t_casscf_base"]))
    groups = defaultdict(list)
    for x in rows:
        if x["ref"] and f(x["t_ci_on_qicas"]) is not None and not excluded(x):
            groups[(x["system"], x["basis"], x["group"], x["ref"], x["tol"], int(x["m"]), x["target"])].append(x)
    res = []
    for k, xs in sorted(groups.items(), key=lambda kv: (kv[0][0] != "Cu2O2", kv[0][1:3], kv[0][6],
                                                         int(kv[0][3].split(",")[1][:-2]), kv[0][4], kv[0][5])):
        route, base, ratio, own, dshare = [], [], [], 0, []
        for x in xs:
            r = f(x["t_dmrg"]) + f(x["t_qicas"]) + f(x["t_ci_on_qicas"])
            b = f(x["t_casscf_base"])
            if b:
                own += 1
            else:
                p = pool.get((x["system"], x["basis"], x["group"], x["target"], x["geom"], x["spin"]))
                b = statistics.median(p) if p else None
            route.append(r)
            dshare.append(f(x["t_dmrg"]) / r)
            if b:
                base.append(b); ratio.append(r / b)
        med = lambda v: statistics.median(v) if v else None
        res.append(dict(
            system=k[0], basis=k[1], symmetry=k[2], ref_space=k[3], tol=k[4], m=k[5], target_space=k[6],
            n_runs=len(xs), n_geom=len({(x["geom"], x["spin"]) for x in xs}),
            t_dmrg_med=med([f(x["t_dmrg"]) for x in xs]), t_qicas_med=med([f(x["t_qicas"]) for x in xs]),
            t_ci_med=med([f(x["t_ci_on_qicas"]) for x in xs]),
            ci_solver="DMRG-CI m256" if k[6] == "(28e,32o)" else "CASCI",
            t_route_med=med(route), t_route_min=min(route), t_route_max=max(route),
            dmrg_share_med=med(dshare),
            t_casscf_med=med(base), t_casscf_min=min(base) if base else None, t_casscf_max=max(base) if base else None,
            casscf_solver="DMRG-SCF m256" if k[6] == "(28e,32o)" else "CASSCF",
            baseline_own=f"{own}/{len(xs)}",
            ratio_med=med(ratio), ratio_min=min(ratio) if ratio else None, ratio_max=max(ratio) if ratio else None,
            runs=" ".join(sorted(x["run"].rsplit("_", 1)[-1] for x in xs)) if len(xs) <= 12 else ""))
    with open(out + "_summary.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(res[0])); w.writeheader(); w.writerows(res)
    print(len(res), "groups")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
