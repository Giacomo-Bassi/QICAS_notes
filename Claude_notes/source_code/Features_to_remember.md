# Features to remember (OpenMolcas `&QICAS`, `src/qicas`)

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](../README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

## Which orbital rotations the minimizer optimizes (checked 2026-12-01)

**[cluster]** Source: `~/code/OpenMolcas-QICAS_dev/src/qicas/minimizer.F90`,
function `rotation_allowed` and the two `do p / do q<p` loops.

- **All pairs (p,q) of the DMRG reference space** (`ntot = DMRG_NORB`) are
  candidates: core–core, virtual–virtual, core–virtual, core–active,
  active–virtual **and** active–active.
- The **only restriction is symmetry**: `rotation_allowed(p,q) =
  (DMRG_MO_SYM(p) == DMRG_MO_SYM(q))`. Without symmetry (C1), every pair is allowed.
  Cross-irrep elements are excluded because `rotate_qicas_orbitals` applies only the
  block-diagonal part of U to the MO coefficients.
- There is **no explicit exclusion of active–active or redundant pairs**.
  F_QI does not change under active–active rotations, so their gradient is zero and
  they get X_pq = 0 because of the denominator floor. Core–core and virt–virt
  rotations are **not** redundant for F_QI (they are redundant for the CASCI energy),
  so they are optimized. This is the "all rotations" option of the original thesis
  (the slow and accurate one), not the "non-redundant only" option.
- Orbitals outside the DMRG reference space are never rotated.
- With hybrid reordering, the active/non-active labels can change between
  iterations, so which pairs count as "active–active" also changes.

Relevant to: `theory_notes/QICAS_algo.md` (editorial note on the "or" versus
"xor" convention): the implementation uses neither. It uses all same-irrep pairs.
