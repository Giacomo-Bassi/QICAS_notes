# Cu2O2 run inventory

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

System: Cu2O2(2+), D2h, `Cu.ANO-rcc-VTZP / O.ANO-rcc-VTZP`, DKH2 + AMFI + RICD,
singlet, geometry `F00`. 72 electrons, 178 MOs. That is the `ANO-RCC-VTZP/…/D2h`
part of the archive; the other basis sets and symmetries are listed under
*Basis sets and symmetry* below.

**[cluster]** `F00`…`F100` is the standard Cu2O2 isomerisation coordinate:
`F00` = **bis(μ-oxo)** (Cu–Cu 2.80 Å, O–O 2.30 Å), `F100` = **μ-η²:η²-peroxo**
(Cu–Cu 3.60 Å, O–O 1.40 Å), linearly interpolated in 20 % steps
(Cu–Cu = 2.80 + 0.80f, O–O = 2.30 − 0.90f). **Every point is D2h** — verified
numerically for all six files; see §21 for the `F60` typo that briefly made it
look otherwise. All six geometries are now correct and `prep_dir/` and
`template_files/geoms/` are byte-identical (2026-09-07).

**Two geometry scans have been run**, both m = 128 / tol 1e-8, differing only in
the reference space:

| scan | geometries | runs |
|---|---|---|
| 23o | F00, F20, F40, F60, F80, F100 — **complete** | `218595`, `220566`, `220565`, `220595`, `220563`, `220562` |
| 29o | F00, F20, F40, F60, F80, F100 — **complete** (`F40` = `220591`, not yet in §19) | `219596`, `220592`, `220591`, `220594`, `220589`, `220588` |

What they showed is §19 (the gain is flat along the path once the reference is
big enough) and §20 (the `F100` baseline CASSCF collapsed).
Target CAS: **(8e,8o)**, `Ras2 = 2 0 2 0 2 0 2 0`, in every QICAS run except one.
`221036` (2026-09-11) also runs a **(16e,14o)** target, `Inactive = 7 4 4 2 5 3 2 1`,
`Ras2 = 4 0 3 0 4 0 3 0`, on the same reference (§24). The (16e,14o) plain
CASSCF/CASCI baselines exist at all six geometries. Since 2026-11-01 two more (16e,14o) windows exist,
`16e14oB1` and `16e14oB2`, with out-of-plane orbitals (§29). A target tag may now
carry a variant after its size.

### Two targets per run (from `221036` on)

A run can now carry one QICAS answer per target space on a shared reference. The
input names the files after the target: `<run>.8e8o_qicas.h5`,
`<run>.8e8o_qicas_casCI.h5`, `<run>.16e14o_qicas_casSCF.h5`, and so on, not
`SU2_qicas*`. The run name no longer carries the target either
(`Cu2O2_qicas_F00_m16_29orbs_221036`). `sort_results.sh` files each set under its
own `qicas_runs/<target>/<ref>/<run>/`, and every analysis treats each
(run, target) pair as a calculation of its own. `qicas_report.csv` gives such a
run one row per target, told apart by `target_cas`.

The target in a file name is what the input *asked* for. `sort_results.sh` checks
it against the RASSCF block the file was copied from and warns on a mismatch
(§1); the report and plots flag it again.

### Basis sets and symmetry (from 2026-09-15)

The archive files every run under its **basis set** and its **point group**, both
read from the log: `<tree>/<basis>/<space>/<symmetry>/…`. A (basis, symmetry)
pair is a flavour. Flavours never share a baseline, a zero, a bound or a figure
([`05_tooling.md`](05_tooling.md), §25).

| flavour | runs | notes |
|---|---|---|
| `ANO-RCC-VTZP` / D2h | every run up to `221036` — 56 runs, 57 calculations | the project so far; 178 MOs |
| `ANO-RCC-VQZP` / D2h | `221364` (30e,56o) m = 16, (8e,8o) + (16e,14o) targets, no in-run baselines; `221402` (8e,8o) and `221365` (16e,14o) plain CASSCF/CASCI, all `F00` | 300 MOs (`58 36 45 26 49 30 36 20`). Same per-irrep `Inactive`/`Ras2` as the VTZP `220912` (read from both logs). Whether that window selects the same kind of orbitals in the bigger basis is open (§26) |
| **[cluster]** `ANO-RCC_Cu-10s9p8d5f4g_O-8s7p4d3f` / D2h | `221401` (`Cu2O2_16e14o_F00_cas_large`): (30e,56o) m = 16, (8e,8o) + (16e,14o) targets, in-run baselines, `F00`. Finished 2026-09-15 in 1 h 41 min | 436 MOs (`86 52 64 38 74 42 52 28`), Cu 10s9p8d5f4g / O 8s7p4d3f, **not** a superset of VQZP (no Cu h, no O g). Same window as the VTZP and VQZP runs. First run with **per-target baselines** (`8e8o_no_qicas_casSCF`, …). It started before `run_molcas_slurm.sh` copied those back, so the four were copied out of its scratch by hand (byte-identical) before sorting. Result: §26 |

With `220912`, `221364` and `221401` the same (30e,56o) m = 16 calculation exists
in three basis sets. `plot_basis_sets.py` draws it
(`analysis/basis_set_comparison_D2h_F00.png`), and §26 is what it shows.
| `ANO-RCC-VTZP` / C1 | `221411` (F00 of the scan `221410`): (32e,48o) m = 16, (8e,8o) + (16e,14o) targets, per-target baselines | first nosym point, §28. `221414` (F60) has finished but is not sorted; F20, F40, F80 and F100 were still running on 2026-09-15 |

`221403` (`Cu2O2_qicas_F00_m16_56orbs_large`) was cancelled after 16 min.

`221441` (`Cu2O2_16e14o_F00_cas_DZP`, `ANO-RCC-VDZP`, 96 functions,
`22 11 15 6 18 9 11 4`) stopped in `&DMRGSCF` with `_RC_INPUT_ERROR_`. The copied D2h
(30e,56o) window needs 2 + 14 = 16 orbitals in b2u, which has 15, and 1 + 14 = 15
in b3g, which has 11. Only its four plain CASSCF/CASCI baselines finished. The sort
refuses a run that did not finish cleanly, and the directory has since been
removed. A DZP reference needs a window that fits the basis, chosen by the §27
criterion.

Six reference active spaces have been used for the DMRG-CI:

| tag | `Inactive` | `Ras2` | reference space |
|---|---|---|---|
| (default) | `6 2 4 2 6 2 2 1` | `7 3 3 0 5 2 3 0` | **(22e,23o)** |
| `_LAS` (before 2026-09-01) | `4 1 2 2 3 1 1 1` | `11 10 10 0 12 10 10 0` | **(42e,63o)** |
| `_LAS` (from `219595` on), `_29orbs` (`221036`) | `5 4 2 2 4 3 1 1` | `8 0 6 0 8 0 7 0` | **(28e,29o)** |
| `_XLAS` | `4 4 2 2 4 3 1 1` | `10 0 10 0 10 0 10 0` | **(30e,40o)** |
| `_XXLAS` (from `220022` on) | `4 4 2 2 4 3 1 1` | `14 0 14 0 14 0 14 0` | **(30e,56o)** |
| `_80orbs` (from `220677` on) | `4 4 2 2 3 3 1 1` | `20 0 20 0 20 0 20 0` | **(32e,80o)** |

`_XXLAS` grows `_XLAS` by four orbitals in each of ag/b2u/b1u/b3g and freezes the
same 21 inactive orbitals, so it strictly contains it. Like the 29- and
40-orbital spaces it gives **zero** active orbitals to b3u, b1g, b2g and au, so
it still cannot test whether entanglement lives there (§8 caveat 1, §11).

`_80orbs` grows `_XXLAS` by six orbitals in each of the same four irreps **and
un-freezes one b1u orbital** — `Inactive` is `4 4 2 2 3 3 1 1`, not the
`4 4 2 2 4 3 1 1` of every `_XXLAS` run. That is why it is **(32e,80o)** and not
(30e,80o): two more electrons come out of the core. It still strictly contains
56o (frozen set a subset, active set a superset, verified irrep by irrep), so the
variational chain holds — but note the trap: this is the same `Inactive` line
that made `220027` an accidental sixth space (§17). Here it is deliberate and
identical in all three runs. **It is the fourth space with zero active orbitals
in b3u, b1g, b2g and au** — 29o, 40o, 56o and 80o all share that blind spot
(§22).

Which run used which is in `analysis/qicas_report.csv` (`ref_orbitals`), read
from the log — do not infer it from the tag.

**The 40-orbital m-ladder is one run per bond dimension** since 2026-09-07. It
briefly held two runs each at m = 8 and m = 16 (`219768`/`220390`,
`219769`/`220391`); the older of each pair was deleted after they were shown
identical to ~1e-11 eV (§17 correction).

**The 2026-09-07 scan batch carries no tag at all.** `220588`, `220589`, `220592`
and `220594` are named `Cu2O2_qicas_8o8e_F<nn>_m128_<jobid>` with nothing to say
they ran the **(28e,29o)** space, while the visually identical `220562`,
`220563`, `220566` and `220595` ran **(22e,23o)**. Two runs of the same geometry
whose names differ only by job id can be in different reference spaces. This is
the seventh case; `sort_results.sh` files by the log for exactly this reason.

**The `_LAS` tag no longer means one thing.** On 2026-09-01 the reference space
was changed from (42e,63o) to (28e,29o) without renaming the runs. The new space
is *not* a subset of the old name's meaning — see the containment table below.
Check `Inactive`/`Ras2` in the log before comparing two `_LAS` runs.

Containment (active orbital index ranges per irrep, `ag b3u b2u b1g b1u b2g b3g au`):

| space | ag | b3u | b2u | b1u | b2g | b3g |
|---|---|---|---|---|---|---|
| (8e,8o) target | 10–11 | — | 5–6 | 8–9 | — | 3–4 |
| 23o | 7–13 | 3–5 | 5–7 | 7–11 | 3–4 | 3–5 |
| 29o | 6–13 | — | 3–8 | 5–12 | — | 2–8 |
| 40o | 5–14 | — | 3–12 | 5–14 | — | 2–11 |
| 56o | 5–18 | — | 3–16 | 5–18 | — | 2–15 |
| 80o | 5–24 | — | 3–22 | **4–23** | — | 2–21 |
| 63o | 5–15 | 2–11 | 3–12 | 4–15 | 2–11 | 2–11 |

The target (8e,8o) sits inside all six references, and 23o, 29o and 40o all sit
inside 63o. **23o and 29o are not nested in either direction**: 29o drops the
three b3u and two b2g orbitals that 23o has, and adds ten elsewhere. So their
energies carry no variational relation to each other. **29o ⊂ 40o ⊂ 56o ⊂ 80o** — that
chain is the backbone of the project, because it is what makes the reference
energies comparable and lets a broken run be caught (findings §11, §14, §16).
None of the four contains 23o, since all have nothing in b3u/b2g/au.
`qicas_report.py` checks the containment irrep by irrep rather than trusting the
orbital counts.

## Runs

**Per-run numbers are not kept here.** They live in
`Implementation_data/CopperOx/analysis/qicas_report.csv`, regenerated by
`run_analysis.sh` every time a run lands. What this file records instead is the
part that is *not* in the CSV: which reference space a tag refers to, and the
runs that no longer exist on disk.

```bash
./py4qiqas/run_analysis.sh          # refresh the CSV and all four plots
column -s, -t analysis/qicas_report.csv
```

Two constants worth knowing, because a change in either means something upstream
broke rather than a new result:

* `no_qicas_casSCF` = **-3455.45763690 Ha** — the zero of every VTZP D2h
  (8e,8o) `F00` plot.
* `no_qicas_casCI` = **-3455.36107549 Ha**, +2.628 eV.

Both are bit-identical in every run **that computes them** in that basis and
symmetry: the SCF and the two baseline RASSCF steps do not depend on any DMRG or
QICAS setting. Another basis or symmetry has its own.

**[cluster]** **The `_80orbs` batch (`220677`-`220679`) does not compute them.** Its workflow
drops the plain CASSCF/CASCI steps — three RASSCF blocks in the log instead of
four, no `no_qicas_casSCF`/`no_qicas_casCI` COPY lines, no such `.h5` in the run
directory. `sort_results.sh` files it with `baseline: nothing to sort` and the
analysis lends it `F00`'s shared baseline from `218518`, so every energy is still
right. The one thing that is lost is the **cost ratio**: `plot_qicas_timings.py`
skips a run with no baseline of its own, because §13's ×-figure is defined
against that run's own CASSCF precisely so node-to-node variation cancels. Put
the two steps back in the next input — they cost ~10 s (§22).

### Runs deleted from disk — this is the only record

**[cluster]** `qicas_report.py` cannot regenerate these, and their QCMaquis scratch logs went
with them. Findings §1, §2, §6 and §7 rest on them.

