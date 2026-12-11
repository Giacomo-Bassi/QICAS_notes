"""Inventory of every Cu2O2 F00 calculation: per run, the reference DMRG settings
and energy, and every labelled post-QICAS / baseline step (label from the COPY line).
Usage: f00_inventory.py OUT.csv DIR...   (DIRs searched recursively for *F00*/*.log)"""
import re, sys, glob, os, csv

out = sys.argv[1]
rows, seen = [], set()
for d in sys.argv[2:]:
    for log in glob.glob(os.path.join(d, "**", "*F00*", "*.log"), recursive=True):
        b = os.path.basename(log)
        if b.endswith("QCMaquis.log") or b.startswith("run_scripts") or "Analysis_plots" in log:
            continue
        run = b[:-4]
        if run in seen:
            continue
        seen.add(run)
        t = open(log, errors="replace").read()
        basis = re.search(r"basis\s*=\s*(.+)", t, re.I)
        group = re.search(r"^\s*group\s*=\s*(\S+)", t, re.I | re.M)
        inp = t.split("--- Start Module", 1)[0]
        ms = re.findall(r"max_bond_dimension\s*=\s*(\d+)", inp)
        tols = re.findall(r"conv_thresh\s*=\s*(\S+)", inp)
        nsw = re.findall(r"nsweeps\s*=\s*(\d+)", inp)
        parts = re.split(r"(?=--- Start Module: )", t)[1:]
        di = 0
        ref = {}
        steps = []
        for p in parts:
            mod = re.match(r"--- Start Module: (\S+)", p).group(1)
            stop = re.search(r"/rc=(\S+) ---", p)
            rc = stop.group(1) if stop else "NO_STOP"
            # label: first COPY after this module (text after Stop Module lies in this part)
            cp = re.search(r">>> COPY \S+\.(?:dmrgscf|rasscf|qicas)\.h5 \S+?\.([\w\-]+)\.h5", p)
            label = cp.group(1) if cp else ""
            if mod in ("dmrgscf", "rasscf"):
                ras = re.search(r"RAS2 orbitals\s+([\d ]+)\n", p)
                ina = re.search(r"Inactive orbitals\s+([\d ]+)\n", p)
                nel = re.search(r"Number of electrons in active shells\s+(\d+)", p)
                e = re.findall(r"RASSCF root number\s+1 Total energy:\s+(-?\d+\.\d+)", p)
                nras = sum(map(int, ras.group(1).split())) if ras else ""
                rec = dict(module=mod, label=label, nactel=nel.group(1) if nel else "",
                           norb=nras, inactive=ina.group(1).strip() if ina else "",
                           E=e[-1] if e else "", rc=rc)
                if mod == "dmrgscf":
                    rec.update(m=ms[di] if di < len(ms) else "", tol=tols[di] if di < len(tols) else "",
                               nsweeps=nsw[di] if di < len(nsw) else "")
                    di += 1
                    if not ref and (label == "ref_dmrgCI" or "ref" in label):
                        ref = rec
                steps.append(rec)
            elif mod == "qicas":
                capped = "maximum number" in p
                conv = "Converged:" in p
                steps.append(dict(module="qicas", label=label, rc=rc,
                                  E="", m="", tol="", nsweeps="", nactel="", norb="", inactive="",
                                  qicas="converged" if conv else ("capped" if capped else "?")))
        for s in steps:
            rows.append(dict(run=run, basis=basis.group(1).strip() if basis else "",
                             group=group.group(1) if group else "",
                             ref_norb=ref.get("norb", ""), ref_nactel=ref.get("nactel", ""),
                             ref_m=ref.get("m", ""), ref_tol=ref.get("tol", ""),
                             ref_nsweeps=ref.get("nsweeps", ""), ref_E=ref.get("E", ""),
                             **{k: s.get(k, "") for k in ("module", "label", "nactel", "norb",
                                                          "inactive", "m", "tol", "nsweeps",
                                                          "E", "rc", "qicas")},
                             log=os.path.relpath(log, os.path.commonpath(sys.argv[2:]))))
cols = list(rows[0].keys())
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
print(len(seen), "runs,", len(rows), "steps ->", out)
