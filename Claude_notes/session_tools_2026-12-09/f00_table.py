"""Markdown table of every F00 QICAS CASCI from f00_steps.csv (made by f00_inventory.py)."""
import csv,sys,collections
EV=27.211386
base={('full','8e8o'):-3455.45763690,('full','16e14o'):-3455.49382327,('full','20e18o'):-3455.57462032,
      ('nosym','8e8o'):-3455.45780473,('nosym','16e14o'):-3455.53883772}
rows=list(csv.DictReader(open(sys.argv[1])))
best=collections.defaultdict(lambda:0.0)
for r in rows:
    if r['ref_E'] and r['basis'].startswith('Cu.ANO-rcc-VTZP'):
        k=(r['group'],r['ref_nactel']+'e'+r['ref_norb']+'o'); best[k]=min(best[k],float(r['ref_E']))
print("| run | basis/sym | reference | m | tol | ref minus best ref in same space (eV) | target | QICAS | QICAS CASCI minus plain CASSCF (eV) |")
print("|---|---|---|---|---|---|---|---|---|")
by=collections.defaultdict(list)
for r in rows: by[r['run']].append(r)
def key(run):
    r=by[run][0]; return (r['basis'],r['group'],int(r['ref_norb'] or 0),int(r['ref_m'] or 0))
for run in sorted(by,key=key):
    rs=by[run]; r0=rs[0]
    if not r0['ref_E'] or 'copy' in run: continue
    bs=('VTZP' if 'VTZP' in r0['basis'] else 'VQZP' if 'VQZP' in r0['basis'] else 'large')+'/'+('D2h' if r0['group']=='full' else 'C1')
    sp=r0['ref_nactel']+'e'+r0['ref_norb']+'o'
    dref=f"{(float(r0['ref_E'])-best[(r0['group'],sp)])*EV:+.2f}" if bs.startswith('VTZP') else 'n/a'
    q={}
    for s in rs:
        if s['module']=='qicas': q[s['label'].replace('_qicas','').replace('SU2','8e8o')]=s['qicas']
    for s in rs:
        L=s['label']
        if 'no_qicas' not in L and L.endswith('qicas_casCI') or L.startswith('28e32o_qicas_dmrgCI'):
            t=L.split('_')[0].replace('SU2','8e8o'); act=s['nactel']+'e'+str(s['norb'])+'o'
            b=None if t=='28e32o' or not bs.startswith('VTZP') else base.get((r0['group'],t))
            d=f"{(float(s['E'])-b)*EV:+.3f}" if (b and s['E']) else (f"E = {s['E']}" if s['E'] else 'none')
            note=' (DMRG-CI '+L.split('_')[-1]+')' if t=='28e32o' else ('' if act==t else f" (came out {act})")
            tol=r0['ref_tol']+(' nsw'+r0['ref_nsweeps'] if r0['ref_nsweeps']!='100000' else '')
            print(f"| `{run.rsplit('_',1)[1]}` {run.rsplit('_',1)[0].replace('Cu2O2_','')} | {bs} | {sp} | {r0['ref_m']} | {tol} | {dref} | {t}{note} | {q.get(t,'')} | {d} |")
