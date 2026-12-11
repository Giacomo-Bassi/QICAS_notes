"""Summarise Molcas/QCMaquis run logs: per dmrgscf/rasscf/qicas block, the
settings, energy and rc; then the overall end status. Usage: scan_logs.py DIR..."""
import re, sys, glob, os

def blocks(text):
    # split on module starts
    parts = re.split(r'(?=--- Start Module: )', text)
    return parts[1:]

def summarise(log):
    t = open(log, errors='replace').read()
    out = []
    # input echo: collect max_bond_dimension/conv_thresh/nsweeps in input order
    inp = t.split('--- Start Module', 1)[0]
    ms = re.findall(r'max_bond_dimension\s*=\s*(\d+)', inp)
    tols = re.findall(r'conv_thresh\s*=\s*(\S+)', inp)
    nsw = re.findall(r'nsweeps\s*=\s*(\d+)', inp)
    di = 0
    for b in blocks(t):
        mod = re.match(r'--- Start Module: (\S+)', b).group(1)
        if mod not in ('dmrgscf', 'rasscf', 'qicas'):
            continue
        stop = re.search(r'--- Stop Module: \S+ at .*?/rc=(\S+) ---', b)
        rc = stop.group(1) if stop else 'NO_STOP'
        start = re.search(r'Start Module: \S+ at (.*?) ---', b).group(1)
        rec = {'mod': mod, 'rc': rc.replace('_RC_', '').replace('_', ''), 'start': start}
        if mod in ('dmrgscf', 'rasscf'):
            ina = re.search(r'Inactive orbitals\s+([\d ]+)\n', b)
            ras = re.search(r'RAS2 orbitals\s+([\d ]+)\n', b)
            e = re.findall(r'RASSCF root number\s+1 Total energy:\s+(-?\d+\.\d+)', b)
            ci = 'CIONLY' if re.search(r'CI only|CIONLY|CI-only', b, re.I) else ''
            it = re.findall(r'Convergence after\s+(\d+)\s+iterations', b)
            nras = sum(map(int, ras.group(1).split())) if ras else None
            rec.update(ras=nras, ina=ina.group(1).strip() if ina else '', E=e[-1] if e else None,
                       ci=ci, iters=it[-1] if it else '')
            if mod == 'dmrgscf':
                rec.update(m=ms[di] if di < len(ms) else '?', tol=tols[di] if di < len(tols) else '?',
                           nsw=nsw[di] if di < len(nsw) else '?')
                di += 1
        else:
            conv = re.search(r'Converged:.*', b)
            # only the minimiser trace after the "Step FQI" header (fixed 2026-12-09: the old
            # whole-block regex returned a constant from a later table)
            hdr = re.search(r'^\s*Step\s+FQI.*\n', b, re.M)
            steps = []
            for ln in (b[hdr.end():].splitlines() if hdr else []):
                if 'hybrid_reordering' in ln:
                    continue
                s = re.match(r'\s+(\d+)\s+-?\d\.\d+E[+-]\d+', ln)
                if not s:
                    break
                steps.append(s.group(1))
            rec.update(conv=conv.group(0)[:60] if conv else 'NOT CONVERGED', steps=steps[-1] if steps else '')
        out.append(rec)
    happy = 'Happy landing' in t
    wall = re.findall(r'Timing: Wall=([\d.]+)', t)
    return out, happy, wall[-1] if wall else None

for d in sys.argv[1:]:
    for log in sorted(glob.glob(os.path.join(d, '**', '*.log'), recursive=True)):
        if log.endswith('QCMaquis.log') or 'run_scripts' in log or 'Analysis_plots' in log:
            continue
        recs, happy, wall = summarise(log)
        name = os.path.basename(log)[:-4]
        print(f"## {name}  happy={happy} wall={float(wall)/3600 if wall else 0:.2f}h")
        for r in recs:
            if r['mod'] == 'qicas':
                print(f"   qicas  rc={r['rc']} steps={r['steps']} {r['conv']}")
            else:
                extra = f" m={r.get('m')} tol={r.get('tol')} nsw={r.get('nsw')}" if r['mod'] == 'dmrgscf' else ''
                print(f"   {r['mod']:7s} rc={r['rc']} ras={r['ras']} {r['ci']} it={r['iters']} E={r['E']}{extra}")
