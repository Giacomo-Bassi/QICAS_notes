"""Write the inputs and job lists for the robustness grid (09_robustness_showcase_design.md).

    python3 make_robgrid_inputs.py o2    <out_prep_dir>   # O2: 180 grid + 60 random-start + 6 anchors
    python3 make_robgrid_inputs.py cu2o2 <out_prep_dir>   # Cu2O2 36o: 40 grid + 2 anchors

One input per grid point, written as <out_prep_dir>/<JOB>.inp, plus job lists
<out_prep_dir>/joblist_<family>.txt (one JOB per line, the most expensive first).
Run them with QICAS.molcas_robgrid_array.slurm.

The templates below are copied from the input echo of archived runs:
  O2    scan_12e8o_ref12e32o_m8 (e.g. O2_qicas_singlet_09000_222566); triplet adds QUNE
        to the CASSCF on QICAS orbitals, as in that scan
  Cu2O2 Cu2O2_F00_36o_m16_tol2_231066 (36o in-plane reference, targets 8e8o and 16e14o)
Only the DMRGSettings, the SOCC line and the geometry change across the grid.

Knobs (the design's "Knobs" table):
  capped runs   nsweeps = n, conv_thresh = 1e-12, so only the cap stops them
  nswinf        nsweeps = 100000, conv_thresh = 1e-8 (the old scans' setting)
  anchor        m = 128, nsweeps = 100000, conv_thresh = 1e-10
  init 'hf'     SOCC given -> QCMaquis logs "Start guess in warm-up sweep: Single determinant"
                (every O2 run and every Cu2O2 36o run so far)
  init 'rnd'    SOCC omitted -> "Random numbers (default)" (the early Cu2O2 runs)
Every input keeps the plain CASCI/CASSCF baseline blocks: they cost seconds for these
targets and they make each run self-contained for robgrid_collect.py.
"""
import os
import sys

CLUSTER = "/dss/dsshome1/03/go67sec2/Projects/QICAS/Implementation_data"
ANCHOR_M = 128
MS = (4, 8, 16, 32, 64)


def dmrg_settings(m, nsw):
    """nsw: int cap, 'inf' (uncapped, 1e-8) or 'anchor'."""
    if nsw == "anchor":
        tol, cap = "1e-10", 100000
    elif nsw == "inf":
        tol, cap = "1e-8", 100000
    else:
        tol, cap = "1e-12", nsw
    return (f"  conv_thresh        = {tol}\n"
            f"  nsweeps            = {cap}\n"
            f"  max_bond_dimension = {m}\n"
            f"  MEASURE[2rdm] = 1\n")


def tag(m, nsw, init):
    if nsw == "anchor":
        return "anchor" + ("_rnd" if init == "rnd" else "")
    return f"m{m}_nsw{nsw}" + ("_rnd" if init == "rnd" else "")


# --------------------------------------------------------------------------- O2
O2_GEOMS = ("12075", "16000", "24000")     # 1.2075 (eq.), 1.60 (spike), 2.40 A (stretched)
O2_SPIN = {"singlet": (1, "22222200000000000000000000000000"),
           "triplet": (3, "22222uu0000000000000000000000000")}


