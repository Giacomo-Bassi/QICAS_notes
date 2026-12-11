"""Per-scan summary of O2 scans from scan_*/analysis/o2_scan.csv.
Baseline borrowed from another scan of the same target space when missing."""
import csv, glob, os, sys, statistics as st
from collections import defaultdict

EV = 27.211386
roots = sys.argv[1:]
scans = {}
for r in roots:
    for f in glob.glob(os.path.join(r, 'scan_*', 'analysis', 'o2_scan.csv')):
        name = f.split(os.sep)[-3]
        d = defaultdict(dict)
        meta = {}
        for row in csv.DictReader(open(f)):
            key = (row['spin'], float(row['r_A']))
            if row['energy']:
                d[key][row['step']] = float(row['energy'])
            if row['step'] == 'DMRG-CI reference':
                d[key]['sweeps'] = row['sweeps']; d[key]['m'] = row['m']; d[key]['tol'] = row['tol']
                d[key]['ref_act'] = row['active']; d[key]['ref_inact'] = row['inactive']
            if row['step'] == 'QICAS':
                d[key]['qconv'] = row['qicas_converged']; d[key]['fqi'] = row['fqi_final']
            if row['step'] == 'QICAS CASCI':
                d[key]['act'] = row['active']; d[key]['nact'] = row['nactel']
            d[key].setdefault('rc', set()).add(row['rc']); d[key].setdefault('complete', set()).add(row['complete'])
            d[key].setdefault('run', row['run'])
        scans[(r, name)] = d

# baselines by target space
base = defaultdict(dict)
for (r, name), d in scans.items():
    tgt = name.split('_')[1]
    for k, v in d.items():
        if 'baseline CASSCF' in v:
            base[(tgt, k)] = (v['baseline CASSCF'], v.get('baseline CASCI'))

for (r, name), d in sorted(scans.items(), key=lambda x: x[0][1]):
    tgt = name.split('_')[1]
    print(f"\n### {os.path.basename(r.rstrip('/'))}/{name}")
    for spin in ('singlet', 'triplet'):
        ks = sorted(k for k in d if k[0] == spin)
        if not ks:
            print(f"  {spin}: none"); continue
        sw = [int(d[k]['sweeps']) for k in ks if d[k].get('sweeps', '').isdigit()]
        gap, dscf, bad = [], [], []
        for k in ks:
            v = d[k]; b = base.get((tgt, k))
            if b and 'QICAS CASSCF' in v:
                x = (v['QICAS CASSCF'] - b[0]) * EV; dscf.append(x)
                if x > 0.05: bad.append(f"{k[1]}:{x:+.2f}")
            if 'QICAS CASCI' in v and b:
                gap.append((v['QICAS CASCI'] - b[0]) * EV)
        nconv = sum(1 for k in ks if d[k].get('qconv') == 'True')
        rcs = set().union(*(d[k]['rc'] for k in ks)) - {''}
        k0 = ks[0]
        jobs = sorted(int(d[k]['run'].rsplit('_', 1)[1]) for k in ks)
        print(f"  {spin}: n={len(ks)} jobs {jobs[0]}-{jobs[-1]} m={d[k0].get('m')} tol={d[k0].get('tol')} ref={d[k0].get('ref_act')}o/inact {d[k0].get('ref_inact')} "
              f"target act={d[k0].get('act')} ne={d[k0].get('nact')} | sweeps med {st.median(sw) if sw else '-'} [{min(sw) if sw else ''}-{max(sw) if sw else ''}] "
              f"| QICAS conv {nconv}/{len(ks)} | CASSCF(QICAS)-base med {st.median(dscf) if dscf else float('nan'):+.3f} eV, >50meV at {bad} "
              f"| CASCI(QICAS)-CASSCF(base) med {st.median(gap) if gap else float('nan'):.2f} max {max(gap) if gap else float('nan'):.2f} | rc {rcs}")
