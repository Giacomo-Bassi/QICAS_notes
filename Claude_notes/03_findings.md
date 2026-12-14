# Findings from the Cu2O2 runs

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

Evidence: `python py4qiqas/qicas_report.py Implementation_data/CopperOx/Cu2O2_*`
and the plots it writes to `Implementation_data/CopperOx/analysis/`.

---

## 1. The `_LAS` run did not fail — it selected a different active space

`F00_conv8_m128_LAS_219449` produced a **(10e,8o)** CAS, not the requested
(8e,8o). The final `N_ActEl` is 9.962, and the post-QICAS RASSCF reports
"62 closed-shell electrons, 10 in active shells". Total electron count and charge
are still right (72 e, +2); QICAS simply put one fewer orbital in the core
(31 inactive instead of 32) and the log carries its own warning:

```
WARNING: QICAS: the final per-irrep inactive counts differ from INACTorb
         the orbital occupations decided the core/virtual split.
```

**So the +13.98 eV / +16.27 eV numbers in the table are not "QICAS being wrong by
14 eV" — they are a different wave function.** They should not be compared with
the (8e,8o) baselines at all. `plot_qicas_energies.py` currently plots them side
by side, which is misleading; `qicas_report.py` flags the mismatch.

**Why it happens silently.** The two post-QICAS `&RASSCF` blocks in the input
carry no `Nactel`, no `Inactive` and no `Ras2` — only `Charge = 2` and
`File = $Project.SU2_qicas.h5`:

```
&RASSCF
 CIONLY
 Charge = 2
 File = $Project.SU2_qicas.h5
 CIroot = 1 1 1
```

So the active space is whatever QICAS wrote into the orbital file. QICAS ended
with 16 core orbitals instead of the 17 it was asked for (`NINACTOR: 17 -> 16`,
irrep b2g losing one), MOLCAS counted 31 inactive → 62 closed-shell electrons,
and 72 − 62 = 10 went into the 8 active orbitals. Nothing in the input pins it
down, so nothing complains. **If you want the target space enforced, spell
`Nactel` / `Inactive` / `Ras2` out in those two blocks** — then a mismatch
becomes an error instead of a silent redefinition.

## 2. …because the per-irrep active window cannot hold the entanglement

This is the real problem, and it is structural, not numerical.

In the 63-orbital reference the entanglement is spread over irreps that the
target window `Ras2 = 2 0 2 0 2 0 2 0` gives **zero** active orbitals:

| orbital | irrep | occupation | entropy | where it ended up |
|---|---|---|---|---|
| 11 | 2 (b3u) | 1.0009 | 0.722 | **inactive (core)** |
| 44 | 6 (b2g) | 0.9986 | 0.709 | **virtual** |

Both are essentially singly occupied and among the six most entangled orbitals in
the whole reference (see `qicas_entropy_assignment.png`, bottom-left panel: two
non-blue bars sitting at S ≈ 0.71 inside the top of the distribution). One is
forced to double occupancy, the other to zero. A b3u/b2g pair at occupation ≈ 1
each is exactly the open-shell character of this molecule, and the requested
window has no slot in either irrep to hold it.

Consequences, all visible in the report:

* the cost function stalls at **FQI = 2.424** versus 0.15–0.21 for the 23-orbital
  runs — an order of magnitude more entanglement stranded outside the CAS;
* only **68 %** of the total single-orbital entropy is captured, versus 96 % in
  the 23-orbital runs;
* it took 669 minimiser iterations to get there, versus 26–32.

**Why rotation cannot rescue it.** QICAS minimises FQI over orbital rotations,
and rotations conserve symmetry — an orbital of b3u symmetry can only ever mix
with other b3u orbitals. The window gives b3u zero active slots, so no sequence
of rotations can move that orbital into the CAS. The cost function is exactly the
entropy left outside the active space (FQI = 2.4240 = the 2.4240 the report
computes as "left in core+virtual"), and those two orbitals alone contribute
**1.431 of it, 59 % of the residual**. That part is structurally unreachable,
which is why 669 iterations bought nothing after the first ten.

You can watch the minimiser do its best against the constraint: before rotation,
irrep b3u held two awkward orbitals (occ 1.18, S 1.06 and occ 1.80, S 0.64) in
the core; after rotation it holds one at occ 1.0009 and two at occ ≈ 2. QICAS
purified the core as far as symmetry allowed and concentrated the irreducible
part into a single orbital. It did its job — the job was impossible.

QICAS is doing what it was told; the instruction is inconsistent with the
reference. **But see §7 before changing the window** — the reference itself is
the deeper problem.

## 3. The `m = 512` references are the *worst* ones, because they barely swept

`status/sweep` in `*.chkpfiles/*/props.h5`:

| m | tol | sweeps completed | ref DMRG-CI (Ha) |
|---|---|---|---|
| 128 | 1e-8 | 14 | **-3455.41606** |
| 128 | 1e-4 | 4 | -3455.41599 |
| 50 | 1e-4 | 7 | -3455.41032 |
| 512 | 1e-4 | **2** | -3455.41011 |
| 512 | 1e-8 | **1** | -3455.40144 |

DMRG is variational at fixed active space and fixed orbitals, so E(m=512) can
never lie above E(m=128). It does — by 0.398 eV. The cause is not the bond
dimension: the m = 512 runs stop after 1–2 sweeps, long before the random guess
has relaxed.

> **The mechanism stated here was wrong — corrected 2026-09-02.** This section
> used to say "the larger m makes the sweep-to-sweep energy change small early,
> the sweep tolerance trips after one sweep". That is contradicted by the data.
> `218594` (1e-4) and `218596` (1e-8) share seed 42, Jacobi-Davidson threshold
> 1e-11, truncation and warm-up guess, so they follow the same trajectory:
> `218596` stops at sweep 1 with -3455.40144, `218594` runs one more sweep to
> -3455.41011. The last sweep-to-sweep change is therefore **8.7 mHa — 87× above
> even the looser 1e-4 threshold**. Neither run stopped because its energy
> converged, and the sweep tolerance is not what terminated them.
>
> At m = 128 the criterion demonstrably *does* work: `218593` (1e-4, 4 sweeps)
> and `218595` (1e-8, 14 sweeps) differ by 6.5e-5 Ha, neatly between the two
> thresholds. So the anomaly is specific to m = 512, where tightening the
> tolerance makes the run stop **earlier** (2 → 1 sweeps) instead of later.
>
> **Answered 2026-09-02 by reading the QCMaquis source — see §10.** The check
> is not on the sweep-to-sweep energy change at all; it fires whenever a sweep
> fails to improve the running minimum, which makes its argument exactly 0 and
> therefore smaller than any threshold.

This invalidates `plot_qicas_vs_bonddim.py` as it stands. Its x axis is *nominal*
m, but the runs are not converged, and the ordering of reference quality is the
opposite of the ordering of m. Any "QICAS vs bond dimension" statement made from
those five points is an artefact.

Note `conv_thresh` 1e-4 vs 1e-8 barely matters at fixed m (final FQI 0.1923 vs
0.1930 at m=128) — the sweep *count* is what varies.

