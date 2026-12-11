# Data moved off home (2026-11-27)

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

**[cluster]** *This whole file is about the HPC cluster side (home, scratch, archive transfer).*

**[cluster]** On 2026-11-27 the user moved the whole production archive out of
`Implementation_data/` to save home quota. The moved copy is a folder named
**`Implementation_data_27Nov2026/`**. Its location is not recorded here (ask the
user). Its folder map, three levels deep with folder/file/size counts, is
split per system:
[`data_at29Nov_2026_CopperOx.txt`](data_at29Nov_2026_CopperOx.txt),
[`data_at29Nov_2026_NiCl2PH3.txt`](data_at29Nov_2026_NiCl2PH3.txt),
[`data_at29Nov_2026_O2.txt`](data_at29Nov_2026_O2.txt). The full listing is a
`folder_map.txt` that sits with the moved data.

## What moved

| tree | folders | files | size | contents |
|---|---|---|---|---|
| **[cluster]** `CopperOx/` | 1367 | 7743 | 1.0 GB | `reference_runs/`, `qicas_runs/`, `casscf_and_ci_runs/`, `analysis/`, `prep_dir/`, `template_files/`, `instructive_fails/`, six loose `Cu2O2_28e32o_*_56oDS_m64_dmrg512_*` runs |
| **[cluster]** `NiCl2PH3/` | 359 | 2181 | 869 MB | `casscf_and_ci_runs/`, `follow_guess/`, `instructive_fails/`, `scf_runs/`, `analysis/`, `prep_dir/`, slurm out/err |
| **[cluster]** `O2/` | 5454 | 28008 | 4.1 GB | all 13 `scan_*` folders, the five `iterscan_*` folders, `analysis/`, `prep_dir/` |
| **total** | 7183 | 37933 | **5.9 GB** | |

## What stays on home

Only `Implementation_data/O2/` remains, and it holds just these:

* `analysis/`: the five `iterscan_*` analysis folders, `o2_cas_spaces.{csv,png}`, `sweep_replay.csv`
* **[cluster]** `prep_dir/`: templates, geometries, array scripts
* **[cluster]** `Slurm_sbatch.log`

`CopperOx/` and `NiCl2PH3/` are gone from home entirely.

## Consequences

* **Every archive-reading script finds nothing on home now.** These are
  `run_analysis.sh`, `qicas_report.py`, the `o2_*.py` scripts (through
  `o2_layout.O2_DIR`) and the NiCl2 scripts. Re-analysing an old scan means
  bringing it back first, or pointing the script at the moved copy.
* **[cluster]** The `make_*_inputs.py` generators have hard-coded
  `Implementation_data/CopperOx/prep_dir` / `…/NiCl2PH3` paths. Those directories
  no longer exist on home.
* Paths in the other notes (`Implementation_data/<system>/…`) now refer to the
  moved copy.
* **[cluster]** **The six `Cu2O2_28e32o_*_56oDS_m64_dmrg512_*` folders in the moved copy are
  near-empty**: 1.4–1.8 KB, with 0-byte `.chkpfiles`. The jobs (array `241940`,
  finished 2026-11-26, all `COMPLETED`) wrote little or nothing back to home.
  Their real output was only in scratch. It was restored to home and sorted on
  2026-11-30 (next section).

## Scratch as of 2026-11-30, and what was done with it

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

**[cluster]** `/dss/lxclscratch/03/go67sec2/molcas/` had 252 folders:

* **[cluster]** **240 O2 folders, `O2_qicas_{singlet,triplet}_r32{m16,m8t4,m4,m4t4}_<geom>` (69 GB): deleted
  2026-11-30.** These were the 2026-11-25 scans (arrays `242225`–`242232`), already sorted and
  analysed (`06_o2_runs.md` items 13–14). Their archived copies are in the moved data. They
  could not be byte-checked against the archive, because it is off home. **There were no new O2
  runs**: sacct shows no O2 job after those arrays.
* **[cluster]** **6 Cu2O2 (28e,32o) `241940` folders: restored to home, sorted, then deleted from scratch.**
  Every copy was byte-checked against scratch first. Details are in
  [`02_copperox_runs.md`](02_copperox_runs.md) under "`28e32o_56oDS` results". On home they now sit
  in a fresh `Implementation_data/CopperOx/` (57 MB):
  * `reference_runs/ANO-RCC-VTZP/28e56o/D2h/<run>/`: `.log`, `.QCMaquis.log`, `.ref_dmrgCI.h5`, `.chkpfiles/` (the reference MPS)
  * `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/<run>/`: `.28e32o_qicas.h5`, `.28e32o_qicas_dmrgCI.h5`, `.log`
  * **[cluster]** `instructive_fails/Cu2O2_28e32o_F00_56oDS_m64_dmrg512_242184/`: F00, which was OOM-killed (log, QCMaquis log, MPS)

  These files were not kept: the reference RDMs (`results_state.0.h5`, 274 MB each), the final
  MPS (`.28e32o_dmrgCI.mps`, 5.5 MB), and the generic `.qicas.h5`, which is byte-identical to
  `.28e32o_qicas.h5`. The job's own copy-back does not keep them either.
* **[cluster]** 5 NiC10H10 / `rhodyn_*` folders (32 GB): another project, left alone.
  `NiC10H10_D5d_C1_dmrgci_28e24o_CX_T_30r_m256` disappeared from scratch during the session.
  This session did not delete it.

## Merging back into the moved archive

* **[cluster]** **Delete from the moved archive** these six empty folders:
  `CopperOx/Cu2O2_28e32o_F{00,20,40,60,80,100}_56oDS_m64_dmrg512_<jobid>/` (1.4–1.8 KB each).
  They hold logs truncated by the full home quota and a `.chkpfiles` of 0-byte files.
* **Merge into the moved archive** the new home `CopperOx/{reference_runs,qicas_runs,instructive_fails}`
  subtrees. They add new folders only (`28e56o`, `28e32o`) and collide with nothing.

The archive-side steps (delete the empty folders, merge, export for home) are written as agent
instructions in [`archive_agent_instructions.md`](archive_agent_instructions.md).

**[cluster]** **2026-11-30, export received.** The archive agent's `to_home_2026-11-30/` (10 files) passed its
`MANIFEST.txt` sha256 check and was merged into `Implementation_data/CopperOx/` without
overwriting anything: `analysis/qicas_report.csv` (the energies of every archived run) and, in
`prep_dir/`, the F00 rerun input, `joblist_28e32o_56oDS.txt`,
`QICAS.molcas_joblist_array.slurm` and `Cu2O2_F{00..100}.xyz`. The export folder is deleted.
