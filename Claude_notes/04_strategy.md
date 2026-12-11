# Strategy — what to run next

> Lines marked **[cluster]** refer to the HPC cluster (Slurm, its file system and paths); see the legend in [README](README.md#cluster-label). On other machines (Windows included) those paths, scripts and queues do not exist.

Ordered by how much each one unblocks. Each item names the finding it answers.

---

> **[cluster]** **Added 2026-09-15** (findings §25–§28). **Choosing a reference window without
> symmetry has one criterion: the SCF MO-energy gap at each cut, taken as its
> smallest value over every geometry of the scan.** No `Alter`, and no window
> copied from D2h or from another basis set: a copied window is what broke the DZP
> run (`221441`, window larger than the basis) and is the untested suspect in §26.
> Applied to the C1 VTZP path, it gives **(28e,62o)**: `Inactive = 22`, `Ras2 = 62`,
> smallest gaps 10.8 and 3.8 eV. Its six inputs are ready
> (`prep_dir/Cu2O2_16e14o_F*_62o_nosym.inp`, array `QICAS.molcas_nosym_array.slurm`).
> Apply the same check before any new scan: basis, symmetry or geometry.

> **Priority corrected 2026-09-01** after finding §7. An earlier version of this
> file put the window change first. That was wrong: the entropy distribution it
> was derived from comes from a reference that is provably ≥ 7 eV unconverged, so
> changing the window first would bake the artefact into the input.

> **Re-prioritised 2026-09-02** after finding §8. The `219595`/`219596` runs
> replaced the broken 63-orbital reference with a **(28e,29o)** one that works:
> the target space comes out right, no entangled orbital is stranded outside the
> CAS, and QICAS CASCI improves to +1.167 eV. Item 1 below is therefore no longer
> the blocker it was — the project has a usable reference again. What is left is
> to establish the m limit of *that* reference (new item 0), and item 1 only
> matters if a 63-orbital reference is genuinely wanted.

> **Re-prioritised again 2026-09-02** (findings §11, §12). Item 0 as written
> below is **answered**: the m = 32 and m = 256 points show the QICAS answer
> stops moving with m long before the reference energy does. Meanwhile a
> **(30e,40o)** reference at m = 50 beats everything, and is the first larger
> reference here to respect its own variational bound. **The reference space,
> not m, is the live variable.** New item 0 below; the old one is kept as 0b
> because the m = 512 bug it diagnoses is still real, just no longer blocking.

> **Updated 2026-09-04** (findings §14, §15, §16). Both sub-items of the old
> item 0 are done: `_XLAS` at m = 128 is in (the 40-orbital answer was already at
> its m limit), and a fifth space — **(30e,56o)** `_XXLAS` — closes **85 %** of
> the gap. The trend has not turned over in four spaces. What changed
> strategically is the *floor*: m = 8 is enough in 40 orbitals but in 56 nothing below
> m = 128 has worked yet, so "push the space, not m" now has to be read as "push the
> space, and re-establish the m floor each time".

> **Updated 2026-09-07** (findings §19, §20, §21). The project moved off `F00`:
> two geometry scans exist, and §19 changes what "the reference space is the live
> variable" means. It is not only that a bigger reference gives a better number at
> one geometry — it is that a big enough reference gives a **stable** number
> across geometries. The 23-orbital scan decays from 40 % to 31 % along the path;
> the 29-orbital one is flat at 54-56 %. Any claim about a reaction profile needs
> the second property, and only a scan can test for it.
>
> Two new blockers, both cheap, both ahead of item 0:

> **Updated 2026-09-09** (finding §22). A **sixth** reference space —
> **(32e,80o)**, `220677`/`220678`/`220679` — closes **91 %** of the gap at
> `F00` and the trend still has not turned over: 37 → 56 → 71 → 85 → **91 %**.
> Three things change strategically:
>
> 1. **Item 0.1 was not done and is now more overdue, not less.** The ask was a
>    sixth space that *restores* b3u/b2g/au; this batch grew ag/b2u/b1u/b3g
>    again. Four spaces now assume the entanglement is confined to those four
>    irreps (29o, 40o, 56o, 80o), and the trend built on that assumption is the project's
>    headline result. It is the single largest untested premise here.
> 2. **The m floor did not keep growing.** §15 predicted it would; at 80
>    orbitals the answer is within 0.13 eV across m = 16…64 while two of the
>    three references are 1–3 eV out of bound. Good news for cost, bad news for
>    diagnosis: a broken reference no longer announces itself in the answer, so
>    the nested-space check is now the *only* guard (§16, §22).
> 3. **The 80-orbital reference is not converged in m** — it is still falling
>    2.1 eV per doubling, and m = 64 swept only 14 times. **+0.240 eV is an
>    upper bound, not the answer.** New item 0a below.

> **Updated 2026-09-10** (finding §23). The nested-space check now compares
> against a contained space at the same or a smaller m only. **Point 2 above is
> withdrawn**: the 80o m = 16/32 references were short of m convergence, not out
> of bound, and §15's growing 56o "m floor" was two stuck runs. The matched-m
> nested check remains the guard against a *stuck* reference.

> **Updated 2026-09-11** (finding §24). `221036` ran two targets, (8e,8o) and
> (16e,14o), on one 29-orbital m = 16 reference in 18 min.
>
> * **(8e,8o):** closes 55.6 %, the same as m = 32…256, so §12's decoupling holds
>   down to m = 16 in that space.
> * **(16e,14o):** closes 41.4 % of its own, larger gap.
> * **Item 4:** no longer a draft to fix but a series to extend, and the inputs
>   for the next step exist.
>
> Two cautions before a (16e,14o) scan. Half its CASSCF window is inert, exactly
> at `cas_collapsed()`'s threshold. And its CASSCF, not the DMRG, is now the most
> expensive step.

---

## −1. Re-run the `F100` CASSCF from QICAS orbitals (finding §20)

**Blocking anything that quotes an `F100` number.** The plain baseline CASSCF at
`F100` converged into a collapsed active space (6 of 8 orbitals inert) and sits
0.93 eV above the CASSCF built on QICAS orbitals, in an orthogonal space. It is
the zero of that whole column in both scans, so every `F100` energy in the
analysis is currently offset by roughly +0.93 eV and `F80` is the last
trustworthy point of either scan.

The QICAS orbitals already give the better solution, so the fix is to restart the
baseline `&RASSCF` from them rather than from the SCF guess. Worth checking the
other geometries of any *new* space the same way — the collapse is a property of
the SCF guess at the peroxo end, not of `F100` alone, and nothing but the new
`cas_collapsed()` check will tell you it happened.

## −0.5. Finish the 29-orbital scan: `F40` (finding §19)

> **Done:** `220591` (29o, m = 128, `F40`) is in the archive and in `scan_29o`. Its
> number has not yet been written into §19.

The only hole in it. `scan_29o` marks it. With `F40` in, the 29-orbital series is
complete and the flatness claim of §19 rests on six points instead of four.

The `F60` geometry is fixed and verified (§21), so the remaining runs are routine.

---

## 0a. Converge the 80-orbital reference in m: run m = 128 (finding §22)

**The cheapest run with the highest information content on the list.** The
80-orbital reference energy is still dropping steeply (−0.556 → −2.479 →
**−4.561 eV** at m = 16/32/64) with no sign of levelling, and the best point
swept only 14 times. Every other space in the project had a visibly flattened
reference by the m being quoted.

One run at m = 128 settles three things at once:

* whether **+0.240 eV** is the space's converged answer or still an upper bound;
* ~~whether m = 16 and m = 32 become trustworthy~~ — settled 2026-09-10 without
  it: at matched m they pass the nested bound against 56 orbitals (§23);
* whether the §15 m-floor rule survives at all (§22 is the first evidence
  against it).

Budget from the trend: m = 32 cost 7 h 59 m at 81 sweeps, m = 64 cost 5 h 57 m at
14. Sweep count, not m, is driving the wall clock here, so m = 128 is hard to
predict — allow ~12 h and check `status/sweep`.

**Restore the two baseline RASSCF steps in that input** (§22, `02_copperox_runs.md`).
They cost ~10 s and without them the run has no cost ratio and no self-contained
baseline.

---

## 0. Keep extending the reference space, and re-find the m floor each time (findings §14, §15)

**Five** reference spaces now form a clean trend and it has not turned over:
23o → 29o → 40o → 56o → 80o closes 37 % → 56 % → 71 % → 85 % → **91 %** of the
CASCI→CASSCF gap (§22).
Live numbers: `analysis/qicas_report.csv`, `analysis/qicas_vs_bonddim.png`.

Next runs, in order:

1. **A reference space that restores b3u/b2g/au — STILL OUTSTANDING.** The 29-,
   40-, 56- and now 80-orbital spaces all zero those irreps out by construction,
   so **four** spaces now *assume* the entanglement lives in ag/b2u/b1u/b3g
   (§8 caveat 1, §11, §14, §22). This item asked for the sixth space to be the
   one that tests it; the sixth space (`_80orbs`) grew the same four irreps
   again and bought another 6 % of the gap. That was worth having, but it did
   not test anything new about *where* the entanglement is. The 23-orbital
   reference is still the only evidence for the premise, and the bigger the
   trend gets the more it rests on it. **Do this before a seventh space.**
   **First test in (2026-11-01, §29):** `29oop` adds out-of-plane b3u/b1g but
   drops the Cu 3p. It is worse for the in-plane target A (2–7 points). The
   out-of-plane *targets* B1/B2, though, have plain CASSCFs 0.5–1.45 eV below A.
   Next: a reference that keeps the Cu 3p *and* adds b3u/b1g, run on target B1.
2. **Find the m floor of whatever space that is, before trusting any answer from
   it.** Cheapest protocol: one run at the m that worked for the previous space,
   then one at 2×. If either breaks the nested bound against the contained
   space **at the same m**, it is stuck: re-run it, do not use it (§16, §23). A
   large gap between the two references on its own only says the space is short
   of m convergence, and the answer may already be fine (§22).
3. **Then ask where it saturates.** 80o vs 56o moved the answer 0.14 eV, against
   0.34 eV for 56o vs 40o and 0.44 eV for 40o vs 29o. The steps are halving each
   time — the first real sign of flattening — but 80o is not converged in m
   (item 0a), so that 0.14 eV is a lower bound on the step.
4. **[cluster]** **Extend the larger target CAS — the first point is in (§24).**
   **Second step in (2026-11-02, §30):** on a (28e,36o) in-plane reference, A
   closes 59–63 % (up from 41 % on 29o), settled by m = 32, with m = 16 within
   ~2 points. The F00→F80 profile is still off by 0.55 eV (0.89 eV on 29o).
   Judge the next reference by that spread, not by the share of the gap. The
   paragraph below predates this result. From the
   29-orbital reference at m = 16, (16e,14o) closes 41 % of its gap; (8e,8o)
   closes 56 % from the same reference. Next is the same two-target workflow on a
   larger reference. `prep_dir/Cu2O2_qicas_F*_m16_56orbs.inp` is that batch for
   the 56-orbital space at all six geometries. Before submitting, pin
   `Nactel`/`Inactive`/`Ras2` in its four post-QICAS `&RASSCF` blocks (§1). A
   bigger target CAS is still the larger remaining prize, and the literature says
   this system needs more than 8 orbitals anyway (§2 of this file).
   `prep_dir/Cu2O2_28e32o_*_cas.inp` goes further, to (28e,32o). As plain
   `&RASSCF` it cannot run (~3×10¹⁵ CSFs) and has to become `&DMRGSCF`.

Acceptance: QICAS CASCI changes by less than ~0.05 eV between the two largest
reference spaces, with both references converged (variational ordering respected,
`qicas_report.py` clean — **not** merely "enough sweeps", §16).

**Do not use FQI to compare spaces, or bond dimensions** (§11, §16) — it gets
better as the reference gets coarser and as the answer gets worse. It compares
runs that share a space *and* an m, and nothing else.

---

## 0b. The m = 512 termination bug — real, but no longer blocking (findings §9, §10, §12)

> **Downgraded 2026-09-02** by finding §12. The heading below is kept as written
> because the diagnosis and the fix are still correct; what changed is the
> urgency. The QICAS active space is insensitive to m well before the reference
> energy is, so no result waits on m = 512. Fix it when convenient, or when a
> reference space large enough to need m > 256 comes along.

> **Update 2026-12-11 (findings §36–§39):** for the (28e,32o) CI the working recipe at m ≥ 512 is a **cold start with
> `Fiedler=ON`**. It converged at F20–F100. Warm restarts that raise m fail (§36, §37), and so does the default irrep-blocked order (§38).
> Open: F00, where the Fiedler order itself traps the DMRG. Next try there: an explicit `orbital_order` copied from F20.
> The order matters at m = 256 too (11–23 mEh), so compare m values only at a fixed, good order.

**[cluster]** The (28e,29o) reference behaves: 14–18 sweeps, correct variational ordering, and
it is ~30× cheaper than the 63-orbital one (7–18 min, no OOM risk). But
**m = 128 beats m = 50 by 0.905 eV**, which is far too large a residual to call
the *reference energy* converged at m = 128.

> That last sentence is still true and still only about the reference energy.
> m = 256 lowered it further, so the reference is indeed not converged in m at
> 128 — but the **QICAS CASCI derived from it barely moved**, which is what
> finding §12 turns on. An unconverged reference energy is not by itself a
> reason to distrust the active space.

> **Updated 2026-09-02.** The m = 512 point was re-run as `219698`. It failed the
> same way the 23-orbital m = 512 runs did — 1 sweep, and 11.53 eV *above* the
> m = 128 result in the same space (finding §9). **m = 512 is currently unusable
> at any active-space size**, so this item is blocked on the sub-item below
> rather than on more compute.

> **Updated 2026-12-09 (findings §36).** The warm start does not fix it either. In (28e,32o), m = 512 restarted from a
> converged m = 256 MPS (12 jobs, `alpha_initial` 1e-4) jumps up 35–71 mEh at the 7th two-site update of its first
> sweep and stops there. The remaining untried knobs are a `sweep_bond_dimensions` ramp *inside* QCMaquis (it cannot be
> passed through OpenMolcas, see `02_copperox_runs.md` 2026-11-30), a smaller `alpha_initial`, or an intermediate
> m (384). The converged m = 256 MPS for all 12 jobs are kept in `instructive_fails/`.

> **Updated 2026-12-09 (findings §37).** m = 1024 from the same warm start (`252031`, `ietl_jcd_maxiter = 30`) breaks at the
> same 7th update, ends 42–397 mEh above m = 256, and goes *sub-variational* mid-sweep (down to −4446 Eh). The
> warm restart with a larger m is defective here; drop it. Use a cold start at the target m or an in-run
> `sweep_bond_dimensions` ramp. A small-system 256 → 1024 restart test (O2) would tell a code bug from this system.

> **Updated 2026-12-09 (findings §38).** A cold m = 512 with `ietl_jcd_maxiter = 10000` (`252095`) fails too, after 4–5 sweeps, at
> the same 7th update. Every m ≥ 512 failure (cold, warm, QICAS, HF, m 512/1024) breaks there; site 6 is the first orbital of
> the second irrep. Next: inspect the bond dimensions/sectors at bonds 5–7 in the `252096` checkpoint, and try a different
> `orbital_order` to see whether the break moves with the irrep boundary.

* **Fix the m = 512 termination first — nothing else in this item can proceed.**
  The cause is known (finding §10, read from the QCMaquis source):
  `checkEnergyConvergence` fires whenever a sweep fails to improve the running
  minimum, because its argument is then exactly 0 and beats any threshold. At
  m = 512 the MPS gets all 512 states at sweep 0 (`sweep_bond_dimensions` unset)
  while the noise is still at `alpha_initial = 1e-2` (`ngrowsweeps = 2`), the
  state leaks out of the physical sector mid-sweep, and sweep 1 ends worse than
  sweep 0. The run then reports that worse energy.
* **The concrete change**: set `sweep_bond_dimensions` to ramp m
  (`50, 100, 200, 512, 512, …`) and/or lower `alpha_initial` below its 1e-2
  default. **Changing `conv_thresh` cannot help** — the failing comparison is
  against exactly 0.
* **[cluster]** **Always keep the QCMaquis log.** It is written to scratch and holds the
  per-sweep energies and the microiteration trace; it has now been deleted twice,
  and `219698`'s copy is the only reason §10 could be written.
* Once m = 512 completes a real sweep schedule, add m = 256 and m = 1024 if 512
  has not flattened the reference energy.
* **Check `status/sweep` on every new run** — fewer than ~10 sweeps means the
  number is not usable, whatever m says. `qicas_report.py` flags this.

Acceptance: the reference energy changes by less than ~0.05 eV between the two
largest m, *and* the QICAS CASCI derived from it is stable to the same order.
A run that lands **above** a smaller-m run in the same space has failed outright,
whatever its sweep count says.

Only then is "does a larger reference help?" answered quantitatively. The
provisional answer from §8 is **yes, by 0.49 eV**; §11 adds a third point and
makes it 1.89 eV over the CASCI baseline, 72 % of the gap.

## 1. Converge the 63-orbital DMRG reference — only if a 63-orbital reference is wanted (findings §3, §7, §8)

> **Downgraded 2026-09-02.** This no longer blocks everything: the 29-orbital
> reference of §8 gives the project a working reference without it. Do this only
> if the extra 34 orbitals are wanted for their own sake. Note that none of the
> fixes below were applied in **any** 29- or 40-orbital run — every log still
> shows `Fiedler ordering OFF` and a random warm-up guess — and those references
> converge fine anyway. Worth knowing before assuming the fixes are required.


The 63-orbital DMRG-CI sits **≥ 8.14 eV above** a calculation in a space it
strictly contains (§8 tightened this from the 7.06 eV of §7). Its energy, its RDMs, its entropies and the active space QICAS derived
from them are all unusable. Nothing downstream can be interpreted until this is
fixed. In `DMRGSettings`:

* **Turn Fiedler ordering on.** It is `OFF` in every run so far. For 63 orbitals
  on two transition metals this alone is usually the difference between
  converging and not.
* **Replace the random warm-up guess** (`Start guess in warm-up sweep: Random
  numbers (default)`) with a CI-DEAS / HF-based guess.
* **Force a real sweep schedule.** `nsweeps = 100000` is a maximum, not a
  minimum; set `ngrowsweeps` / `nmainsweeps` explicitly so a run cannot stop
  after one sweep, as the m = 512 runs did.
* Raise m well above 128 once the above is in place — m = 128 for 63 orbitals
  with 42 electrons is far too small regardless of convergence.

Acceptance test, and it is a hard one: **the 63-orbital reference must come out
below -3455.45582 Ha** — the 29-orbital result, which is a space it strictly
contains (the old target of -3455.41606 Ha is the weaker 23-orbital bound and is
now superseded). If it does not, it is still wrong. `qicas_report.py` checks this
automatically (`nested-space check`).

## 2. The window is fine — leave it alone (findings §2, §7, §8)

**Largely settled 2026-09-02.** `Ras2 = 2 0 2 0 2 0 2 0` was right all along.
With the 29-orbital reference the eight most entangled orbitals are all inside
the CAS, the highest entropy left outside is S = 0.050, and N_ActEl = 8.0016.
The 40-orbital reference behaves the same way. The §1/§2 failure modes do not
occur in any surviving run. Do not change the window.

One honest caveat (§8, caveat 1): the 29-orbital reference has **zero** b3u and
b2g active orbitals by construction, so it cannot put entanglement there and
therefore cannot test the question. The real evidence is still the 23-orbital
reference, which *did* have 3 b3u and 2 b2g active orbitals and put no
entanglement in them. If a converged 63-orbital reference is ever produced
(item 1), that is the run that would settle it properly.

For reference, the window the *unconverged* run asks for (highest-entropy
orbitals of the `219449` final table, counted per irrep `ag b3u b2u b1g b1u b2g
b3g au`):

| window size | `Ras2` | electrons |
|---|---|---|
| 8 orbitals | `2 1 2 0 1 1 1 0` | 9.95 → (10e,8o) |
| 9 orbitals | `2 1 2 0 2 1 1 0` | 10.02 → (10e,9o) |
| 10 orbitals | `2 1 2 0 2 1 2 0` | 11.96 → (12e,10o) |

Treat this table as a record of what the artefact wanted, not as a
recommendation.

Independently of any of that: **pin the target space explicitly in the two
post-QICAS `&RASSCF` blocks** (`Nactel`, `Inactive`, `Ras2`). Right now they
inherit whatever QICAS wrote, which is how (8e,8o) silently became (10e,8o)
(finding §1). This is a one-line change and it is worth making regardless.

If the physics really does need b3u/b2g slots, the honest fix is a wider target
CAS — (12e,12o) or (14e,14o) — rather than a hand-tuned 8-orbital window; the
bis(μ-oxo)/peroxo problem is generally quoted as needing more than 8 orbitals.

## 3. Fix the Slurm request before resubmitting anything (finding §6)

**[cluster]** *This whole section is about the HPC cluster (Slurm jobs, memory, scratch, files there).*

**[cluster]** Job 219448 was OOM-killed because `--mem=80000` under-states the real requirement
by roughly 19×, and nothing on this cluster enforces the request, so Slurm packed
both LAS jobs onto one 2 TB node.

**[cluster]** In `template_files/QICAS.molcas_light.slurm` and `prep_dir/QICAS.molcas_HM.slurm`:

* **[cluster]** `--mem=0` (all memory on the node) or an honest `--mem=1900000`;
* **[cluster]** add `--nodes=1 --exclusive` so a second job cannot land on the same node —
  this is the change that actually prevents the failure, since the memory request
  alone is not enforced;
* `--job-name` and `--output`/`--error` are still `NiC10H10*` from the template.
  Make them `%x_%j` so jobs are distinguishable and stderr is not overwritten.
* keep `MOLCAS_MEM` consistent with the request (currently `80000MB`).

Do **not** treat m = 50 as the cheap option. Its memory peak equals m = 128's
because the cost is in the m-independent 2-RDM measurement (finding §6), and it
needed more sweeps. If you want a cheaper probe, shrink the *reference active
space*, not m.

**[cluster]** **This advice was taken and it worked** (§8): shrinking the reference from 63 to
29 orbitals brought the runs down to 7–18 min with no OOM, where lowering m had
done nothing. The Slurm fixes above are still worth making before any 63-orbital
attempt, but they are no longer urgent for the 29-orbital series.

## 4. Do not read the *63-orbital* `_LAS` energies as a QICAS quality metric (finding §1)

`plot_qicas_energies.py` puts the (10e,8o) `219449` points on the same axes as the
(8e,8o) baselines. Either filter by active space or annotate it. Same for
`plot_qicas_vs_bonddim.py`, which additionally assumes the m ordering is a
quality ordering (finding §3).

**Narrowed 2026-09-02.** This applies only to `219449`. The 29-orbital `_LAS`
runs come out at a clean (8e,8o) (N_ActEl = 8.0016) and *are* directly comparable
with the baselines. Filter on the active space, not on the `_LAS` tag — the tag
no longer identifies the reference space (`02_copperox_runs.md`).

## 4b. Two checks worth adding to `qicas_report.py` (findings §16, §17)

Both are cross-run checks the plots already make, and the text report does not:

* **flag a run whose post-QICAS CASSCF does not reproduce the plain CASSCF
  energy.** It held in every run until `220027` landed 0.665 eV above, and it is
  the cheapest possible signal that the QICAS orbitals are badly wrong (§17).
* **stop treating the sweep count as the trust flag.** `MIN_SWEEPS` misses a
  63-sweep reference that is 16 eV out; the variational checks catch everything
  (§16). The report already prints them — what is missing is one line per run
  saying "this reference broke a bound", next to the other problems.

## 5. Then, and only then, the physics questions

Once the reference is converged and the window is consistent:

* **Does a larger reference help at all?** — **answered: yes, monotonically over
  four spaces.** +1.650 → +1.167 → +0.726 → **+0.383 eV** for 23o → 29o → 40o →
  56o (§8, §11, §14), each at its own m limit. The 63-orbital reference is still
  *worse*, and §7 explains why — that is a convergence failure, not an answer to
  the question. The open form of the question is now **where it saturates**, and
  **what it costs**: the 56-orbital point is 4569× the CASSCF it replaces.
* **Geometry dependence.** — **answered for two spaces (§19).** Both scans are
  run; the 23-orbital one is complete and the 29-orbital one lacks only `F40`.
  The QICAS active space *is* consistent along the coordinate once the reference
  is big enough: closure flat at 54-56 % across the 29-orbital scan, against a
  40 %→31 % decay across the 23-orbital one. The open form is now whether the 40-
  and 56-orbital references hold that flatness too, and at what cost — a scan in
  the 56-orbital space is six runs at ~7 h 36 m each.
* **Is the CI-only comparison the right figure of merit?** Finding §5 shows the
  CASSCF washes out the QICAS orbitals completely — the two converge to the same
  solution, |det S| = 1. So QICAS's value here is entirely in the CI-only step;
  say that explicitly rather than reporting CASSCF numbers that carry no signal.
  **Qualified by §20:** that holds wherever the plain CASSCF finds the right
  solution, which is four of the five original scan points. At `F100` it does not,
  and there the QICAS orbitals are worth 0.93 eV *in the CASSCF* — |det S| = 0.000
  between the two active spaces. So the honest claim is narrower and more useful:
  QICAS adds nothing to a CASSCF that was already going to converge properly, and
  rescues one that was not.

## Open questions worth an answer before the next batch

1. Why does the log say `Converged` while `Max|grad|` is 5–75× the threshold?
   Is the cost threshold (1e-9) simply too loose relative to the gradient one
   (1e-6), or is the line search collapsing? (finding §4)
2. Does the QICAS core/virtual re-assignment step have a guard against putting an
   occupation-≈1 orbital in the core? The `219449` warning suggests it reassigns
   silently. If it does not, that is a code-level fix worth making upstream.