| run | space | what it was | why it matters |
|---|---|---|---|
| **[cluster]** `219448` (deleted 2026-09-02) | 63o, m = 50 | OOM-killed at sweep 71, `rc = -9`, after 4 h 41 m | finding §6 — the 2-RDM measurement blew an 80 GB request by ~19× |
| `219449` (deleted 2026-09-02) | 63o, m = 128 | ran 6 h 21 m; reference -3455.15677 Ha, **≥ 8.14 eV above a space it contains**; FQI 2.424; target space silently became (10e,8o) | findings §1, §2, §7 — the unconverged-reference failure mode |
| `219597` (deleted 2026-09-02) | 29o | labelled `m512`, actually ran `max_bond_dimension = 50` — byte-identical to `219595` | the mislabel pattern below; re-run properly as `219698` |
| `220024` (deleted 2026-09-04) | 40o, m = 50 | labelled `_XXLAS`, actually ran the 40-orbital space — an accidental repeat of `219703` | finding §17 — it is the only measurement of run-to-run reproducibility: 7 meV on the reference, 0.4 meV on the answer |

### The (16e,14o) window batch, 2026-11-01 (`230043`–`230091`)

48 runs, 54 calculations, on two **(28e,29o)** references of one size: `29o`
(in-plane, the `221036` window) and `29oop` (out-of-plane b3u/b1g in, Cu 3p out).
They carry three **(16e,14o)** targets, also of one size: A = `16e14o` (the
existing in-plane target) and two out-of-plane variants, `16e14oB1` and
`16e14oB2`. Windows, families and results are in findings §29. The tag in the
run name (`_29o_`, `_29oop_`, `_29oopB_`, `_tol2`/`_tol8`) was correct in every
log this time.

* The archive keeps the two references apart by **name**, not folder. Both sit
  under `reference_runs/ANO-RCC-VTZP/28e29o/` and `qicas_runs/…/28e29o/`; the
  analysis names the out-of-plane window `29oop` from its `Inactive`/`Ras2`
  (`qicas_report.REFERENCE_NAMES`). The B targets have their own folders:
  `qicas_runs/ANO-RCC-VTZP/16e14oB1/`, `casscf_and_ci_runs/ANO-RCC-VTZP/16e14oB1/`,
  and the same for B2.
* **[cluster]** `230043` (`F20_targetB_cas`, plain CASSCF of A/B1/B2 on one node) is not
  archived. Each of its three CASSCFs equals one already held, to 0.0 Eh.
* The loose run folders are still in `Implementation_data/CopperOx/`. They have
  been checked and may be deleted.

### The (28e,36o) reference batch, 2026-11-02 (`231059`–`231075`, `231173`–`231360`)

24 runs, 48 calculations, on one **(28e,36o)** in-plane reference (`36o`: the
29o window grown at the top in ag/b2u/b1u/b3g, `Ras2 = 9 0 9 0 10 0 8 0`). There
are two targets, (8e,8o) and (16e,14o) A, at m = 8/16/32/64, tol 1e-2, all six
geometries. Inputs come from `py4qiqas/make_36o_inputs.py` (families `36o_tol2` and
`36o_tol2_m32m64`). Results are in findings §30.

* Only the m = 8/16 runs carry baselines. They match the archived ones, so
  nothing new was filed under `casscf_and_ci_runs/`.
* Archive: `reference_runs/ANO-RCC-VTZP/28e36o/D2h/` and
  `qicas_runs/ANO-RCC-VTZP/{8e8o,16e14o}/D2h/28e36o/`.
* The 12 loose m = 32/64 folders were deleted on 2026-11-03, after sorting.
  Every file had a byte-identical archive copy except `<run>.qicas.h5` (a
  duplicate of `<run>.16e14o_qicas.h5`) and `run_scripts.log` (plot-script log).

### The (36e,42o) reference batch, 2026-11-02/03 (`231121`–`231128`, `231174`, `231441`–`231445`, `231466`, `231517`–`231544`)

24 runs on one **(36e,42o)** reference: `42o` is 36o plus the out-of-plane
`b3u` 3–5 and `b1g` 1–3, `Ras2 = 9 3 9 3 10 0 8 0`. There are two targets,
(16e,14o) A and **(20e,18o) = A ∪ B2**, at m = 8/16/32/64, tol 1e-2, all six
geometries. Inputs come from `py4qiqas/make_42o_inputs.py` (families `42o_tol2`,
`42o_tol2_m32m64`). Results are in findings §31.

* **Baselines:** none in the job. A uses the archived ones. (20e,18o) has its
  own family, `20e18o_base` (`231122`–`231133`, one job per geometry, plain
  CASCI + CASSCF), filed under `casscf_and_ci_runs/ANO-RCC-VTZP/20e18o/D2h/`.
  All six geometries are complete (2026-11-09). F20 and F60 (`231130`,
  `231132`) had been filed early as CASCI-only halves (`--stopped`); their
  finished CASSCFs (25 and 43 iterations) were added by hand, the log replaced
  (the old one was a byte-exact prefix) and the `.stopped` markers deleted.
* **(20e,18o) QICAS CASSCF:** absent everywhere. At m = 8/16 it was stopped by
  hand at iteration 13 (~20 h in). The `.stopped` marker and
  `…_casSCF_stopped_it13.RasOrb` sit in the run folders. The m = 32/64 inputs
  leave it out.
* **Archive:** `reference_runs/ANO-RCC-VTZP/36e42o/D2h/` and
  `qicas_runs/ANO-RCC-VTZP/{16e14o,20e18o}/D2h/36e42o/`.
* **[cluster]** **Scratch:** cleaned on 2026-11-04. No `results_state.0.h5` was kept, as for
  every filed run. The sweep history is in the archived `.QCMaquis.log`.

### The (40e,60o) reference batch, 2026-11-04 (array `232307`) — 4 of 24 finished, 20 killed, none rerun

**[cluster]** 24 jobs on one **(40e,60o)** reference, `60o`, at m = 8/16/32/64, tol 1e-2, all
six geometries. Inputs come from `py4qiqas/make_60o_inputs.py` (one family,
`60o_tol2`, `prep_dir/joblist_60o_tol2.txt`). Array task i is line i + 1 of the
job list: tasks 0–5 are m = 8 F00…F100, 6–11 m = 16, 12–17 m = 32, 18–23 m = 64.
Each task gets its own job ID, and that ID goes into the run directory name. The
IDs are **not** `232308` + i: they run `232308`–`232314`, `232343`…`232414`, and
the last task (F100 m64) carries the array ID `232307` itself.

**Outcome (checked 2026-11-09).** Only tasks 0, 21, 22, 23 finished:
F00 m8 (`232308`), F60 m64 (`232409`), F80 m64 (`232414`), F100 m64 (`232307`).
They are archived and analysed. No m-series is complete at any geometry.

* **[cluster]** **Why the other 20 died.** All 20 were SIGKILLed (`rc=-9` in `dmrgscf`) after the
  reference sweeps had finished, during QCMaquis `Measuring twoptdm`. That is the full
  60-orbital 2-RDM, which QICAS needs for the FQI terms. Its working memory grows
  past 800 GB and keeps growing.
* **[cluster]** **What decided survival.** Slurm packed two 500G jobs onto each 2 TB
  `httc_high_mem` node (`OverSubscribe=OK`, and the 500G was never enforced). When
  both jobs on a node reached the 2-RDM together, the node ran out of memory. The
  survivors measured theirs alone on the node: `_0` on s03 the whole time, and the
  three m64 runs after their partners had died. Bond dimension does not matter.
* **[cluster]** **Slurm hides it.** Slurm records every task as `COMPLETED 0:0`, and MaxRSS reads
  ~100–137 GB. The visible error in `prep_dir/Cu2O2_60o_tol2_<i>.slurmerr` is the
  post-processing `KeyError: 'Energy (eV)'`, which is only a side effect (no `.h5`
  was written).
* **[cluster]** **The rerun never ran.** `232421_[1-20]` (`Cu2O2_60o_tol2_ex`, `--exclusive`,
  32 CPUs, QOS `httc_mid_hm`, submitted 2026-11-04 18:10) sat pending on
  `QOSMaxCpuPerJobLimit` for five days. It was cancelled on 2026-11-09 without
  starting a task.
* **[cluster]** **What was deleted.** The 20 dead run folders were deleted on 2026-11-05, and their
  scratch on 2026-11-09. They had no results, so nothing usable was lost. The killed
  references' energies are gone with the logs.
* **[cluster]** **To rerun,** each job needs a whole 2 TB node to itself. `--exclusive` under
  `httc_mid_hm` breaks the QOS CPU-per-job cap, so this needs a different QOS or
  request, or a 2-RDM measured in index blocks (unexplored).

**The window.** `60o` is the (36e,42o) `42o` window, `Ras2 = 9 3 9 3 10 0 8 0`,
with two additions:

* the out-of-plane `b2g` 3–4 and `au` 1–2, which no earlier D2h window had
  (`b2g` 3 and `au` 1 are occupied, hence 40e);
* virtual orbitals on top: `ag` 15–20, `b3u` 6–9, `b1u` 15–16, `b3g` 10–11.

| | ag | b3u | b2u | b1g | b1u | b2g | b3g | au |
|---|---|---|---|---|---|---|---|---|
| Inactive | 5 | 2 | 2 | 0 | 4 | 2 | 1 | 0 |
| Ras2 | 15 | 7 | 9 | 3 | 12 | 2 | 10 | 2 |
| active | 6–20 | 3–9 | 3–11 | 1–3 | 5–16 | 3–4 | 2–11 | 1–2 |
| smallest gap at the top cut over F00…F100 (eV) | 10.02 | 14.92 | 10.19 | 15.93 | 11.66 | 15.02 | 25.18 | 18.56 |

* **Chosen by the §27 rule alone.** Every cut sits in an SCF MO-energy gap of
  ≥ 10 eV at all six geometries. The bottom cuts are 42o's (≥ 48 eV) plus
  `b2g` 2|3 at 78 eV. The occupation per irrep, `10 4 5 2 8 3 3 1`, is the same
  at every geometry, so one `SOCC` serves all six.
* **What it contains.** It holds 42o irrep by irrep, so also 36o and 29oop, and
  both targets; the generator asserts this.
* **Cu 3p.** The four in-plane Cu 3p stay active, as in 42o; the out-of-plane
  `b3u` 2 and `b2g` 2 stay inactive.
* **Other sizes considered.** ~60 orbitals was the size asked for. With every
  cut ≥ 10 eV the window comes out at exactly 60. Going larger would need a
  cut below 10 eV (e.g. `b3u` 8|9 at 7.7 eV) or bigger steps (`ag` to 21 at
  13.5 eV).

**What each job runs:** SCF, the DMRG-CI reference (with `MEASURE[2rdm]`), then
for each of (16e,14o) A and (20e,18o) one `&QICAS` (`HYBR`) and **only the CASCI
on the QICAS orbitals**. There is **no QICAS CASSCF.** That step, for
(20e,18o), ran over a day on 42o, and the 42o m = 8/16 jobs had it stopped by
hand at iteration 13, ~20 h in (findings §31). Files per run: `ref_dmrgCI.h5`,
`{16e14o,20e18o}_qicas.h5`, `{16e14o,20e18o}_qicas_casCI.h5`.

**Baselines are not in these jobs.** The (16e,14o) A baselines are archived;
the (20e,18o) ones are the `20e18o_base` family (`231122`–`231133`). On
2026-11-04, F20, F60 and F100 of that family (`231130`, `231132`, `231122`) were
still running their CASSCF; all three are complete and archived as of 2026-11-09.

**[cluster]** **Resources:** the same as 42o: `httc_high_mem` / `httc_mid_HM`, 500 G,
32 cores, 4-23:55. Seven run at once (`QOSMaxJobsPerUserLimit`). For timing,
the 42o DMRG took 21–23 min at every m and its (20e,18o) CASCI on QICAS
orbitals took 3–4 h (one outlier, 12.4 h). That CASCI does not depend on the
reference size, so it is likely to dominate here too.

**[cluster]** **Where the gaps came from.** The archive keeps no `scf.h5`, and the SCF section
of the log prints virtual orbitals only up to about `ag` 13, too few to set a
top cut. F20/F60/F100 came from the scratch of the running `20e18o_base` jobs.
F00/F40/F80 came from an SCF-only job (`232304`, run in a temporary directory,
not kept), whose SCF energies equal the archived 42o ones to every printed
digit. `make_60o_inputs.py --gaps <scf.h5 …>` reprints the table from any set of
`scf.h5`.

### The (28e,32o) target batch, 2026-11-25 → 12-08 (`241940`–`249800`, `5778898`–`5780277`)

*Merged 2026-12-11 from the snapshot-side notes (written 2026-12-09 against the
`Implementation_data_27Nov2026`/`_08Dec2026` copies). Later cluster-side entries in this
file and findings §38–39 supersede it where they disagree; notably m = 512 with Fiedler
ordering is no longer broken at F20–F100.*

**[cluster]** **Where it is.** Only `Implementation_data_08Dec2026/CopperOx/` holds the sorted
batch. `Implementation_data_27Nov2026/CopperOx/` holds just the six first
`…_56oDS_m64_dmrg512_*` folders, loose at the top level and partly copied
(empty `.chkpfiles/`). The two snapshots differ in this batch only. The 08Dec
`analysis/qicas_report.csv` is stale and has **no** 28e32o rows. The batch's
numbers are in `analysis/ANO-RCC-VTZP/D2h/28e32o_trajectory.csv` and
`28e32o_timings.csv` (with `.png`s). Job IDs `57xxxxx` come from a second
cluster or partition; the `24xxxx` IDs are the usual `httc` ones.