def o2_input(spin, geom, m, nsw, init):
    s, socc = O2_SPIN[spin]
    socc_line = f" SOCC = {socc}\n" if init == "hf" else ""
    qune = " QUNE\n" if spin == "triplet" else "\n"
    nswtxt = {"anchor": f"anchor (m = {m}, conv_thresh = 1e-10, uncapped)",
              "inf": "uncapped, conv_thresh = 1e-8"}.get(nsw, f"sweep cap {nsw}, conv_thresh = 1e-12")
    return f"""*-------------------------------------------------------------------------------
* Molecule: O2, {spin}, r = {int(geom) / 1e4:.4f} A
* Basis: ANO-RCC-VTZP
* Symmetry: No (C1)
* Features tested: robustness grid (Claude_notes/09_robustness_showcase_design.md):
*   QICAS (12e,8o) from a (12e,32o) DMRG-CI reference (Inactive = 2),
*   m = {m}, {nswtxt}, start guess {'HF determinant (SOCC)' if init == 'hf' else 'random (no SOCC)'}
* Responsible person: G. Bassi
* Comments: written by make_robgrid_inputs.py; template = scan_12e8o_ref12e32o_m8
*-------------------------------------------------------------

> export MOLCAS_MOLDEN=ON
> export MOLCAS_PRINT=2
> export HDF5=ON
> export MOLCAS_TRAP=ON

>> COPY {CLUSTER}/O2/prep_dir/geom_trajectories/O2_{geom}.xyz $CurrDir/O2_current.xyz

&GATEWAY

 coord = O2_current.xyz
 basis = O.ANO-rcc-VTZP
 group = nosym
 Douglas-Kroll
 AMFI
 SDipole
 RICD

&SEWARD
 Cholesky

&SCF
Charge = 0

&RASSCF
 CIONLY
 File = $Project.scf.h5
 Spin = {s}
 Inactive = 2
 Nactel = 12
 Ras2 = 8
 CIroot = 1 1 1

>>> COPY $Project.rasscf.h5 $Project.12e8o_no_qicas_casCI.h5

&RASSCF

 File = $Project.scf.h5
 Spin = {s}
 Inactive = 2
 Nactel = 12
 Ras2 = 8
 CIroot = 1 1 1

>>> COPY $Project.rasscf.h5 $Project.12e8o_no_qicas_casSCF.h5

&DMRGSCF

ActiveSpaceOptimizer=QCMaquis
donotdelete=1
DMRGSettings
{dmrg_settings(m, nsw)}
EndDMRGSettings

OOptimizationSettings

 CIONLY
 File = $Project.scf.h5
 Spin = {s}
 Nactel = 12
 Inactive = 2
 Ras2 = 32
{socc_line} CIroot = 1 1 1

 EndOOptimizationSettings

>>> COPY $Project.dmrgscf.h5 $Project.ref_dmrgCI.h5

&QICAS

FILE=$Project.ref_dmrgCI.h5
RDMS=$Project.results_state.0.h5

HYBR

ACTO=8
INAC=2

&RASSCF
 CIONLY
 File = $Project.qicas.h5

 CIroot = 1 1 1

>>> COPY $Project.rasscf.h5 $Project.12e8o_qicas_casCI.h5

&RASSCF

 File = $Project.qicas.h5
{qune} CIroot = 1 1 1

>>> COPY $Project.rasscf.h5 $Project.12e8o_qicas_casSCF.h5
"""


def o2_jobs():
    caps = (1, 2, 4, 8, 16, "inf")
    jobs = {"o2_anchor": [], "o2_grid": [], "o2_rnd": []}
    for spin in O2_SPIN:
        for g in O2_GEOMS:
            jobs["o2_anchor"].append((spin, g, ANCHOR_M, "anchor", "hf"))
            for m in MS:
                for n in caps:
                    jobs["o2_grid"].append((spin, g, m, n, "hf"))
                for n in (1, 2):
                    jobs["o2_rnd"].append((spin, g, m, n, "rnd"))
    out = {}
    for fam, lst in jobs.items():
        lst.sort(key=lambda j: (-(j[2] * (1000 if j[3] in ("inf", "anchor") else j[3])), j))
        out[fam] = [(f"O2rg_{sp}_{g}_{tag(m, n, i)}", o2_input(sp, g, m, n, i)) for sp, g, m, n, i in lst]
    return out


# ------------------------------------------------------------------------ Cu2O2
CU_GEOMS = ("F00", "F100")
CU_SOCC = "222220000222000000222200000022000000"


