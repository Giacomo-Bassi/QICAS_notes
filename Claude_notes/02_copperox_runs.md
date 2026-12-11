# Cu2O2 run inventory

System: Cu2O2(2+), D2h, `Cu.ANO-rcc-VTZP / O.ANO-rcc-VTZP`, DKH2 + AMFI + RICD,
singlet, geometry `F00`. 72 electrons, 178 MOs. That is the `ANO-RCC-VTZP/…/D2h`
part of the archive; the other basis sets and symmetries are listed under
*Basis sets and symmetry* below.

`F00`…`F100` is the standard Cu2O2 isomerisation coordinate:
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
| `ANO-RCC_Cu-10s9p8d5f4g_O-8s7p4d3f` / D2h | `221401` (`Cu2O2_16e14o_F00_cas_large`): (30e,56o) m = 16, (8e,8o) + (16e,14o) targets, in-run baselines, `F00`. Finished 2026-09-15 in 1 h 41 min | 436 MOs (`86 52 64 38 74 42 52 28`), Cu 10s9p8d5f4g / O 8s7p4d3f, **not** a superset of VQZP (no Cu h, no O g). Same window as the VTZP and VQZP runs. First run with **per-target baselines** (`8e8o_no_qicas_casSCF`, …). It started before `run_molcas_slurm.sh` copied those back, so the four were copied out of its scratch by hand (byte-identical) before sorting. Result: §26 |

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

**The `_80orbs` batch (`220677`-`220679`) does not compute them.** Its workflow
drops the plain CASSCF/CASCI steps — three RASSCF blocks in the log instead of
four, no `no_qicas_casSCF`/`no_qicas_casCI` COPY lines, no such `.h5` in the run
directory. `sort_results.sh` files it with `baseline: nothing to sort` and the
analysis lends it `F00`'s shared baseline from `218518`, so every energy is still
right. The one thing that is lost is the **cost ratio**: `plot_qicas_timings.py`
skips a run with no baseline of its own, because §13's ×-figure is defined
against that run's own CASSCF precisely so node-to-node variation cancels. Put
the two steps back in the next input — they cost ~10 s (§22).

### Runs deleted from disk — this is the only record

`qicas_report.py` cannot regenerate these, and their QCMaquis scratch logs went
with them. Findings §1, §2, §6 and §7 rest on them.

| run | space | what it was | why it matters |
|---|---|---|---|
| `219448` (deleted 2026-09-02) | 63o, m = 50 | OOM-killed at sweep 71, `rc = -9`, after 4 h 41 m | finding §6 — the 2-RDM measurement blew an 80 GB request by ~19× |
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
* `230043` (`F20_targetB_cas`, plain CASSCF of A/B1/B2 on one node) is not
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
* **Scratch:** cleaned on 2026-11-04. No `results_state.0.h5` was kept, as for
  every filed run. The sweep history is in the archived `.QCMaquis.log`.

### The (40e,60o) reference batch, 2026-11-04 (array `232307`) — 4 of 24 finished, 20 killed, none rerun

24 jobs on one **(40e,60o)** reference, `60o`, at m = 8/16/32/64, tol 1e-2, all
six geometries. Inputs come from `py4qiqas/make_60o_inputs.py` (one family,
`60o_tol2`, `prep_dir/joblist_60o_tol2.txt`). Array task i is line i + 1 of the
job list: tasks 0–5 are m = 8 F00…F100, 6–11 m = 16, 12–17 m = 32, 18–23 m = 64.
Each task gets its own job ID, and that ID goes into the run directory name. The
IDs are **not** `232308` + i: they run `232308`–`232314`, `232343`…`232414`, and
the last task (F100 m64) carries the array ID `232307` itself.

**Outcome (checked 2026-11-09).** Only tasks 0, 21, 22, 23 finished:
F00 m8 (`232308`), F60 m64 (`232409`), F80 m64 (`232414`), F100 m64 (`232307`).
They are archived and analysed. No m-series is complete at any geometry.

* **Why the other 20 died.** All 20 were SIGKILLed (`rc=-9` in `dmrgscf`) after the
  reference sweeps had finished, during QCMaquis `Measuring twoptdm`. That is the full
  60-orbital 2-RDM, which QICAS needs for the FQI terms. Its working memory grows
  past 800 GB and keeps growing.
* **What decided survival.** Slurm packed two 500G jobs onto each 2 TB
  `httc_high_mem` node (`OverSubscribe=OK`, and the 500G was never enforced). When
  both jobs on a node reached the 2-RDM together, the node ran out of memory. The
  survivors measured theirs alone on the node: `_0` on s03 the whole time, and the
  three m64 runs after their partners had died. Bond dimension does not matter.
* **Slurm hides it.** Slurm records every task as `COMPLETED 0:0`, and MaxRSS reads
  ~100–137 GB. The visible error in `prep_dir/Cu2O2_60o_tol2_<i>.slurmerr` is the
  post-processing `KeyError: 'Energy (eV)'`, which is only a side effect (no `.h5`
  was written).
* **The rerun never ran.** `232421_[1-20]` (`Cu2O2_60o_tol2_ex`, `--exclusive`,
  32 CPUs, QOS `httc_mid_hm`, submitted 2026-11-04 18:10) sat pending on
  `QOSMaxCpuPerJobLimit` for five days. It was cancelled on 2026-11-09 without
  starting a task.