**The spaces.** These are the first D2h windows with active orbitals in all
eight irreps.

| | `Inactive` | `Ras2` | |
|---|---|---|---|
| reference `56oDS` | `7 2 4 0 5 2 2 0` | `13 7 7 5 11 4 6 3` | **(28e,56o)** |
| target `28e32o` | `7 2 4 0 5 2 2 0` | `6 4 4 4 6 2 4 2` | **(28e,32o)**, Cu 3d+4d / O 2p+3p |

The target is the plain-`&RASSCF` space of `221340` that "cannot run" (see
*Not yet run*). Here it runs as `&DMRGSCF`. Every post-QICAS step is a
**DMRG-CI or DMRG-SCF in (28e,32o)**, not a CASCI, so the final number also
depends on the target's m. The reference is cheap on purpose: m = 16 or 64,
`conv_thresh = 1e-2`, `nsweeps = 10`.

**Families** (all six geometries unless stated; everything below ended
`_RC_ALL_IS_WELL_` unless stated):

| family | what | runs |
|---|---|---|
| `56oDS_m64_dmrg512` | ref m64 → QICAS → DMRG-CI m512 (ramp 64→512, tol 1e-8, 200 sweeps) | `241940`, `242690`, `242705`, `242789`, `242794`; F00 = `243708` (below) |
| `56oDS_m64_qicasDMRG_m256` | F00 redo: ref m64 → QICAS → DMRG-CI m256 (tol 1e-6) | `243708` |
| **[cluster]** `qicasDMRG_m512` | DMRG-CI m128 → m256 → m512 on the m64 QICAS orbitals (`prep_dir/Cu2O2_F*_28e32o_qicas_<job>.h5`), F20–F100; F00 = `qicasDMRG_m128` `5780277` | `243696`–`243700` |
| `56oDS_m16_qicasDMRG_m256` | ref **m16** → QICAS → DMRG-CI m256 | `244184`, `244288`, `244293`, `244294`, `244310`, `244311` |
| `hfDMRGCI_m128` / `_m256` | baseline DMRG-CI (28e,32o) on SCF orbitals | `5779149`, `5779438`–`5779442` / `249567`–`249605` |
| `hfDMRGSCF_m128` / `_m256` | baseline DMRG-SCF from SCF orbitals | `5779150`, `5779657`–`5779667` / `243994`–`244269` |
| `qicasDMRGSCF_m256` | DMRG-SCF started from the m64 QICAS orbitals | `249667` (F00), `249792` (F20), `249793` (F40), `249800` (F80). **F60 and F100 (`249604`) are missing.** |
| `rsttest_m64to128` | restart test, F00: DMRG-CI m64 cold → m128 restarted | `technical_tests/…_5778898` |
| `ordertest_bare` / `_quoted` | input test, F20: is an explicit `orbital_order` read bare or only in quotes (DMRG-CI m32, 2 sweeps) | `technical_tests/…_253903`, `…_253904` |
| **[cluster]** `instructive_fails/…F00_56oDS_m64_dmrg512_242184` | the first F00 attempt: `rc = -9` in the reference `dmrgscf` after 21 min | killed; redone as `243708` |

Also on disk: `qicasDMRGSCF_m128` F00 (`5781253`, −3455.78313 Eh; the HF-start
m128 gives −3455.76938, so the QICAS start is 0.37 eV lower).

**[cluster]** **Not run yet** (inputs and job lists in `prep_dir/`): `hfCI_m512` and
`qicasCI_m512` (m256 cold → m512 warm restart, all geometries), and
`qicasDMRGSCF_m128` at F20–F100.

**What the logs say** (read 2026-12-09):

* **Final DMRG-CI m256 on QICAS orbitals vs. reference quality.** The m16
  references sit 1.5–1.8 eV above the m64 ones (e.g. F00 −3455.47103 vs
  −3455.53465 Eh). The m256 DMRG-CI on the resulting QICAS orbitals differs by
  only **−0.05 … +0.07 eV** between the two (F00 +0.060, F20 −0.041, F40 −0.014,
  F60 −0.050, F80 +0.066, F100 +0.052 eV; m16 minus m64). This is the robustness
  result on Cu2O2. Caveat: at F20–F100 the m64-side m256 number comes from the
  `qicasDMRG_m512` chain, which is a restart, not a cold start.
* **QICAS with an m16 reference hit its 1000-iteration cap** at F00, F20 and
  F60 (`WARNING: QICAS: minimizer reached the maximum number`). At F40, F80
  and F100 it converged on |dFQI|. Every m64 QICAS converged. The capped runs
  still land within 0.06 eV of the m64 ones.
* **QICAS orbitals ≫ HF orbitals for the (28e,32o) DMRG-CI:** m256 on QICAS
  orbitals is **4.2 eV** lower than m256 on SCF orbitals at F00
  (−3455.6124 vs −3455.4585 Eh). Along the path the gap is 4.2–5.0 eV.