def cu_input(geom, m, nsw, init):
    socc_line = f" SOCC={CU_SOCC}\n\n" if init == "hf" else ""
    nswtxt = {"anchor": f"anchor (m = {m}, conv_thresh = 1e-10, uncapped)",
              "inf": "uncapped, conv_thresh = 1e-8"}.get(nsw, f"sweep cap {nsw}, conv_thresh = 1e-12")
    targets = ""
    for t, ina, act in (("8e8o", "9 4 4 2 7 3 2 1", "2 0 2 0 2 0 2 0"),
                        ("16e14o", "7 4 4 2 5 3 2 1", "4 0 3 0 4 0 3 0")):
        targets += f"""&QICAS

FILE=$Project.ref_dmrgCI.h5
RDMS=$Project.results_state.0.h5

HYBR

 Inactive =        {ina}
 Actorbitals =     {act}

>>> COPY $Project.qicas.h5 $Project.{t}_qicas.h5

&RASSCF

 CIONLY
 Charge = 2
 File = $Project.{t}_qicas.h5

 CIroot = 1 1 1

>>> COPY $Project.rasscf.h5 $Project.{t}_qicas_casCI.h5

&RASSCF

 Charge = 2
 File = $Project.{t}_qicas.h5

 CIroot = 1 1 1

>>> COPY $Project.rasscf.h5 $Project.{t}_qicas_casSCF.h5

"""
    base = ""
    for t, ne, ina, act in (("8e8o", 8, "9 4 4 2 7 3 2 1", "2 0 2 0 2 0 2 0"),
                            ("16e14o", 16, "7 4 4 2 5 3 2 1", "4 0 3 0 4 0 3 0")):
        for ci, suf in ((" CIONLY\n", "casCI"), ("", "casSCF")):
            base += f"""&RASSCF

{ci} File = $Project.scf.h5
 Spin = 1
 Nactel = {ne}
 Inactive = {ina}
 Ras2 =     {act}
 CIroot = 1 1 1

>>> COPY $Project.rasscf.h5 $Project.{t}_no_qicas_{suf}.h5

"""
    return f"""*-------------------------------------------------------------------------------
* Molecule: Cu2O2 2+ at {geom}, D2h
* Basis: ANO-RCC-VTZP
* Responsible person: G. Bassi
* Comments: robustness grid (Claude_notes/09_robustness_showcase_design.md); reference 36o (28e,36o)
*   in-plane, m = {m}, {nswtxt}, start guess {'HF determinant (SOCC)' if init == 'hf' else 'random (no SOCC)'};
*   targets 8e8o, 16e14o; in-job HF baselines. Template = Cu2O2_F00_36o_m16_tol2_231066.
*-------------------------------------------------------------

> export MOLCAS_MOLDEN=ON
> export MOLCAS_PRINT=2
> export HDF5=ON
> export MOLCAS_TRAP=ON

>> COPY {CLUSTER}/CopperOx/prep_dir/Cu2O2_{geom}.xyz $CurrDir/Cu2O2_{geom}.xyz

&GATEWAY

 coord = Cu2O2_{geom}.xyz
 basis = Cu.ANO-rcc-VTZP, O.ANO-rcc-VTZP
 group = full
 Douglas-Kroll
 AMFI
 SDipole
 RICD

&SEWARD

&SCF
Charge = 2

{base}&DMRGSCF

ActiveSpaceOptimizer=QCMaquis
donotdelete=1
DMRGSettings
{dmrg_settings(m, nsw)}
EndDMRGSettings

OOptimizationSettings

 CIONLY
 File = $Project.scf.h5
 Spin = 1
 Charge = 2

 Inactive = 5 4 2 2 4 3 1 1
 Ras2 =     9 0 9 0 10 0 8 0

{socc_line} CIroot = 1 1 1

 EndOOptimizationSettings

>>> COPY $Project.dmrgscf.h5 $Project.ref_dmrgCI.h5

{targets}"""


def cu_jobs():
    lst = [(g, ANCHOR_M, "anchor", "hf") for g in CU_GEOMS]
    lst += [(g, m, n, "hf") for g in CU_GEOMS for m in MS for n in (1, 2, 4, "inf")]
    # wall time is dominated by the 2-RDM, not m, so plain order: anchors first
    return {"cu2o2_36o": [(f"Cu2O2rg_{g}_36o_{tag(m, n, i)}", cu_input(g, m, n, i)) for g, m, n, i in lst]}


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("o2", "cu2o2"):
        sys.exit(__doc__)
    system, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    fams = o2_jobs() if system == "o2" else cu_jobs()
    for fam, jobs in fams.items():
        names = [n for n, _ in jobs]
        assert len(set(names)) == len(names), f"duplicate job names in {fam}"
        for name, text in jobs:
            with open(os.path.join(out, name + ".inp"), "w", newline="\n") as f:
                f.write(text)
        with open(os.path.join(out, f"joblist_{fam}.txt"), "w", newline="\n") as f:
            f.write("\n".join(names) + "\n")
        print(f"{fam:12s} {len(jobs):4d} inputs   sbatch --array=0-{len(jobs) - 1}%10 "
              f"--export=ALL,TREE=<tree>,FAMILY={fam} QICAS.molcas_robgrid_array.slurm")


if __name__ == "__main__":
    main()
