"""Per-term calibration of the cost model of Sec. "Scaling" (main.tex, Eqs. c_casscf, c_dmrg, c_qicas)
against the measured step times in cost_runs.csv.

Usage (from calc_result/):
  python ../Claude_notes/session_tools_2026-12-11/fit_terms.py ../Claude_notes/session_tools_2026-12-11/cost_runs.csv OUT.csv

Model (unit prefactors, as in the paper):
  C_CI1     = K_CI o^4 D,  D = C(o,na) C(o,nb)          one CI solve
  C_CASCI   = C_CI1 + N^4 o
  C_CASSCF  = K_mac [C_CI1 + N^4 o + N^2 o^2]
  C_DMRG    = N^4 o' + K_sw (o'^3 m^3 + o'^4 m^2) + o'^4 m^3
  C_Q       = K_Q o'^5
Two parameter sets: "paper" (K_mac 30, K_CI 20, K_sw 10, K_Q 300) and "measured"
(K_mac, K_sw, K_Q read per run; K_CI stays 20, it is not in the logs).

Per run, the unit time u = t_CASSCF / C_CASSCF (s per model operation) is taken from the
run's own CASSCF, as the paper does. Then
  kappa_X  = t_X / (u C_X)                     (1 if the unit-prefactor model held for step X)
  c0_total = (t_route/u - C_route) / o'^4      (the paper's single-constant fit)
  c0_DMRG  = (t_DMRG/u - C_DMRG) / o'^4        (the same, on the DMRG step alone)
"""
import csv, glob, math, os, statistics as st, sys
from collections import defaultdict

PAPER = dict(K_mac=30, K_CI=20, K_sw=10, K_Q=300)


def sp(s):
    n, o = s.strip("()").split(",")
    return int(n[:-1]), int(o[:-1])


def sweeps():
    sw = {}
    for f in glob.glob("Implementation_data_*/CopperOx/analysis/**/qicas_report.csv", recursive=True) + \
             glob.glob("Implementation_data_*/to_home*/CopperOx/analysis/qicas_report.csv"):
        for x in csv.DictReader(open(f)):
            if x.get("dmrg_sweeps"):
                sw.setdefault(x["run"], float(x["dmrg_sweeps"]))
    for f in glob.glob("Implementation_data_*/O2/**/o2_scan.csv", recursive=True):
        for x in csv.DictReader(open(f)):
            if x.get("sweeps"):
                sw.setdefault(x["run"], float(x["sweeps"]))
    return sw


def model(x, K, sw):
    n, o = sp(x["target"]); n_, o_ = sp(x["ref"]); m = int(x["m"]); N = int(x["nbas"])
    trip = x["spin"] == "triplet"
    na, nb = (n // 2 + 1, n // 2 - 1) if trip else (n // 2, n // 2)
    D = math.comb(o, na) * math.comb(o, nb)
    Kmac = K["K_mac"] if K is PAPER else float(x["casscf_base_iters"])
    Ksw = K["K_sw"] if K is PAPER else sw
    KQ = K["K_Q"] if K is PAPER else float(x["qicas_iters"])
    ci1 = K["K_CI"] * o**4 * D
    c = dict(CASCI=ci1 + N**4 * o, CASSCF=Kmac * (ci1 + N**4 * o + N**2 * o**2),
             DMRG=N**4 * o_ + Ksw * (o_**3 * m**3 + o_**4 * m**2) + o_**4 * m**3, Q=KQ * o_**5)
    c["route"] = c["DMRG"] + c["Q"] + c["CASCI"]
    return c, o_


def main(inp, out):
    sw = sweeps()
    rows = []
    for x in csv.DictReader(open(inp)):
        if not (x["ref"] and x["t_ci_on_qicas"] and x["t_casscf_base"] and x["casscf_base_iters"]
                and x["qicas_iters"] and x["ci_kind"] == "rasscf" and x["m"] != "512"):
            continue                      # own CASSCF in the same job only; CASCI routes only
        if x["run"] not in sw or x["target"] in ("(6e,8o)", "(8e,14o)"):
            continue
        t = dict(DMRG=float(x["t_dmrg"]), Q=float(x["t_qicas"]), CASCI=float(x["t_ci_on_qicas"]),
                 CASSCF=float(x["t_casscf_base"]))
        t["route"] = t["DMRG"] + t["Q"] + t["CASCI"]
        row = dict(system=x["system"], run=x["run"], basis=x["basis"], group=x["group"], ref=x["ref"],
                   m=x["m"], tol=x["tol"], target=x["target"], spin=x["spin"], N=x["nbas"],
                   K_sw=sw[x["run"]], K_Q=x["qicas_iters"], K_mac=x["casscf_base_iters"],
                   Kmac_eff=t["CASSCF"] / t["CASCI"] if t["CASCI"] else "",
                   R_meas=t["route"] / t["CASSCF"])
        for tag, K in (("paper", PAPER), ("meas", None)):
            c, o_ = model(x, PAPER if tag == "paper" else {"K_CI": 20}, sw[x["run"]])
            u = t["CASSCF"] / c["CASSCF"]
            row[f"R_model_{tag}"] = c["route"] / c["CASSCF"]
            row[f"c0_total_{tag}"] = (t["route"] / u - c["route"]) / o_**4
            row[f"c0_DMRG_{tag}"] = (t["DMRG"] / u - c["DMRG"]) / o_**4
            for k in ("DMRG", "Q", "CASCI"):
                row[f"kappa_{k}_{tag}"] = t[k] / (u * c[k])
            row[f"u_{tag}"] = u
        rows.append(row)
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
    print(len(rows), "runs with own CASSCF")


if __name__ == "__main__":
    main(*sys.argv[1:3])
