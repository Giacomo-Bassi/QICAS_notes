# Instructions for the agent working on the QICAS archive

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

**[cluster]** *This whole file is about the HPC cluster side (home, scratch, archive transfer).*

**[cluster]** Written 2026-11-30 on the HPC home side. Copy this file into the archive root
`Implementation_data_27Nov2026/`, then hand it to the agent there.

## Context

**[cluster]** `Implementation_data_27Nov2026/` is the QICAS production archive. On 2026-11-27 it
was moved off the HPC home to save quota. It has three trees: `CopperOx/`,
`NiCl2PH3/` and `O2/`. On home, only `O2/analysis`, `O2/prep_dir` and
`O2/Slurm_sbatch.log` remained.

There are three tasks. Run every command from the archive root. **Delete nothing
except the six folders in Task 1**, and only after their checks pass. Do not
rename, re-sort or "tidy" anything else.

## Task 1: delete six empty Cu2O2 run folders

**[cluster]** The home quota was full when array `241940` finished, so these folders hold
only truncated logs and a `.chkpfiles/` of 0-byte files. Each is 1.4–1.8 KB. The
real data was recovered from scratch and is sorted on home (Task 2 brings it
here).

```
CopperOx/Cu2O2_28e32o_F00_56oDS_m64_dmrg512_242184/
CopperOx/Cu2O2_28e32o_F20_56oDS_m64_dmrg512_242690/
CopperOx/Cu2O2_28e32o_F40_56oDS_m64_dmrg512_242705/
CopperOx/Cu2O2_28e32o_F60_56oDS_m64_dmrg512_242789/
CopperOx/Cu2O2_28e32o_F80_56oDS_m64_dmrg512_242794/
CopperOx/Cu2O2_28e32o_F100_56oDS_m64_dmrg512_241940/
```

Check each folder first. Delete it only if **both** of these hold:

* its total size is under 10 KB (`du -sb <dir>`);
* it contains no non-empty `.h5` file (`find <dir> -name '*.h5' -size +0`
  prints nothing).

If a folder fails either check, **do not delete it**. Report its size and file
list instead. List what you deleted.

## Task 2: merge the recovered runs from home

The user will place the home copy at `from_home_2026-11-30/CopperOx/`. It holds
only these three subtrees, all new:

```
reference_runs/ANO-RCC-VTZP/28e56o/D2h/<5 runs>/
qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/<5 runs>/
instructive_fails/Cu2O2_28e32o_F00_56oDS_m64_dmrg512_242184/
```

1. If `from_home_2026-11-30/` is not there yet, stop this task and say so.
2. **[cluster]** Dry run:
   `rsync -aH --ignore-existing --dry-run --itemize-changes from_home_2026-11-30/CopperOx/ CopperOx/`.
   Every line should create a file or folder. If any destination file already
   exists, stop and report it. Nothing may be overwritten.
3. Run the same command without `--dry-run`.
4. Verify: every file under `from_home_2026-11-30/CopperOx/` exists in `CopperOx/` with the
   same size, checked with `cmp` or matching `sha256sum`.
5. Only then delete `from_home_2026-11-30/`.

## Task 3: build a small export folder for home

The user will move this folder to home and then delete it here. **Copy, do not
move**: the archive keeps its originals. Copy **only these ten files**, and
nothing else, at the same relative paths:

```
to_home_2026-11-30/CopperOx/analysis/qicas_report.csv
to_home_2026-11-30/CopperOx/prep_dir/Cu2O2_28e32o_F00_56oDS_m64_dmrg512.inp
to_home_2026-11-30/CopperOx/prep_dir/joblist_28e32o_56oDS.txt
to_home_2026-11-30/CopperOx/prep_dir/QICAS.molcas_joblist_array.slurm
to_home_2026-11-30/CopperOx/prep_dir/Cu2O2_F00.xyz
to_home_2026-11-30/CopperOx/prep_dir/Cu2O2_F20.xyz
to_home_2026-11-30/CopperOx/prep_dir/Cu2O2_F40.xyz
to_home_2026-11-30/CopperOx/prep_dir/Cu2O2_F60.xyz
to_home_2026-11-30/CopperOx/prep_dir/Cu2O2_F80.xyz
to_home_2026-11-30/CopperOx/prep_dir/Cu2O2_F100.xyz
```

* Use `mkdir -p` and `cp -p <archive path> <export path>`. The archive path is the
  same path without the `to_home_2026-11-30/` prefix.
* If a file is missing, do not substitute another file. List it in the report.
* The whole folder should be well under 1 MB.
* Write `to_home_2026-11-30/MANIFEST.txt` listing each file's size and `sha256sum`.

What each file is for:

* `qicas_report.csv` holds the energies of every archived run. It lets the
  (28e,32o) profile be compared with the other targets without bringing their runs
  back.
* **[cluster]** The other nine files are what the rerun of F00 needs. F00 was OOM-killed at
  480G and must be resubmitted at `--mem=1000G`. The rerun needs its input, the
  joblist, the array script, and the geometry the input reads
  (`coord = Cu2O2_F00.xyz`). The six `.xyz` files are a few hundred bytes each.

No run folders are needed. `qicas_report.py`'s nested-space check would compare
the new `56oDS` reference with archived references, but none of those windows
lies inside `56oDS` or contains it. Every archived window starts at ag orbital
≤ 6, and `56oDS` starts at ag 8. The 80o and 60o windows have no b3u/b2g active
orbitals. The (28e,32o) target also has no plain CASSCF baseline.

## Report back

End with a short report:

* the folders deleted in Task 1, plus any that failed a check;
* the number of files merged in Task 2, and whether any collided;
* the path and total size of `to_home_2026-11-30/`, and any of the ten files that were missing.

## On home, after the transfer (for the user)

```
rsync -aH --ignore-existing to_home_2026-11-30/ ~/Projects/QICAS/Implementation_data/
# check against MANIFEST.txt, then delete to_home_2026-11-30 on both sides
```