**Cost model** (from the `Total time spent` line the dmrgscf block prints, which
is the DMRG's own timer, not the module wall time). Two sweep counts at the same
m pin down both terms:

| m | fixed cost (warm-up + 2-RDM) | per sweep |
|---|---|---|
| 128 (23o) | 200 s | 12 s |
| 512 (23o) | 245 s | 125 s |

So one m = 512 sweep costs about ten m = 128 sweeps. The m = 512 runs are not
cheap because they stopped early — `218596` burned 6 min to produce one sweep.
The model closing on both points also confirms `status/sweep` is the true sweep
count, not a checkpoint-write artefact.

## 4. The minimiser never meets its own gradient threshold

Every single QICAS run stops on `|dFQI| <= cost threshold` (1e-9) with
`Max|grad|` still 5–75× above the gradient threshold (1e-6):

| run | final max|grad| | × threshold |
|---|---|---|
| 23-orbital runs | 5.3e-6 … 1.4e-5 | 5–14× |
| `_LAS` | 7.5e-5 | 75× |

`MaxTheta` has decayed to 1e-4…1e-5 by then, i.e. the step size collapsed and the
cost stopped moving — that is stagnation, not convergence. For the 23-orbital
runs it probably does not matter (FQI is flat and the answers agree to 0.01 eV);
for the `_LAS` run it compounds the §2 problem. Worth knowing that the
"Converged" line in the log does **not** mean the gradient condition was met.

## 5. On the 23-orbital series, QICAS works but does not close the gap

Consistent across all five runs, insensitive to m and tolerance:

```
CASCI on SCF orbitals    +2.628 eV
CASCI on QICAS orbitals  +1.655 eV      <- QICAS gains 0.97 eV
CASSCF                    0.000 eV      <- 1.65 eV still on the table
reference DMRG-CI(22e,23o) +1.13 eV
```

QICAS recovers about 37 % of the orbital-relaxation gap between CASCI on SCF
orbitals and full CASSCF.

Also note the plain **CASSCF (8e,8o) lies 1.13 eV *below* the (22e,23o) DMRG-CI
reference** it is being judged against. That is not a contradiction: the
reference is CI-only on unrelaxed SCF orbitals, so it is not an upper bound on
anything an orbital-optimised calculation can reach. It does mean the reference
is a poor yardstick for "how good is this active space" — a CI-only reference can
only rank orbital *choices*, never bound the energy.

`SU2_qicas_casSCF` collapses onto the plain CASSCF energy to all printed digits
in every 23-orbital run (and in every run of every space until `220027`, §17), and `compare_activeMOs.py` confirms it is literally the
same solution — |det S| between the two active spaces is **1.000000**
(`conv8_m128_218595`). The QICAS starting orbitals change *where the CASSCF
starts*, not where it ends.

The same table shows the QICAS active space is genuinely different from both
baselines: |det S| = 0.505 against the SCF-ordered CASCI space and 0.324 against
the converged CASSCF space. So QICAS reaches 37 % of the CASSCF energy gain with
an active space that is *not* an approximation to the CASSCF one — it is a
different choice that happens to be better than the SCF ordering.

## 6. `F00_conv8_m50_LAS_219448` was OOM-killed during the 2-RDM measurement

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

**Corrected 2026-09-01.** An earlier version of this note guessed the DMRG was
"oscillating rather than converging" at sweep 71. That was wrong — the sweeps
finished. The job died in the measurement step that follows them.

### What the QCMaquis log shows

**[cluster]** `<scratch>/219448/*.QCMaquis.log` is 71 038 lines. Sweeping runs to line ~70 986
(the last Jacobi-Davidson block). Measurement starts at line 70 990:

```
Measuring oneptdm
Measuring twoptdm
Measuring Nup / Ndown / Nupdown / oneptspdm / dm_up / dm_down
Measuring nupnup / nupndown / ndownnup / ndownndown / doccdocc
Measuring transfer_up_while_down / transfer_down_while_up / ..._at_1 / ..._at_2
Measuring transfer_pair / spinflip / nupdocc / ndowndocc / doccnup / doccndown
Measuring splus_sminus          <- log ends here, mid-measurement
```

**[cluster]** 26 measurement blocks in total — the spin-resolved components QCMaquis needs to
assemble the 2-RDM in the 2U1 representation. On disk at the moment of death:
`results_state.0.h5` 1.08 GB plus a `results_state.0.h5.tmp.0` rewrite buffer of
656 MB. The scratch filesystem had 810 TB free, so this was not a write failure.

### What Slurm accounting shows

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

```
JobID   State      NodeList        ReqMem    MaxRSS        Elapsed
219448  COMPLETED  hpdar06c01s04   80000Mn   1555822704K   04:42:35
219449  COMPLETED  hpdar06c01s04   80000Mn   1552376272K   06:21:39
```

* **[cluster]** **Both LAS jobs ran on the same node**, `hpdar06c01s04`.
* **[cluster]** Each requested `--mem=80000` (78 GB) and each peaked at **≈ 1.45 TB** — 19× the
  request.
* **[cluster]** That node has `RealMemory = 2057013 MB` ≈ **2.0 TB**. Two such jobs do not fit.

**[cluster]** Why the request was not enforced: `TaskPlugin = task/affinity`, not
`task/cgroup`. `cgroup.conf` sets `ConstrainRAMSpace=yes`, but that only bites
with `task/cgroup` in the TaskPlugin list, so **per-job RAM is not capped here**.
Meanwhile `SelectTypeParameters = CR_CORE_MEMORY` means Slurm schedules on the
*requested* 78 GB — so it saw 2 × 78 GB against a 2 TB node, called that trivially
safe, and co-located them. Both then grew past the request until the node's
physical memory ran out and the **kernel OOM killer** fired. That is the SIGKILL
(`rc=-9`) with no MOLCAS or QCMaquis error message.

**[cluster]** 219448 was the victim because at 21:50–21:52 it had just entered the measurement
phase and was the fastest allocator on the node; 219449 was still sweeping,
survived, and finished at 23:32.

**[cluster]** (Caveat: `jobacct_gather/linux` polls `/proc` and can over-report for threaded
jobs, so treat 1.45 TB as an upper estimate. The conclusion does not depend on
the exact figure — the step demonstrably exceeded its 78 GB request by a wide
margin, and nothing enforced the limit.)

### The consequence that matters

**[cluster]** **The peak is set by the 2-RDM measurement, which scales with the number of
orbitals, not with m.** The m=50 and m=128 jobs peaked within 0.2 % of each other
(1.4837 vs 1.4804 TB). Lowering the bond dimension does **not** make this
workflow cheaper — the sweeps get faster, the measurement costs the same.

So "re-run m=50 as a cheap probe" is a false economy: it costs the same memory as
m=128 and, on this evidence, more wall time in sweeps (71 sweeps vs 42).

### Why there was no `.slurmerr` to look at

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

**[cluster]** The submit script still carries the template's header:

```
#SBATCH --job-name=NiC10H10_28e28o
#SBATCH --output=NiC10H10.slurmout
#SBATCH --error=NiC10H10.slurmerr
```

**[cluster]** Every job is named after a different molecule in `squeue`/`sacct`, and every
job's stderr is written to the same fixed filename, so concurrent jobs overwrite
each other. Fix both before the next batch.

---

## 7. …but the 63-orbital reference is not converged, and that is the root cause

**This supersedes the reading of §2 as physics.** The two "open-shell" orbitals
are almost certainly an artefact of an unconverged DMRG, not a property of the
molecule.

The proof is variational and does not depend on any threshold. The two reference
spaces are built on the same SCF orbitals, and irrep by irrep the 63-orbital
active space **strictly contains** the 23-orbital one:

| irrep | 23o active (SCF indices) | 63o active | contained |
|---|---|---|---|
| ag | 7–13 | 5–15 | yes |
| b3u | 3–5 | 2–11 | yes |
| b2u | 5–7 | 3–12 | yes |
| b1u | 7–11 | 4–15 | yes |
| b2g | 3–4 | 2–11 | yes |
| b3g | 3–5 | 2–11 | yes |

Therefore `E_exact(63o) ≤ E_exact(23o) ≤ E_DMRG(23o) = -3455.41606 Ha`.
The 63-orbital DMRG returned **-3455.15677 Ha**, i.e. **at least 7.06 eV above a
calculation in a space it contains**. A variational method cannot do that unless
it is badly unconverged. `qicas_report.py`'s `nested-space check` reports this.

So the entropies that §2 is built on come from an MPS carrying ≥ 7 eV of error.
The signature fits: two orbitals pinned at occupation 1.0009 / 0.9986 with
entropies 0.722 / 0.709, both just above **ln 2 = 0.693** — the maximum for a
purely singly-occupied orbital. That is what an MPS stuck in a local minimum with
two unpaired electrons it cannot recouple looks like. 42 sweeps converged the
*sweep tolerance*, not the state.

Compare the two references directly (all orbitals with S > 0.15):

| reference | irreps carrying entanglement | outside the CAS |
|---|---|---|
| 23o, m=128 | ag, b2u, b1u, b3g — **exactly the four the window feeds** | 0.193 (4 %) |
| 63o LAS, m=128 | those four **plus b3u and b2g** | 2.424 (32 %) |

The 23-orbital reference — which *is* converged, 14 sweeps, and consistent across
m — puts **zero** entanglement in b3u or b2g, even though it has 3 b3u and 2 b2g
orbitals in its active space. The window `2 0 2 0 2 0 2 0` matches it perfectly.
The b3u/b2g character appears only in the reference that is provably 7 eV wrong.

**Confirmed independently 2026-09-02 (§8).** The 29-orbital reference is also
strictly inside the 63-orbital one and lands at -3455.45582 Ha, so the bound
tightens from ≥ 7.06 eV to **≥ 8.14 eV**. Two different contained spaces now say
the same thing.

---

## 8. The 29-orbital reference works — and it is the first run where QICAS gains anything from a larger reference

**Added 2026-09-02, from jobs `219595`/`219596` (submitted 2026-09-01 18:02).**

These three are still tagged `_LAS`, but the reference space was changed under
the tag: **(28e,29o)**, `Inactive = 5 4 2 2 4 3 1 1`, `Ras2 = 8 0 6 0 8 0 7 0`,
not the (42e,63o) of `219448`/`219449`. All three finished cleanly — `Happy
landing`, every module `_RC_ALL_IS_WELL_` — in 7–18 minutes.

A third run of that batch, `219597`, was labelled `m512` but ran
`max_bond_dimension = 50` — byte-identical to `219595`. It was deleted on
2026-09-02 and re-run properly as `219698` (§9).

### It passes every check the 63-orbital reference failed

| check (finding it came from) | 63o `219449` | 29o `219596` |
|---|---|---|
| sweeps completed (§3) | 42 | 18 |
| m ordering variational (§3) | untestable | ✅ m=128 is 0.905 eV **below** m=50 |
| target space realised (§1) | ✗ became (10e,8o) | ✅ N_ActEl = **8.0016** |
| `NINACTOR` reassignment warning (§1) | present | **absent** |
| entangled orbital outside the CAS (§2) | ✗ two, S ≈ 0.71 | ✅ highest outside is S = **0.050** |
| final FQI | 2.424 | **0.280** |
| entropy captured | 68 % | **94.2 %** |
| minimiser iterations | 669 | **32** |

The QICAS window came out as exactly what was asked for —
`QICAS active = 2 0 2 0 2 0 2 0` — and the eight most entangled orbitals in the
reference are all `ACT`. The §1 and §2 failure modes are simply gone.

### The energy result, which is new

```
CASCI on SCF orbitals             +2.628 eV
QICAS CASCI, 23o reference        +1.655 eV     <- gain 0.97 eV, 37 % of the gap
QICAS CASCI, 29o reference        +1.167 eV     <- gain 1.46 eV, 56 % of the gap
CASSCF                             0.000 eV
```

**This is the first evidence in the project that a larger DMRG reference makes
QICAS pick a better active space.** Strategy §5 asked "does a larger reference
help at all?" — on this evidence, yes, by 0.49 eV. Every earlier attempt to
answer it was contaminated by the unconverged 63-orbital reference.

The reference itself is also far better: **-3455.45582 Ha, only +0.049 eV above
the (8e,8o) CASSCF**, against +1.13 eV for the best 23-orbital reference. It is a
CI-only reference on unrelaxed SCF orbitals, so it still is not a bound on
anything orbital-optimised (§5), but it is a much sharper yardstick.

`SU2_qicas_casSCF` still lands exactly on the plain CASSCF energy. §5 stands:
the CI-only comparison is the only one that carries signal.

### It also settles the 63-orbital run, retroactively

The 29-orbital space is strictly inside the 63-orbital one (containment table in
[`02_copperox_runs.md`](02_copperox_runs.md)), so
`E_exact(63o) ≤ E_exact(29o) ≤ E_DMRG(29o) = -3455.45582 Ha`.
`219449` returned -3455.15677 Ha, i.e. **≥ 8.14 eV above a space it contains** —
a tighter bound than the ≥ 7.06 eV of §7, and confirmation from a second
direction that §7 was right. `qicas_report.py` reports this automatically.

### What this does *not* show

Three caveats, and the first is the important one:

1. **The new reference has zero active orbitals in b3u and b2g by construction**
   (`Ras2 = 8 0 6 0 8 0 7 0`). So "all the entanglement lives in ag/b2u/b1u/b3g"
   is now an *assumption baked into the input*, not a result. §7 reached that
   conclusion from the 23-orbital reference, which *did* have 3 b3u and 2 b2g
   active orbitals and put no entanglement in them — that remains the only real
   evidence for it. The 29-orbital run is consistent with it and cannot test it.
2. **The 63-orbital reference is still unconverged.** This batch sidesteps it
   rather than fixing it. Strategy §1's actual prescriptions — Fiedler ordering,
   a CI-DEAS warm-up guess, an explicit sweep schedule — were **not applied**;
   the log still shows `Fiedler ordering OFF` and a random warm-up guess. If a
   63-orbital reference is ever needed, that work is still to do.
3. **m = 128 is not the bond-dimension limit here.** m = 128 beats m = 50 by
   0.905 eV, which is a large residual m-dependence. A genuine m = 512 run is
   needed to see where the reference energy settles.
   **Attempted 2026-09-02 as `219698` — it failed; see §9. The m = 512 point of
   the 29-orbital series still does not exist.**


---

## 9. The m = 512 pathology is reproducible, and it now bites the 29-orbital reference too

**Added 2026-09-02, from job `219698`** (submitted 11:49, COMPLETED, `Happy
landing`, every module `_RC_ALL_IS_WELL_`, 21 min wall). This is the real m = 512
run that `219597` was supposed to be: `max_bond_dimension = 512`, verified in the
log and in the checkpoint, on the (28e,29o) reference.

**It is unconverged, badly.**

| | m = 50 `219595` | m = 128 `219596` | m = 512 `219698` |
|---|---|---|---|
| sweeps | 14 | 18 | **1** |
| ref DMRG-CI | -3455.42257 | **-3455.45582** | **-3455.03208** |
| vs m = 128 | +0.905 eV | 0.000 | **+11.531 eV** |
| QICAS CASCI | +1.186 eV | **+1.167 eV** | **+4.283 eV** |
| final FQI | 0.185 | 0.280 | **1.660** |
| N_ActEl | 7.995 | 8.002 | **8.288** |
| entropy captured | 96.0 % | 94.2 % | **77.9 %** |

Same active space, same orbitals, same seed — so DMRG is variational and m = 512
cannot lie above m = 128. It lies **11.53 eV above**. `qicas_report.py` flags it.

It also drags the §1/§2 symptoms back with it: N_ActEl = 8.288 rather than 8, and
two fractionally occupied orbitals stranded in the core (idx 14, irrep b1u,
occ 1.858, S 0.512; idx 0, irrep ag, occ 1.873, S 0.416). Those are downstream of
the broken reference, exactly as §7 argued for the 63-orbital case — not evidence
about the window.

### Why this matters more than one bad run

The m = 512 failure is now **reproducible across two different active spaces**:

| run | ref space | tol | sweeps |
|---|---|---|---|
| `218594` | 23o | 1e-4 | 2 |
| `218596` | 23o | 1e-8 | **1** |
| `219698` | 29o | 1e-8 | **1** |

m = 512 with `conv_thresh = 1e-8` stops after exactly one sweep in both the 23-
and 29-orbital references, so the failure is not specific to one active space.

> **Corrected 2026-09-02.** This section originally read that claim as proof the
> failure is *deterministic* and that re-running would teach nothing. That is
> wrong — see §10, which gets the mechanism from the source and shows the runs
> are **not** reproducible. What is systematic is that m = 512 fails, not how
> many sweeps it survives.

Until that is fixed, `max_bond_dimension = 512` is unusable in this workflow at
any active-space size, and no statement about the m limit of the 29-orbital
reference can be made.


---

## 10. Why the m = 512 runs stop: the convergence test fires on any non-improving sweep

**[cluster]** **Added 2026-09-02.** Source read from the tree the binary was built from,
`~/code/OpenMolcas-QICAS_dev/build/External/qcmaquis/src/qcmaquis`, and confirmed
against `219698`'s scratch, which had not yet been cleaned.

**[cluster]** The evidence is preserved in
`Implementation_data/CopperOx/analysis/dmrg_evidence_219698/` — the QCMaquis log
(31 kB) and `sweep_energies.csv` — because scratch is cleaned and this is the
only m = 512 run whose trace survived.

### The check

`dmrg/framework/dmrg/sim/interface_sim.h:487`:

```cpp
bool checkEnergyConvergence(double convergenceThreshold) {
  auto emin    = *std::min_element(energies_.begin(), energies_.end()-1);
  auto eminNew = *std::min_element(energies_.begin(), energies_.end());
  auto eDiff   = std::abs(emin - eminNew);
  return eDiff < convergenceThreshold;
}
```

`energies_` holds the initial-MPS energy plus one entry per sweep. So `eDiff` is
**how much the last sweep improved the running minimum**, not |E(n) − E(n−1)|.
When a sweep fails to beat the best so far, `eminNew == emin` and **eDiff is
exactly 0**, which is below any positive threshold.

**The run therefore stops on the first sweep that does not improve, and
`conv_thresh` is irrelevant in that branch.** With `measure_each = 1` (default)
the first check happens at sweep index 1, so a run can exit after two sweeps.

### What goes wrong at m = 512

Per-sweep energies for `219698`, from
`results_state.0.h5:/spectrum/iteration/<n>/results/Energy/mean/value`:

| sweep | energy |
|---|---|
| 0 | **-3455.42423238** |
| 1 | -3455.03208413 |

The `.QCMaquis.log` shows sweep 1 in detail: at microiteration 8 the energy falls
to **≈ -3989 Ha**, some 530 Ha below the true ground state — the MPS has left the
correct particle-number/symmetry sector. It stays there for most of the sweep,
then recovers to -3455.032, worse than it started.

Two defaults make m = 512 the case that breaks:

* `sweep_bond_dimensions` is unset, so `get_Mmax` (`optimize.h:177`) returns
  `max_bond_dimension` **from sweep 0** — there is no gradual growth, the MPS has
  all 512 states immediately;
* `ngrowsweeps = 2`, so sweeps 0 and 1 run at `alpha_initial = 1e-2`, the maximum
  noise (`GenericSweepSimulation.h:241`). The log prints `Noise parameter: 0.01`
  on both.

Full variational freedom plus 1 % noise plus a random start lets the state wander
out of the physical sector. At m = 50/128 the same noise applies but the MPS has
far less room, so the sweeps improve monotonically past the grow phase into
`alpha_main = 1e-4` (sweeps 2–6) and `alpha_final = 1e-8` (sweep 7+).

### And the reported energy is the last, not the best

OpenMolcas prints -3455.03208413, which is sweep 1 exactly. Sweep 0's better
-3455.42423238 is discarded. So the run reports precisely the energy that caused
it to stop. Note sweep 0 at m = 512 was **better** than the m = 50 result
(-3455.42257) — the run was on track until sweep 1 destroyed it.

### The fix

Not the tolerance — no value helps when the failing branch compares against
exactly 0. Instead:

* **ramp the bond dimension**: set `sweep_bond_dimensions` (e.g.
  `50, 100, 200, 512, 512, …`) so the state is well formed before it gets full
  freedom;
* **and/or lower `alpha_initial`** from its 1e-2 default.

**2026-11-30: the ramp cannot be passed this way.** OpenMolcas reads DMRGSettings lines with a
list-directed Fortran read (`src/rasscf/qcmaquis_rdinp.F90`), which stops at the first comma, so
`sweep_bond_dimensions = 64,128,256,512` reaches QCMaquis as `64`. The `28e32o_56oDS` final step
ran at m = 64 throughout because of this ([`02_copperox_runs.md`](02_copperox_runs.md)). To ramp,
chain several `&DMRGSCF` steps of growing `max_bond_dimension` instead. QCMaquis restarts from the
checkpoint and continues the sweep count (array `243696`).

### Correction: the m = 512 runs are *not* reproducible

§9 claimed the failure was deterministic and that re-running was pointless. That
does not survive this reading. `218594` (1e-4) and `218596` (1e-8) share seed 42
and every other setting, so they should follow one trajectory and stop at the
same sweep — under the real rule both thresholds stop on eDiff = 0. They stopped
at sweeps 2 and 1. So there is genuine run-to-run non-determinism (threaded
floating-point reduction is the likely source), amplified by a state that is
wandering at sweep 1. What §9 does establish is that m = 512 fails in **both**
active spaces, which is about robustness, not repeatability.


---

## 11. Bigger reference space, better active space — three points, no turnover

**2026-09-02, job `219703`** (`_XLAS`, a fourth reference space: **(30e,40o)**,
`Inactive = 4 4 2 2 4 3 1 1`, `Ras2 = 10 0 10 0 10 0 10 0`), at m = 50 only.

The pattern §8 opened now has three points and keeps going: 23o → 29o → 40o
closes 37 % → 56 % → **72 %** of the CASCI→CASSCF gap. Current numbers are in
`analysis/qicas_report.csv` and `analysis/qicas_vs_bonddim.png`.

Two things about it are structural, not just a better number:

**The variational bound is respected — the first time for a larger reference
here.** The 40-orbital space strictly contains the 29-orbital one, so its DMRG-CI
must sit no higher, and it does — at a fifth of the bond dimension. Contrast §7:
the 63-orbital reference sat ≥ 8.14 eV *above* a space it contained, which is how
it was caught. `qicas_report.py` runs this check automatically (`nested-space
check`); it is the single most useful cross-run test in the suite, so **always
run the report over the whole folder, not one run at a time.**

**QICAS is selecting a different subspace, not rotating inside the same one.**
From `compare_activeMOs.py` on the QICAS CASCI orbitals
(`analysis/qicas_space_vs_reference.png`), as |det S| over the 8 active MOs:

* 23o and 29o pick **almost the same space** (0.976) yet differ by ~0.5 eV. An
  8-orbital space at |det S| = 0.976 is ~0.3 % per orbital, so **small rotations
  move the CASCI energy a lot**. Never read |det S| ≈ 1 as "nothing changed".
* The 40o space is the one that moved (~0.70 against the others) — and it moved
  **towards the CASSCF orbitals** (0.609, against ~0.33 for the other two). The
  better answer looks more like what orbital optimisation would have chosen.

### FQI and captured entropy point the wrong way across spaces

Both get monotonically **worse** as the answer gets **better** (23o → 29o → 40o).
Not a paradox: FQI sums the entanglement left outside the CAS over the reference
orbitals, and a bigger reference has more to leave out (15, 21, 32 orbitals). The
sums are over different sets. **Within** one space FQI still ranks runs correctly
(§3, §9); **across** spaces only the energy does. This is the easiest way to
mis-rank a batch — the cost function looks like a quality metric and is not one.

### Caveats

* **Answered 2026-09-02**: the m = 32 point (`219747`, 24 sweeps) gives a QICAS
  CASCI a shade *better* than m = 50, on a reference 0.36 eV worse. So the
  40-orbital result is not an artefact of one bond dimension, and §12's
  decoupling holds in this space too — now seen in all three.
* **Zero active orbitals in b3u, b2g and au by construction**, as in the
  29-orbital space (§8 caveat 1). Both spaces therefore *assume* the answer to
  "is the entanglement confined to ag/b2u/b1u/b3g" rather than testing it. The
  23-orbital reference remains the only run that could have put entanglement in
  b3u/b2g and did not.
* One point is not a curve. `_XLAS` at m = 128 is the cheap next test.
  **Run 2026-09-04 as `219702` (101 sweeps): +0.756 eV, i.e. the 40-orbital
  answer was already at its m limit at m = 50.** The series now runs m = 4…128
  and is flat from m = 8 on (§15).

> **Superseded in part 2026-09-04 by §14.** A fourth space, (30e,56o), closes
> 85 % of the gap, so "three points, no turnover" is now four. The two structural
> claims above still hold and get stronger: the bound is respected, and the
> selected active space keeps moving towards the CASSCF one (|det S| 0.90).
> The claim that FQI still ranks runs *within* a space does **not** survive —
> see §16.

---

## 12. The QICAS answer decouples from the reference energy

**2026-09-02, jobs `219704`** (29-orbital, m = 256, 24 sweeps) **and `219745`**
(29-orbital, m = 32, 53 sweeps).

Across m = 32 → 256 in the 29-orbital space — an 8× range, all well swept:

* the **reference energy moves by ~1.0 eV** and keeps improving with m, exactly
  as a variational method should;
* the **QICAS CASCI moves by 0.02 eV**, and not monotonically — m = 128 is the
  best of the four, m = 256 slightly worse.

Against the ~0.5 eV that changing the reference *space* buys (§11), the whole
m-dependence of the answer is noise.

**What this changes.** The open blocker in [`04_strategy.md`](04_strategy.md) was
"m = 128 might not be converged, so the 29-orbital result may not be real". It is
real. More usefully, the general rule: **an unconverged reference energy is not
by itself a reason to distrust the active space QICAS derives from it.** The two
converge at very different rates in m. Judge a reference by its sweep count and
its variational ordering (both in `qicas_report.py`), not by how far its energy
still has to fall.

This takes the m = 512 breakage (§9, §10) off the critical path. It is still a
real bug and the fix in §10 still stands, but nothing waits on it.

**The cheap protocol that follows: push the reference space, not the bond
dimension.** m = 50 in 40 orbitals costs less wall time than m = 256 in 29 and is
worth ~0.4 eV more. Watch for this to break — if a larger space ever *does* need
a large m to behave, that is a finding.

> **It broke, 2026-09-04 — see §15.** The 56-orbital reference needs m ≥ 128:
> below that its energy is ~15 eV out and the QICAS answer degrades with it. The
> decoupling holds only while the reference is roughly right, and the m that
> buys that grows with the reference space.

### The m = 512 collapse now has a third victim, and it reached it through a mislabel

`219705` is named `m256_XLAS` and its log says `max_bond_dimension = 512`. It
stopped after 2 sweeps and its reference landed **13.5 eV above the m = 50 run in
the same space** — the §9/§10 pathology, now in the 40-orbital reference too. So
the collapse is not a property of one reference space; it follows m = 512 into
every space tried so far (23o, 29o, 40o).

Two things to take from it. First, the fix in §10 is still the fix and is still
unapplied. Second, **the failure arrived disguised as a different run**: had the
plots labelled points from directory names, this would have been recorded as a
converged m = 256 point at +13.5 eV and poisoned the m-trend of §12. The
label-from-the-log rule earned its keep here.



---

## 13. QICAS costs 1-2 orders of magnitude more than the CASSCF it replaces, and it is all DMRG

> **Range widened 2026-09-04**: the largest reference now costs **4569-7957×**
> the CASSCF, and the DMRG share falls to 80 % when the QICAS minimiser runs for
> hundreds of iterations (§18). Everything below still holds.

**2026-09-02**, from `analysis/qicas_timings.png` — wall times per workflow step,
across every surviving run.

Three things, and the third is the one to watch:

**The reference DMRG-CI is 97-99.9 % of the cost.** QICAS itself runs in 1-15 s
and the post-QICAS RASSCF steps in 1-17 s, against minutes to an hour of DMRG.
So *the cost of a QICAS run is the cost of its reference*, and the only lever on
it is the reference space and m. Nothing is to be gained optimising the QICAS
step.

**The two QICAS routes cost the same.** `DMRG+QICAS+CASSCF` exceeds
`DMRG+QICAS+CASCI` by the final RASSCF alone — seconds. Combined with §5 (the
post-QICAS CASSCF always relaxes back to the plain CASSCF energy), the
orbital-optimised route is nearly free to run and tells you nothing. Run it as a
consistency check, not as a result.

**Against the plain (8e,8o) CASSCF, QICAS is 18-364x more expensive** — and §11
says it still does not reach it. On *this* system CASSCF is cheap and QICAS is a
bad trade; the method is for systems where CASSCF is not an option. Worth stating
plainly because the cost gap grows with exactly the thing that makes QICAS better
(a larger reference space), so it will not improve on its own.

### Cost is not a proxy for quality — the broken runs are the cheap ones

The m = 512 runs are among the **fastest** in the set, because they stopped after
one sweep (§9). A run finishing early is the failure mode, not a saving. Always
read a timing next to `dmrg_sweeps` in `analysis/qicas_report.csv`.

### The baseline doubles as a node-speed normaliser

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

**[cluster]** The baseline CASSCF is the identical calculation in every run and still takes
7-19 s, tracking the `scf` and `seward` times in the same run. That is node
speed, a ~2.4x spread between batches. **Absolute wall times are therefore not
comparable across batches; the ratio to that run's own baseline is.** The plot
prints the ratio in the right margin for this reason.


---

## 14. The 56-orbital reference closes 85 % of the gap, and it is the first reference that is a real yardstick

**2026-09-04, jobs `220022`-`220027`** (`_XXLAS`, a fifth reference space:
**(30e,56o)**, `Inactive = 4 4 2 2 4 3 1 1`, `Ras2 = 14 0 14 0 14 0 14 0`). The
trend of §8 and §11 has four points and still has not turned over:

| reference | QICAS CASCI | of the CASCI→CASSCF gap | reference DMRG-CI |
|---|---|---|---|
| 23o | +1.655 eV | 37 % | +1.13 eV |
| 29o | +1.167 eV | 56 % | +0.05 eV |
| 40o | +0.756 eV | 71 % | −0.73 eV |
| **56o** | **+0.383 eV** | **85 %** | **−3.27 eV** |

(all at m = 128, the one bond dimension every space has; each space's own best
run differs by ≤ 0.03 eV — 40o is +0.726 at m = 32. Live numbers in
`analysis/qicas_report.csv`.)

Two things are new in kind, not just in size.

**The reference is now well below the target CASSCF.** At −3.267 eV
(−3455.57770 Ha, m = 128, 58 sweeps) the 56-orbital DMRG-CI is no longer the
"poor yardstick" of §5 — it is a CI-only calculation on unrelaxed SCF orbitals
that nonetheless beats the orbital-optimised (8e,8o) CASSCF by 3.3 eV. It is
still not a variational bound on anything orbital-optimised, but it is the first
reference in the project that is obviously the better wave function.

**It respects its own bound and is converged in m.** 56o strictly contains 40o,
and at m = 128 and m = 256 it sits below the best 40-orbital reference, as it
must. The two differ by 0.42 eV in the reference and **0.02 eV in the answer**
(+0.383 vs +0.402 eV) — so the 56-orbital result is at its own m limit, and
§12's decoupling holds here too *once m is large enough* (§15).

**What it costs.** 7 h 36 m at m = 128 and 13 h 15 m at m = 256, against a 6 s
CASSCF: **4569× and 7957× the calculation it is replacing** (§13). The trend in
quality and the trend in cost are the same trend.

### And the active space it picks is converging on the CASSCF one

`compare_activeMOs.py` over the four m = 128 QICAS CASCI orbital sets and the two
baselines (`analysis/qicas_space_vs_reference.csv`), as |det S| over the 8 active
MOs:

| QICAS space from | vs CASSCF orbitals | vs SCF-ordered CASCI orbitals |
|---|---|---|
| 23o reference | 0.324 | 0.505 |
| 29o reference | 0.333 | 0.470 |
| 40o reference | 0.600 | 0.335 |
| **56o reference** | **0.900** | 0.171 |

This is the cleanest statement of what QICAS is doing that the project has: as
the reference grows, the active space it selects moves **monotonically towards
the one full orbital optimisation would have found**, and away from the naive
SCF-ordered choice — in exactly the order of the energies above. §11 saw the
first step of this (40o moving to 0.609 against ~0.33); with 56o it is a trend,
not a data point. It also explains why the energy keeps improving without the
window ever changing: same eight slots, progressively better orbitals in them.

### The caveats are the same two as before, and one is now sharper

* **Still zero active orbitals in b3u, b1g, b2g and au** by construction. Four
  reference spaces in a row now *assume* the entanglement is confined to
  ag/b2u/b1u/b3g; the 23-orbital reference remains the only run that could have
  contradicted it and did not (§8 caveat 1, §11).
* **FQI and captured entropy keep pointing the wrong way**: 0.770 and 85.2 % for
  the best run in the project, against 0.185 and 96.0 % for a 29-orbital run
  0.8 eV worse. §11 said "within one space FQI still ranks runs correctly" —
  §16 shows that is not true across m either.


---

## 15. The decoupling of §12 has a floor: the bond dimension a reference needs grows with the reference

**2026-09-04**, from the low-m series `219768`/`219769`/`220021` (40o, m = 4, 8,
16) and the 56-orbital batch.

§12 established that the QICAS active space stops moving with m long before the
reference energy does. That is still true, and the 40-orbital series pushes it
further than expected:

| 40o reference | m = 4 | m = 8 | m = 16 | m = 32 | m = 50 | m = 128 |
|---|---|---|---|---|---|---|
| reference DMRG-CI | +14.09 eV | +1.39 | +0.71 | −0.00 | −0.36 | −0.73 |
| QICAS CASCI | +7.89 eV | **+0.815** | **+0.784** | **+0.726** | **+0.741** | **+0.756** |

From m = 8 to m = 128 the reference improves by 2.1 eV and the answer moves by
0.06 eV — and **m = 8 already beats every 29-orbital run** (+0.815 vs +1.167),
although its reference sits 1.5 eV *above* the 29-orbital one. A worse reference
in a better space is worth more than a better reference in a worse space. That is
the strongest form of "the space is the only knob that matters" seen so far.

But it collapses at both ends of the size scale:

| 56o reference | m = 16 | m = 32 | m = 128 | m = 256 |
|---|---|---|---|---|
| reference DMRG-CI | +15.27 eV | +14.28 | −3.27 | −3.69 |
| QICAS CASCI | +3.07 eV | +2.03 | +0.383 | +0.402 |

Here the answer tracks the reference all the way down, and m = 16 is *worse than
doing nothing* (+3.07 eV against the +2.628 eV CASCI baseline). The same happens
at 40o/m = 4 (+7.89 eV).

> **Corrected 2026-09-10 (§23).** The 56o m = 16 and m = 32 points above are not
> a floor, they are **stuck** runs: each sits ~14.5 eV above the 40-orbital
> reference *at the same m*, which an m-state MPS of the larger space can always
> reproduce. A second m = 16 run, `220912`, lands at −0.18 eV with an answer of
> +0.424 eV, and m = 50 (`220392`) and m = 64 (`220892`) are sound as well. The
> rule below overstates how fast the floor grows; what survives is that one
> low-m run can get stuck, so check it at matched m before reading a floor
> into it.

**The rule.** The decoupling holds while the reference is *roughly* right — say
within ~2 eV of its own converged value. Beyond that the RDMs are garbage and the
active space follows. The m that buys "roughly right" grows steeply with the
reference: m = 8 suffices in 40 orbitals, while in 56 the last failure is m = 32
and the first success m = 128 — everything between them is untested, so treat
m = 128 as the cheapest *known*-good point there, not as the floor.
**Do not carry a cheap-m protocol into a larger space** — §12's "push the space,
not the bond dimension" needs "and re-establish the m floor each time you do".


---

## 16. Sweep count is not a convergence test — the variational check is

**2026-09-04.** `MIN_SWEEPS` was doing more work than it can bear. The
56-orbital m = 16 run swept **63 times** and came out **16.00 eV above** the
40-orbital reference it contains; m = 32 swept 27 times and is 15.01 eV out. Both
would have been drawn as trustworthy points by any sweep-count rule, and both are
worthless.

The test that catches them is variational and needs no threshold:

* a reference must not sit above one taken in a space it **contains**
  (`qicas_report.py`'s `nested-space check`, findings §7, §11);
* a reference must not sit above one at a **smaller m in the same space**
  (`cross_run_checks`, finding §3).

> **Tightened 2026-09-10 (§23):** the first bound is now taken against a
> contained space at the **same or a smaller m** only. The 16.00 / 15.01 eV above
> were measured against the 40-orbital m = 128 reference; at matched m the two
> runs are 14.56 and 14.28 eV out and still fail.

Every broken run in the set fails one of the two, including the ones the sweep
count already caught. `plot_qicas_energies.py` and `plot_qicas_vs_bonddim.py` now
draw a point hollow when *either* fires, which is why the scale of those plots is
usable again ([`05_tooling.md`](05_tooling.md)).

**The same correction applies to FQI.** §11 said FQI is not comparable across
reference spaces but still ranks runs within one. Across bond dimensions it does
not:

| 40o reference | m = 8 | m = 32 | m = 128 |
|---|---|---|---|
| final FQI | **0.073** | 0.287 | 0.425 |
| entropy captured | **98.5 %** | 93.9 % | 91.4 % |
| QICAS CASCI | +0.815 eV | **+0.726** | +0.756 |

A coarse MPS is less entangled overall, so less entanglement is left outside the
CAS and FQI looks excellent. The lowest FQI in the entire project belongs to a
run that is not the best answer in its own space. **FQI compares runs that share
a reference space *and* a bond dimension. Nothing else.**


---

## 17. What the two mislabelled `_XXLAS` runs actually were

Both were input-copy accidents ("naming is not evidence" in
[`02_copperox_runs.md`](02_copperox_runs.md)), and both turned out to measure
something the project had not measured.

### `220024` was an accidental repeat of `219703` — so it pins the run-to-run noise

**[cluster]** It was named `m50_XXLAS` and ran `Ras2 = 10 0 10 0 10 0 10 0`, i.e. the
40-orbital space at m = 50: the same calculation as `219703`, on a different
node, 25 sweeps against 28.

> **Deleted from disk 2026-09-04**, shortly after this was written. The table
> below is the only record of it; it cannot be regenerated.

| | `219703` | `220024` | difference |
|---|---|---|---|
| reference DMRG-CI | −3455.47102 Ha | −3455.47076 Ha | **0.007 eV** |
| QICAS CASCI | −3455.43039 Ha | −3455.43038 Ha | **0.0004 eV** |
| final FQI | 0.3438 | 0.3420 | 0.5 % |

So the non-determinism §10 inferred from the m = 512 runs is real but tiny where
the state is well formed: **7 meV on the reference, 0.4 meV on the answer.** Two
consequences. Differences below ~0.01 eV between runs are noise, so the
0.02 eV spread over m in §12 and §14 is barely above it. And the wild
irreproducibility of the m = 512 runs is not a property of the code but of a
state that is wandering out of its symmetry sector (§10).

### Correction: the noise is 7 meV only when the sweep count differs

The `219703`/`220024` pair above swept **25 times against 28**. Two further
accidental repeats, both in the 40-orbital space, swept the *same* number of
times — and they agree six orders of magnitude better:

| pair | m | sweeps | wall | reference DMRG-CI | QICAS CASCI |
|---|---|---|---|---|---|
| `220391` / `219769` | 16 | 50 / 50 | 1448 s / 1298 s | **1.2e-11 eV** | **3.7e-11 eV** |
| `220390` / `219768` | 8 | 20 / 20 | 950 s / 1060 s | **1.2e-11 eV** | **5.0e-11 eV** |

**[cluster]** These were genuinely separate Slurm jobs two days apart (2026-09-02 and -09-04)
with wall times differing by ±10 %, so the agreement is not a filing accident.
The wave functions differ a little more than the energies but still negligibly:
rotated RDMs at 1e-13, orbital entropies at 1e-12, `MO_VECTORS` at 3e-10 (m = 16)
and 3e-8 (m = 8). The AO integrals are bit-identical, as they must be.

**So the non-determinism is not in the DMRG arithmetic — it is in where the sweep
loop stops.** Same reference space, same m, same sweep count → the run lands on
the same fixed point and the difference is double-precision round-off. Different
sweep count → up to the ~7 meV `220024` showed. The arithmetic itself is merely
not bit-reproducible (parallel reduction order), which costs 1e-11 eV.

The practical rule replaces the one above, which was too permissive:

* comparing runs that swept the **same** number of times — anything above
  ~1e-10 eV is a real effect;
* comparing runs that swept **different** numbers of times — treat differences
  below ~0.01 eV as noise.

That matters for §12 and §14: the 0.02 eV spread over m that this finding
originally called "barely above noise" is, for same-sweep comparisons,
comfortably real.

> **The evidence was deleted 2026-09-07.** The duplicates were collapsed to one
> run per bond dimension — `219768` and `219769` went, `220390` and `220391`
> stayed (they carry the `QCMaquis.log` the older pair never had). The table
> above is the only record, exactly as for `220024`.

### `220027` is the §1 failure mode again, in a sixth space nobody meant to define

Its DMRG block reads `Inactive = 4 4 2 2 3 3 1 1` — one fewer inactive b1u
orbital than every other `_XXLAS` run — so the reference is **(32e,56o)**, not
(30e,56o): one orbital moved out of the frozen core and into the DMRG active
space. It is therefore *not* the m = 8 point of the 56-orbital series, and the
series has no m = 8 point.

At m = 8 in 56 orbitals it produced the worst numbers in the project: reference
**+92.99 eV** above the 40-orbital space it contains, 3.6 % of the entropy
captured, four entangled orbitals stranded outside the CAS, and the `NINACTOR`
warning of §1 — the target space silently becoming **(10e,8o)**. Everything §1,
§2 and §7 describe, in one run, downstream of a reference 93 eV out.

**Its post-QICAS energies are therefore not on the same axis as anyone else's**,
including its `SU2_qicas_casSCF` at +0.665 eV vs the plain CASSCF. That file is a
**(10e,8o)** CASSCF (`NACTEL = 10`, 31 inactive), not an (8e,8o) one, so the
+0.665 eV is a *different wave function*, not the same CASSCF converging to a
different minimum.

> **Correction, 2026-09-04.** This section first read that as the first breach of
> the "`SU2_qicas_casSCF` always lands exactly on the plain CASSCF" regularity
> (§5), and concluded that a bad starting guess can trap the CASSCF in a higher
> solution. Checking `MO_TYPEINDICES` in the file shows that is wrong — the
> active space changed, which is §1, not a new phenomenon. **§5 stands
> unqualified**: in every run whose CAS actually came out (8e,8o), the post-QICAS
> CASSCF reproduces the plain CASSCF exactly. The lesson is the older one:
> *always check the active space of a post-QICAS file before comparing its
> energy*, which is why `plot_qicas_energies.py` now draws such a point as an
> `X` and labels the space it actually used.

The still-open action from this is §1's: **pin `Nactel` / `Inactive` / `Ras2` in
the two post-QICAS `&RASSCF` blocks**, so a redefinition is an error rather than
a silent one.


---

## 18. The QICAS minimiser is no longer free

§13 measured the QICAS step at 1-15 s and concluded the reference DMRG-CI is
97-99.9 % of the cost. With the 56-orbital reference that is no longer true:

| run | reference | QICAS step | iterations | DMRG share |
|---|---|---|---|---|
| `219596` | 29o, m = 128 | 1 s | 32 | 99.7 % |
| `219703` | 40o, m = 50 | 15 s | 105 | 99.1 % |
| `220023` | 56o, m = 128 | 191 s | 234 | 99.3 % |
| `220025` | 56o, m = 32 | 496 s | 662 | 88.7 % |
| `220026` | 56o, m = 16 | **708 s** | **1000 (capped)** | **84.6 %** |
| `220027` | 56o, m = 8 | 495 s | 744 | **80.5 %** |

The minimiser cost scales with the reference size and, worse, with how badly the
reference is converged: the runs that need the most iterations are the ones whose
RDMs are broken, and `220026` hit what looks like a 1000-iteration cap without
meeting either convergence criterion (max|grad| 3.4e-5, 34× the threshold).

**It does not change the conclusion of §13** — the DMRG is still ≥ 80 % of every
run, and optimising the QICAS step would buy at most 20 % on the runs that should
not have been run at all. But "QICAS itself is free" is now a statement about
small references only, and the info box in `qicas_entropy_assignment.png` still
prints only the DMRG time on that assumption.


---

## 19. The geometry scan: with a good enough reference, QICAS holds its gain along the whole coordinate

The first runs away from `F00`. Two scans now exist, both at m = 128, tol 1e-8,
both walking `F00`…`F100` in 20 % steps. Fraction of the CASCI→CASSCF gap that
QICAS closes at each point:

| reference | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|
| 23o | 37.0 % | 39.6 % | 40.1 % | 34.9 % | 31.0 % | 28.1 %* |
| 29o | 55.6 % | 55.9 % | — | 53.8 % | 55.0 % | 75.9 %* |

\* the `F100` baseline has collapsed (§20); both numbers in that column are
measured against a bad zero and are not to be quoted.

**With the 23-orbital reference the gain decays along the path** — 40 % at `F40`
down to 31 % at `F80`. It is tempting to read that as QICAS working less well on
the peroxo side. It is not: **with the 29-orbital reference the closure is flat
at 54-56 % across every usable point.** The decay is a property of the 23-orbital
reference running out of road as the electronic structure changes, not of the
method.

This is §11 restated along a second axis. There, a bigger reference bought a
better answer *at one geometry*; here it buys **stability of that answer across
geometries**, which is the property a method needs before it can be used to
compute a reaction profile. A reference that is merely adequate at `F00` is not
adequate at `F80`, and nothing at `F00` alone would have revealed that.

### The profile is reproduced far better than the absolute energy

Reading the lower panel of `qicas_energies_scan_23o.png`: against its own `F00`
value, the QICAS CASCI tracks the reference DMRG-CI to **within 0.06 eV at every
geometry** (−0.393/−0.366/+1.019/+1.928 vs −0.396/−0.373/+0.960/+1.880), while
sitting 1-3 eV above it in absolute terms. The error QICAS carries is therefore
largely a *constant offset*, which cancels in a relative energy.

That is why the scan figure has two panels. The reference DMRG-CI lives in its
own 23- or 29-orbital space, so its distance from the (8e,8o) CASSCF is not a
variational statement — but a difference between two geometries *within that one
space* is a real relative energy, and only the profile panel can show it.

### The plain CASSCF gets the shape of the curve wrong

Also in the lower panel: the CASSCF profile bottoms out at `F60` (−0.76 eV vs
`F00`) and only turns up afterwards, while CASCI, QICAS CASCI and the reference
DMRG-CI have all turned upward by `F60` (+0.19 to +0.61 eV). The three correlated
curves agree with each other and disagree with CASSCF. Whatever else is true, the
(8e,8o) CASSCF is not a usable description of this isomerisation.


---

## 20. A converged CASSCF can be the wrong wave function: the `F100` baseline collapsed

At `F100` the QICAS-orbital CASSCF comes out **0.93 eV below** the plain CASSCF.
Both converged cleanly (49 and 50 iterations, `_RC_ALL_IS_WELL_`), both are
(8e,8o), same symmetry, same root. They are two different solutions, and the
overlap of their active spaces says how different:

| |det S| plain vs QICAS | F00 | F20 | F40 | F80 | **F100** |
|---|---|---|---|---|---|---|
| | 1.000 | 1.000 | 1.000 | 1.000 | **0.000** |

At every other geometry QICAS selects *the same eight orbitals* the plain CASSCF
converges to (it only reorders the last irrep pair, which is why the energies
agree to 1e-6). At `F100` the two spaces are **orthogonal**.

The natural occupations say which one broke:

```
F100  plain CASSCF   1.994 0.006 | 1.368 0.007 | 1.994 0.006 | 1.990 0.636
F100  QICAS CASSCF   1.939 0.003 | 1.274 0.063 | 1.989 0.021 | 0.733 1.979
F80   QICAS = plain  1.891 0.003 | 1.236 0.116 | 1.988 0.023 | 0.771 1.972
```

Six of the plain CASSCF's eight active orbitals are pinned at 0 or 2. It has
rotated the correlated orbitals *out* of the active space and filled it with
closed and virtual ones — an (8e,8o) label on the work of a (2e,2o). The QICAS
solution keeps all four pairs fractional and is the smooth continuation of `F80`.

Since both are (8e,8o) CASSCF wave functions of the same Hamiltonian, the lower
one is simply the better variational solution: **QICAS rescued the `F100` point.**
The cause is the SCF guess being poor at the peroxo end, where the orbitals QICAS
wants are not the highest-occupied ones.

### Why this needed a new check

Nothing upstream rejects it. The run finishes, the rc is clean, the sweep count
is fine, and the variational checks of §16 only compare *references* — this is a
broken **baseline**, the zero every other energy in that column is measured
against. `qicas_report.py` now flags it: `cas_collapsed()` fires when more than
half the active orbitals are within `OCCUPATION_INERT = 0.02` of 0 or 2. Across
all 34 runs it fires exactly once. The scan plots shade that geometry's column.

**Open action:** re-run the `F100` CASSCF from the QICAS orbitals. Until then the
whole `F100` column of both scans is offset by roughly +0.93 eV and `F80` is the
last trustworthy point.


---

## 21. `F60` was a broken geometry file, not chemistry

**[cluster]** `220567` and `220590` both died at `F60` with `_RC_INPUT_ERROR_` and a CAS the log
reported as (8e,4o). The cause was **not** the missing dot in
`template_files/geoms/Cu2O2_F60xyz` (that was real, and fixed, but it is a second
defect). The file's coordinates were wrong:

```
Cu 0.00 0.00 0.00      Cu-Cu = 3.280   correct
Cu 0.00 0.00 3.28      O-O   = 1.760   correct
O  0.00  0.88 1.44     <-- Cu midpoint is 1.640, not 1.440
O  0.00 -0.88 1.44
```

Both **distances are exactly right** for f = 0.6 (Cu–Cu = 2.80 + 0.80f,
O–O = 2.30 − 0.90f). The single defect is the oxygen *z*: 1.44 where 1.64 was
meant. That 0.20 Å offset puts the O pair off the Cu–Cu midpoint, so the Cu and O
centroids no longer coincide — no inversion centre, no σ through the oxygens.
What survives is C2 along *z* plus σ(xz) and σ(yz): **C2v**. The inputs use
`group = full`, so OpenMolcas believed the file and built 4 irreps instead of 8.

**Every point of this coordinate is D2h**, verified numerically for all six files.
The Cu2O2 core is a planar rhombus with the two pairs on perpendicular axes;
interpolating the diagonals preserves all three C2 axes, all three mirror planes
and the inversion centre. C2v was never the common symmetry of the scan — it was
one typo.

**[cluster]** Corrected 2026-09-07 in `prep_dir/` and `template_files/geoms/` (which also got
its extension back). `220595` (23o) and `220594` (29o) then ran clean D2h and
completed both scans.

### The generalisable lesson

The geometry is the one input no check in the pipeline was validating. A run can
be `_RC_ALL_IS_WELL_`, converge, and describe a different molecule. `group = full`
makes the xyz file load-bearing for the irrep layout, and therefore for what
`Ras2 = 2 0 2 0 2 0 2 0` even means. `sort_results.sh` catches the consequence
(it refuses to file a run whose CAS it cannot read as the target) but not the
cause.


---

## 22. The 80-orbital reference closes 91 % of the gap — and a broken reference stops showing up in the answer

**2026-09-08, jobs `220677`/`220678`/`220679`** — a **sixth reference space**,
**(32e,80o)**, `Inactive = 4 4 2 2 3 3 1 1`, `Ras2 = 20 0 20 0 20 0 20 0`, run at
m = 16, 32 and 64. Tag: `_80orbs`, and for once the names are honest — m and the
space were read back from `parameters/max_bond_dimension` and the log and both
match. Geometry `F00`, D2h, all three `_RC_ALL_IS_WELL_`.

The trend of §8, §11 and §14 now has five points and **still has not turned
over**:

| reference | QICAS CASCI | of the CASCI→CASSCF gap | reference DMRG-CI |
|---|---|---|---|
| 23o | +1.655 eV | 37 % | +1.13 eV |
| 29o | +1.167 eV | 56 % | +0.05 eV |
| 40o | +0.756 eV | 71 % | −0.73 eV |
| 56o | +0.383 eV | 85 % | −3.27 eV |
| **80o** | **+0.240 eV** | **91 %** | **−4.56 eV** |

(80o at its best *trusted* m = 64; the others at m = 128. Live numbers in
`analysis/qicas_report.csv`.)

### The m-series, and why m = 64 is the one to quote

> **Corrected 2026-09-10 (§23).** The "fails" verdicts below compare m = 16 and
> m = 32 against the 56-orbital **m = 256** reference. At matched m — the binding
> bound is the 56-orbital m = 16 run `220912`, since 56o m = 32 is itself stuck —
> both pass and are now drawn solid. So "a broken reference stops showing up in
> the answer" is not what this series shows: the references are short of m
> convergence, not broken, and the stable answer is §12's decoupling. m = 128
> (`220680`) has since run and is not yet written up here.

| 80o reference | m = 16 | m = 32 | m = 64 |
|---|---|---|---|
| sweeps | 17 | 81 | 14 |
| reference DMRG-CI | −0.556 eV | −2.479 | **−4.561** |
| QICAS CASCI | +0.365 eV | +0.289 | **+0.240** |
| nested bound vs 56o | **fails** by 3.13 eV | **fails** by 1.21 eV | **passes** |

Monotone in m in both rows. The first two points sit *above* the 56-orbital
m = 256 reference, a space they contain, so by §16 they are not converged and
their RDMs are not trustworthy — `plot_qicas_vs_bonddim.py` draws them hollow.
m = 64 is the first 80-orbital reference to clear its own bound, and it is also
the best answer in the entire project.

**What is new is how quiet the failure is.** In every earlier space a badly
unconverged reference announced itself in the answer: at 56 orbitals the broken
points were +34, +3.07 and +2.03 eV, the last two *worse than doing nothing*
against the +2.628 eV CASCI baseline, and only at m = 50 did the answer drop to
+0.329 and flatten. Here all three answers are within **0.13 eV** of each other
and all three are better than anything the 56-orbital space produced — while two
of the three references are 1–3 eV outside their own variational bound. A run
that is not to be trusted now looks like the best result in the project.

So §15's decoupling is *back* at 80 orbitals: the answer is nearly converged in m
long before the reference is. That is the opposite of what §15's "the m floor
grows with the reference" predicted, and it is the first evidence against
extrapolating that rule to a new space.

**Do not read this as "m = 16 is good enough here."** It is a hollow point. What
it says is that the *quality of the answer* is no longer a reliable symptom of a
broken reference in this space, which makes the nested-space check the only thing
standing between the project and a wrong number. §16 with sharper teeth.

### The reference is not converged in m and the answer probably is not either

The reference energy is still falling steeply — **−0.556 → −2.479 → −4.561 eV** —
with no sign of flattening, and m = 64 stopped after only **14 sweeps**. Every
other space in the project had a reference that had visibly levelled off by the
m being quoted (56o moved 0.42 eV between m = 128 and m = 256; 80o moves 2.08 eV
between m = 32 and m = 64). **+0.240 eV is an upper bound on what this space can
do, not its converged value.** An m = 128 point is the obvious next run and it
would also settle whether m = 16 and m = 32 become trustworthy against a better
80-orbital reference rather than against the 56-orbital one.

### The active space is now 95 % the CASSCF one

`compare_activeMOs.py` over the three new QICAS CASCI orbital sets plus the 40o
and 56o m = 128 ones and the CASSCF baseline
(`analysis/qicas_space_80orbs.csv/.png`), as |det S| over the 8 active MOs:

| QICAS space from | vs CASSCF orbitals |
|---|---|
| 40o reference | 0.600 |
| 56o reference | 0.900 |
| 80o, m = 16 | 0.813 |
| 80o, m = 32 | 0.942 |
| **80o, m = 64** | **0.951** |

The §14 series extends: **0.32 → 0.33 → 0.60 → 0.90 → 0.95**. Note the two hollow
points sit *below* their own space's trusted point and below 56o at m = 16 — the
overlap degrades with the broken reference exactly as the energy does, so |det S|
and the nested check agree. The eight slots have never changed; the orbitals in
them have marched all the way from "SCF-ordered guess" to "what full orbital
optimisation would have found".

### What it costs, and the one thing that cannot be quoted

Wall clock: **3 h 02 m** (m = 16), **7 h 59 m** (m = 32), **5 h 57 m** (m = 64).
m = 32 is the most expensive of the three because it swept **81** times against
m = 64's 14 — sweep count, not bond dimension, dominates the cost here.

**[cluster]** **No ×-baseline ratio exists for these runs.** Unlike every earlier batch, this
workflow **omits the plain CASSCF/CASCI steps entirely** — there are no
`no_qicas_casSCF`/`no_qicas_casCI` COPY lines in the logs, and only three RASSCF
blocks instead of four. The energies still work, because the archive lends them
`F00`'s shared baseline (§ `02_copperox_runs.md`), but `plot_qicas_timings.py`
skips all three by design: §13's ratio is defined against *that run's own*
baseline precisely because wall times are not comparable across nodes and
batches. Restore the two baseline steps in the next input if the cost trend
matters; they cost ~10 s.

### The caveat is now four spaces old

**Still zero active orbitals in b3u, b1g, b2g and au** — 29o, 40o, 56o and 80o
all share that blind spot by construction. Strategy item 0.1 asked for the next
space to be the one that *restores* those irreps and tests the assumption the
whole series rests on; this batch grew ag/b2u/b1u/b3g again instead. The 23-orbital reference remains the only run that could ever have
contradicted it. The trend is now very strong and rests on an untested premise.

### One trap this space walks straight into

`Inactive = 4 4 2 2 3 3 1 1` is **one fewer inactive b1u** than every `_XXLAS`
run — which is exactly the accidental pattern that made `220027` a space nobody
meant to define (§17, `02_copperox_runs.md`). Here it is deliberate and
consistent across all three runs, and it is *why* the space is (32**e**,80o)
rather than (30e,80o): un-freezing b1u #4 hands two more electrons to the active
space. Containment still holds — verified irrep by irrep, 80o's frozen set is a
subset of 56o's and its active set a superset (b1u 4–23 ⊃ 5–18) — so the
variational comparison against 56o is legitimate. But the "80" in the tag is the
orbital count only; **the electron count changed too**, and any future space
built by copying this `Inactive` line inherits that.


---

## 23. The nested-space bound is exact only at matched m — most of what it flagged was m convergence, not failure

**2026-09-10**, prompted by `220912` (56o, m = 16, 17 sweeps), which was drawn
hollow for sitting 0.56 eV above the 40-orbital **m = 128** reference.

**Why matched m.** Each smaller reference space is built on the same SCF orbitals
as the larger ones, and the orbitals it leaves out are doubly occupied or empty in
it — including the b1u orbital 80o un-freezes, which is doubly occupied in 56o.
Each is a one-state site and adds nothing to the bond dimension, so an m-state
MPS of the smaller space *is* an m-state MPS of the larger one. The best
larger-space energy at m therefore cannot lie above the best smaller-space
energy at m or below. This needs the shared orbitals to keep their relative order
in the larger chain, and here they do: every 40/56/80-orbital reference runs with
the identity `orbital_order` (Fiedler off, `props.h5` → `parameters`), i.e. irrep
blocks in index order. A per-run reordering would make the bound approximate.
Against a smaller space at a *larger* m there is no bound at all; the comparison
only says the run is short of m convergence.

So `untrusted()` (plots) and `nesting_check` (`qicas_report.py`) now compare a
reference only with contained spaces at the **same or a smaller m**. The
same-space "smaller m" rule (§3) and the sweep threshold are unchanged.

**What flipped at `F00`:**

| run | reference, m | before | now |
|---|---|---|---|
| `220912` | 56o, 16 | 0.56 eV above 40o m = 128 | solid |
| `220021` | 40o, 4 | 14.20 eV above 29o | solid (no contained run at m ≤ 4) |
| `220390` / `220391` / `219747` | 40o, 8 / 16 / 32 | 1.50 / 0.82 / 0.11 eV above 29o | solid |
| `220677` / `220678` | 80o, 16 / 32 | 3.13 / 1.21 eV above 56o m = 256 | solid |
| `220393` | 56o, 8 | hollow | **still hollow** — 47.35 eV above 40o m = 8 |
| `220026` | 56o, 16 | hollow | **still hollow** — 14.56 eV above 40o m = 16 |
| `220025` | 56o, 32 | hollow | **still hollow** — 14.28 eV above 40o m = 32, 14.46 eV above 56o m = 16 |

The 80o m = 16 geometry scan, whose six references were all out of bound, is now
entirely solid too: its only yardstick at those geometries was the 56-orbital
**m = 64** scan.

**What stays flagged is a different failure — stuck, not short.** The three runs
still hollow sit 14–47 eV above a smaller space *at their own m*, far beyond
anything m convergence explains, and one is contradicted by a sibling: `220026`
and `220912` are both 56o, m = 16, tolerance 1e-8, and `220912` lands **15.4 eV
lower**. Why `220026` got stuck is not established.

**Consequences for earlier findings:**

* **§15** — the growing m floor in 56 orbitals rested on `220026` and `220025`.
  With `220912` (answer +0.424 eV), `220392` (m = 50, +0.329) and `220892`
  (m = 64, +0.335), m = 16 already works there.
* **§22** — "a broken reference stops showing up in the answer" is withdrawn. The
  80o m = 16/32 references were short of m convergence, not broken; the stable
  answer is §12's decoupling.
* **§16** stands: sweep count still misses stuck runs (`220026`, 63 sweeps) and the
  matched-m nested check still catches them.
* **Blind spot:** runs in the same space at *equal* m are not compared with each
  other (§3's rule needs a strictly smaller m). `220026` is caught by the nested
  check anyway; a stuck duplicate in the smallest space of a comparison would not
  be.

**Plot side-effect.** `220021` (40o, m = 4) is now trustworthy and 14 eV up. It set
the `F00` method figure's cap and pulled the hollow 15 eV points back onto a
squeezed linear axis. The method figures now send trustworthy outliers to the
off-scale strip as well (`OUTLIER_FENCE`, [`05_tooling.md`](05_tooling.md)).


---

## 24. Two target spaces on one reference: (8e,8o) is converged at m = 16, (16e,14o) closes 41 % of its gap

**2026-09-11, job `221036`** (`Cu2O2_qicas_F00_m16_29orbs`): the first run with
**two `&QICAS` modules on one reference**. The reference is the (28e,29o) `_LAS`
space at m = 16, geometry `F00`. On it run a (8e,8o) QICAS and a (16e,14o) QICAS,
each followed by its CASCI and CASSCF. Every module is `_RC_ALL_IS_WELL_`; wall
time 17 min 39 s. The input names its files after the target (`8e8o_qicas*`,
`16e14o_qicas*`) instead of `SU2_qicas*`, and has no baseline steps. Both targets
borrow the archived `F00` baselines: `218518` for (8e,8o), `220597`/`220883` for
(16e,14o).

Both post-QICAS spaces came out as asked, with the input's per-irrep `Inactive`
and no "inactive counts differ" warning. The reference swept 12 times. It sits
0.28 eV above 29o m = 32 and 0.61 eV above 40o m = 16 (`220391`), so it passes
the matched-m bound (§23).

| | (8e,8o) | (16e,14o) |
|---|---|---|
| plain CASCI → CASSCF gap | 2.628 eV | 2.717 eV |
| QICAS CASCI vs plain CASSCF | +1.167 eV | +1.593 eV |
| share of the gap closed | **55.6 %** | **41.4 %** |
| QICAS CASSCF vs plain CASSCF | 0.000 eV, \|det S\| = 1.000 | 0.000 eV, \|det S\| = 1.000 |
| CASSCF iterations, QICAS / plain orbitals | 11 / 15 | 25 / 25 |
| QICAS CASCI active space vs plain CASSCF, \|det S\| | 0.333 | 0.044 |
| QICAS minimiser | 74 it, max\|grad\| 1.3e-6 | 243 it, max\|grad\| 9.1e-5 (91×) |

### The (8e,8o) answer needs no more than m = 16 in this space

55.6 % at m = 16, against 55.0–55.6 % at m = 32, 50, 128 and 256 (`219745`,
`219595`, `219596`, `219704`). That holds even though the reference is 1.27 eV
above the m = 128 one. The selected active space matches the m = 128 one to
|det S| = 0.997. §12's decoupling reaches all the way down to m = 16 here.

It is also a second matched-m witness for §23: the stuck `220026` (56o, m = 16)
sits 13.95 eV above this reference, in a space it contains.

### The (16e,14o) window: more energy, a smaller share of its gap

**[cluster]** The larger target recovers more in absolute terms. Its QICAS CASCI is 0.559 eV
below the (8e,8o) one, and its plain CASSCF is 0.985 eV below the (8e,8o)
CASSCF. But from the same reference it closes a smaller share of *its own* gap,
and its QICAS CASCI is still 0.608 eV above the (8e,8o) CASSCF. That is one point.
Whether a bigger reference lifts it the way §22 lifted (8e,8o) is what the
56-orbital two-target inputs in `prep_dir/` would show.

**The |det S| of 0.044 is less dramatic than it reads.** Resolved into
principal-angle cosines, 8 of the 14 directions agree to ≥ 0.996 and 6 are
rotated, one or two per irrep: ag 0.768/0.334, b2u 0.520, b1u 0.856/0.425,
b3g 0.907. The (8e,8o) space from the same reference has one badly rotated
direction (0.375) and one moderate one (0.896). A determinant over 14 orbitals
punishes every partial rotation, so **|det S| does not compare across target
sizes**.

The minimiser again stopped on |dFQI|, now at 91× the gradient threshold after
243 iterations (§4). FQI (0.039 vs 0.110) and captured entropy (99.2 % vs 97.5 %)
both look better for (16e,14o) and mean nothing: a wider window leaves less
outside by construction. §11 and §16 extend to **target spaces**. FQI compares
runs that share a reference space, a bond dimension *and* a target window.

### Half the (16e,14o) CASSCF window is inert

The two (16e,14o) CASSCFs are the same solution, and it has **7 of 14** active
orbitals within 0.02 of 0 or 2: 1.998, 1.996, 2.000, 1.998 and 0.014, 0.005,
0.011. The other seven occupations are within 0.05 of the (8e,8o) CASSCF ones.
`cas_collapsed()` fires only for *more* than half, so this window sits exactly on
its line. One more inert orbital at another geometry and that column gets shaded
as collapsed (§20), although nothing is wrong with the solution. Decide before a
(16e,14o) scan whether that threshold should depend on the window. Why six
near-inert orbitals are worth 0.985 eV at CASSCF level is not established.

### Cost: the target CASSCF is now the expensive step

**[cluster]** DMRG 5 m 42 s. The two QICAS modules 2 s and 8 s. (8e,8o) CASCI 3 s, CASSCF 7 s.
(16e,14o) CASCI 1 m 20 s, **CASSCF 9 m 52 s: 56 % of the run**. For the first
time a target-space CASSCF, not the DMRG, is the largest cost, and QICAS orbitals
do not shorten it: 25 iterations either way. The plain one took 12 m 03 s on
another node. In the 56-orbital space the m = 16 DMRG is ~46 min (`220912`), so
there the (16e,14o) steps would add about a quarter.

### What the pipeline did with it

Nothing, until this was fixed. `sort_results.sh` took the smallest RASSCF block as
the only target, warned that the target had "drifted to (16e,14o)", and filed
neither QICAS answer. `parse_log` would have glued the two minimiser traces into
one. Both now handle per-space names ([`05_tooling.md`](05_tooling.md)).

## 25. Without symmetry the energy-ordered windows are not the D2h ones — the core cut is safe, the target windows and the top of the reference are not

**[cluster]** **2026-09-15, no run yet.** A design check for the nosym (C1) scan prepared in
`prep_dir/` (`Cu2O2_16e14o_F*_cas_nosym.inp`), made on SCF orbital energies
before submitting. The goal is a workflow with **no `Alter`**, so every window has
to come out right from `Inactive`/`Ras2` alone. In C1 those slice the SCF orbitals
in energy order; in D2h they slice each irrep.

**Source.** The D2h `F00` SCF orbitals, ranked by energy. The only surviving
`scf.h5` is that of `221401` (D2h, the larger `…10s9p8d5f4g` contraction). Its
occupied ordering is identical to the VTZP SCF printout of `221036`, and its
virtuals agree with it up to rank 47, the last one the VTZP log prints. Above
that it is a proxy. A C1 SCF may also break symmetry and reorder: **read the
real order off the nosym runs before trusting any rank below.**

72 electrons, 36 doubly occupied. Ranks 1–20 are core (Cu 1s–3p, O 1s), 21–22 the
O 2s (ag #7, b2u #4), 23–36 the 14 valence orbitals, and in-plane and out-of-plane
irreps interleave through all of them:

| rank | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| orbital | ag 8 | b1u 6 | b3u 3 | b1g 1 | au 1 | b2g 3 | b1u 7 | ag 9 | b3g 3 | b3u 4 | b1u 8 | b1g 2 | b2u 5 | ag 10 | b3g 4 | b2u 6 | ag 11 | b1u 9 | b3u 5 | b2g 4 | b2u 7 | ag 12 | b3g 5 |

| C1 window | ranks | against D2h |
|---|---|---|
| (8e,8o), `Inactive = 32` | 33–40 | 7 of the 8 D2h (8e,8o) orbitals: b1g #2 instead of b3g #3 |
| (16e,14o), `Inactive = 28` | 29–42 | 10 of 14: b3u #4, b1g #2, b3u #5, b2g #4 instead of ag #8, b1u #6, b2u #7, b3g #5 |
| reference (22e,40o), `Inactive = 25` — first draft | 26–65 | cuts b3u #3 (−1.2327 Eh) from b1g #1 (−1.2252 Eh), 0.2 eV apart, and leaves ag #8 and b1u #6 inactive: only 12 of the 14 D2h (16e,14o) orbitals reachable by QICAS |
| reference (32e,45o), `Inactive = 20`, `Ras2 = 45` — submitted | 21–65 | all 8 (8e,8o) and all 14 (16e,14o) D2h orbitals inside; 14 of its 45 in b3u/b1g/b2g/au |

### What it means for a workflow without `Alter`

* **The core cut is the one safe energy cut.** `Inactive = 20` sits in a 2.34 Eh
  (64 eV) gap, rank 20 at −4.091 and rank 21 at −1.751 Eh. No SCF along the scan
  can move an orbital across it.
* **The plain C1 baselines are not the D2h baselines.** They start from windows
  that share 7/8 and 10/14 orbitals with the D2h ones. They are the honest
  no-`Alter` baseline, what CASSCF gives from the energy window, but a different
  zero. That is why the archive files them under `C1/`, apart from `D2h/`
  ([`05_tooling.md`](05_tooling.md)). Whether they converge onto the D2h solution
  anyway is the first thing to read off the scan.
* **The top of the reference is fragile.** `Ras2 = 45` cuts between rank 65
  (b2g #6, −0.0032 Eh) and rank 66 (b1g #4, −0.0021 Eh), 0.03 eV apart. Which of
  the two is in the reference is decided by noise and will flip along the scan,
  so the reference is not one space at every geometry. Real gaps nearby, in the
  proxy basis: after rank 61 (0.55 eV, `Ras2 = 41`), 64 (0.47 eV, 44), 67
  (0.52 eV, 47), 68 (1.17 eV, 48). The first scan went with 45.
* **It is the first reference with active out-of-plane orbitals.** Every D2h
  reference from 29o to 80o has none in b3u, b1g, b2g or au (§22); this one has
  14. The scan is therefore also the first test of §8 caveat 1.

The first draft of the input had two further errors, both caught before
submission: `basis = …ANO-rcc-TZP` (no such label: `basis.tbl` has MB, VDZ,
VDZP, VTZ, VTZP, VQZP) and a (8e,8o) `Inactive = 31` with 8 active electrons,
which is 70 electrons, the 4+ ion, since those `&RASSCF` blocks carry no `Charge`.

## 26. One calculation in three basis sets: QICAS gets worse as the basis grows, because the reference does

**2026-09-15, jobs `220912` (VTZP), `221364` (VQZP), `221401` (large contraction).**
The same workflow at `F00`, D2h: a (30e,56o) DMRG-CI reference at m = 16, tol 1e-8,
with the identical window in all three logs (`Inactive = 4 4 2 2 4 3 1 1`,
`Ras2 = 14 0 14 0 14 0 14 0`), then QICAS to (8e,8o), and in the two larger bases
also to (16e,14o). Baselines: `218518` (VTZP, (8e,8o)), `220597`/`220883` (VTZP,
(16e,14o)), `221402`/`221365` (VQZP), in-run per-target baselines (`221401`). Figure:
`analysis/basis_set_comparison_D2h_F00.png` ([`05_tooling.md`](05_tooling.md)).

| basis (Cu / O contraction) | functions | ref sweeps |
|---|---|---|
| ANO-RCC-VTZP (6s5p3d2f1g / 4s3p2d1f) | 178 | 17 |
| ANO-RCC-VQZP (7s6p4d3f2g1h / 5s4p3d2f1g) | 300 | 17 |
| ANO-RCC 10s9p8d5f4g / 8s7p4d3f ("large") | 436 | 13 |

The large contraction has more s–g functions than VQZP but **no Cu h and no O g**,
so it does not contain VQZP. Nothing below is a variational statement across
bases.

**(8e,8o)**, eV against the plain CASSCF of the same basis [against the VTZP CASSCF]:

| | VTZP | VQZP | large |
|---|---|---|---|
| plain CASSCF | 0 [0] | 0 [−0.355] | 0 [−0.430] |
| plain CASCI → CASSCF gap | 2.628 | 2.668 | 2.685 |
| reference DMRG-CI | −0.176 [−0.176] | +0.365 [+0.010] | **+1.318 [+0.888]** |
| QICAS CASCI | +0.424 | +0.651 | **+1.140** |
| share of the gap closed | 83.9 % | 75.6 % | **57.5 %** |
| \|det S\|, QICAS CASCI space vs plain CASSCF | 0.838 | 0.721 | 0.380 |

**(16e,14o)** (no 56o run in VTZP; `221036` used the 29-orbital reference):

| | VQZP | large |
|---|---|---|
| plain CASSCF [vs VTZP] | 0 [−0.360] | 0 [−0.435] |
| plain CASCI → CASSCF gap | 2.919 | 3.084 |
| reference DMRG-CI | +1.355 | **+2.307** |
| QICAS CASCI | +0.743 | **+1.515** |
| share of the gap closed | 74.6 % | **50.9 %** |
| \|det S\| vs plain CASSCF | 0.161 | 0.060 |

### What moves and what does not

* **The problem does not get harder.** The (8e,8o) CASCI→CASSCF gap is
  2.63–2.69 eV in all three bases. The plain CASSCF falls by 0.36 and 0.43 eV as
  the basis grows, the way a bigger basis should, and (16e,14o) stays 0.99 eV
  below (8e,8o) in both larger bases, as in VTZP (§24).
* **The reference gets worse.** Against its own CASSCF it climbs from −0.18 to
  +0.37 to +1.32 eV. Against the VTZP CASSCF it *rises* by 0.89 eV while every
  plain energy falls. The QICAS answer follows it, and the space QICAS picks
  drifts away from the CASSCF one (|det S| 0.84 → 0.72 → 0.38).
* **It is not a stuck run.** The large reference is flat over its last four sweeps
  (|ΔE| < 1e-4 eV), and VQZP over its last three. Both converged at m = 16, to a
  worse state.

### Two explanations, neither tested

1. **[cluster]** **The window.** `Inactive`/`Ras2` count orbitals per irrep from the bottom, so
   the same numbers select different virtuals when every irrep has more of them.
   In the large basis the window ends at very different heights: ag #18 at
   +0.025 Eh, b1u #18 at +0.518, b2u #16 at +0.831, b3g #15 at +1.329 (from the
   `221401` SCF orbitals). The VQZP SCF orbitals are gone from scratch, and the
   VTZP log prints virtuals only up to about −0.12 Eh, so the comparison cannot be
   made from disk. Test: a large-basis reference whose window is chosen by an
   energy cut, or natural occupations, instead of copied counts.
2. **The bond dimension.** m = 16 is enough for this window in VTZP: the answer
   is within 0.1 eV of m = 50…256 (§22, §23). Nothing says it is enough in a
   basis with 2.4× the functions. Test: m = 32 and 64 for the large reference.

Until one of these is settled, **basis-set convergence of the QICAS answer cannot
be read from these runs**. What moves between them is the quality of the
reference, not the basis.

### Cost of `221401`

1 h 41 min wall. The DMRG + QICAS + CASCI route is 53 min 19 s for (8e,8o), against
a 55 s plain CASSCF (58×). The (16e,14o) CASSCF alone takes 13 min 16 s, so that
route is only 4× its baseline. The QICAS minimisers ran 677 and 852 iterations and
converged on the gradient (9.99e-7 ≤ 1e-6). The report's "stalled" line for both is
a false alarm ([`05_tooling.md`](05_tooling.md), known rough edges).

## 27. The reference window has one selection criterion: a large SCF MO-energy gap at every cut, at every geometry

**2026-09-15.** The rule for the nosym (C1) workflow. There, `Inactive`/`Ras2` slice
the SCF orbitals in energy order, and `Alter` is ruled out so the workflow stays
black box:

> **Put each cut — at `Inactive` and at `Inactive + Ras2` — where the gap between
> neighbouring SCF orbital energies is large at *every* geometry of the scan.
> Judge a window by its smallest gap over F00…F100, never by one geometry.**

**Why this is the criterion.** A cut through close orbitals is decided by SCF
noise, and along a scan the order of close orbitals changes. The window then
quietly becomes a different space at different geometries, and the profile is no
longer one calculation. Nothing else is available without hand work or a prior
reference: orbital character, entropies and the D2h window all need one or the
other. §25 checked at one geometry; this is the same test applied to the whole
path.

**Evidence** — the C1 VTZP SCF orbitals of the six scan runs (`221411`, `221412`,
`221413`, `221414`, `221415`, `221410` for F00…F100); gap in eV between orbital k
and k + 1:

| bottom cut (`Inactive`) | F00 | F20 | F40 | F60 | F80 | F100 | smallest |
|---|---|---|---|---|---|---|---|
| 20 \| 21 (all core frozen) | 63.58 | 62.00 | 59.95 | 57.84 | 55.42 | 47.86 | 47.86 |
| 21 \| 22 (splits the O 2s pair) | 1.32 | 2.01 | 3.02 | 4.50 | 6.72 | 10.25 | 1.32 |
| **22 \| 23 (both O 2s frozen)** | 11.61 | 12.68 | 13.88 | 14.54 | 13.81 | 10.81 | **10.81** |
| 25 \| 26 ((22e,40o) first draft) | 0.21 | 0.32 | 0.55 | 0.97 | 1.21 | 0.01 | 0.01 |

| window | top cut | F00 | F20 | F40 | F60 | F80 | F100 | smallest |
|---|---|---|---|---|---|---|---|---|
| (32e,45o), first draft | 65 \| 66 | 0.08 | 0.13 | 0.50 | 0.44 | 0.18 | 0.04 | 0.04 |
| (22e,40o), first draft | 65 \| 66 | 0.08 | 0.13 | 0.50 | 0.44 | 0.18 | 0.04 | 0.04 |
| (32e,48o), the running scan `221410` | 68 \| 69 | 1.06 | 0.54 | 3.22 | 4.00 | 3.62 | 2.97 | 0.54 |
| (30e,56o), `Inactive = 21` | 77 \| 78 | 1.25 | 3.36 | 3.24 | 0.20 | 2.41 | 2.26 | 0.20 |
| (28e,56o), `Inactive = 22` | 78 \| 79 | 2.39 | 1.30 | 0.25 | 2.21 | 0.39 | 0.64 | 0.25 |
| **(28e,62o), chosen** | 84 \| 85 | 6.09 | 6.49 | 6.83 | 8.29 | 7.05 | 3.78 | **3.78** |

With `Inactive = 22`, the top cut was scanned over `Ras2` = 44…64. The smallest
gap over the six geometries is 3.78 eV for `Ras2 = 62` and 2.20 eV for 48; every
other value is at most 0.74 eV, and 16 of the 21 are at most 0.54 eV. Only 62
and 48 stay above 1 eV at every geometry, and 62 is the larger window.

**[cluster]** **The chosen window.** `Inactive = 22`, `Ras2 = 62`: **(28e,62o)**, with smallest
gaps of 10.81 eV at the bottom and 3.78 eV at the top. `SOCC` is 14 × `2` then
48 × `0`. All six SCFs have their 72 electrons in the 36 lowest orbitals, so one
`SOCC` is right everywhere. At F00 it holds every orbital of the D2h (8e,8o) and
(16e,14o) windows (energy ranks 31–40 and 23–45, §25). The inputs are
`prep_dir/Cu2O2_16e14o_F{00..100}_62o_nosym.inp`, identical apart from `coord`.

What the criterion does and does not guarantee:

* It guarantees the **same** window at every geometry, not a **good** one. Whether
  (28e,62o) is a better reference than the D2h 56-orbital one is for the runs to
  show.
* The gaps are those of the existing SCFs. A later C1 SCF that breaks symmetry
  differently could reorder the orbitals; re-check on the first run at each
  geometry.
* The running scan `221410` was set up before the rule. Its (32e,48o) window holds
  only 0.54 eV at F20, so its six points are not guaranteed to be one space.

## 28. The first nosym (C1) point: the (8e,8o) CASSCF is the D2h solution, the (16e,14o) one is 1.22 eV lower

**2026-09-15, job `221411`** (`Cu2O2_16e14o_F00_cas_nosym`, F00 of the scan
`221410`), VTZP, C1. A (32e,48o) m = 16 reference (`Inactive = 20`, `Ras2 = 48`),
plain and QICAS (8e,8o) and (16e,14o), per-target baselines. 3 h 44 min wall;
the reference swept 79 times, DMRG 52 min 50 s. Filed under `…/ANO-RCC-VTZP/…/C1/`.

eV against the plain C1 CASSCF of the same target unless stated:

| | (8e,8o) | (16e,14o) |
|---|---|---|
| plain C1 CASSCF vs plain D2h CASSCF | −0.005 | **−1.225** |
| plain CASCI (energy-ordered window) | +5.456 (D2h: +2.628) | +4.521 (D2h: +2.717) |
| reference DMRG-CI | +1.025 | +3.230 |
| QICAS CASCI | +0.947 (82.6 % of the C1 gap) | +2.257 (50.1 %) |
| QICAS CASSCF | −0.049 | +0.726 |
| entropy captured in the active space | 97.9 % | 99.1 % |

* **(8e,8o): the same solution without `Alter`.** The plain C1 CASSCF starts from
  a window sharing 7 of the 8 D2h orbitals (§25), and still lands 4.6 meV below
  the D2h CASSCF with the same natural occupations to 0.02. The energy-ordered
  CASCI pays for the window, at +5.46 eV instead of +2.63 eV. QICAS CASCI ends
  +0.94 eV above the D2h zero, against +0.42 eV for the D2h 56-orbital m = 16 run.
  **A gap-closed percentage does not compare across flavours**: the C1 gap is
  inflated by the poor CASCI.
* **(16e,14o): a different, lower CASSCF.** The plain C1 CASSCF is 1.22 eV below
  the D2h one, with fewer near-inert orbitals: largest occupation 1.996, where D2h
  has three at 1.998–2.000; smallest 0.016 against 0.005. The likely reason, not
  checked, is that it uses out-of-plane orbitals the D2h
  `Ras2 = 4 0 3 0 4 0 3 0` excludes. In C1, (16e,14o) lies 2.21 eV below
  (8e,8o); in D2h, 0.99 eV. The QICAS CASSCF ends +0.73 eV above the plain one, in
  another local minimum.
* **The (16e,14o) minimiser did not converge.** It hit 1000 iterations at 16× the
  gradient threshold, with no `Converged:` line. The report's warning is genuine
  here.
* **Cost.** The C1 (16e,14o) CASSCF alone takes 1 h 41 min, as long as the whole
  QICAS route (1×). The (8e,8o) CASSCF takes 2 min 59 s, and its route is 20×.

## 29. Out-of-plane orbitals: in the reference they cost target A 2–7 points; in the target they lower the (16e,14o) CASSCF by 0.5–1.45 eV

**2026-11-01, jobs `230043`–`230091`**, VTZP D2h, all six geometries, every
reference (28e,29o) and every target (16e,14o). Inputs are made by
`py4qiqas/make_29oop_inputs.py`. Two reference windows of the same size:

* **`29o`**: the in-plane window of `221036`. `Inactive = 5 4 2 2 4 3 1 1`,
  `Ras2 = 8 0 6 0 8 0 7 0`.
* **`29oop`**: out-of-plane b3u/b1g in, Cu 3p out. `Inactive = 6 2 3 0 5 3 2 1`,
  `Ras2 = 6 3 6 3 6 0 5 0`.

And three (16e,14o) target windows:

* **A** (`16e14o`): in-plane only, `Ras2 = 4 0 3 0 4 0 3 0`. This is the archive's
  existing (16e,14o); its baselines are bit-identical to the old ones.
* **B1** (`16e14oB1`): `Inactive = 8 3 3 1 7 3 2 1`, `Ras2 = 2 2 3 2 2 0 3 0`.
* **B2** (`16e14oB2`): `Inactive = 7 3 4 1 7 3 2 1`, `Ras2 = 3 2 3 2 2 0 2 0`.

**[cluster]** The families: 29o and 29oop at m = 8/16/32 with tol 1e-2 on A; 29oop m = 16 at
1e-8 on A; 29oop m = 16 at 1e-2 on B1 + B2. `230043` is a plain CASSCF of A, B1
and B2 at F20 on one node (1118 s wall). Its energies equal the in-run baselines
to 0.0 Eh, so nothing of it is archived.

Per cent of the CASCI→CASSCF gap closed by QICAS CASCI, m = 16. Each target is
measured against its own zero:

| | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|
| A on 29o, 1e-2 | 41.5 | 41.9 | 41.3 | 41.0 | 39.8 | 42.4 |
| A on 29oop, 1e-2 | 34.1 | 36.6 | 38.3 | 39.1 | 37.9 | 40.7 |
| A on 29oop, 1e-8 | 34.1 | 36.8 | 38.2 | 39.0 | 37.8 | 40.6 |
| B1 on 29oop, 1e-2 | 28.6 | 31.7 | 36.8 | 41.4 | 44.9 | 46.5 |
| B2 on 29oop, 1e-2 | 38.4 | 37.9 | 36.2 | 36.0 | 37.0 | 42.8 |

Plain CASSCF of B1 and B2 against A's, in eV (the comparison that crosses targets):

| | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|
| B1 − A | −1.031 | −1.194 | −1.321 | −1.453 | −1.450 | −1.377 |
| B2 − A | −0.494 | −0.590 | −0.674 | −0.792 | −0.779 | −0.712 |

* **For target A, the out-of-plane reference is worse.** It is 7 points worse at
  F00, narrowing to 2 points at F100, at every m. At F00, m = 8/16/32: 29o
  37.2/41.5/41.2, 29oop 29.7/34.1/34.5. Taking the Cu 3p out of the reference
  costs A more than the out-of-plane orbitals give it. The A target has no
  out-of-plane orbitals to receive them anyway. The 29o m = 16 value at 1e-2
  (41.5 %) matches `221036` at 1e-8 (41 %, §24).
* **`conv_thresh` does not matter here.** 1e-2 and 1e-8 agree to within 0.2
  points at every geometry, although 1e-2 stops after 2–3 sweeps and 1e-8 after
  3–16. This is the O2 result again (`06_o2_runs.md` item 8), now at m = 16 in a
  29-orbital space.
* **The out-of-plane orbitals belong in the target.** B1 lies 1.0–1.45 eV below
  A at every geometry, and B2 0.5–0.8 eV below. This supports §28's untested
  guess: the C1 (16e,14o) CASSCF is 1.22 eV below the D2h one because it uses
  out-of-plane orbitals. D2h B1 at F00 recovers 1.03 of those 1.22 eV. On
  29oop m = 16, QICAS CASCI for B1 sits +1.4…+2.3 eV above A's CASSCF, below
  A's own QICAS CASCI (+1.7…+2.6) at every point.
* **CASSCF on QICAS orbitals equals the plain CASSCF**, except about −35 meV for
  A at F100 (and some F60 points), where the report flags the plain A CASSCF as
  collapsed: the §20 problem, now in (16e,14o).
* **F00 29o m = 8 looks stuck:** its reference is 2.0 eV above m = 16, against
  0.2–0.3 eV at the other geometries. No smaller m exists to convict it, and its
  answer is unremarkable (37.2 %).

What to read off: B1 is the (16e,14o) target to keep, and the reference that
serves it is open. 29oop has the out-of-plane orbitals but lost the Cu 3p. A
reference with both is the next test (strategy item 1).

---

## 30. A (28e,36o) in-plane reference: target A goes from 41 % to 59–63 % of its gap, the answer settles by m = 32, the profile keeps its shape error

**[cluster]** **2026-11-02, jobs `231059`–`231075` (m = 8, 16) and `231173`–`231360`
(m = 32, 64)**, VTZP D2h, all six geometries, `conv_thresh` 1e-2, 24 runs and 48
calculations. Inputs are made by `py4qiqas/make_36o_inputs.py`. The reference is
the `29o` window (`221036`) grown at the top only, and only in the in-plane irreps:
`Inactive = 5 4 2 2 4 3 1 1`, `Ras2 = 9 0 9 0 10 0 8 0`. That makes (28e,36o).
Every cut sits in an SCF MO-energy gap of at least 8.5 eV at every geometry
(§27). The window contains 29o and is contained in 40o, so both nested bounds
apply. The targets are (8e,8o) and (16e,14o) A, as in §24. The m = 8/16 runs carry the
in-job baselines. The m = 32/64 runs carry none, and their baselines equal the
archived ones. Every run ended with "Happy landing". The 2-RDM step needs ~173 GB
at any m, so all ran on `httc_std`/`httc_mid` (240 GB). Wall times are
20–60 min. They do not grow with m because the 2-RDM dominates. The two
outliers, F00 m = 8 (3.3 h) and F20 m = 64 (2.0 h), are node noise.

Share of the CASCI→CASSCF gap closed by QICAS CASCI, in %:

| target | m | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|---|
| (8e,8o) | 8 | 68.2 | 72.5 | 71.2 | 69.1 | 66.6 | 83.6\* |
| | 16 | 68.7 | 71.8 | 71.9 | 70.6 | 67.9 | 84.4\* |
| | 32 | 69.7 | 72.4 | 72.4 | 70.8 | 68.5 | 84.3\* |
| | 64 | 69.5 | 72.3 | 72.2 | 70.7 | 68.3 | 83.9\* |
| (16e,14o) A | 8 | 55.7 | 60.8 | 61.4 | 60.7 | 56.6 | 48.5 |
| | 16 | 58.6 | 62.2 | 63.4 | 62.2 | 58.8 | 56.8 |
| | 32 | 59.4 | 62.1 | 63.5 | 63.1 | 59.7 | 58.5 |
| | 64 | 59.5 | 61.9 | 63.4 | 63.1 | 59.9 | 58.6 |
| A on 29o, m = 16 (§29) | | 41.5 | 41.9 | 41.3 | 41.0 | 39.8 | 42.4 |

\* The plain (8e,8o) CASSCF at F100 has collapsed (§20): the CASSCF on QICAS
orbitals lies 0.93 eV below it, so the gap is too small and the share too large.

Reference DMRG-CI relative to m = 64, in eV:

| m | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|
| 8 | +1.541 | +1.478 | +1.578 | +1.580 | +1.611 | +1.944 |
| 16 | +1.121 | +1.078 | +0.974 | +0.874 | +0.838 | +0.760 |
| 32 | +0.325 | +0.342 | +0.309 | +0.275 | +0.310 | +0.276 |

* **For target A, the first reference step measured is a large one.** A
  closes 59–63 % against 40–42 % on 29o, about 20 points at every geometry.
  (8e,8o) at F00 goes from 55.6 % (§24) to 69.5 %, close to 40o's 71 % (§14) with
  4 fewer orbitals and no out-of-plane irreps.
* **The answer settles by m = 32. The reference does not.** m = 32 and m = 64
  agree to within 0.3 points everywhere. The m = 32 reference still lies
  0.28–0.34 eV above m = 64. This is §11/§12 again. m = 16 is within 1.7 points
  of m = 64 for both targets. m = 8 is not good enough for A: at F100 it gives
  48.5 against 58.6, while its reference is out by 1.9 eV, the worst of the six
  geometries.
* **The nested bound holds.** At the same m, the 36o reference lies 0.28–1.91 eV
  below 29o at every geometry and every m (8/16/32). No run is stuck. The F00 m = 8
  gap (−1.91 eV, against −0.28…−0.67 elsewhere) fits §29's suspicion that the 29o
  F00 m = 8 run is stuck.
* **CASSCF on QICAS orbitals equals the plain CASSCF**, to within 1 meV, except
  where the plain CASSCF has collapsed: (8e,8o) at F100 (−0.930 eV) and A at
  F60/F100 (−35 meV). These are the §20/§29 points again.
* **The per cent is flat but the profile is not.** QICAS CASCI (A, m = 64) lies
  above the plain CASSCF by

  | F00 | F20 | F40 | F60 | F80 | F100 |
  |---|---|---|---|---|---|
  | +1.101 | +1.027 | +1.121 | +1.339 | +1.651 | +1.665 eV |

  This is a constant share of a gap that grows from 2.7 to 4.1 eV. On F00→F80,
  QICAS CASCI gives −0.33 eV against the CASSCF's −0.88 eV. The F00→F80 shape
  error is therefore 0.55 eV, down from 0.89 eV on 29o (+1.590 → +2.481). The
  profile figure shows the curve following the CASSCF to F40 and then rising
  above it (`analysis/ANO-RCC-VTZP/D2h/16e14o/qicas_energies_16e14o_scan_36o_by_m_profile.png`).
  (8e,8o) behaves the same: +0.80 eV at F00 and +1.53 eV at F80. **For a reaction
  profile, the number to watch is this spread, not the share of the gap.**

What to read off: m = 32 is enough for the answer in 36o. m = 16 is enough
for a first look. Growing the in-plane reference still pays at this size. The
§29 recommendation is still open: B1 is the target to keep, and none of the 36o
runs serves it, because 36o has no out-of-plane orbitals. The next step is a
reference that holds the 36o in-plane window, the Cu 3p and b3u/b1g, with B1 as the target.

## 31. A (36e,42o) reference (36o plus out-of-plane b3u/b1g): target A moves by ≤ 1.6 points; the (20e,18o) target closes only 38–48 % of a gap that is 2.2 eV deeper

**2026-11-02/03, jobs `231121`–`231128`, `231174`, `231441`–`231445`,
`231466`, `231517`–`231544`**, VTZP D2h, all six geometries, `conv_thresh` 1e-2,
m = 8/16/32/64, 24 runs. Inputs are made by `py4qiqas/make_42o_inputs.py`
(families `42o_tol2`, `42o_tol2_m32m64`, `20e18o_base`). The reference is the 36o
window plus the out-of-plane `b3u` 3–5 and `b1g` 1–3 of 29oop:
`Inactive = 5 2 2 0 4 3 1 1`, `Ras2 = 9 3 9 3 10 0 8 0`. That makes (36e,42o).
It contains both 36o and 29oop irrep by irrep, and its cuts are ≥ 7.5 eV at
every geometry (§27).

There are two targets:

* (16e,14o) A, as in §30;
* **(20e,18o) = A ∪ B2**, which is A plus `b3u` 4–5 and `b1g` 2–3 (§29):
  `Inactive = 7 3 4 1 5 3 2 1`, `Ras2 = 4 2 3 2 4 0 3 0`.

Each target has a QICAS step and the CASCI on QICAS orbitals. A also has the
CASSCF on QICAS orbitals. The (20e,18o) one was dropped: it was stopped by hand
at iteration 13 in the m = 8/16 runs (`.stopped` markers) and left out of the
m = 32/64 inputs. There are no in-job baselines: A borrows the archived ones,
and (20e,18o) has its own `20e18o_base` jobs (`231122`–`231133`). Of those, the
**CASSCF exists only at F00, F40 and F80**. The other three were still running
on 2026-11-04 and are filed as CASCI-only halves.

**Cost.** The DMRG-CI took 21–23 min at every m; the 2-RDM dominates, as in §30.
Each QICAS step took 0.4–3 min. The A CASCI took 1–2 min and the A CASSCF
8–24 min (one outlier, F100 m = 8, 142 min). **The (20e,18o) CASCI on QICAS
orbitals took 3–4 h** (one outlier, F20 m = 8, 12.4 h). The DMRG took 2–3 sweeps,
and `n_act_el` came out 15.99 / 19.99 in every run.

Share of the CASCI→CASSCF gap closed by QICAS CASCI, in %:

| target | m | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|---|
| (16e,14o) A | 8 | 55.4 | 60.5 | 62.2 | 60.5 | 55.1 | 53.8 |
| | 16 | 57.9 | 61.7 | 63.5 | 62.8 | 61.2 | 57.5 |
| | 32 | 59.2 | 62.3 | 64.3 | 64.9 | 61.5 | 59.2 |
| | 64 | 59.2 | 61.9 | 64.2 | 64.7 | 61.5 | 59.2 |
| A on 36o, m = 64 (§30) | | 59.5 | 61.9 | 63.4 | 63.1 | 59.9 | 58.6 |
| (20e,18o) | 8 | 38.0 | — | 43.5 | — | 43.1 | — |
| | 16 | 40.0 | — | 44.6 | — | 47.5 | — |
| | 32 | 40.8 | — | 45.0 | — | 47.6 | — |
| | 64 | 40.9 | — | 45.1 | — | 47.6 | — |

— means no (20e,18o) CASSCF baseline yet.

QICAS CASCI minus plain CASCI of the same target, in eV, at all six geometries
(this needs no CASSCF):

| target | m | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|---|
| (20e,18o) | 8 | −1.731 | −1.873 | −2.129 | −2.459 | −2.617 | −2.509 |
| | 64 | −1.864 | −1.920 | −2.205 | −2.623 | −2.895 | −2.772 |
| (16e,14o) A | 64 | −1.608 | −1.670 | −1.967 | −2.349 | −2.535 | −2.377 |

Reference DMRG-CI relative to m = 64, in eV:

| m | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|
| 8 | +1.738 | +1.816 | +1.760 | +1.707 | +2.051 | +2.160 |
| 16 | +1.260 | +1.123 | +1.113 | +1.046 | +0.927 | +0.985 |
| 32 | +0.449 | +0.388 | +0.327 | +0.346 | +0.257 | +0.291 |

* **Out-of-plane orbitals in the reference leave A where 36o put it.** At
  m = 64, A on 42o is within −0.3…+1.6 points of A on 36o. The largest moves
  are at F60/F80 (+1.6), and they reduce the profile error only a little:
  QICAS CASCI − plain CASSCF is +1.108, +1.026, +1.099, +1.283, +1.586,
  +1.639 eV, against +1.101 … +1.665 on 36o. The F00→F80 shape error is
  0.48 eV, down from 0.55 eV on 36o. On 29oop the same orbitals cost A 2–7
  points (§29); next to the full 36o in-plane window they cost nothing and gain
  almost nothing.
* **(20e,18o): a much lower CASSCF, of which QICAS recovers little.** The plain
  (20e,18o) CASSCF lies **2.20–2.27 eV below** the plain A CASSCF (F00/F40/F80).
  That is well beyond the 0.5–1.45 eV of B1/B2 in §29, and its CASCI→CASSCF gap
  is 4.6–6.1 eV, against 2.7–4.1 for A. The QICAS CASCI of (20e,18o) is only
  **0.61–0.67 eV** below A's at every geometry and m = 64. So the share of the gap
  drops to 41–48 %. Not yet checked: whether the (20e,18o) CASSCF converged to the
  intended state and orbital character. A 2.2 eV drop from four more orbitals is
  large enough to warrant a look at its natural occupations.
* **Both targets' QICAS CASCI have the same profile.** Relative to F00, at
  m = 64:

  | | F20 | F40 | F60 | F80 | F100 |
  |---|---|---|---|---|---|
  | A, QICAS CASCI | −0.440 | −0.669 | −0.664 | −0.401 | +0.175 |
  | (20e,18o), QICAS CASCI | −0.441 | −0.686 | −0.703 | −0.458 | +0.168 |
  | A, plain CASSCF | −0.358 | −0.660 | −0.839 | −0.879 | −0.356 |
  | (20e,18o), plain CASSCF | — | −0.678 | — | −0.947 | — |

  Both QICAS curves follow the CASSCF to F40 and then rise above it. The rise
  is the same within 0.06 eV for a 14- and an 18-orbital target. **The profile
  error belongs to the QICAS orbitals from this reference, not to the target
  size.**
* **The answer settles by m = 32, as in 36o.** m = 32 vs 64: ≤ 0.4 points for A
  and ≤ 0.1 for (20e,18o). m = 16 is within 2.4 points. m = 8 is not enough at
  F80/F100, where A is 5–6 points short. The m = 32 reference is still
  0.26–0.45 eV above m = 64.
* **The nested bound fails once, at m = 8.** 42o lies 0.16–0.49 eV below 36o at
  m = 16/32/64. At m = 8 it lies **+0.035 eV above** 36o at F20 and +0.001 at
  F80. It lies below 29oop and 29o everywhere (0.29–2.01 eV at m = 8/16/32).
  At fixed small m, a truncated DMRG in a larger space is not guaranteed to be
  lower: the bound holds between exact energies, not between equal-m ones. This
  is the first time the project has seen a violation. It does not touch the
  QICAS answer, which the m = 8 reference already gets right at F20 (60.5 against
  61.9).
* **CASSCF on QICAS orbitals equals the plain CASSCF** for A: 0.000 eV, and
  −0.035 at F60/F100, the same collapsed points as §29/§30.
* **FQI grows with m** (A: 0.08 at m = 8 to 0.30–0.41 at m = 64). This is the
  wrong-way trend of §11/§16; compare only at fixed m.

What to read off: adding the out-of-plane `b3u`/`b1g` to the in-plane 36o
reference does not help A. Putting them into the target does lower the CASSCF a
great deal, but QICAS from a 42o reference recovers only ~0.6 eV of the 2.2 eV.
The batch does not answer §29's open item (B1 as the target) either. The
(40e,60o) batch (`232307`, [`02_copperox_runs.md`](02_copperox_runs.md)) tests
whether a larger reference, with `b2g`/`au` included, closes more of the
(20e,18o) gap.

---

## 32. Against the literature: our plain CASSCF is the literature CAS(16,14) and has its known failure, so it is the right yardstick for QICAS but not a benchmark

Checked 2026-11-09 against [`07_CopperOx_literature_review.md`](07_CopperOx_literature_review.md).
Our F00…F100 are the [C06] geometries. Below, ΔE = E(F) − E(F100) in kcal mol⁻¹
(the review's sign convention: positive means the peroxo is more stable), converted
from our eV values at 1 eV = 23.0605 kcal mol⁻¹. Energies are read through
`plot_qicas_energies.collect`. ANO-RCC-VTZP, DKH2, D2h.

| | F00 | F20 | F40 | F60 | F80 | F100 |
|---|---|---|---|---|---|---|
| CAS(16,14) [C06], BS1 | 0.2 | −7.2 | −12.7 | −16.3 | −14.0 | 0 |
| **(16e,14o) plain CASSCF** (`220597`…`220873`) | **8.2** | **0.0** | **−7.0** | **−11.1** | **−12.1** | 0 |
| (16e,14o) CASSCF on QICAS orbitals, 42o m = 64 | 9.0 | 0.8 | −6.2 | −11.1 | −11.3 | 0 |
| **(20e,18o) plain CASSCF** (`231122`–`231133`) | **10.2** | **1.7** | **−5.5** | **−10.9** | **−11.6** | 0 |
| (20e,18o) QICAS CASCI, 42o m = 64 | −3.9 | −14.0 | −19.7 | −20.1 | −14.4 | 0 |
| (20e,18o) QICAS CASCI, 42o m = 8 | −6.9 | −19.0 | −24.0 | −22.4 | −14.1 | 0 |
| (20e,18o) plain CASCI (SCF orbitals) | −24.8 | −33.7 | −32.8 | −23.5 | −11.6 | 0 |
| (36e,42o) reference DMRG-CI, m = 64 | 0.9 | −12.0 | −18.4 | −18.9 | −12.8 | 0 |
| (36e,42o) reference DMRG-CI, m = 8 | −8.8 | −20.0 | −27.7 | −29.4 | −15.3 | 0 |
| RASPT2(24 in 28)//4 [M08-RAS], BS1 | 28.6 | 21.2 | 15.1 | 7.1 | 0.8 | 0 |
| CR-CC best estimate [C06], BS1 | 34 | 24 | 16 | 8 | 2 | 0 |
| fp-AFQMC, ANO-RCC TZ, X2C, 32e (review §4.6) | 29(1) | | | | | 0 |

* **Our (16e,14o) is the literature CAS(16,14), and it reproduces its curve.**
  * **Same space:** `Ras2 = 4 0 3 0 4 0 3 0` is the [M08-DMRG] split (ag 5–8,
    b2u 4–6, b1u 3–6, b3g 2–4).
  * **Same shape:** the curve falls from F00 into a spurious well at F60–F80, then
    climbs back to F100.
  * **The offset looks like a basis effect.** Our curve sits +8 kcal mol⁻¹ above
    [C06] at F00, and the gap shrinks to +2 at F80. The literature's CAS(16,14) F00
    value is −1.9 (BS1 in [M08-DMRG]), 0.2 [C06] and 6.5 (BS2). Our all-electron
    ANO-RCC-VTZP/DKH2 value of 8.2 lies at the high end, in the BS2 direction. The
    basis and relativistic contributions have not been separated.
* **(16e,14o) → (20e,18o) changes little.** Adding the `b3u`/`b1g` pairs moves F00
  by +2 and leaves the F60–F80 well where it was. [C06] saw the same going from
  (8,8) to (16,14), +3.8 at F00. The literature says the missing piece is the Cu 3d
  double shell (4d) plus O 3p, about 24 electrons in 28 orbitals ([M08-RAS]).
  Neither of our targets contains it.
* **Against the near-exact value the CASSCF has the known error.**
  * At F00 it is about 19 kcal mol⁻¹ below fp-AFQMC in a comparable basis
    (29(1) in ANO-RCC TZ/X2C, 26.0(7) at CBS), so it overstabilises the bis(μ-oxo).
  * It has a −12 minimum at F80, where the true curve is monotonic at about +1 to +4.
  * This is the CASSCF/CASPT2 failure that [C06] and [M08-RAS] describe. It belongs
    to the target space, not to QICAS.
* **So the plain CASSCF is the yardstick for QICAS, not the literature value.**
  * A perfect QICAS CASCI could at best reproduce the CASSCF curve. "Share of the
    CASSCF gap" (§24–§31) is the right measure.
  * The QICAS CASCI is currently further from the true curve than plain CASSCF:
    14 kcal mol⁻¹ below it at F00 and 9 at F60. That is the ~0.5 eV profile error
    of §30/§31, in literature units.
  * Agreeing with the benchmark needs a bigger target plus dynamical correlation
    (PT2 or similar) on top.
* **The (36e,42o) reference DMRG-CI is no benchmark either.**
  * It covers only its active space, sits on unoptimised orbitals, and is still
    moving with m: F00 goes from −8.8 at m = 8 to +0.9 at m = 64, and it is still
    0.26–0.45 eV short of convergence (§31).
  * The literature drifts the same way (review §4.3): [M08-DMRG]'s under-converged
    DMRG(26,44) gave 18.5, and converged runs in the same space give 26.1–26.7. More
    convergence raises ΔE.
* **(8e,8o) not compared.**
  * The archived (8e,8o) baseline mixes runs: the F00 point comes from `218518`, a
    different run from the m128 set.
  * The F100 log (`220562`) carries five RASSCF blocks. The block-1 and last-block
    energies differ by 0.93 eV.
  * The resulting profile, −31 to −38 at F20–F80, is far from [C06]'s CAS(8,8)
    (−11 to −20). The F100 point may be a different local minimum. Check it before
    reading anything off it.

## 33. (28e,32o): the reference m does not move the QICAS orbitals; a DMRG-SCF from HF lies 6.5 eV lower by re-choosing the weakly occupied shell (2026-12-07)

Runs: `244184` (QICAS on a 56oDS reference at m = 16, final DMRG-CI m = 256) and `243994` (DMRG-SCF from HF
orbitals in the same `Inactive`/`Ras2`, m = 256, the final DMRG-CI's settings). Numbers in
`analysis/ANO-RCC-VTZP/D2h/28e32o_trajectory.csv`, figure `28e32o_trajectory.png`; inventory in
`02_copperox_runs.md`.

* **Reference m = 16 vs 64 changes nothing that matters.** The m = 16 reference is 1.6–1.9 eV above the
  m = 64 one, yet the m = 256 DMRG-CI on its QICAS orbitals is within ±0.07 eV of the m = 64 case at all six
  geometries, and the two QICAS active spaces overlap at |det S| 0.71–0.93. The profile differs by
  ≤ 2.3 kcal mol⁻¹, inside the m = 128 → 256 drift of the final step. This repeats §12 (answer decoupled from
  the reference's m convergence) in the largest target so far, and says the 56o 2-RDM at m = 16 is enough.
* **The DMRG-SCF baseline lies 0.23–0.24 Eh (6.2–6.7 eV) below the QICAS DMRG-CI, nearly uniformly.** Its
  profile (+32.8 / +22.3 / +10.3 / +2.9 / −1.9 kcal mol⁻¹, F00…F80) is within 2–6 kcal mol⁻¹ of the CR-CC
  estimate (34 / 24 / 16 / 8 / 2) and above fp-AFQMC at F00 (29). The QICAS curve (+21.5 at F00) is
  ~12 kcal mol⁻¹ too flat at F00–F40.
* **Same strongly correlated core, different correlating shell.** The overlap of the whole active spaces is
  |det S| ≈ 0 (0.000–0.027), but that is a product of 8 per-irrep factors of 0.5–0.8, with b2u nearly
  disjoint at F00–F80. Projected onto the QICAS partition, the DMRG-SCF active orbitals have ≤ 0.09 weight on
  the QICAS inactive. Its ~14 orbitals with occupation 0.3–1.99 lie in the QICAS active space, and 5–8
  orbital-equivalents of its 16 weakly occupied (≤ 0.04) orbitals are QICAS secondaries. So the 6.5 eV is
  the energy-optimal choice of the second (4d/3p-like) shell against the entanglement-chosen one.
  That the DMRG-SCF shell is still Cu 4d / O 3p has not been checked by population analysis.
* **Reading.** For a double-shell target, QICAS (on this reference) picks the strongly correlated orbitals
  correctly but not the correlating shell, which carries most of the energy and the profile. The
  plain-CASSCF-as-yardstick rule of §32 now has a (28e,32o) yardstick, and QICAS closes none of its gap.
  It is a different measure from the CASCI→CASSCF gap of §24–§31, because the QICAS step here is a DMRG-CI
  at the same m, not a CASCI.

## 34. (28e,32o) DMRG-CI on HF orbitals: 4.2–5.0 eV above QICAS-CI, with a wrong profile; the HF DMRG-SCF's gain is almost all orbital relaxation (2026-12-07)

Array `249567` (`28e32o_hfDMRGCI`): the `28e32o_hfDMRGSCF` input with `CIONLY`, i.e. the same (28e,32o) window
(Inactive 7 2 4 0 5 2 2 0, Ras2 6 4 4 4 6 2 4 2) cut from the SCF orbitals, m = 256, no orbital optimisation. It is the
CASCI-on-SCF corner that makes the three m = 256 (28e,32o) numbers differ in one thing each:

* **QICAS vs HF orbitals, both CI only:** QICAS is lower by 4.19 / 4.23 / 4.31 / 4.52 / 4.75 / 5.02 eV (F00…F100); the gap
  grows towards side-on peroxo. Likely cause, not checked orbital by orbital: the HF window is an energy slice per irrep and starts without most of the Cu 4d (§33 caveat).
* **HF CI vs HF DMRG-SCF:** 10.3–12.0 eV. So the DMRG-SCF's 6.2–6.7 eV below QICAS (§33) is orbital relaxation from a
  start 4–5 eV *worse* than QICAS, not a better starting window.
* **Profile (each to its own F100):** +2.3 / −7.1 / −11.6 / −11.2 / −7.7 / 0 kcal mol⁻¹: an intermediate (F40–F60) minimum and
  almost no bis-μ-oxo/peroxo gap, against CR-CC +34 at F00. QICAS-CI (+21.5) and the HF DMRG-SCF (+32.8) both have the right sign;
  HF CI is the only (28e,32o) series with the wrong shape.
* It is also 0.35 eV above that m = 16 (28e,56o) reference and 2.1 eV above the m = 64 one, in absolute energy.
* Cost: 41–59 min each, about the QICAS m = 256 DMRG-CI step (0.8–1.3 h); 13–22 sweeps.

Open: does a DMRG-SCF started from the QICAS orbitals (array `249604`, `28e32o_qicasDMRGSCF`) reach the HF DMRG-SCF minimum, and
in fewer macro-iterations than 22–121?


## 35. (28e,32o) DMRG-SCF from QICAS orbitals reaches the HF DMRG-SCF orbital space (5 of 6 geometries), no faster; m = 128 baselines are 50–70 mEh short and stuck at F60 (2026-12-08)

Runs: array `249604` (`28e32o_qicasDMRGSCF`: `249667`, `249792`, `249793`, `249794`, `249800`, `249604`), serial arrays `5779149` / `5779150`
(HF DMRG-CI / DMRG-SCF at m = 128), restart test `5778898`. Numbers in `analysis/ANO-RCC-VTZP/D2h/28e32o_trajectory.csv` and
`28e32o_timings.csv`; inventory in `02_copperox_runs.md`. Overlaps computed inline (|det(C_A S C_Bᵀ)| per irrep, as in §33).

* **Same minimum from both starts.** Started from the m = 64-reference QICAS orbitals, the m = 256 DMRG-SCF converges to the
  orbital space of the HF-started one: active |det S| 0.998–0.999 (every irrep 1.00), inactive 0.9997–0.9999, the same
  occupation pattern (5 above 1.99, 10–11 between 0.3 and 1.99, 16 below 0.04). Both are equally far from the QICAS start
  (|det S| ≈ 0, b2u ≈ 0.01, as in §33). So §33's DMRG-SCF minimum is not an artefact of the HF start.
* **Its energy is 6.6 / 7.9 / 8.0 mEh (0.18–0.22 eV) lower** at F00 / F20 / F40. In the same space this is the DMRG at m = 256,
  not the orbitals: a finite-m MPS depends on the active-orbital basis and on its history. It is ~10 % of the m = 128 → 256 shift
  (50–70 mEh, below), and it varies by 1.4 mEh along F00–F40 (≈ 0.9 kcal mol⁻¹ on the profile). Read the m = 256 DMRG-SCF
  profiles as ± a few kcal mol⁻¹.
* **[cluster]** **No saving.** 34 / 64 / 22 macro-iterations against 22 / 26 / 30 from HF; 7.0 / 6.6 / 4.5 h against 5.0 / 4.6 / 7.3 h
  (different nodes; §13). QICAS orbitals are not a better DMRG-SCF guess for this target, consistent with §33/§34: they
  share the strongly occupied orbitals but need the whole correlating shell re-chosen.
* **m = 128 is far from converged for the (28e,32o) target.** On HF orbitals the CI moves 4–10 mEh from m = 128 to 256, the
  DMRG-SCF 50–69 mEh. F60 is stuck at m = 128 in both (CI +29 mEh, SCF +86 mEh, 131 macro-iterations) while its orbital space
  matches m = 256 (|det S| 0.99): a stuck MPS, not a wrong orbital solution. The m = 128 DMRG-SCF profile is unusable
  (F60 above F40). The m = 256 numbers stay the baseline; whether they are converged in m is open.
* **Restart path verified** (`5778898`): a second &DMRGSCF with `donotdelete = 1` inside DMRGSettings loads the checkpoint,
  resumes at the next sweep at the previous energy, and `nsweeps` adds to the sweeps already done (`02_copperox_runs.md`, restart test).
  Chained m ramps on fixed orbitals are now possible without a cold start.

* **Complete array (F60/F80/F100 added 2026-12-08, `249794` / `249800` / `249604`).** F60 and F100 are again in the HF
  orbital space (|det S| 0.998 / 0.999), 10.7 / 7.8 mEh lower. F80 is the only geometry where the two starts end in
  different spaces (b2u 0.54, about one orbital; 4.0 mEh lower). Across the six geometries the QICAS-start energy is lower by
  4.0–10.7 mEh, the spread (6.7 mEh ≈ 4 kcal mol⁻¹) being m = 256 MPS history. The QICAS-start profile is monotonic
  (+33.6 / +22.2 / +10.1 / +1.1 / +0.45 / 0 kcal mol⁻¹) and has no F80 dip; the HF-start one has one (−1.95). That dip is within
  this noise, so neither profile settles the shape near F80–F100.
* **Cost, all six:** 34 / 64 / 22 / 71 / 32 / 27 macro-iterations from QICAS against 22 / 26 / 30 / 27 / 49 / 121 from HF
  (7.0 / 6.6 / 4.5 / 8.7 / 4.9 / 5.2 h against 5.0 / 4.6 / 7.3 / 5.3 / 7.0 / 12.5 h). Faster at F40, F80 and F100, slower at the
  other three, 37 h against 41.7 h in total: no systematic saving.
  The energy settles much earlier than the convergence flag: it stays within 0.1 mEh of its final value from iteration
  21 / 19 / 15 / 21 / 22 / 12 (QICAS start) against 14 / 15 / 15 / 13 / 18 / 20 (HF start). The long runs (QICAS F20 64, F60 71;
  HF F100 121) spend 40–100 iterations on the gradient, not the energy. By that measure HF starts settle 3–8 iterations earlier at
  F00–F60, QICAS starts at F100.

Open: are the m = 256 DMRG-SCF energies converged in m? The m = 512 CI arrays (`249845`, `250645`) answer this for the CI. *They did not: see §36.*


## 36. m = 512 still fails, now from a warm m = 256 start; at m = 128 the QICAS orbitals are the better DMRG-SCF start (2026-12-09)

Runs: arrays `249845` / `250645` (m = 512 DMRG-CI warm-started from m = 256, QICAS / HF orbitals; `instructive_fails/`) and serial array
`5780742` (DMRG-SCF m = 128 from the m = 64-reference QICAS orbitals; `casscf_and_ci_runs/…/28e32o/D2h/`). Numbers in
`02_copperox_runs.md`, `analysis/ANO-RCC-VTZP/D2h/28e32o_trajectory.csv` and `28e32o_timings.csv`.

* **The m = 512 warm restart loads correctly and fails anyway.** The checkpoint loads, the sweep index carries on, and the first energy is
  the m = 256 one. Then every job runs **one** sweep. In 11 of 12 jobs the energy jumps up by 35–71 mEh at the 7th two-site update and
  never recovers. F20 HF leaves the physical sector (−3457.25 Eh) instead. All 12 end 5–312 mEh *above* their m = 256 start, and the
  §10 termination fires on that non-improving sweep. So the old m = 512 failure (§9, §10, the 243696 cold starts) is not about the cold start:
  warm, with `alpha_initial` 1e-4, it fails the same way.
  The m = 64 → 128 restart (`5778898`) had no such jump (largest rise 0.26 mEh).
  Not checked: why the 7th update, which may be the first bond where the m = 256 MPS was truncated, so the first one m = 512 can grow.
  **The (28e,32o) m = 256 numbers stay the best available; their m convergence is still open**, and the m256cold steps reproduce
  them to ≤ 0.5 mEh. The converged m = 256 MPS of all 12 jobs are kept, so a later attempt (`sweep_bond_dimensions` ramp,
  smaller `alpha`, or m = 384) need not redo m = 256.
* **At m = 128 the QICAS start beats the HF start on every count.** It ends at the same orbital space: active |det S| 0.98–0.998 against
  the HF-start m = 128 at F00–F60 and F100, inactive ≥ 0.997, and 0.98–0.997 against the QICAS-start m = 256 at all six geometries.
  F80 is again the exception (b2u 0.27 against the HF start, as at m = 256 in §35). Against the HF start:
  * **Lower energy** at every geometry, by 1–38 mEh. The 38 mEh is at F60, where the HF start was stuck (§35); from QICAS orbitals
    F60 is not stuck.
  * **Fewer macro-iterations** at 5 of 6 geometries: 23/18/30/38/48/21 against 31/41/33/131/35/26.
  * **[cluster]** **Less time**: 16.8 h against 22.9 h. Both arrays ran on the same serial partition, so this time comparison is fairer than the
    m = 256 one of §35.
  * **A monotonic profile**, +43.6 / +28.1 / +22.2 / +9.3 / +5.2 / 0 kcal mol⁻¹. The HF-start m = 128 profile is unusable (§35).
  It still lies 46–65 mEh above the QICAS-start m = 256, so the m = 128 profile is ~10 kcal mol⁻¹ too steep at F00 and F40 (+43.6 vs
  +33.6, +22.2 vs +10.1), and is not a substitute.
* **Reading.** At m = 256 the two starts were a wash (§35). At m = 128, where the MPS is easier to trap, starting from the QICAS orbitals
  avoids the trap the HF start fell into at F60 and saves ~25 % of the cost. That is one array per start, so it is a pattern to recheck,
  not a rule. The case for QICAS orbitals as a DMRG-SCF guess for this target is therefore robustness at low m, not speed at m = 256.


## 37. m = 1024 from the same warm m = 256 start fails worse, and goes sub-variational mid-sweep (2026-12-09)

Runs: array `252031` (m = 1024 DMRG-CI on the QICAS orbitals, warm-started from an in-job m = 256 cold step, `ietl_jcd_maxiter = 30`;
F00–F60 in `instructive_fails/`, F80/F100 cancelled during their m = 256 step). Numbers in `02_copperox_runs.md`.

* **Same failure point as m = 512 (§36).** The checkpoint loads, the sweep index carries on, and the first six two-site updates give
  the m = 256 energy. At the **7th update** the energy rises by 59–63 mEh at all four geometries, as for m = 512. The run then stops
  after **one** sweep, the §10 termination, so the 30-sweep budget is never used. Each job took 1.4–1.8 h in total.
* **Final energies are 42–397 mEh above the m = 256 start**: F00 +143, F20 +42, F40 +98, F60 +397.
* **New at m = 1024: the energy goes below the m = 256 value in mid-sweep, which a correct variational sweep cannot do.** The lowest
  values are −4445.9 (F00), −3455.95 (F20), −3467.0 (F40) and −3464.7 (F60) Eh, against ≈ −3455.6 Eh. Values like these mean the warm
  restarted state, or its environments, are corrupt, so this is a defect in the restart with a bond-dimension increase, not slow
  convergence. The m = 512 logs (§36) never go below the start. The defect grows with the jump in m.
* **`ietl_jcd_maxiter = 30` made no difference.** It was in effect (`props.h5` lists it, with m 1024 and nsweeps 30), so the
  Jacobi-Davidson cap of §36 is ruled out as the cause.
* **The m256cold steps reproduce the m = 512 jobs' m = 256 energies** (identical at F20–F60, 0.14 mEh lower at F00).
* **Reading.** With this QCMaquis (3.1.3/3.1.4 nag-compiler-fix build) and OpenMolcas interface, a warm restart that raises m from 256 is
  unusable for (28e,32o), and m = 64 → 128 (`5778898`) worked only because that jump is small, or because nothing was truncated
  there. To get larger m: start cold at that m, or grow m within one run (`sweep_bond_dimensions` ramp, no reload). Open: whether a
  small system (e.g. O2) shows the same sub-variational dip on a 256 → 1024 restart, which would separate a code bug from this system.

## 38. Cold m = 512 with no Jacobi-Davidson cap gets further, then breaks at the same update; every m ≥ 512 failure is at the 7th update (2026-12-09)

Runs: array `252095` (cold m = 512 DMRG-CI on the QICAS orbitals, the `243696` m = 512 settings plus `ietl_jcd_maxiter = 10000`).
F00 `252096` and F20 `252097` finished and are in `instructive_fails/`. F40/F60 were cancelled in sweeps 0–1 and F80/F100 while pending
(user). `props.h5` confirms m 512 and `ietl_jcd_maxiter 10000`.

* **Without the cap, Jacobi-Davidson converges every update in 20–90 iterations** (none unconverged). So the old cap of 10 cut most
  updates short, but lifting it does not fix m = 512.
* **The runs get further than the capped cold m = 512 of `243696` (1–2 sweeps).** F00 ran 5 sweeps, F20 4, with sweep energies falling
  normally. F00's sweep 3 ended at −3455.61828 Eh, **5.8 mEh below its m = 256** (−3455.61246): the first m = 512 below m = 256 in
  (28e,32o). F20's best (sweep 2, −3455.61015) was still 18.7 mEh above its m = 256 (−3455.62883).
* **Then each breaks at the 7th two-site update (microiteration 6, sites 6–7) of a later sweep.** Updates 1–6 leave the energy unchanged,
  and JD converges normally at the break (43–57 iterations).
  * F00, sweep 4: the energy drops 1.59 Eh in that one update, sub-variationally, and the sweep ends at −3457.62 Eh. The reported
    final energy is −3455.43999 Eh, **+172 mEh** above m = 256.
  * F20, sweep 3: the energy rises 26.5 mEh at that update and stays. Final −3455.58544 Eh, **+43 mEh**.
  * Both runs then stop on the non-improving sweep (§10).
* **Every m ≥ 512 failure so far breaks at this same update:** warm m = 512 (§36, 12 jobs, QICAS and HF orbitals), warm m = 1024 (§37),
  and now cold m = 512. So the cause is not the cold start, the noise, the JD cap or the jump in m. In the default orbital order
  (`props.h5`: `orbital_order` 1…32, `site_types` 0×6, 1×4, 2×4, 3×4, 4×6, 5×2, 6×4, 7×2), **site 6 is the first orbital of the
  second irrep**, so microiteration 6 is the first update fully past the first irrep boundary.
* **Reading (not yet checked):** something at that bond (the symmetry-block structure of the bond between the first two irreps)
  goes wrong once m is large, and a non-orthonormal or inconsistent environment there would also explain the sub-variational
  energies. Next checks: the bond dimension and sector count at bonds 5–7 across sweeps (checkpoint MPS of `252096`), and a run
  with a different `orbital_order` (irreps interleaved, or Fiedler) to see whether the break moves with the boundary.

## 39. Fiedler ordering fixes m = 512 at F20–F100, and at m = 256 the order alone moves the energy by up to 23 mEh; F00's Fiedler order traps the DMRG (2026-12-11)

Runs: arrays `252611` (cold m = 512 DMRG-CI on the QICAS orbitals, `Fiedler=ON`, `ietl_jcd_maxiter = 10000`) and `5783546`
(the same at m = 256, serial). F20–F100 of both are filed under `qicas_runs/…/28e32o/D2h/28e56o/`, both F00 in `instructive_fails/`.
Numbers and job ids are in `02_copperox_runs.md`. "Default" below means the archived default-order m = 256 (`243696`/`243708`).

| F | m256 default / Eh | m256 Fiedler − default / mEh | m512 Fiedler − m256 Fiedler / mEh | m512 Fiedler − default / mEh |
|---|---|---|---|---|
| F00 | −3455.61239 | **+100.0** (stuck, killed) | −99.1 | **+0.9** (stuck) |
| F20 | −3455.62883 | −23.1 | −6.0 | −29.1 |
| F40 | −3455.63918 | −17.6 | −6.5 | −24.2 |
| F60 | −3455.64597 | −0.8 | −13.8 | −14.6 |
| F80 | −3455.64908 | −11.3 | −7.8 | −19.1 |
| F100 | −3455.64660 | −15.7 | −5.2 | −20.9 |

* **The §38 break is gone with Fiedler order.** None of the 10 completed Fiedler runs (5 at m = 512, 5 at m = 256) has an energy
  jump > 1 mEh after the guess, and no energy anywhere falls below the converged value by more than ~1 mEh. All ended
  on the convergence test after 10–24 sweeps, with `_RC_ALL_IS_WELL_`. So the failure of §36–§38 was tied to the default
  order (irrep-blocked, break at the first irrep boundary), not to m = 512 as such.
* **At m = 256 the order alone moves the energy by 11–23 mEh** (F20, F40, F80, F100). The archived default-order m = 256 points
  are therefore not just short of m convergence, they are short in a way that depends on the order, by up to 14 kcal mol⁻¹.
  F60 gains only 0.8 mEh from the order. It then gains the most from m (13.8 mEh), so its m = 256 Fiedler point is probably trapped too.
* **m = 512 Fiedler lies 5–14 mEh below m = 256 Fiedler**, so even with a good order the CI is not converged in m at 512.
* **The profile at fixed QICAS orbitals is not converged.** Relative to F100, in kcal mol⁻¹, F20/F40/F60/F80 are:
  * default m = 256: +11.2 / +4.7 / +0.4 / −1.6;
  * Fiedler m = 256: +6.5 / +3.4 / +9.7 / +1.2;
  * Fiedler m = 512: +6.0 / +2.6 / +4.3 / −0.4.

  The relative energies move by 5–9 kcal mol⁻¹ with order and m, and the m = 512 profile is not monotonic. The DMRG-CI on QICAS
  orbitals was already 6 eV above the DMRG-SCF (§33), so this series is a test of the DMRG, not a profile to quote.
* **F00 is the exception: its Fiedler order traps the DMRG at both m.** OpenMolcas takes the order from the mutual information of
  a QCMaquis starting-guess run (m = 320, 4 sweeps, default order). At F00 that guess itself is fine: −3455.6157 Eh, already 3.3 mEh
  *below* the default m = 256. The Fiedler order it gives, however, is unlike the other five geometries. It starts
  `30,13,14,29,12,28,…`, against `18,31,32,17,25/26,…` at F20–F100. In that order:
  * **[cluster]** m = 256 converged in 16 sweeps to −3455.51240 Eh, 100 mEh above default. The job was then killed (`rc=-9`) while measuring
    the 1-RDM (MaxRSS 298 GB against a 250G request; sacct still says `COMPLETED 0:0`), so it wrote no `.h5`.
  * m = 512 crept down for 30 sweeps (8.1 h) to −3455.61152 Eh, **0.9 mEh above default m = 256**. By the matched-m rule
    (README) a larger m above a smaller m is stuck, so it is not accepted.
* **Reading.** For (28e,32o) on these orbitals, the orbital order matters as much as m between 256 and 512. Fiedler is the working
  order at 5 of 6 geometries. To close F00: run m = 512 (and m = 256) with an explicit `orbital_order` taken from a neighbouring
  geometry (F20's), or redo the Fiedler step from a longer/larger guess. Any m = 1024 attempt should be cold and Fiedler-ordered,
  never a warm restart (§37).

### 16e14o from the in-plane (28e,29o) reference at m = 64 (`252654`/`252655`, 2026-12-09/10)

Target A on `29o`, tol 1e-2, the §29 recipe at m = 64. It closes **41.3 / 42.0 / 41.6 / 41.3 / 40.1 / 42.6 %** of the CASCI→CASSCF gap
(F00…F100), against 41.5 / 41.9 / 41.3 / 41.0 / 39.8 / 42.4 % at m = 16 (§29). Larger m buys ≤ 0.3 points: in 29o the answer is
settled by m = 16, as §30 found for 36o by m = 32. QICAS → CASSCF reproduces the plain CASSCF exactly at F00–F80. At F100 it ends
**1.27 mEh below** it, a slightly different CASSCF minimum (the F100 baseline is the §20 trouble spot again, here only mildly).

## 40. Cold m = 1024 in default order fails at 5 of 6 geometries; the break moves to the next irrep boundary (microiteration 10); F60 gives the first m = 1024 point below m = 512 (2026-12-14)

Runs: array `253319` (cold m = 1024 DMRG-CI on the `scan_ref64/` QICAS orbitals, default order, `ietl_jcd_maxiter = 10000`; the
`252095` input with only m changed). Numbers and job ids are in `02_copperox_runs.md`. F60 is filed under
`scan_ref64/CI_m1024cold/`, the other five in `instructive_fails/`. `props.h5` confirms m 1024, `ietl_jcd_maxiter` 10000, order 1…32.

* **A cold start and an uncapped Jacobi-Davidson do not rescue the default order at m = 1024.** JD converged every update (≤ 192
  iterations). Still, F00, F20, F40 and F100 each fell sub-variationally in one update (by 8 Eh, 444 Eh, 621 Eh and 70 Eh) and ended
  on a non-improving sweep (§10). F80 jumped +41 / −152 / +304 mEh in its first full sweep and stopped there. Reported finals are 59–559 mEh
  above each run's own best sweep end, so those `.h5` energies are unusable.
* **The break is no longer at microiteration 6.** All catastrophic drops start at **forward microiteration 10** (sites 10–11). In
  the default order (`site_types` 0×6, 1×4, 2×4, …) site 10 is the **first orbital of the third irrep**, just as site 6 (the §38
  break) is the first of the second. So at m ≥ 512 the default order breaks at an irrep boundary, and at m = 1024 at the next one.
  Backward microiteration m acts on sites 61 − m (31 bonds); anomalies seen there (m = 51 → site 10, m = 34 → site 27) fall on the
  same sites as the forward ones, which supports a site-local fault rather than a sweep-direction one.
* **A second, milder recurring defect at forward microiteration 27** (sites 27–28, inside irrep 6, not on a boundary): in nearly
  every sweep of every run the energy rises 22–38 mEh there and the backward half recovers it. At F60 sweep 5 it was a −1.59 Eh dip
  that also recovered (backward microiteration 34 = site 27). F60 also rises ~9 mEh at microiteration 8 each sweep. Why site 27 is not
  yet understood.
* **Before breaking, m = 1024 does gain.** Best sweep ends below the default m = 256: F00 −26.7, F40 −20.5, F60 −18.1, F100 −5.4 mEh.
  Against Fiedler m = 512 (§39) only F60 is lower (−3.6 mEh, −3455.66411 Eh, the first m = 1024 below m = 512). F40 and F100 were
  still 3.7 and 15.5 mEh above it when they broke. F00's best (−3455.63917) is 27.7 mEh below its stuck Fiedler m = 512, so a good
  F00 m ≥ 512 energy exists and the F00 Fiedler order (§39) is what traps it.
* **F60 is a usable point, with a caveat:** 10 sweeps, last change +0.05 mEh, but sweep 5 went 1.6 Eh sub-variational mid-sweep before
  recovering. Treat it as a bound, not a converged m = 1024 value.
* **Cost [cluster]:** 1.7–6.5 h, MaxRSS ≈ 216 GiB at every geometry (600G requested). Wall time per sweep 0.5–0.9 h in the healthy runs (F20, whose 2 sweeps went sub-variational, 1.9 h).
* **Reading.** This settles §38's question: the default-order failure is tied to the irrep-block boundaries and gets worse with m, not
  a cold/warm or JD-cap effect. The next m = 1024 should be cold and Fiedler-ordered (F20's order for F00, §39), with ≥ 250G.
