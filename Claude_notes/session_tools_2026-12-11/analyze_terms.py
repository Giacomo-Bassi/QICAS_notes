"""Per-term calibration of the cost model, with every iteration count taken from the logs.

Usage (from calc_result/):
  python ../Claude_notes/session_tools_2026-12-11/analyze_terms.py \
         ../Claude_notes/session_tools_2026-12-11/fit_terms_runs.csv ../Claude_notes/session_tools_2026-12-11/cost_runs.csv

The K's are free parameters of each calculation, so they are counted, not fitted:
  K_mac   CASSCF macro-iterations              ("Convergence after N iterations")
  K_CI    Davidson iterations, CASSCF and CASCI separately
          (preliminary CI iterations + the "CI iter" column of the RASSCF table)
  K_sw    DMRG sweeps actually done            (qicas_report.csv / o2_scan.csv)
  K_Q     QICAS iterations                     (QICAS minimiser table)
Only per-operation prefactors are fitted, on Cu2O2 VTZP/D2h runs with their own CASSCF:
  t_CASSCF = a K_mac N^4 o + b K_CI^SCF o^4 Ndet          (Ndet = determinants actually used, with symmetry)
  t_CASCI  = a       N^4 o + b K_CI^CI  o^4 Ndet          (same a, b: no extra CASCI factor)
  t_DMRG   = a [c0 o'^4 + c_sw K_sw (o'^3 m^3 + o'^4 m^2) + c_rdm o'^4 m^3]
  t_QICAS  = a kq K_Q o'^5
"""
import csv, math, sys
from collections import defaultdict
import numpy as np
from scipy.optimize import nnls


def sp(s):
    n, o = s.strip("()").split(","); return int(n[:-1]), int(o[:-1])


fit = list(csv.DictReader(open(sys.argv[1])))
runs = {(x["run"], x["target"]): x for x in csv.DictReader(open(sys.argv[2]))}
cu = [x for x in fit if x["system"] == "Cu2O2" and x["group"] == "D2h" and x["basis"] == "VTZP"]
R = lambda x: runs[(x["run"], x["target"])]
cu = [x for x in cu if R(x)["casscf_base_davidson"] and R(x)["casci_davidson"] and R(x)["ndet"]]
print(f"fit set: {len(cu)} (run, target) pairs, Cu2O2 VTZP/D2h, own CASSCF")


def relfit(A, y):
    A, y = np.asarray(A, float), np.asarray(y, float)
    c, _ = nnls(A / y[:, None], np.ones_like(y))
    pred = A @ c
    return c, pred / y


# 1. CASSCF and CASCI together, one (a, b)
A, y, tag = [], [], []
for x in cu:
    r = R(x); n, o = sp(x["target"]); N = int(x["N"]); nd = float(r["ndet"])
    A.append([float(x["K_mac"]) * N**4 * o, float(r["casscf_base_davidson"]) * o**4 * nd]); y.append(float(r["t_casscf_base"])); tag.append((x["target"], "CASSCF"))
    A.append([N**4 * o, float(r["casci_davidson"]) * o**4 * nd]); y.append(float(r["t_ci_on_qicas"])); tag.append((x["target"], "CASCI"))
(a, b), ratio = relfit(A, y)
print(f"a = {a:.3g} s per N^4 o op,  b = {b:.3g} s per o^4 Ndet op  (b/a = {b / a:.2f})")
for k in sorted(set(tag)):
    v = [1 / q for q, t in zip(ratio, tag) if t == k]
    print(f"   {k[0]:9s} {k[1]:6s} measured/fit median {np.median(v):.2f}  [{np.percentile(v, 10):.2f}-{np.percentile(v, 90):.2f}]  n={len(v)}")
for tg in sorted({x["target"] for x in cu}):
    xs = [x for x in cu if x["target"] == tg]
    print(f"   {tg}: K_mac {np.median([float(x['K_mac']) for x in xs]):.0f}, "
          f"Davidson CASSCF {np.median([float(R(x)['casscf_base_davidson']) for x in xs]):.0f} "
          f"({np.median([float(R(x)['casscf_base_davidson']) / float(x['K_mac']) for x in xs]):.1f}/iter), "
          f"CASCI {np.median([float(R(x)['casci_davidson']) for x in xs]):.0f}; "
          f"Ndet/D(no sym) {np.median([float(R(x)['ndet']) / math.comb(sp(tg)[1], sp(tg)[0] // 2)**2 for x in xs]):.2f}")

# 2. DMRG, one row per run
seen = {}
for x in cu:
    seen[x["run"]] = x
