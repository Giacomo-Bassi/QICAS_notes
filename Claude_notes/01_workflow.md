# The QICAS workflow

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

**[cluster]** Code: `OpenMolcas-QICAS_dev` at `~/code/OpenMolcas-QICAS_dev/build` (a private
`&QICAS` module added to OpenMolcas). Driver: `Slurm_sbatch.log` records every
submission; inputs are kept in `<system>/prep_dir/`, geometries in
`<system>/template_files/geoms/`.

## What the input does

Every Cu2O2 input runs five wave-function steps on the same SCF orbitals:

| # | module | output file | purpose |
|---|---|---|---|
| 1 | `&RASSCF` | `.no_qicas_casSCF.h5` | the baseline: orbital-optimised CAS in the target space |
| 2 | `&RASSCF CIONLY` | `.no_qicas_casCI.h5` | the same space, CI only, on SCF orbitals — the "do nothing" point |
| 3 | `&DMRGSCF CIONLY` | `.ref_dmrgCI.h5` | the **reference**: DMRG-CI in a large space, on SCF orbitals. Produces the RDMs QICAS consumes. |
| 4 | `&QICAS` | `.SU2_qicas.h5` | rotates the reference orbitals so that entanglement concentrates in a small window; writes new orbitals |
| 5 | `&RASSCF` (×2) | `.SU2_qicas_casCI.h5`, `.SU2_qicas_casSCF.h5` | the target-space CAS on the QICAS orbitals, CI-only and orbital-optimised |

**Several targets on one reference (since 2026-09-11, `221036`).** Steps 4–5 can
run more than once on the same reference RDMs, once per target CAS. Each set is
then named after its target instead of `SU2`: `.8e8o_qicas.h5`,
`.8e8o_qicas_casCI.h5`, `.8e8o_qicas_casSCF.h5`, then `.16e14o_qicas.h5` and so
on. Steps 1–2 can be left out when the archive already holds that target's
baseline at that geometry. The analysis borrows it, but the run then has no cost
ratio (§22).

The claim being tested: **step 5 CI-only should beat step 2 CI-only**, because
QICAS picked better active orbitals than the plain SCF ordering did — and ideally
should approach the step-1 CASSCF energy without any orbital optimisation.

## What QICAS actually does

It reads the reference 1- and 2-RDMs (`results_state.0.h5`) and minimises a cost
function **FQI** = the entanglement (single-orbital entropy) left *outside* the
requested active window, over orbital rotations within the reference active space.
Then it splits the rotated orbitals into core / active / virtual.

Two things follow that are easy to forget:

* **QICAS can only see the reference active space.** Orbitals the DMRG-CI treated
  as inactive are frozen; nothing can be pulled out of them.
* **The active window is fixed per irrep** by `Actorbitals` in the input
  (e.g. `2 0 2 0 2 0 2 0`). If the entanglement in the reference does not
  distribute over irreps the way that window assumes, QICAS *cannot* place the
  entangled orbitals in the active space, no matter how well it converges. See
  [`03_findings.md`](03_findings.md) §2.

## Reading the log

Useful markers in the OpenMolcas `.log`:

| marker | meaning |
|---|---|
| `Number of renormalized states` | the DMRG bond dimension m |
| `Convergence threshold (sweep tolerance)` | the `conv_thresh` of `DMRGSettings` — the `conv4`/`conv8` in the run names |
| `Start guess in warm-up sweep` | `Single determinant` when `SOCC` is given (every O2 run; the Cu2O2 36o batch, `221364`, `221476`); `Random numbers (default)` without it (early Cu2O2 runs). Checked 2026-12-09 |
| `Fiedler ordering` | `OFF` in every run so far |
| `QICAS: Initial/Final populations and entropies` | per-orbital occupation, entropy and INAC/ACT/VIRT assignment |
| `Step FQI dFQI Max|grad| MaxTheta (p,q) NAct_el` | the minimiser trace |
| `Converged: |dFQI| <= cost threshold` | stopped on **cost stagnation**, not on the gradient |
| `Active El. [= N_ActEl]` | electrons the chosen window actually holds |

`status/sweep` in `*.chkpfiles/*/props.h5` is the sweep the reference DMRG
reached — **the single most useful number for judging whether the reference is
worth anything**, and it is not printed in the log.

## Naming

`Cu2O2_qicas_8o8e_F00_conv<N>_m<M>[_LAS|_XLAS]_<jobid>`

* `8o8e` — the *target* CAS, (8e,8o). **Gone from `221036` on**
  (`Cu2O2_qicas_F00_m16_29orbs_<jobid>`, where `29orbs` is the reference size).
  A run can carry several targets, so the target now lives in the file names
  (`.8e8o_qicas*`, `.16e14o_qicas*`).
* `F00` — geometry, the isomerisation coordinate (F00…F100 in `geoms/`); all six
  have been run (`02_copperox_runs.md`)
* `conv<N>` — DMRG `conv_thresh` = 1e-N
* `m<M>` — DMRG bond dimension
* `LAS` / `XLAS` — the DMRG-CI reference uses a bigger space than the default
  (22e,23o). **The tag does not say which one** — `_LAS` has meant both
  (42e,63o) and (28e,29o), changed under the tag without renaming. Read
  `Inactive`/`Ras2` out of the log's `&DMRGSCF` block before comparing two of
  them; the tag→space table is in [`02_copperox_runs.md`](02_copperox_runs.md).

**Nothing in the name is authoritative.** `m` is not (the deleted `219597` was
called `m512` and ran `max_bond_dimension = 50`), and `conv<N>` is the sweep
*tolerance*, not a sweep count — a `conv8` run can still stop after one sweep.
The three things that matter all come from elsewhere:

| what | where it actually lives |
|---|---|
| bond dimension | log, `Number of renormalized states` / checkpoint `parameters/max_bond_dimension` |
| reference space | log, the `&DMRGSCF` `Inactive`/`Ras2` block |
| **sweeps completed** | `*.chkpfiles/*/props.h5`, `status/sweep` — **not in the log at all** |

`qicas_report.py` reads all three and every plot labels its points from them.