* **DMRG-SCF from QICAS orbitals lands lower than from HF orbitals.** At m256:
  F00 −0.18, F20 −0.21, F40 −0.22, F80 −0.11 eV. The two runs find different
  minima. Wall times are comparable (QICAS start 4.5–7.0 h, HF start 4.6–7.3 h;
  F100's HF run took 12.5 h). The HF-start m128 DMRG-SCF at F60 is a bad
  minimum, about 0.7 eV out of line along the curve.
* **The target DMRG is not converged in m.** On the same QICAS orbitals, m128
  → m256 still lowers the energy by 0.6–1.0 eV.
* **m512 is broken everywhere.** In the `qicasDMRG_m512` chain the m512 step
  stops after 2–4 sweeps and lands *above* m256: F20 +0.85, F60 +0.59,
  F100 +0.47, **F80 +9.8 eV**. At F40 it never finished (no `Stop Module`).
  The `dmrg512` runs (tol 1e-8, 20–63 sweeps) also sit 1.3–2.6 eV above the m256
  numbers at F20–F100. Do not use any m512 number until the warm-restart
  (`*_CI_m512`) inputs have run. The trajectory CSV already leaves them out.
* `rsttest`: m128 restarted from m64 for 10 sweeps gave −3455.54544 Eh. A cold
  m128 (`5780277`) gave −3455.57565 Eh, 0.82 eV lower. **A short restart is
  not a substitute for a cold run.**

### Naming is not evidence — read the log

This has bitten the project five times, and every time the plots or the notes
inherited the error:

* **`_LAS` names two different spaces.** `219448`/`219449` are 63-orbital;
  everything from `219595` on is 29-orbital. The space was changed under the tag
  without renaming.
* **A run named `m512` ran m = 50** (`219597`), and a run named `m256` ran
  m = 512 (`219705`). Both are inputs copied without editing
  `max_bond_dimension`. This is now the most common defect in the set, and it is
  invisible unless you read the log.
* **`m50_XXLAS_220024` ran the 40-orbital `_XLAS` space**, not the 56-orbital
  one — `Ras2 = 10 0 10 0 10 0 10 0` in the log. It was therefore a repeat of
  `219703`, which was useful by accident: see the reproducibility numbers in
  finding §17. **Deleted from disk 2026-09-04**; §17 is the only record.
* **`m8_XXLAS_220027` ran a *sixth* space nobody meant to define**:
  `Inactive = 4 4 2 2 3 3 1 1` — one fewer inactive b1u than every other
  `_XXLAS` run — so it is **(32e,56o)**, not (30e,56o). It is the run that broke
  every way a run can break (§14, §17); do not read it as an m = 8 point of the
  56-orbital series.
* **`conv4`/`conv8` is the sweep tolerance, not the sweep count.** A `conv8` run
  can still stop after 1 sweep (§9).
* **`_80orbs` (`220677`-`220679`) checked out clean** — m = 16/32/64 in the name,
  m = 16/32/64 in `parameters/max_bond_dimension`, 80 orbitals in the log. The
  first batch in a while where the tag survived contact with the log. Verify
  anyway; the point of this list is that it is not predictable which batch lies.

So: `qicas_report.py` reads `m`, the reference space and the sweep count from the
log and the QCMaquis checkpoint, never from the directory name, and every plot
labels its points from those. Do the same by hand. `status/sweep` in
`*.chkpfiles/*/props.h5` is the number that matters and it is **not** in the log.

## Things that hold across every run

* `no_qicas_casSCF` and `no_qicas_casCI` are bit-identical everywhere they are
  computed in one basis set and symmetry: the SCF and the two baseline RASSCF
  steps are unaffected by any DMRG/QICAS setting. Good consistency check — if they ever differ, something
  upstream changed. They are **absent** from the `_80orbs` runs, which skip both
  steps (above); absent is not the same as different.
* In **every** run whose CAS came out (8e,8o), `SU2_qicas_casSCF` lands
  **exactly** on the no-QICAS CASSCF energy: the orbital optimisation washes out
  the QICAS starting guess entirely. Only the **CI-only** comparison carries
  information. The first (16e,14o) QICAS run does the same: `221036`'s QICAS
  CASSCF is the plain (16e,14o) one, |det S| = 1.000 (§24).
  `220027` looks like an exception at +0.665 eV and is not one —
  its post-QICAS files are (10e,8o), a different wave function (§1, §17). Check
  `NACTEL` before reading any post-QICAS energy.
* **The reference space is the only knob that moves the answer.** Within one
  space, m and `conv_thresh` are worth hundredths of an eV; changing the space is
  worth half an eV a time. This is the central pattern of the project — check it
  still holds on every new batch, and treat a violation as a finding.
  Findings §8, §11, §12.
* **The QICAS answer decouples from the reference energy — up to a point.** In
  the 29-orbital space, m = 32…256 moves the reference by ~1.0 eV and the QICAS
  CASCI by 0.02 eV; in the 40-orbital space m = 8 already gives the right answer
  from a reference 1.5 eV above its own bound. But in the 56-orbital space the
  m = 16 and m = 32 references are ~15 eV out and the answer degrades with them.
  The decoupling holds while the reference is *roughly* right, and the m that
  buys "roughly right" grows with the reference. Findings §12, §15.
* **Final FQI and captured entropy are not comparable between reference spaces,
  nor between bond dimensions.** Both sum entanglement over the orbitals
  *outside* the CAS, and how much there is to leave out changes with both. Across
  m they run the *wrong* way: the lowest FQI in the whole set (0.073, 40o m = 8)
  is not the best answer. Compare FQI only at fixed space *and* fixed m.
  Findings §11, §16.
* **The cost of a QICAS run is the cost of its reference DMRG-CI** — 80-99.9 %
  of it. In the small spaces the QICAS step is seconds; in the 56-orbital space
  it reached 1000 iterations and 12 minutes. Findings §13, §18.
* **[cluster]** **Wall times are not comparable across batches.** The baseline CASSCF is the
  same calculation every time and varies 7-19 s with the node. Compare the ratio
  to that run's own baseline, which is what `qicas_timings.png` prints. §13.
* **An explicit `orbital_order` in `DMRGSettings` must be in double quotes** (`orbital_order = "18,31,…"`). Bare, QCMaquis
  aborts with an orbital-count mismatch (test `253903`, above). After any ordered run, check `props.h5` `parameters/orbital_order`.
* **Every run so far stops on `|dFQI|`, not on the gradient** — `max|grad|` is
  1–100× above its threshold in all of them, including the good ones. The log's
  `Converged:` line is about the cost function only. Finding §4.

## Not yet run

**`28e32o_56oDS` results (sorted 2026-11-30, not yet analysed).**
F20–F100 finished ("Happy landing") and are filed under `reference_runs/ANO-RCC-VTZP/28e56o/D2h/`
and `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/` (jobs F20 `242690`, F40 `242705`, F60 `242789`,
F80 `242794`, F100 `241940`).
* **[cluster]** **F00 (`242184`) was OOM-killed** in the reference `&DMRGSCF` while it measured the 56-orbital
  2-RDM (`rc=-9`). Task 0 asked for 480G and peaked at 485 GB. Tasks 1–5 had 1000G and peaked
  at ~710 GB. The 56o 2-RDM needs ~700 GB, so F00 has to be rerun at `--mem=1000G`. It is in
  `instructive_fails/`.
* Every QICAS run stopped on `|dFQI|` < 1e-9.
* Raw log energies, final DMRG-CI (32o, QICAS orbitals) − reference DMRG-CI (56o, m = 64), eV:
  F20 +0.15, F40 −0.01, F60 −0.93, F80 +0.21, F100 −0.01. The two are different spaces, so this is
  not a variational check, but the jump at F60 needs a look.
* **`qicas_report.py` does not read `.28e32o_qicas_dmrgCI.h5` yet**, so `run_analysis.sh` cannot
  analyse this family as it stands.
* **The final "m = 512" DMRG-CI ran at m = 64 throughout** (checked 2026-11-30 in every QCMaquis
  log: every sweep has `Maximum bond dimension: 64`; 21–64 sweeps to 1e-8). OpenMolcas echoes
  512 renormalized states, but QCMaquis takes m per sweep from `sweep_bond_dimensions`
  (`GenericSweepSimulation::get_Mmax`), and the list `64,128,256,512` evidently reached it as
  `[64]`. **The ramp, and so the findings §10 fix, did not take effect.** Cause: OpenMolcas reads
  every DMRGSettings line with a list-directed Fortran read (`src/rasscf/qcmaquis_rdinp.F90`,
  `read(luinput,*) line`), which stops at the first comma. **No comma-separated QCMaquis value can be
  passed from an OpenMolcas input.** The reference log was overwritten by
  the final step's (`QCMaquis.log` holds only one simulation).
* **The profile is not usable.** ΔE = E(F) − E(F100), kcal mol⁻¹, F20/F40/F60/F80:
  reference (56o, m = 64, tol 1e-2) −1.5 / −6.5 / −7.4 / −7.7; final (32o, m = 64) +2.1 / −6.5 /
  **−28.8** / −2.7. The F60 final lies 0.93 eV below its reference while the other points are within
  0.2 eV, with the same singlet Ag state and the same occupation pattern, so the scatter is
  convergence noise, not physics. Point-to-point noise of 5–20 kcal mol⁻¹ is larger than the
  features of any curve in findings §32.
* QICAS itself behaved: 190–352 Newton steps, FQI 0.33–0.45 → 0.10–0.11, active electrons
  27.987 (the non-integer warning is from the 0.013 e left in the virtuals), and the same
  6 4 4 4 6 2 4 2 window everywhere.
* **[cluster]** **F00 resubmitted 2026-11-30 as `243708`**, finished 16:50 (1 h 54 min, "Happy landing"), filed 2026-11-30
  (reference + QICAS trees, source removed; `.qicas.h5` was a byte copy of `.28e32o_qicas.h5` and was not kept).
  Reference (56o, m = 64) −3455.53465, final DMRG-CI m = 256 (34 sweeps, really m = 256) **−3455.61239 Eh**:
  ΔE vs F100 = **+21.5 kcal mol⁻¹** (CR-CC 34, fp-AFQMC 29). Profile plot: `py4qiqas/plot_28e32o_trajectory.py`
  → `analysis/ANO-RCC-VTZP/D2h/28e32o_trajectory.{png,csv}`. F00 has no m = 128 point.
  It runs the whole workflow at 1000G (`prep_dir/Cu2O2_28e32o_F00_56oDS_m64_qicasDMRG_m256.inp`,
  `joblist_28e32o_F00_m256.txt`). The SCF, the reference (m = 64, 1e-2, 2-RDM) and QICAS are
  byte-identical to the 241940 input. The final step is a single DMRG-CI at m = 256 (`alpha_initial`
  1e-4, 1e-6, ≤ 100 sweeps), saved as `.28e32o_qicas_dmrgCI_m256.h5`. It is comparable with the m = 256
  step of `243696`, not with its m = 128 or m = 512 steps.
* **[cluster]** **Rerun of the final DMRG-CI at m = 512 submitted 2026-11-30 as array `243696` (tasks 0–4 = F20…F100,
  jobs `243696`–`243700`), family `28e32o_fin512`, no results yet** (`py4qiqas/make_28e32o_fin512_inputs.py`,
  `prep_dir/Cu2O2_28e32o_<F>_qicasDMRG_m512.inp`).
  * **[cluster]** Only `&GATEWAY`/`&SEWARD` plus the final step, on the archived QICAS orbitals. These are copied into
    `prep_dir/` as `Cu2O2_<F>_28e32o_qicas_<jobid>.h5`, short names because OpenMolcas truncates
    long paths. No SCF, reference or QICAS step is repeated.
  * The ramp is three chained `&DMRGSCF` CIONLY steps at m = 128 → 256 → 512, each with
    `alpha_initial` 1e-4 and `conv_thresh` 1e-6. QCMaquis restarts from the existing checkpoint
    and carries the sweep index, so `nsweeps` (60 / 100 / 130) is an absolute cap.
  * Each step is kept as `.28e32o_qicas_dmrgCI_m{128,256,512}.h5`, which gives an m series per geometry.
  * **[cluster]** Resources: `httc_high_mem`/`httc_mid_HM`, 300G, 32 CPUs, 4-23:55. Memory is not the problem in
    32 orbitals. Time is the risk: estimated from the m = 64 sweep time and scaled as m³, it is
    roughly 4 h per m = 512 sweep. If the wall time hits, the job is killed before the copy-back,
    and the finished steps are only in scratch.
  * At start all five reached `SWEEP NUMBER 0` with `Maximum bond dimension: 128`.
  * **The chained restart does not happen** (checked 2026-11-30 13:54). Each m = 256 step starts at
    `SWEEP NUMBER 0`, has no `Loading checkpoint` line, and its first energy is exactly the seed-42
    random start of the old m = 64 runs. OpenMolcas deletes `$Project.checkpoint_state.*` at the start
    of every `&DMRGSCF`/`&RASSCF` (`src/rasscf/rasscf.F90:284`) unless `DoDelChk` is set.
    `qcmaquis_rdinp.F90` sets it only from a line `donotdelete` *inside* DMRGSettings followed by a
    line `1`. The one-line `donotdelete=1` above DMRGSettings, used in every input so far, does
    nothing. So the m = 256 and m = 512 steps are cold starts at full m, with `alpha_initial` 1e-4.
    They are cheap here: m = 256 ran 7 sweeps in under 20 min. Check that m = 512 ≤ m = 256 ≤ m = 128
    at every point before using them; the §9–§10 cold-start failure would show up as m = 512 lying above.
  * **The m = 512 cold start fails as in findings §9–§10, even at `alpha_initial` 1e-4.** F80 (`243700`,
    finished 14:53, copied back) dropped to −4367 Eh mid-sweep (out of the physical sector), came back
    to −3455.2885 and stopped on the first non-improving sweep. That is 9.6 eV above its m = 256
    (−3455.64908). F40/F60 at m = 512 sweep 2 were also above their m = 256 (+1.1 / +0.6 eV). **The
    m = 512 numbers of this array are not usable; m = 128 and m = 256 are.** A real m = 512 needs a
    restart from the m = 256 MPS (first test the two-line `donotdelete` / `1` form).
  * **[cluster]** **Filed 2026-11-30** (user's call): F40 (`243698`) was cancelled in its m = 512 step. F60/F80 had
    ended on their own. Each rerun has its own folder
    `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/Cu2O2_28e32o_<F>_qicasDMRG_m512_<jobid>/` with `.log`,
    `.QCMaquis.log` (the last step only) and `.28e32o_qicas_dmrgCI_m{128,256}.h5`. The orbitals are those of
    the `…_56oDS_m64_dmrg512_<jobid>` folder of the same geometry. The failed m = 512 `.h5` and checkpoint
    were not kept; the energies are in the log. Scratch deleted after a byte check. F20 (`243697`) and F100
    (`243696`) were already in m = 512 and run until it ends. Both are filed the same way; their m = 512
    failed too (F20 +0.85 eV, F100 +0.47 eV above m = 256), so no m = 512 file was kept anywhere.
  * **m = 256 energies (Eh):** F20 −3455.62883, F40 −3455.63918, F60 −3455.64597, F80 −3455.64908,
    F100 −3455.64660. Each is 0.6–0.7 eV below m = 128. ΔE vs F100, kcal mol⁻¹, F20/F40/F60/F80:
    m = 128 +13.2 / +6.8 / +0.6 / −1.1, m = 256 **+11.2 / +4.7 / +0.4 / −1.6**. The shape is stable from
    m = 128 to 256 within ~2 kcal mol⁻¹, while the absolute energies are not converged.
  * m = 128 energies (all five finished): 0.7–2.0 eV below the old m = 64 ones. ΔE vs F100,
    kcal mol⁻¹, F20/F40/F60/F80: **+13.2 / +6.8 / +0.6 / −1.1** (m = 64: +2.1 / −6.5 / −28.8 / −2.7).
    The curve is now monotonic, with the same sign as the CR-CC best estimate (24 / 16 / 8 / 2),
    and the F60 outlier is gone. It is not converged in m yet.
* **[cluster]** **Baseline submitted 2026-11-30 as array `243994` (tasks 0–5 = F00…F100), family `28e32o_hfDMRGSCF`,
  no results yet**: (28e,32o) DMRG-SCF from HF orbitals, same `Inactive`/`Ras2` as the target, with the
  final DMRG-CI's settings (m = 256, `alpha_initial` 1e-4, `conv_thresh` 1e-6, `nsweeps` 100), so it differs
  from the m = 256 QICAS DMRG-CI only in the orbitals (`py4qiqas/make_28e32o_hfdmrgscf_inputs.py`,
  `prep_dir/Cu2O2_28e32o_<F>_hfDMRGSCF_m256.inp`). Output `.28e32o_no_qicas_dmrgSCF_m256.h5`.
  `httc_high_mem`/`httc_mid_HM`, 300G, 32 CPUs, 4-23:55. Caveat: the per-irrep window on energy-ordered
  SCF orbitals starts without most of the Cu 4d (ag 4d only above orbital 20); check what the converged
  active space holds before comparing.
  * **Results (all six finished, filed 2026-12-07** under `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/<run>/`,
    with the 32-site MPS; jobs F00 `243997`, F20 `244051`, F40 `244052`, F60 `244209`, F80 `244269`,
    F100 `243994`). Every DMRG-SCF converged (22–49 macro-iterations, F100 121). 4.8–12.8 h each.
  * **It lies 0.23–0.24 Eh (6.2–6.7 eV) below the QICAS DMRG-CI m = 256 at every geometry**, and its profile
    is close to CR-CC: ΔE vs F100 = **+32.8 / +22.3 / +10.3 / +2.9 / −1.9** kcal mol⁻¹ (F00…F80; CR-CC 34 / 24 / 16 / 8 / 2).
  * **Its active space is the QICAS one only in its strongly occupied part** (findings §33): |det S| with the
    QICAS orbitals is 0.000–0.027, but no active orbital leans on the QICAS inactive (weight ≤ 0.09) and the
    ~14 orbitals with occupation 0.3–1.99 sit inside the QICAS active space. About 5–8 orbital-equivalents of
    the weakly occupied (~0.01) correlating shell are QICAS secondaries instead. 16 of 32 active orbitals
    have occupation < 0.04.
* **[cluster]** **m = 1024 (array `243996`) cancelled while pending on 2026-12-01. Plan dropped 2026-12-07 (user): the inputs and
  `joblist_28e32o_m1024.txt` were deleted from prep_dir; `py4qiqas/make_28e32o_m1024_inputs.py` can remake them. Was submitted 2026-11-30 as array `243996` (first `243995` on `httc_high_mem`, cancelled while pending and resubmitted on `httc_std`/`httc_heavy`, 400G, 9-23:55; the m ≤ 512 runs of `243696` peaked at 215 GiB, independent of m, too close to `httc_mid`'s 240G cap) (tasks 0–5 = F00…F100), family `28e32o_m1024`, no
  results yet** (`py4qiqas/make_28e32o_m1024_inputs.py`, `prep_dir/Cu2O2_28e32o_<F>_qicasDMRG_m1024.inp`).
  On the archived QICAS orbitals (staged copies checked equal with `h5diff`): `&DMRGSCF` CIONLY at m = 256 (cold, as the
  archived m = 256 points, nsweeps 60), then m = 1024 **restarted from it** (nsweeps 100 absolute, conv 1e-6,
  `alpha_initial` 1e-4). Restart fix: the Molcas reader splits `key = value` into two lines and
  `qcmaquis_rdinp.F90` sets `DoDelChk` from a `donotdelete` line followed by `1`, so **`donotdelete = 1`
  inside DMRGSettings is the working form** (the line above DMRGSettings did nothing). Untested in a run:
  check that the m = 1024 step loads the checkpoint and does not restart at sweep 0.
  **Source check 2026-12-07:** the restart path is sound in the code (rasscf.F90 deletes the checkpoint at module start
  unless DoDelChk; QCMaquis sim.hpp restores when `<chkp>/mps0.h5` exists and resumes at sweep+1; a converged step does
  write its checkpoint). Correction: on a restart `nsweeps` is **added** to the sweeps already done
  (qcmaquis_interface.f90 reads them back from results_state.0.h5), not an absolute cap. Noise after a restart
  at sweep ~20 is `alpha_final` (1e-8), since ngrowsweeps 2 + nmainsweeps 5 are counted from sweep 0. The 243697 chain confirms
  the failure mode: its m = 512 step began at SWEEP NUMBER 0 and stopped after 5 sweeps, 0.84 eV above m = 256.
  **Restart test: `249609` on httc cancelled while pending; resubmitted on the serial cluster as `5778898`** (`-M serial`, serial_std, cm4_serial, 250G, 32 CPUs; kept after the m = 1024 plan was dropped; F00, m = 64 cold -> m = 128 with `donotdelete = 1` inside, step-2 nsweeps 10;
  `py4qiqas/make_28e32o_restart_test_input.py`, family `28e32o_rsttest`; its docstring lists what to check). 32 CPUs; `httc_heavy` runs at most 5 jobs per user;
  if the wall time hits, the m = 256 result is lost too (copy-back only at the end).
  **Result (filed 2026-12-08 under `technical_tests/Cu2O2_28e32o_F00_rsttest_m64to128_5778898/`, with the step-1
  `.step1.QCMaquis.log` copied from scratch): the restart works.** Step 2's QCMaquis log says "Will start again at site -1 in
  sweep 29" and loads the step-1 checkpoint; its first energy is the step-1 energy (−3455.506405 Eh), not a cold start. Step 1
  ran sweeps 0–28, step 2 sweeps 29–38, so **`nsweeps` adds** to the sweeps done, as the source said. The m = 128 step stopped
  at its 10-sweep allowance while still falling (−0.22 mEh in the last sweep; −3455.54544 Eh), so it is **not** an F00 point of
  the m = 128 series; it is kept out of `qicas_runs/` on purpose, so the trajectory plot does not pick it up. 47 min.
* **[cluster]** **DMRG-CI on HF orbitals, array `249567` (tasks 0–5 = F00…F100), family `28e32o_hfDMRGCI`, submitted 2026-12-07,
  finished, checked and filed the same day** (results below) (`py4qiqas/make_28e32o_hfdmrgci_inputs.py`, `prep_dir/Cu2O2_28e32o_<F>_hfDMRGCI_m256.inp`,
  `joblist_28e32o_hfDMRGCI.txt`). It is the `28e32o_hfDMRGSCF` input with `CIONLY` and nothing else changed (diffed), output
  `.28e32o_no_qicas_dmrgCI_m256.h5`. It is the CASCI-on-SCF test for the (28e,32o) target: QICAS vs HF orbitals at the same m,
  and HF CI vs HF SCF = the baseline's orbital relaxation (findings §33). Iteration 1 of each DMRG-SCF is this CI but
  stopped after 1–4 sweeps (F00 −3455.458 Eh), so it does not replace the run. `httc_high_mem`/`httc_mid_HM`, 300G, 32 CPUs,
  1-23:55. File the results under `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/`, where `plot_28e32o_trajectory.py` already looks for them
  (series `28e32o_no_qicas_dmrgCI_m256`).
  Runs (in `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/`): `Cu2O2_28e32o_F{00,20,40,60,80,100}_hfDMRGCI_m256_{249575,249592,249602,
  249603,249605,249567}` (the job id is per task). All `_RC_ALL_IS_WELL_`, DMRG converged in 19/22/21/21/15/13 sweeps
  (F00…F100) of the 100 allowed, 41–59 min wall; stderr only module-unload and
  legend warnings. Home copies (log, h5, QCMaquis.log, MPS checkpoint) byte-identical to scratch, then scratch (~2 GB) and
  the slurm out/err deleted.

  | F | E / Eh | − QICAS-CI m256 / eV | − HF DMRG-SCF / eV | profile / kcal mol⁻¹ |
  |---|---|---|---|---|
  | F00 | −3455.45848 | +4.19 | +10.33 | +2.30 |
  | F20 | −3455.47350 | +4.23 | +10.38 | −7.13 |
  | F40 | −3455.48065 | +4.31 | +10.71 | −11.62 |
  | F60 | −3455.47990 | +4.52 | +11.05 | −11.15 |
  | F80 | −3455.47434 | +4.75 | +11.41 | −7.66 |
  | F100 | −3455.46214 | +5.02 | +12.0 | 0 |
* **[cluster]** **F00 QICAS m = 128 DMRG-CI submitted 2026-12-07 on serial as `5779153`** (family `28e32o_F00_qicas_m128`,
  `py4qiqas/make_28e32o_F00_qicas_m128_input.py`): the missing F00 of the m = 128 series, on the 243708 QICAS orbitals with
  the exact m = 128 step of the 243696 chain (nsweeps 60, conv 1e-6, alpha 1e-4, cold; diffed). File under qicas_runs/…/28e56o/.
  **Cancelled before it started** (sacct `CANCELLED`, 0 s); F00 still has no m = 128 point. `joblist_28e32o_F00_qicas_m128.txt`
  is still in prep_dir. **Resubmitted 2026-12-08 as `5780277`** (same command, serial_std, 250G, 32 CPUs, 12 h; started at once).
  When done, file it under `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/`, where the trajectory plot reads it as the F00 point of
  `28e32o_qicas_dmrgCI_m128`.
  **Done and filed 2026-12-08** (`qicas_runs/…/28e56o/Cu2O2_28e32o_F00_qicasDMRG_m128_5780277/`): 18 sweeps, 31 min,
  −3455.57565 Eh, 37 mEh above m = 256 (22–25 mEh at F20–F100). The m = 128 profile now has F00: +30.8 kcal mol⁻¹ vs F100.
  The restart test's 10-sweep value at F00 was 30 mEh higher (unconverged). Byte-checked, scratch and slurm out/err deleted.
* **[cluster]** **DMRG-SCF from the QICAS orbitals at m = 128, submitted 2026-12-08 on serial as array `5780742` (tasks 0–5 = F00…F100),
  family `28e32o_qicasDMRGSCF_m128`; results below** (`py4qiqas/make_28e32o_qicasdmrgscf_inputs.py 128`; the script gained the
  optional m argument of the HF generator, and its default still writes the m = 256 inputs byte for byte). Identical to the m = 256
  inputs except m and the output stem (`.28e32o_qicas_dmrgSCF_m128.h5`, diffed). The QICAS-start counterpart of the HF m = 128
  DMRG-SCF (`5779150`): serial_std, cm4_serial, 250G, 32 CPUs, 23:55. File under `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/`;
  both plot scripts know series `28e32o_qicas_dmrgSCF_m128`.
  **Results (all six finished, filed 2026-12-09** under `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/`; jobs F00…F100
  `5781253`/`5781254`/`5781255`/`5781256`/`5781257`/`5780742`). All `_RC_ALL_IS_WELL_`, every DMRG-SCF converged in
  23/18/30/38/48/21 macro-iterations (HF start at m = 128: 31/41/33/131/35/26), 2.3–3.5 h each (HF start 2.9–6.2 h; same
  cluster and partition), 16.8 h in total against 22.9 h. Home copies (log, h5, QCMaquis.log, MPS) byte-identical to scratch,
  then scratch and slurm out/err deleted. Findings §36.

  | F | E / Eh | − HF-start m128 / mEh | − QICAS-start m256 / mEh | profile / kcal mol⁻¹ |
  |---|---|---|---|---|
  | F00 | −3455.78313 | −13.8 | +61.7 | +43.6 |
  | F20 | −3455.80781 | −21.2 | +55.1 | +28.1 |
  | F40 | −3455.81730 | −9.9 | +64.9 | +22.2 |
  | F60 | −3455.83779 | **−37.6** | +58.8 | +9.3 |
  | F80 | −3455.84427 | −0.9 | +53.3 | +5.2 |
  | F100 | −3455.85262 | −13.7 | +45.7 | 0 |
* **[cluster]** **m = 512 warm-start DMRG-CI, submitted 2026-12-08: arrays `249845` (`28e32o_qicasCI_m512`, QICAS orbitals) and `250645`
  (`28e32o_hfCI_m512`, HF orbitals), tasks 0–5 = F00…F100; failed, see results below** (`py4qiqas/make_28e32o_m512_warm_inputs.py`).
  Each job runs two &DMRGSCF CIONLY steps on fixed orbitals: m = 256 cold with the archived settings (QICAS: nsweeps 60 as 243696;
  HF: &SCF first, then CI on `$Project.scf.h5`, nsweeps 100, i.e. the 249567 input) -> `<tag>_dmrgCI_m256cold.h5`, then m = 512
  restarted from it (`donotdelete = 1` inside DMRGSettings, nsweeps 40 *added*) -> `<tag>_dmrgCI_m512warm.h5`; tags `28e32o_qicas`
  and `28e32o_no_qicas`. The m256cold step reproduces the archived m = 256 point; m = 512 tests whether the QICAS → DMRG-CI and
  HF → DMRG-CI profiles are converged in m. httc_high_mem, 400G, 4-23:55. `plot_28e32o_trajectory.py` knows both `_m512warm` series.
  Rough cost: an m = 512 sweep is ~8× an m = 256 one, so ≤ 40 sweeps could take ~10–15 h per job.
  A first HF array, `249846` (`28e32o_hfscfCI_m512`: CI on the converged HF DMRG-SCF orbitals), was cancelled while pending
  the same day (user): the HF series wanted is the CI on SCF orbitals. Its inputs and staged orbitals were deleted.
  **Results: the m = 512 step failed in all 12 jobs (finished 2026-12-08, 49 min–1 h 34 min each; filed 2026-12-09 in
  `instructive_fails/`, not in the analysis trees).** QICAS jobs F00…F100 `251235`/`251238`/`251919`/`251920`/`251921`/`249845`,
  HF jobs `251923`/`251958`/`251959`/`251960`/`251961`/`250645`. Findings §36.
  * The m256cold step reproduces the archived m = 256 points (QICAS F20–F100 to < 0.01 mEh, F00 0.07 mEh; HF to ≤ 0.5 mEh),
    so the m = 256 numbers stand.
  * The m = 512 step **did** restart: "Loading checkpoint", "Will start again … in sweep N", first energy = the m = 256 energy.
    It then ran **one sweep** and stopped. In 11 of 12 jobs the energy jumps up by 35–71 mEh at the same place (microiteration 6,
    the 7th two-site update), climbs back only part of the way, and the sweep ends 5–24 mEh above m = 256. That is a non-improving
    sweep, so the §10 termination fires. F20 HF fell out of the physical sector instead (to −3457.25 Eh), then ended 312 mEh high.
    Final m = 512 − m = 256, mEh: QICAS +22.8 / +23.7 / +21.8 / +17.2 / +13.5 / +13.4, HF +12.6 / +312 / +7.5 / +6.5 / +6.3 / +5.4
    (F00…F100).
  * **[cluster]** Each folder keeps its log, QCMaquis.log (m = 512 step only), both `.h5` and the failed m = 512 MPS
    (`<run>.chkpfiles/<run>.checkpoint_state.0.h5`). **It also keeps the converged m = 256 MPS** from the job's scratch backup,
    as `<run>.chkpfiles/<run>.m256cold.checkpoint_state.0.h5` (props.h5 says m = 256). It is the starting point for any later
    m > 256 attempt on these orbitals without the cold m = 256 step. Byte-checked against scratch, then the scratch (29 GB with the
    m = 128 array) and slurm out/err were deleted.
* **[cluster]** **m = 1024 DMRG-CI on the QICAS orbitals, warm-started from m = 256, submitted 2026-12-09 as array `252031`
  (`28e32o_qicasCI_m1024`, tasks 0–5 = F00…F100), FAILED, see results below** (`py4qiqas/make_28e32o_m1024_inputs.py`, rewritten; the
  2026-11-30 version is superseded). It is the m = 512 warm recipe of `249845` (diffed) with m = 1024, `nsweeps` 30 added, and
  **`ietl_jcd_maxiter = 30`** in the m = 1024 step (built default 10). The m = 512 jump came at an update where Jacobi-Davidson
  hit its cap, but healthy m = 256 runs hit it at 70–85 % of updates too, so this is a guess, not a fix (findings §36).
  Outputs `.28e32o_qicas_dmrgCI_{m256cold,m1024warm}.h5`. Submitted to httc_std / httc_heavy (9-23:55), where it waited on
  resources; moved while pending (user) to **httc_high_mem / httc_mid_HM, 400G, 32 CPUs, 4-23:55**, where F00–F60 started at once.
  If m = 1024 works, 5 days may not be enough, and a wall-time kill loses both steps (copy-back only at the end). **Check first:** does the m = 1024 sweep end below m = 256, and does `props.h5` list `ietl_jcd_maxiter 30` (that is,
  did OpenMolcas pass the key through)? If it fails like m = 512, file it in `instructive_fails/`. If it works, file it under
  `qicas_runs/…/28e56o/`; the trajectory plot knows series `28e32o_qicas_dmrgCI_m1024warm`.
  **Results (2026-12-09): FAILED like m = 512, but worse** (findings §37). F00–F60 ran on httc_high_mem in 1.4–1.8 h each. F80/F100
  were cancelled during their m = 256 step (user), so their m = 256 checkpoints already in `instructive_fails/` from the m = 512 runs
  stand. Each m = 1024 step ran one sweep, rose 59–63 mEh at the 7th update, and dipped sub-variationally in mid-sweep:

  | F | job | m256cold / Eh | m1024warm / Eh | Δ / mEh | lowest mid-sweep / Eh |
  |---|---|---|---|---|---|
  | F00 | 252032 | −3455.61246 | −3455.46892 | +143.5 | −4445.9 |
  | F20 | 252033 | −3455.62883 | −3455.58642 | +42.4 | −3455.95 |
  | F40 | 252034 | −3455.63918 | −3455.54134 | +97.8 | −3467.0 |
  | F60 | 252035 | −3455.64597 | −3455.24904 | +396.9 | −3464.7 |

  **[cluster]** Filed in `instructive_fails/` (with the m = 1024 checkpoint; the in-job m = 256 backups were deleted with scratch because they
  duplicate the m = 512 ones). Results byte-checked against scratch, then scratch and slurm out/err deleted.
* **[cluster]** **Cold m = 512 DMRG-CI on the QICAS orbitals with `ietl_jcd_maxiter = 10000`, submitted 2026-12-09 as array `252095`
  (`28e32o_qicasCI_m512cold`, tasks 0–5 = F00…F100), FAILED, see results below** (`py4qiqas/make_28e32o_m512cold_inputs.py`,
  `prep_dir/Cu2O2_28e32o_<F>_qicasCI_m512cold.inp`). User's request: raise the Jacobi-Davidson cap (built default 10) so it is never
  reached, then retry the cold m = 512. It is one CIONLY step with the settings of `243696`'s m = 512 step (alpha_initial 1e-4,
  conv 1e-6, nsweeps 130, no restart; diffed), plus that one line; output `.28e32o_qicas_dmrgCI_m512cold.h5`. httc_high_mem /
  httc_mid_HM, 300G, 32 CPUs, 4-23:55 (252031 peaked at 216 GiB). Tasks 0–1 started at once, 2–5 wait for resources.
  **Check first:** final energy below the archived m = 256; more than a couple of sweeps; QCMaquis log never far below
  −3456 Eh (the §9/§10/§37 sub-variational dip); `props.h5` lists `ietl_jcd_maxiter 10000`. With no cap, each update may be much
  slower, and a wall-time kill loses the run (copy-back only at the end). File under `qicas_runs/…/28e56o/` if it works,
  `instructive_fails/` if not.
  **Results (2026-12-09): FAILED** (findings §38). JD converged every update in 20–90 iterations. F00 (`252096`, 1.6 h) and F20 (`252097`, 1.3 h)
  ran 5 and 4 sweeps. Both then broke at the 7th update of a later sweep and stopped on the non-improving sweep:

  | F | job | sweeps | best sweep end / Eh | final / Eh | m = 256 / Eh | final − m256 / mEh | lowest mid-sweep / Eh |
  |---|---|---|---|---|---|---|---|
  | F00 | 252096 | 5 | −3455.61828 (sw 3) | −3455.43999 | −3455.61246 | +172.5 | −3457.68 |
  | F20 | 252097 | 4 | −3455.61015 (sw 2) | −3455.58544 | −3455.62883 | +43.4 | −3455.61 |

  **[cluster]** F40/F60 cancelled in sweeps 0–1 and F80/F100 while pending (user), nothing kept. F00/F20 filed in `instructive_fails/` (log,
  QCMaquis log, `.h5`, m = 512 checkpoint; `.h5` byte-checked against scratch). Scratch and slurm out/err deleted.
* **[cluster]** **Cold m = 512 with Fiedler ordering, submitted 2026-12-09 as array `252611` (`28e32o_qicasCI_m512fiedler`, tasks 0–5 =
  F00…F100), F20 done and filed, the rest running/pending** (`py4qiqas/make_28e32o_m512cold_inputs.py --fiedler`, `prep_dir/Cu2O2_28e32o_<F>_qicasCI_m512fiedler.inp`).
  User's request after findings §38: the `252095` input (m = 512 cold, `ietl_jcd_maxiter = 10000`) plus `Fiedler=ON` in `&DMRGSCF`
  (diffed: that line and the output stem `.28e32o_qicas_dmrgCI_m512fiedler.h5`). Same resources as `252095`. OpenMolcas first runs
  the QCMaquis starting-guess DMRG (`<project>_guess.checkpoint_state.0.h5`: m = 320, 4 sweeps, default order), takes the Fiedler
  order from its mutual information and sets `orbital_order`. Task 0 (F00, `252612`) started at once and was in the guess run at
  16:36; tasks 1–5 wait for resources. **Check first:** the log line `Fiedler orbital ordering: …` and `orbital_order` in the main
  `props.h5`; where the irrep boundaries fall in the new order; whether the break moves, disappears, or stays at the 7th update;
  final energy against m = 256.
  **F20 (`252632`) converged — the first working m = 512 at any geometry.** `_RC_ALL_IS_WELL_`, 2 h 54 min. QCMaquis log: 4
  guess sweeps (default order), then **10 m = 512 sweeps**, last change < 1e-6. **E = −3455.65795960 Eh, 29.1 mEh (0.79 eV,
  18.3 kcal mol⁻¹) below the archived m = 256 (−3455.62883)**; m = 128 → 256 had gained only ~23 mEh, so the m = 256 points are
  far from converged in m. Fiedler order (log and `props.h5` `orbital_order` agree):
  `18,31,32,17,26,25,10,6,3,24,22,16,9,23,4,2,20,5,15,21,7,8,11,1,19,27,12,28,29,14,30,13`; `ietl_jcd_maxiter` 10000.
  **No break:** after the guess no energy jump > 5 mEh anywhere; lowest energy in the whole log −3455.65815 Eh (physical, 0.19 mEh
  below the final). Caveat: m and order changed together vs m = 256 → the m = 256 Fiedler array `5783546` below separates them.
  Filed 2026-12-10 as `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/Cu2O2_28e32o_F20_qicasCI_m512fiedler_252632/` (log,
  QCMaquis.log, `.28e32o_qicas_dmrgCI_m512fiedler.h5`, 33-file m = 512 MPS in `.chkpfiles/`, `Analysis_plots_*`, `run_scripts.log`);
  all four byte-identical to scratch, then scratch (621 MB) and slurm out/err of task 1 deleted. F00 (`252612`) was at sweep ~27
  after 8 h, still drifting down ~1.5e-5 Eh/sweep; F40 `252653` and F60 running, F80/F100 pending.
  **All six finished (2026-12-10); checked, filed and analysed 2026-12-11 (findings §39).** F40 `252653`, F60 `252663`, F80 `252664`,
  F100 `252611` converged cleanly (11/17/18/16 sweeps, 2.6–4.3 h, no jump > 1 mEh): −3455.66336 / −3455.66056 / −3455.66819 /
  −3455.66749 Eh, 14.6–24.2 mEh below default m = 256. They were filed (whole folder moved) to `qicas_runs/…/28e32o/D2h/28e56o/`.
  **F00 `252612` is stuck**: 30 sweeps, 8.1 h, −3455.61152 Eh, **0.9 mEh above the default m = 256**. Its Fiedler order
  `30,13,14,29,12,28,1,21,27,19,11,6,2,20,9,7,15,23,3,22,5,24,4,17,8,10,25,26,16,31,18,32` is unlike F20–F100's. It was moved to
  `instructive_fails/` (with its m = 512 MPS).
* **[cluster]** **m = 256 Fiedler DMRG-CI, submitted 2026-12-10 on serial as array `5783546` (`28e32o_qicasCI_m256fiedler`, tasks 0–5 =
  F00…F100), finished 2026-12-10, filed 2026-12-11, see below** (`py4qiqas/make_28e32o_m512cold_inputs.py --fiedler --m 256`, new `--m` option; the default still
  writes the m = 512 inputs byte for byte, md5-checked). User's request after F20 above: the `252611` input with only
  `max_bond_dimension` 256 and the output stem `.28e32o_qicas_dmrgCI_m256fiedler.h5` (diffed). Against the archived m = 256
  (default order, `ietl_jcd_maxiter` 10) it isolates the ordering; against `252611` it isolates m.
  `-M serial`, serial_std, cm4_serial, 250G, 32 CPUs, 23:55 (m = 256 CI peaked at 203 GiB). File under `qicas_runs/…/28e56o/`.
  **Results (findings §39).** Jobs F00…F100 `5783567`/`5783568`/`5783572`/`5783573`/`5783574`/`5783546`, 2.1–3.4 h each. The
  Fiedler orders are identical to `252611`'s at each geometry (same guess run).
  * F20–F100 converged cleanly (12/15/24/16/14 sweeps): −3455.65195 / −3455.65681 / −3455.64681 / −3455.66037 / −3455.66229 Eh,
    i.e. 23.1 / 17.6 / 0.8 / 11.3 / 15.7 mEh below the default-order m = 256. They are filed (moved) to `qicas_runs/…/28e56o/`.
  * **[cluster]** **F00 (`5783567`) failed.** The DMRG converged in 16 sweeps to −3455.51240 Eh, 100 mEh above default (stuck in the F00 Fiedler
    order). It was then killed (`rc=-9`) in the 1-RDM measurement, MaxRSS 298 GB against 250G, while sacct says `COMPLETED 0:0`.
    It wrote no `.h5`. The log, QCMaquis.log and m = 256 MPS are in `instructive_fails/`.
  * **[cluster]** Before filing, all 17 runs of this batch (this array, `252611`, `16e14o_29o_m64_tol2`) were byte-checked against scratch:
    every home file was identical. Then their scratch (5.9 GB) and their 34 slurm out/err were deleted.
* **[cluster]** **Cold m = 1024 DMRG-CI, default order, `ietl_jcd_maxiter = 10000`, submitted 2026-12-11 as array `253319`
  (`28e32o_qicasCI_m1024cold`, tasks 0–5 = F00…F100), FAILED at 5 of 6 geometries, F60 usable, see results below** (`py4qiqas/make_28e32o_m512cold_inputs.py --m 1024`,
  `prep_dir/Cu2O2_28e32o_<F>_qicasCI_m1024cold.inp`). User's request. It is the `252095` cold m = 512 input with only
  `max_bond_dimension` 1024 and the output stem `.28e32o_qicas_dmrgCI_m1024cold.h5` (diffed). Orbitals: the `scan_ref64/` QICAS
  orbitals (byte-checked). It is the first *cold* m = 1024: the only earlier m = 1024 (`252031`) was a warm restart. Every default-order run
  at m ≥ 512 so far broke at the 7th two-site update (§36–§38), so this tests whether that holds cold at m = 1024 too.
  httc_high_mem / httc_mid_HM, **600G** (252031 ran at 400G; a cold run adds full sweeps and the m = 1024 RDM measurement, where the
  F00 m = 256 Fiedler job was killed), 32 CPUs, 4-23:55. If it works, an m = 1024 sweep is ~8× an m = 512 one (~2 h), so a long run
  can hit the wall time, and with copy-back only at the end that loses everything. **Check first:** a jump at microiteration 6 of
  some sweep; any mid-sweep energy far below −3456 Eh (sub-variational); final energy against the default m = 256 and the Fiedler
  m = 512; `props.h5` m 1024 and `ietl_jcd_maxiter` 10000. If it works, file under `scan_ref64/CI_m1024cold/`; if not, in `instructive_fails/`.
  **Results (all six finished 2026-12-12/13; checked and filed 2026-12-14, findings §40).** Jobs F00…F100 = `253416` / `253417` /
  `253418` / `253443` / `253476` / `253319` (tasks 0–5 of `253319`). All `_RC_ALL_IS_WELL_`, 1.7–6.5 h, MaxRSS ≈ 216 GiB each
  (600G request is ~2.8× too much). `props.h5`: m 1024, `ietl_jcd_maxiter` 10000, `orbital_order` 1…32. JD converged every update
  (≤ 192 iterations, none unconverged). **Only F60 ran to a normal end. The other five went sub-variational or jumped mid-sweep, and
  stopped on a non-improving sweep (§10), so their reported final energies lie 59–559 mEh above their own best sweep.**

  | F | job | sweeps | wall | best sweep end / Eh | final / Eh | lowest mid-sweep / Eh | best − m256 default / mEh | best − m512 Fiedler / mEh |
  |---|---|---|---|---|---|---|---|---|
  | F00 | 253416 | 6 | 4.4 h | −3455.63917 (sw 4) | −3455.36423 | −3463.94 | −26.7 | −27.7 (Fiedler F00 stuck) |
  | F20 | 253417 | 2 | 3.8 h | −3455.46547 (sw 0) | −3455.40642 | **−3900.79** | +163 | +192 |
  | F40 | 253418 | 5 | 6.5 h | −3455.65967 (sw 3) | −3455.37457 | **−4405.69** | −20.5 | +3.7 |
  | F60 | 253443 | 10 | 5.6 h | −3455.66416 (sw 8) | **−3455.66411** | −3457.24 (sw 5, recovered) | −18.1 (final) | −3.6 (final) |
  | F80 | 253476 | 2 | 1.7 h | −3455.52153 (sw 0) | −3455.46163 | −3455.77 | +128 | +147 |
  | F100 | 253319 | 4 | 4.1 h | −3455.65200 (sw 2) | −3455.09274 | −3526.29 | −5.4 | +15.5 |

  "m256 default" = the archived default-order m = 256 (F00 −3455.61246, rest as in the `qicasDMRG_m512` entry); "m512 Fiedler" = `252611`.
  * **Where it breaks.** Not at microiteration 6 any more. The catastrophic drops start at **forward microiteration 10** (sites
    10–11): F20 sw 1 (−444 Eh in one update), F40 sw 4 (−621 Eh), F100 sw 3 (−70 Eh), F00 sw 5 (−8.0 Eh). F80 sw 1 jumps +41 mEh there
    and goes −152 / +304 mEh around backward microiteration 50–51. In every run and almost every sweep, **forward microiteration 27
    raises the energy by 22–38 mEh** and the backward sweep recovers it; F60 sw 5 dropped 1.59 Eh there and came back at backward
    microiteration 34. F60 also rises ~9 mEh at microiteration 8 in every sweep.
  * **F60 is the only usable point:** −3455.66411 Eh, 10 sweeps, the last change +0.05 mEh (sweep 9 vs 8), i.e. stopped on the
    non-improving test at ~1e-5 Eh precision. It is 18.1 mEh below default m = 256 and 3.6 mEh below Fiedler m = 512 (−3455.66056),
    the first m = 1024 point below m = 512. Caveat: its sweep 5 dipped to −3457.24 Eh mid-sweep before recovering.
  * **[cluster]** F60 filed in `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/scan_ref64/CI_m1024cold/`, F00/F20/F40/F80/F100 in `instructive_fails/`
    (whole folders: log, QCMaquis.log, `.28e32o_qicas_dmrgCI_m1024cold.h5`, 33-file m = 1024 MPS in `.chkpfiles/`, `Analysis_plots_*`,
    `run_scripts.log`). Log, QCMaquis.log, `.h5` and MPS byte-identical to scratch (2026-12-14); then the six scratch dirs (19 GB)
    and the 12 slurm out/err in `prep_dir/` were deleted. Inputs and job list stay in `prep_dir/`.
* **[cluster]** **Cold m = 1024 in F20's Fiedler order, submitted 2026-12-15 as array `254051` (`28e32o_qicasCI_m1024f20order`,
  tasks 0–5 = F00…F100).** Inputs = the `253319` (m1024cold) ones plus one line, `orbital_order = "<F20 Fiedler order>"` (quoted, see
  the syntax test below), and the output stem `.28e32o_qicas_dmrgCI_m1024f20order.h5` (diffed). One order for all six geometries, so
  F00 does not use its own trapping Fiedler order (§39). Resources as `253319`: httc_high_mem / httc_mid_HM, 600G, 32 CPUs, 4-23:55;
  slurm out/err `prep_dir/Cu2O2_28e32o_m1024f20order_<task>.slurm*`. Submitted **without** first resolving the syntax test's rc = −9
  in the 1-RDM measurement (user's call). **Check first:** `props.h5` `orbital_order` = the F20 list; no sub-variational drop
  mid-sweep (§40 broke at forward microiteration 10); the run reaches "Measuring oneptdm" **and** writes the `.h5` (an `rc=-9` there
  with sacct `COMPLETED 0:0` is the `5783567`/`253904` failure); final energies against Fiedler m = 512 (`252611`) and F60 m1024cold
  (−3455.66411 Eh).
  * **F00 (task 0, job `254303`) done 2026-12-16, checked:** `props.h5` order = the F20 list; RDMs measured, `.h5` written,
    rc all well (DMRG-CI 6 h 10 min). 13 sweeps, sweep-end energies monotonic, last change < 1e-9 Eh:
    **E = −3455.64744 Eh**, **35.0 mEh (0.95 eV, 22.0 kcal mol⁻¹) below default m = 256** (−3455.61246), 8.3 mEh below the best
    physical F00 so far (m1024cold sweep 4, −3455.63917), 36 mEh below the stuck Fiedler m = 512 (−3455.61152). Gain over m = 256 is
    in line with F20 (m = 512 Fiedler: 29.1 mEh). **Caveat, same as F60 m1024cold:** in sweeps 1, 2, 3, 5, 6, 7 the energy went
    5–10 Eh sub-variational at the right end of the chain (forward microiterations 27–33; lowest −3465.10 Eh) and recovered within the
    same sweep; sweeps 8–12 were clean. F20 (task 1, `254307`) shows the same, worse (below). Tasks 2–5 pending (Resources).
  * **F20 (task 1, job `254307`) done 2026-12-16, checked:** `props.h5` order = the F20 list, m = 1024; RDMs measured, `.h5`
    written, `_RC_ALL_IS_WELL_` (DMRG-CI 5 h 49 min, wall 20984 s). 13 sweeps, sweep-end energies monotonic, last change
    6×10⁻⁷ Eh (stopped on conv_thresh 1e-6): **E = −3455.66087237 Eh**, **32.0 mEh (0.87 eV, 20.1 kcal mol⁻¹) below default
    m = 256** (−3455.62883) and **2.9 mEh (0.08 eV) below Fiedler m = 512** (`252632`, −3455.65796). m = 512 → 1024 gains only
    ~3 mEh against 29 mEh for 256 → 512, so F20 is close to converged in m. Sweep 0 already ended at −3455.65818 (≈ the m = 512
    value); sweeps 1–12 added the last 2.7 mEh. **Caveat, larger than F00:** sub-variational dips in the forward half of sweeps
    1, 2, 3, 4, 5, 7, 9, 10, 12, always at microiterations 26–34 (right end of the chain); most 2–35 Eh low, but **−4183.53 Eh in
    sweep 9 and −4072.28 Eh in sweep 12** (~700 Eh off). Each recovered within the sweep and the sweep-end energies are unaffected,
    so the result stands, but the cause (shared with F00 and F60 m1024cold) is still open. Natural occupations: strongly
    correlated pairs 1.611/0.306 (irrep 3) and 0.454/1.886 (irrep 7), plus 1.775 (irrep 1); all others > 1.97 or < 0.03.
    **[cluster]** Run dir (log, QCMaquis log, `.28e32o_qicas_dmrgCI_m1024f20order.h5`, 33-file MPS in `.chkpfiles/`,
    `Analysis_plots_20261216-113246/`, `run_scripts.log`) in `Implementation_data/CopperOx/`, not yet filed into `qicas_runs/`.
* **[cluster]** **`orbital_order` syntax test, F20, array `253903` (2026-12-14; checked and filed 2026-12-15).** Before the
  `28e32o_qicasCI_m1024f20order` family (F20's Fiedler order given explicitly at every geometry, inputs in `prep_dir/`), two copies of a
  short (28e,32o) DMRG-CI on the F20 QICAS orbitals (`Cu2O2_F20_28e32o_qicas_242690.h5`, m = 32, `nsweeps = 2`, tol 1e-6,
  `ietl_jcd_maxiter` 10000) differed only in how `orbital_order` is written. httc_std, 20G. Task 0 = `quoted` (dir `…_253904`),
  task 1 = `bare` (dir `…_253903`).
  * **Bare** (`orbital_order = 18,31,32,…`): QCMaquis aborts before the first sweep, *"Number of orbitals in the orbital order does
    not match the total number of orbitals"*, `dmrgscf` rc = −6 after ~2 s. Unquoted, the list is not read whole.
  * **Quoted** (`orbital_order = "18,31,32,…"`): accepted. `props.h5` `parameters/orbital_order` equals the requested F20 Fiedler
    list. Both sweeps ran (17:19 → 17:23), last energy −3455.56750 Eh (m = 32, not a result). Then `dmrgscf` was **killed (rc = −9)
    during the 1-RDM measurement** (QCMaquis log ends at "Measuring oneptdm", 8.5 min after the sweeps ended), so
    `.28e32o_qicas_dmrgCI_ordertest_quoted.h5` was never written. Slurm still says COMPLETED/0 (the wrapper carries on) and reports
    MaxRSS ≈ 356 GiB against the 20G request. Not understood: a 1-RDM at m = 32 should need almost nothing. **Same signature as
    F00 m = 256 Fiedler (`5783567`, below):** non-identity order, sweeps done, then `rc=-9` in the 1-RDM measurement with MaxRSS far
    above the request (298 GB vs 250G) and sacct `COMPLETED 0:0`. The other non-identity-order runs (`252611` m = 512, the F20–F100
    m = 256 Fiedler runs) measured their RDMs fine, so the order alone does not always trigger it. Cause open.
  * **Consequence:** the `m1024f20order` inputs already use the quoted form. Before submitting them, settle the rc = −9 (e.g. the same
    test at m = 32 with a large memory request, and once with the identity order) so a 4-day m = 1024 run is not lost at the last step.
  * Filed in `technical_tests/` (logs, QCMaquis logs, slurm out/err, `run_scripts.log`; the quoted run also keeps its m = 32
    `.chkpfiles/` and the scratch `results_state.0.h5`, renamed `…_253904.results_state.0.h5`). Logs byte-identical to scratch;
    scratch deleted 2026-12-15. The "Failed to run analysis script" lines are py4spectra's post-run step finding no states.
* **[cluster]** **(16e,14o) from the in-plane (28e,29o) reference at m = 64, conv 1e-2, F00…F100, 2026-12-09/10 — filed 2026-12-11** with
  `sort_results.sh` into `reference_runs/…/28e29o/D2h/`, `qicas_runs/…/16e14o/D2h/28e29o/`, `casscf_and_ci_runs/…/16e14o/D2h/`
  (new trees on home; the m = 8/16/32 runs of §29 are in the off-home archive). **The user then moved them to the off-home archive
  (2026-12-11)**, next to the m = 8/16/32 runs of §29. Their `qicas_runs/` and `casscf_and_ci_runs/` copies are gone from home.
  The six reference copies (`reference_runs/ANO-RCC-VTZP/28e29o/D2h/`, 32 MB) were still on home afterwards. Gap closed 41.3/42.0/41.6/41.3/40.1/42.6 %,
  the same as m = 16 (findings §39).
  `prep_dir/Cu2O2_16e14o_<F>_29o_m64_tol2.inp`: the `29o_tol2` recipe of `make_29oop_inputs.py` (target A, in-job HF baselines) at
  m = 64; F20–F100 are the F00 input with only `coord` changed (windows identical at all geometries). F00 job `252654`, F20–F100
  array `252655` (`16e14o_29o_m64_tol2`); httc_high_mem, qos httc_light_hm, 16 CPUs, 80G, 6 h; 36–51 min each. Run folders
  `CopperOx/Cu2O2_16e14o_<F>_29o_m64_tol2_<jobid>/`. QICAS → CASCI lowers the HF-orbital CASCI by 41/42/47/55/61 mEh (F00…F80) but
  stays 59/57/66/78/91 mEh above CASSCF; QICAS → CASSCF lands on the plain CASSCF energy to all printed digits at F00–F80. At F100 (checked 2026-12-11) it ends
  1.27 mEh below the plain CASSCF.
* **[cluster]** **HF baselines at m = 128 submitted 2026-12-07 on the serial cluster** (instead of the dropped m = 1024 plan):
  DMRG-CI array `5779149` (family `28e32o_hfDMRGCI_m128`) and DMRG-SCF array `5779150` (`28e32o_hfDMRGSCF_m128`), tasks 0–5 =
  F00…F100. Inputs from `make_28e32o_hfdmrgci_inputs.py 128` / `make_28e32o_hfdmrgscf_inputs.py 128` (new optional m argument);
  identical to the m = 256 inputs except m and the output stem (`.28e32o_no_qicas_dmrg{CI,SCF}_m128.h5`, diffed).
  `-M serial`, serial_std, cm4_serial, 250G, 32 CPUs, 23:55 (m = 256 SCF took ≤ 12.5 h; m = 256 CI peaked at 203 GiB).
  File under `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/`; both plot scripts know the two m = 128 series.
  **Results (all 12 finished, filed 2026-12-08** under `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/`; CI jobs F00…F100
  `5779438`/`5779439`/`5779440`/`5779441`/`5779442`/`5779149`, SCF jobs `5779657`/`5779659`/`5779660`/`5779661`/`5779667`/`5779150`).
  All `_RC_ALL_IS_WELL_`; CI 23/18/14/16/13/12 sweeps, 22–30 min; every DMRG-SCF converged, 31/41/33/131/35/26 macro-iterations,
  2.9–6.2 h. Home copies byte-identical to scratch (log, h5, QCMaquis.log, MPS); scratch (~25 GB) and slurm out/err deleted.
  Findings §35.

  | F | CI m128 / Eh | CI m128 − m256 / mEh | SCF m128 / Eh | SCF m128 − m256 / mEh |
  |---|---|---|---|---|
  | F00 | −3455.44828 | +10.2 | −3455.76938 | +68.8 |
  | F20 | −3455.46373 | +9.8 | −3455.78665 | +68.4 |
  | F40 | −3455.47397 | +6.7 | −3455.80738 | +66.8 |
  | F60 | −3455.45068 | **+29.2** | −3455.80018 | **+85.8** |
  | F80 | −3455.47034 | +4.0 | −3455.84339 | +50.2 |
  | F100 | −3455.45718 | +5.0 | −3455.83893 | +51.6 |

  **F60 is stuck at m = 128 in both runs** (the SCF needed 131 macro-iterations), and its orbital space is the m = 256 one
  (|det S| 0.99), so it is the MPS, not the orbitals. The m = 128 SCF profile (+43.7 / +32.8 / +19.8 / +24.3 / −2.8 kcal mol⁻¹)
  is not usable.
* **[cluster]** **DMRG-SCF from the QICAS orbitals submitted 2026-12-07 as array `249604` (tasks 0–5 = F00…F100), family `28e32o_qicasDMRGSCF`,
  no results yet** (`py4qiqas/make_28e32o_qicasdmrgscf_inputs.py`, `prep_dir/Cu2O2_28e32o_<F>_qicasDMRGSCF_m256.inp`,
  `joblist_28e32o_qicasDMRGSCF.txt`). The `28e32o_hfDMRGSCF` input with `File =` the m = 64-reference QICAS orbitals instead of
  `$Project.scf.h5`, no &SCF, nothing else changed (diffed): m = 256, alpha_initial 1e-4, conv 1e-6, 100 sweeps, cold start
  (user's choice, so wall times compare with the HF DMRG-SCF). Orbitals = `prep_dir/Cu2O2_<F>_28e32o_qicas_<job>.h5`, byte-identical
  to the archived `.28e32o_qicas.h5` of 243708 / 242690 / 242705 / 242789 / 242794 / 241940. Output `.28e32o_qicas_dmrgSCF_m256.h5`.
  Question: does the orbital optimisation from QICAS land at the HF DMRG-SCF minimum (6.2–6.7 eV below QICAS-CI, findings §33)
  or in a different one, and at what cost. `httc_high_mem`/`httc_mid_HM`, 300G, 32 CPUs, 4-23:55. File under
  `casscf_and_ci_runs/ANO-RCC-VTZP/28e32o/D2h/`; both plot scripts know series `28e32o_qicas_dmrgSCF_m256`
  (timings: route "QICAS + DMRG-SCF, m = 64 ref.", reference + QICAS time taken from the reference run).
  **F00/F20/F40 finished and filed 2026-12-08** (jobs `249667`, `249792`, `249793`; F60/F80/F100 = tasks 3–5 still running
  then, their scratch and slurm out/err left alone). Converged in 34/64/22 macro-iterations, 7.0/6.6/4.5 h (HF start: 22/26/30,
  5.0/4.6/7.3 h). E = −3455.84479 / −3455.86291 / −3455.88221 Eh, **6.6 / 7.9 / 8.0 mEh below the HF DMRG-SCF, in the same
  orbital space** (active and inactive |det S| ≥ 0.998 at all three): one minimum, reached from both starts (findings §35).
  Home copies byte-identical to scratch; scratch (~33 GB) and slurm out/err of tasks 0–2 deleted.
  **F80 (`249800`) filed 2026-12-08 (afternoon):** 32 macro-iterations, 4.9 h, −3455.89762 Eh, 4.0 mEh below the HF DMRG-SCF.
  Unlike F00–F40, its orbital space is not quite the HF one: every irrep overlaps at 1.00 except the third (b2u), at 0.54
  (whole active |det S| 0.54, mean σ² 0.98), so about one b2u orbital differs. Byte-checked, scratch (8.3 GB) and slurm out/err deleted.
  **F60 (`249794`) and F100 (`249604`) filed 2026-12-08 (evening); the array is complete.** F60: 71 macro-iterations, 8.7 h
  (HF start: 27, 5.3 h); the energy stayed within 0.1 mEh of its final −3455.89659 from iteration 21; the other 50 iterations only brought down the gradient.
  F100: 27 macro-iterations, 5.2 h (HF start: 121, 12.5 h), −3455.89833 Eh. **10.7 / 7.8 mEh below the HF DMRG-SCF, same orbital
  space** (active |det S| 0.998 / 0.999, every irrep 1.00; inactive 0.9999). Run folders, logs, h5 and MPS checkpoints are
  byte-identical to scratch. Scratch and slurm out/err deleted. Profile (kcal mol⁻¹, to own F100): +33.6 / +22.2 / +10.1 / +1.1 / +0.45
  against HF start +32.8 / +22.3 / … / +2.9 / −1.95.
* `sort_results.sh` now files `<t>_qicas_dmrgCI.h5` with its QICAS set (2026-11-30).
* **[cluster]** All runs were copied back from scratch by hand: the home copy-back hit the full quota
  ([`09_data_archive_2026-11-27.md`](09_data_archive_2026-11-27.md)).

**[cluster]** **Submitted 2026-11-24 as array `241940` (tasks 0–5 = F00…F100): the (28e,32o) double-shell family `28e32o_56oDS`.** An identical earlier array, `241938`, was cancelled while pending and never ran. In between, the inputs briefly used reference m = 32, but they went back to **m = 64** before submission.
(`py4qiqas/make_28e32o_inputs.py`, `prep_dir/Cu2O2_28e32o_F{00..100}_56oDS_m64_dmrg512.inp`,
`joblist_28e32o_56oDS.txt`). The target is [M08-RAS]'s (28 in 32), Cu 3d + 4d and
O 2p + 3p: `Inactive = 7 2 4 0 5 2 2 0`, `Ras2 = 6 4 4 4 6 2 4 2`, the same vector as the
dead `_cas` inputs below. The final step is a **DMRG-CI on the QICAS orbitals instead of the
CASCI**, because a plain CI cannot run in that space. There are no baselines: the comparison
is with the literature only.

* **Reference `56oDS` = (28e,56o)**, `Inactive = 7 2 4 0 5 2 2 0`,
  `Ras2 = 13 7 7 5 11 4 6 3` (ag 8-20, b3u 3-9, b2u 5-11, b1g 1-5, b1u 6-16, b2g 3-6,
  b3g 3-8, au 1-3). It has no Cu 3p and no O 2s, and every cut is ≥ 10 eV at all six
  geometries.
* **Why 56 orbitals and not 44–50.**
  * The ag Cu 4d sits above Cu 4s/5s/4p and O 3s, under gaps of 0.8–3 eV, until the
    cut at 20|21.
  * The b3u 4d moves from orbital 7 at F00 to orbital 9 at F100.
  * Smaller windows miss part of the double shell (Mulliken captured vs needed is in
    the generator docstring).
* **The 60o reference has no b2g Cu 4d at all.** So no earlier reference could have
  held this target.
* **Where the orbital data came from.** SCF orbital energies and characters are from an
  SCF-only array (`241902`). Its energies equal the archived 42o logs to 1e-10 Eh. The
  files were not kept.
* **The two DMRG steps differ.**
  * Reference: m = 64, `conv_thresh` 1e-2, `nsweeps` 10, plus the 2-RDM.
  * Final: `sweep_bond_dimensions = 64,128,256,512`, `alpha_initial = 1e-4` (the
    findings §10 fix), `conv_thresh` 1e-8, `nsweeps` 200.
* **[cluster]** **Checkpoint handling.** QCMaquis restarts from an existing
  `$Project.checkpoint_state.0.h5`, so the input moves the reference checkpoint aside
  (`>>> SHELL mv`) for the final step and back afterwards. The final MPS stays in scratch
  as `$Project.28e32o_dmrgCI.mps`. The result is `$Project.28e32o_qicas_dmrgCI.h5`, which
  `qicas_report.py` does not read yet.
* **[cluster]** **Resources.** `httc_high_mem` / `httc_mid_HM`, **`--mem=1000G`** (the QOS per-job cap),
  32 CPUs, 4-23:55. Two jobs can still share a 2 TB node, but no longer three or four,
  as at 500G. Seven jobs per user can run at once under this QOS.
* **Untested.**
  * **[cluster]** The 56-orbital 2-RDM memory: the 60o one passed 800 GB.
  * The two-`&DMRGSCF` workflow in this build.
* **[cluster]** **Pitfall.** OpenMolcas truncates long paths. A run from the Claude scratchpad
  (~200-character path) failed in `&GATEWAY` (`Is a directory`). Run from a short path.

**Superseded 2026-09-11:** the old `calc_16e14o_as` draft, whose
`Nactel`/`Inactive`/`Ras2` disagreed, is no longer on disk. The (16e,14o) target
has since run cleanly as the second target of `221036` (§24).

**[cluster]** In `prep_dir/` as of 2026-09-15:

* **[cluster]** **Running: the nosym (C1) scan `221410`** (array tasks 0–5 = F00…F100 = jobs
  `221411`–`221415` and `221410`), from `Cu2O2_16e14o_F{00..100}_cas_nosym.inp` via
  `QICAS.molcas_nosym_array.slurm` (`httc_std`/`httc_mid`, 80 GB, 5 d). Plain
  (8e,8o) and (16e,14o) CASSCF/CASCI on the energy-ordered SCF orbitals
  (`Inactive = 32` / `28`); a **(32e,48o)** m = 16 reference (`Inactive = 20`,
  `Ras2 = 48`, `SOCC` 16 × `2`); QICAS to both targets; per-target baselines, filed
  under `C1/`. It was set up **before** the §27 criterion, and its top cut holds
  only 0.54 eV at F20. Those inputs have since been removed from `prep_dir/`. F00
  (`221411`, §28) is sorted; F60 (`221414`) has finished.
* **[cluster]** **Next: `Cu2O2_16e14o_F{00,20,40,60,80,100}_62o_nosym.inp`**, the same workflow on a
  **(28e,62o)** reference picked by the §27 criterion alone — a large SCF MO-energy
  gap at both cuts, at every geometry. `Inactive = 22` freezes both O 2s (smallest
  gap over the scan 10.81 eV); `Ras2 = 62` has the widest top cut, smallest gap
  3.78 eV; `SOCC` is 14 × `2` then 48 × `0`. The six files are identical apart from
  `coord`. `QICAS.molcas_nosym_array.slurm` now runs these
  (`JOB_NAME=Cu2O2_16e14o_${GEOMETRY}_62o_nosym`, array 0–5).
* `221340` (`Cu2O2_28e32o_F00_cas`, D2h (28e,32o) plain `&RASSCF`) was submitted
  on 2026-09-14 and aborted in `&RASSCF` after 1 min 45 s (rc = -6), as the item
  below predicted. Its run directory is gone.

As of 2026-09-11:

* **[cluster]** `Cu2O2_qicas_F{00..100}_m16_56orbs.inp` — the two-target workflow of `221036`
  on the (30e,56o) reference at m = 16, all six geometries. Checked: identical
  apart from `coord`, geometries D2h and equal to `template_files/geoms/`,
  reference block equal to `220912`'s. Still true when written: the four
  post-QICAS `&RASSCF` blocks do not pin `Nactel`/`Inactive`/`Ras2` (§1), and
  there are no baseline steps, so the runs will have no cost ratio (§22).
  `F00` repeats `220912`'s reference exactly, which makes it a useful third
  56o m = 16 point given the 15 eV disagreement of §23.
* `Cu2O2_28e32o_F{00..100}_cas.inp` — renamed from `14o16e` on 2026-09-11,
  because their content had been changed to `Nactel = 28`,
  `Inactive = 7 2 4 0 5 2 2 0`, `Ras2 = 6 4 4 4 6 2 4 2`: a **(28e,32o)** plain
  `&RASSCF`. **That cannot run.** Ms = 0 in Ag is 2.78×10¹⁶ determinants (exact)
  or ~3×10¹⁵ singlet CSFs; one CI vector is ~26 PB. At this size it has to be
  `&DMRGSCF`. It is also the first space with active orbitals in b3u/b1g/b2g/au
  (4/4/2/2), so no reference space run so far contains it as a QICAS target.
  **Superseded 2026-11-25:** this space now runs as a DMRG target on the
  (28e,56o) `56oDS` reference. See *The (28e,32o) target batch* above.

## Older data

O2 earlier tests (triplet / O2+ doublet / singlet) are in `Old_testing/`. The
2026-09-16 O2 bond-stretch scan in `Implementation_data/O2/` has its own file,
[`06_o2_runs.md`](06_o2_runs.md).
`Old_testing/` — Fe singlet, O3 singlet, first tries. Superseded.

**[cluster]** **`28e32o_56oDS_m16`: array `244184` (tasks 0–5 = F00…F100), finished 2026-12-02, filed 2026-12-07.** Same as the F00 rerun `243708`
(SCF, 56oDS window, 28-in-32 target, QICAS, final DMRG-CI m = 256 with alpha_initial 1e-4, 1e-6,
100 sweeps, saved as `.28e32o_qicas_dmrgCI_m256.h5`) except the reference DMRG-CI runs at **m = 16**
(tol 1e-2, 10 sweeps kept). Diffed against `243708`'s input: only `max_bond_dimension` 64 → 16 and the
dropped no-op top-level `donotdelete=1`. Purpose: reference-m dependence of the QICAS orbitals. Not a
repeat of anything archived (the old 56o m = 16 runs are the (30e,56o) in-plane window).
`py4qiqas/make_28e32o_ref_m16_inputs.py`, `prep_dir/Cu2O2_28e32o_F{00..100}_56oDS_m16_qicasDMRG_m256.inp`,
`joblist_28e32o_56oDS_m16.txt`. Needs --mem=1000G (56o 2-RDM).
* **[cluster]** Jobs F00 `244288`, F20 `244293`, F40 `244294`, F60 `244310`, F80 `244311`, F100 `244184`; 1 h 50 min – 3 h 05 min
  each, all "Happy landing". Filed like `243708`: `reference_runs/ANO-RCC-VTZP/28e56o/D2h/<run>/` (log, `.ref_dmrgCI.h5`,
  56-site reference MPS) and `qicas_runs/ANO-RCC-VTZP/28e32o/D2h/28e56o/<run>/` (log hard-linked, `.28e32o_qicas.h5`,
  `.28e32o_qicas_dmrgCI_m256.h5`, final-step `QCMaquis.log`, plots). The generic `.qicas.h5` was byte-identical to
  `.28e32o_qicas.h5` at every point and was not kept; nor were the 56o RDMs (scratch only).
* **QICAS hit its 1000-iteration cap at F00, F20 and F60** (warning in the log) while still lowering FQI by
  2–7e-9 per step against the 1e-9 stop. F40/F80/F100 stopped on |dFQI| (653–~900 steps). FQI 0.036–0.047.
  The leftover is far below anything the energies resolve.
* The final DMRG-CI ran at m = 256 (28–58 sweeps; every sweep `Maximum bond dimension: 256`).
* **The reference m barely matters.** The m = 256 DMRG-CI on the m = 16-reference orbitals is within
  ±2.4 mEh (±0.07 eV) of the one on the m = 64-reference orbitals at every geometry, although the m = 16
  reference itself sits 1.6–1.9 eV higher. The active spaces overlap at |det S| 0.71–0.93. ΔE vs F100,
  kcal mol⁻¹, F00…F80: **+21.7 / +9.0 / +3.1 / −2.0 / −1.2** (m = 64 reference: +21.5 / +11.2 / +4.7 / +0.4 / −1.6).