A, y, keys = [], [], []
for x in seen.values():
    o_ = sp(x["ref"])[1]; m = int(x["m"]); K = float(x["K_sw"]); N = int(x["N"])
    A.append([o_**4, K * (o_**3 * m**3 + o_**4 * m**2), o_**4 * m**3])
    y.append(float(R(x)["t_dmrg"]) / a - N**4 * o_); keys.append((o_, m))
(c0, csw, crdm), ratio = relfit(A, y)
print(f"DMRG (units of a): c0 = {c0:.3g}, c_sw = {csw:.3g}, c_rdm = {crdm:.3g}")
g = defaultdict(list)
for k, q in zip(keys, ratio):
    g[k].append(1 / q)
for k, v in sorted(g.items()):
    print(f"   o'={k[0]:2d} m={k[1]:3d} n={len(v):2d} measured/fit {np.median(v):.2f}")
# c0-only variant, runs with m <= 32 (to compare with the previous version)
c0_only = np.median([yy / AA[0] for yy, AA, k in zip(y, A, keys) if k[1] <= 32])
print(f"   (previous definition t_DMRG/(a o'^4), m <= 32: {c0_only:.3g})")

# 3. QICAS
kq = np.median([float(R(x)["t_qicas"]) / (a * float(x["K_Q"]) * sp(x["ref"])[1]**5) for x in cu if float(R(x)["t_qicas"]) > 0])
print(f"QICAS: kq = {kq:.0f}")

# 4. prediction with the measured K's of each run, against the measured ratio
def t_route(x):
    r = R(x); n, o = sp(x["target"]); o_ = sp(x["ref"])[1]; m = int(x["m"]); N = int(x["N"]); nd = float(r["ndet"])
    dm = a * (N**4 * o_ + c0 * o_**4 + csw * float(x["K_sw"]) * (o_**3 * m**3 + o_**4 * m**2) + crdm * o_**4 * m**3)
    return dm + a * kq * float(x["K_Q"]) * o_**5 + a * N**4 * o + b * float(r["casci_davidson"]) * o**4 * nd


def t_scf(x):
    r = R(x); n, o = sp(x["target"]); N = int(x["N"])
    return a * float(x["K_mac"]) * N**4 * o + b * float(r["casscf_base_davidson"]) * o**4 * float(r["ndet"])


print("\nCASSCF / route, measured vs per-term (each run's own K's):")
g = defaultdict(list)
for x in cu:
    g[(x["target"], x["ref"], int(x["m"]))].append((1 / float(x["R_meas"]), t_scf(x) / t_route(x)))
for k, v in sorted(g.items(), key=lambda kv: (sp(kv[0][0])[1], sp(kv[0][1])[1], kv[0][2])):
    print(f"   {k[0]:9s} {k[1]:9s} m={k[2]:3d} n={len(v):2d}  {np.median([p[0] for p in v]):.3g} | {np.median([p[1] for p in v]):.3g}")

# 5. tab:scaling. The K's are inputs: the paper's values, plus the Davidson counts measured here
print("\ntab:scaling (N = 178, D2h): CASSCF / QICAS-CAS")
sym = 0.25                         # Ndet / D(no symmetry), measured for both targets in D2h
big = [x for x in cu if x["target"] == "(16e,14o)"]
KIT = float(np.median([float(R(x)["casscf_base_davidson"]) / float(x["K_mac"]) for x in big]))
KCI = float(np.median([float(R(x)["casci_davidson"]) for x in big]))
print(f"Davidson counts used (measured, (16e,14o)): {KIT:.1f} per CASSCF iteration, {KCI:.0f} per CASCI")
def table(o, o_, m, Kmac=30, Ksw=10, KQ=300, Kci_it=KIT, Kci_ci=KCI):
    nd = sym * math.comb(o, o // 2)**2
    scf = a * Kmac * 178**4 * o + b * Kmac * Kci_it * o**4 * nd
    rt = a * (178**4 * o_ + c0 * o_**4 + csw * Ksw * (o_**3 * m**3 + o_**4 * m**2) + crdm * o_**4 * m**3) \
        + a * kq * KQ * o_**5 + a * 178**4 * o + b * Kci_ci * o**4 * nd
    return scf / rt
print("   o'   m   (8,8)  (12,12)  (14,14)  (16,16)  (20,20)")
for o_ in (29, 56, 80):
    for m in (8, 16, 32, 128, 512):
        print(f"   {o_:2d} {m:4d}  " + "  ".join(f"{table(o, o_, m):.2g}" for o in (8, 12, 14, 16, 20)))
print(f"bound (C_CI dominant) = K_mac * K_CI^SCF-per-iteration / K_CI^CASCI = 30 * {KIT:.1f} / {KCI:.0f} = {30 * KIT / KCI:.1f}")