* **What was deleted.** The 20 dead run folders were deleted on 2026-11-05, and their
  scratch on 2026-11-09. They had no results, so nothing usable was lost. The killed
  references' energies are gone with the logs.
* **To rerun,** each job needs a whole 2 TB node to itself. `--exclusive` under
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

**Resources:** the same as 42o: `httc_high_mem` / `httc_mid_HM`, 500 G,
32 cores, 4-23:55. Seven run at once (`QOSMaxJobsPerUserLimit`). For timing,
the 42o DMRG took 21–23 min at every m and its (20e,18o) CASCI on QICAS
orbitals took 3–4 h (one outlier, 12.4 h). That CASCI does not depend on the
reference size, so it is likely to dominate here too.

**Where the gaps came from.** The archive keeps no `scf.h5`, and the SCF section
of the log prints virtual orbitals only up to about `ag` 13, too few to set a
top cut. F20/F60/F100 came from the scratch of the running `20e18o_base` jobs.
F00/F40/F80 came from an SCF-only job (`232304`, run in a temporary directory,
not kept), whose SCF energies equal the archived 42o ones to every printed
digit. `make_60o_inputs.py --gaps <scf.h5 …>` reprints the table from any set of
`scf.h5`.

### The (28e,32o) target batch, 2026-11-25 → 12-08 (`241940`–`249800`, `5778898`–`5780277`)

**Where it is.** Only `Implementation_data_08Dec2026/CopperOx/` holds the sorted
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
| `qicasDMRG_m512` | DMRG-CI m128 → m256 → m512 on the m64 QICAS orbitals (`prep_dir/Cu2O2_F*_28e32o_qicas_<job>.h5`), F20–F100; F00 = `qicasDMRG_m128` `5780277` | `243696`–`243700` |
| `56oDS_m16_qicasDMRG_m256` | ref **m16** → QICAS → DMRG-CI m256 | `244184`, `244288`, `244293`, `244294`, `244310`, `244311` |
| `hfDMRGCI_m128` / `_m256` | baseline DMRG-CI (28e,32o) on SCF orbitals | `5779149`, `5779438`–`5779442` / `249567`–`249605` |
| `hfDMRGSCF_m128` / `_m256` | baseline DMRG-SCF from SCF orbitals | `5779150`, `5779657`–`5779667` / `243994`–`244269` |
| `qicasDMRGSCF_m256` | DMRG-SCF started from the m64 QICAS orbitals | `249667` (F00), `249792` (F20), `249793` (F40), `249800` (F80). **F60 and F100 (`249604`) are missing.** |
| `rsttest_m64to128` | restart test, F00: DMRG-CI m64 cold → m128 restarted | `technical_tests/…_5778898` |
| `instructive_fails/…F00_56oDS_m64_dmrg512_242184` | the first F00 attempt: `rc = -9` in the reference `dmrgscf` after 21 min | killed; redone as `243708` |

Also on disk: `qicasDMRGSCF_m128` F00 (`5781253`, −3455.78313 Eh; the HF-start
m128 gives −3455.76938, so the QICAS start is 0.37 eV lower).

**Not run yet** (inputs and job lists in `prep_dir/`): `hfCI_m512` and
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
* **Wall times are not comparable across batches.** The baseline CASSCF is the
  same calculation every time and varies 7-19 s with the node. Compare the ratio
  to that run's own baseline, which is what `qicas_timings.png` prints. §13.
* **Every run so far stops on `|dFQI|`, not on the gradient** — `max|grad|` is
  1–100× above its threshold in all of them, including the good ones. The log's
  `Converged:` line is about the cost function only. Finding §4.

## Not yet run

**Superseded 2026-09-11:** the old `calc_16e14o_as` draft, whose
`Nactel`/`Inactive`/`Ras2` disagreed, is no longer on disk. The (16e,14o) target
has since run cleanly as the second target of `221036` (§24).

In `prep_dir/` as of 2026-09-15:

* **Running: the nosym (C1) scan `221410`** (array tasks 0–5 = F00…F100 = jobs
  `221411`–`221415` and `221410`), from `Cu2O2_16e14o_F{00..100}_cas_nosym.inp` via
  `QICAS.molcas_nosym_array.slurm` (`httc_std`/`httc_mid`, 80 GB, 5 d). Plain
  (8e,8o) and (16e,14o) CASSCF/CASCI on the energy-ordered SCF orbitals
  (`Inactive = 32` / `28`); a **(32e,48o)** m = 16 reference (`Inactive = 20`,
  `Ras2 = 48`, `SOCC` 16 × `2`); QICAS to both targets; per-target baselines, filed
  under `C1/`. It was set up **before** the §27 criterion, and its top cut holds
  only 0.54 eV at F20. Those inputs have since been removed from `prep_dir/`. F00
  (`221411`, §28) is sorted; F60 (`221414`) has finished.
* **Next: `Cu2O2_16e14o_F{00,20,40,60,80,100}_62o_nosym.inp`**, the same workflow on a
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

* `Cu2O2_qicas_F{00..100}_m16_56orbs.inp` — the two-target workflow of `221036`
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
