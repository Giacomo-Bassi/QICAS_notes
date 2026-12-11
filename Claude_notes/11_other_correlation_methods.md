# Discussion point: other correlation methods for the reference (e.g. perturbation theory, as Roemelt does)

Written 2026-12-11; Zotero section added the same day. Source item (paper, discussion/outlook list):

```latex
\item Discuss usage of other correlation method, e.g., some simplified form of perturbation theory as Michael Roemelt is doing
```

Status: literature collected, nothing run. Papers marked "(not read in full)" were seen only as
abstract, record or a secondary description; do not quote numbers from them without opening the paper.

## Why the point matters for QICAS

QICAS needs a correlated reference only to get the one-orbital RDMs (and so the orbital entropies) in
a large reference space; today this is a low-m DMRG (m = 8–32, 2–3 sweeps). The question for the
discussion is whether a cheaper or differently-biased correlated wavefunction could play that role, and
what it would lose. Two things to keep apart:

* **What QICAS needs:** the one-orbital RDM, i.e. the 1-RDM diagonal *and* the on-site pair density
  <n_i,up n_i,dn>. A method that gives only a 1-RDM (natural occupations) is not enough for the
  entropy cost function without an extra approximation.
* **Where the correlation comes from:** low-m DMRG catches static correlation in the reference space
  but is truncated. Perturbation theory catches weak (dynamic) correlation well and static correlation
  poorly, so its entropies would be most reliable for exactly the orbitals QICAS wants to push out.

## Roemelt's line of work (the "simplified perturbation theory")

**ASS1ST** is the closest analogue to what the item means. It builds quasi-natural orbitals by
diagonalising the internal and external blocks of the unrelaxed first-order 1-RDM of a strongly
contracted NEVPT2 wavefunction, and grows the active space bottom-up from a small seed using thresholds
on these occupation numbers ([Khedkar 2019](https://doi.org/10.1021/acs.jctc.8b01293)).
The extension adds a cheaper approximation, analogous to the real level shift of CASPT2, for large
molecules, and a state-averaged variant for excited states
([Khedkar 2020](https://doi.org/10.1021/acs.jctc.0c00332)). It is implemented in
Roemelt's HUMMR code (keyword `DoASSIST` in the CASSCF block, per the HUMMR tutorial page). A review by
the same authors covers it next to other active-space aids for transition-metal chemistry
([Khedkar 2021](https://doi.org/10.1039/d1cp02640b) (not read in full)).

Contrast with QICAS, worth one or two sentences in the paper:
* ASS1ST is bottom-up (seed CAS → add orbitals the PT says are needed); QICAS is top-down (large
  reference → rotate orbitals to minimise the entropy left outside).
* ASS1ST selects on occupation numbers of the PT density; QICAS optimises orbitals on entropies.
  ASS1ST does not rotate orbitals beyond taking the quasi-natural orbitals.
* ASS1ST measures how dynamic correlation from outside leaks into the CAS; that is, it tests the
  active space from the viewpoint of the subsequent NEVPT2, which QICAS does not.

**Current direction of the group: selected CI + NEVPT2.** A spin-adapted, configuration-based heat-bath
CI for large active spaces ([Ugandi 2023](https://doi.org/10.1002/jcc.27203) (not read in full)), and on
top of it SC-NEVPT2 with the residual terms from the incomplete SCI wavefunction, plus a variant that
treats the problematic V(a−1) and V(i+1) perturber classes with Epstein–Nesbet PT
([Ugandi 2026](https://doi.org/10.1021/acs.jctc.6c00414)). Tests there: N2 (10e,8o), polyacene
singlet–triplet gaps up to (34e,34o), and cethrene ring closure (28e,28o); the EN variant was up to an
order of magnitude cheaper than NEVPT2 for the polyacenes with gaps agreeing between the two. Notably,
ASS1ST was used for cethrene to judge (26e,26o) against (28e,28o). A DFG project (since 2024) targets a
partially uncontracted NEVPT reformulation and nuclear gradients. Earlier, Roemelt also wrote a projected
SC-NEVPT2 for DMRG references ([Roemelt 2016](https://doi.org/10.1063/1.4950757) (not read in full)).

## Other "cheap correlation" options relevant to the discussion

**Perturbative corrections on top of a low-m DMRG (closest to our reference).** p-DMRG takes a
small-bond-dimension DMRG as zeroth order and recovers the rest by second-order PT with the first-order
wavefunction as an MPS ([Guo 2018](https://doi.org/10.1021/acs.jctc.8b00273) (not read in full)); it
builds on MPS-PT ([Sharma 2014](https://doi.org/10.1063/1.4895977) (not read in full)). Idea for us:
correct the m = 8–16 reference RDMs perturbatively instead of raising m. In our own stack, DMRG-NEVPT2
with Cholesky decomposition exists in QCMaquis/OpenMolcas
([Freitag 2017](https://doi.org/10.1021/acs.jctc.6b00778) (not read in full)).

**Single-reference natural orbitals.** UHF natural orbitals with fractional occupation
([Pulay 1988](https://doi.org/10.1063/1.454704) (not read in full)) and MP2 natural orbitals
([Jensen 1988](https://doi.org/10.1063/1.453884) (not read in full)) are the classic cheap route.
One comparison found the UNO criterion gave the same active space as much more expensive approximate
FCI for its test molecules ([Tóth 2020](https://doi.org/10.1021/acs.jctc.0c00123) (not read in full));
an earlier comparison is [Keller 2015](https://doi.org/10.1063/1.4922352).

**Entropies without a correlated calculation, or from non-DMRG wavefunctions.**
* APC estimates orbital importance from orbital energies and the HF exchange matrix, used as a cheap
  stand-in for orbital entropies in a ranked-orbital scheme
  ([King 2021](https://doi.org/10.1021/acs.jctc.1c00037) (not read in full); QUESTDB-scale benchmark in
  [King 2022](https://doi.org/10.1021/acs.jctc.2c00630) (not read in full)).
* Single-orbital entropies and mutual information from pCCD-tailored CC wavefunctions; they reproduce
  the pair-correlation pattern in the weak-correlation regime and near equilibrium
  ([Nowak 2021](https://doi.org/10.1063/5.0038205) (not read in full)).
* The Schilling group has already moved QI-driven orbital optimisation onto a CC ansatz (TCCSD) in the
  QIO paper ([Liao 2024](https://doi.org/10.1021/acs.jpclett.4c01105) (not read in full)), which is the
  most direct precedent for "QICAS with a different correlated method".

For context of the QI side: [Stein 2016](https://doi.org/10.1021/acs.jctc.6b00156) (not read in full)
(autoCAS) and [Ding 2023](https://doi.org/10.1021/acs.jpclett.3c02536) (QICAS).

## Papers in the Zotero collection `ActiveSpaceSelection` (discussion)

Read in full (from the Zotero PDFs): Khedkar 2019, Khedkar 2020, Keller 2015, Grimme 2015.
The others are discussed from their abstracts and are marked.

### The papers group into three families

1. **Natural-orbital criteria from a cheap correlated or quasi-correlated state.** Select orbitals whose
   occupation is fractional. The density comes from UHF (UNO), from finite-temperature DFT (FOD) or from
   first-order NEVPT2 (ASS1ST). All of them rest on Löwdin's result that natural orbitals give the most
   rapidly convergent CI expansion ([Löwdin 1955](https://doi.org/10.1103/PhysRev.97.1474) (not read in full)).
2. **Guided (projection) selection without correlation:** AVAS projects onto user-chosen atomic valence
   orbitals ([Sayfutyarova 2017](https://doi.org/10.1021/acs.jctc.7b00128) (not read in full)).
3. **Orbital optimisation tied to a correlated ansatz:** fermionic orbital optimisation inside tensor
   network states ([Krumnow 2016](https://doi.org/10.1103/PhysRevLett.117.210402) (not read in full)).
   This is the family QICAS belongs to, but with a different target.
   Projected HF ([Jiménez-Hoyos 2012](https://doi.org/10.1063/1.4705280) (not read in full)) sits between
   1 and 3: multireference character at mean-field cost.

### UNO criterion (Pulay school)

UHF charge natural orbitals with fractional occupation are the active space, and the same orbitals are
good CASSCF starting orbitals; with several UHF solutions the averaged density is used
([Pulay 1988](https://doi.org/10.1063/1.454704) (not read in full)). CI in the fractionally occupied
UNOs (UNO-CAS) replaces CASSCF at a fraction of the cost with comparable results
([Bofill 1989](https://doi.org/10.1063/1.455822) (not read in full)). [Keller 2015](https://doi.org/10.1063/1.4922352)
is the important test for us because it compares UNO-CAS occupations with DMRG (Budapest, partly
QCMaquis) on F2, O3, NO2, polyenes, acenes, radicals, o/m/p-benzyne, Ni-acetylene and Cr2. Thresholds
0.02–1.98 (wider 0.005–1.995 also shown). The UNO criterion picked the DMRG-relevant orbitals in all
cases, including non-planar ones where intuition fails. Open problems named there:
* finding all UHF solutions;
* the **"sudden death" discontinuity** along a PES: an orbital that crosses the threshold drops out
  of the active space at once;
* dynamic correlation not included;
* excited states.

### FOD (Grimme)

Finite-temperature DFT (e.g. TPSS at 5000 K, T_el rising linearly with the exact-exchange fraction)
gives fractional occupations. The FOD density built from them shows *where* static correlation sits,
and its integral N_FOD is a global diagnostic ([Grimme 2015](https://doi.org/10.1002/anie.201501887)).
The authors note in one sentence that the fractional occupations could select an active space (example
only in their SI). Among the test cases is the Cu2O2 peroxo/bis-μ-oxo transition state, with a large,
delocalised FOD. According to Khedkar 2019, FOD is not always reliable for transition-metal compounds;
that statement rests on a later Grimme-group paper we do not have.

### ASS1ST (Roemelt), read in full

* **Method** ([Khedkar 2019](https://doi.org/10.1021/acs.jctc.8b01293)).
  - Start from a small, "chemically reasonable" CASSCF/DMRG-SCF.
  - Build the unrelaxed first-order SC-NEVPT2 wavefunction and form only the internal/internal and
    external/external blocks of its 1-RDM. The active block is not recomputed, so the trace is not
    N_el. Diagonalise the two blocks separately to get quasi-natural orbitals.
  - Add every orbital with 2 − T ≥ n ≥ T (T ≈ 0.05 by default, lowered to 0.03 for Fe(II)
    porphyrin).
  - Re-run CASSCF; drop active orbitals that became ≈ 2 or ≈ 0. The space can shrink as well as grow.
  - Iterate to self-consistency. It can cycle between two spaces, and then the user decides.
* **Positioning.** The authors call it a generalisation of MP2 natural orbitals to multiconfigurational
  references. They place it explicitly *between* unguided entropy methods (autoCAS) and guided ones
  (AVAS), and say it is not meant as a black box.
* **Results.**
  - Hieber anion: (8,5) and (10,8) starts both end at the same (10,10), with S–T gap 0.11 eV from MRCI+Q.
  - Fe(II) porphyrin: (14,13) for both spin states, which already contains the Gouterman orbitals.
  - Decapentaene: the all-π (10,10).
  - The quasi-natural orbitals are near-ideal CASSCF starting orbitals: DMRG-SCF converged in about 3
    cycles.
* **Limitations stated.**
  - Cost: the 4-RDM terms in two perturber classes take 75–80 % of the CPU time (O(N_act^8)), which
    limits the method to about 20–30 active orbitals.
  - It misses the orbitals needed for antiferromagnetic exchange coupling in a mixed-valence Mn dimer,
    because those correlations are too subtle for first-order occupations.
  - It depends on the initial space.
* **Extension** ([Khedkar 2020](https://doi.org/10.1021/acs.jctc.0c00332)).
  - An IPEA-type approximation (average active orbital energy plus a 0.25 Eh shift) removes the 4-RDM,
    leaving O(N_act^6) with 3-RDMs. It changes the Hieber-anion CASCI(16,13) energy by < 0.05 mEh.
  - SA-ASS1ST averages the state densities.
  - Applications: Mn4O4 cubane transition state → (21,21) from a (15,15) start; [VOCl4]2− → (9,9);
    Mn carbonyl CT states → (10,10); anthracene → all-π (14,14); Cr2 along the PES.
  - Two caveats:
    - The second d-shell, which CASPT2 needs for late transition metals, has n < 0.2 and is *not*
      picked up. It has to be added by hand (Ni(CO)4 in their SI).
    - Different points of a PES need special strategies (Cr2).

### What this means for QICAS (points for the discussion section)

1. **Top-down vs bottom-up is the authors' own framing.** Khedkar 2019 argues that every top-down
   scheme (autoCAS, Wouters' DMRG-NOON, so also QICAS) needs a first reference space that already
   contains all relevant orbitals; for large systems this needs manual preselection. Our reference-space
   tests (two to four times the target, m = 8–32) are the answer to this objection and should be cited
   as such. A bottom-up PT step could also be used to *build* the QICAS reference space.
2. **Occupations vs entropies.** UNO, FOD and ASS1ST select on 1-RDM occupations. QICAS minimises the
   orbital entropy outside the space, which also needs the on-site pair density. For a closed-shell
   orbital the two are close. For open-shell orbitals they are not: a singly occupied high-spin orbital
   has n ≈ 1 but low entropy. This is exactly the O2-triplet HYBR failure in `10_…` item 2. Worth one
   sentence.
3. **Orbital optimisation.** UNO and ASS1ST take natural orbitals as they are; ASS1ST relies on CASSCF to
   relax them. QICAS optimises the orbitals against a correlation measure. Krumnow 2016 is the closest
   precedent for orbital optimisation *inside* a tensor-network ansatz and should be cited next to
   QICAS.
4. **Shared failure modes we can test against.**
   - The "sudden death" discontinuity (Keller 2015) and the PES problems of ASS1ST (Cr2) are the same
     issue as our Cu2O2 profile. A smooth QICAS profile with a fixed (n_e, n_o) is a selling point.
   - The second d-shell is missed by occupation criteria. Check whether QICAS on Cu2O2 keeps any Cu 4d
     (the `10_…` item 10 notes say no Cu 4d in the (16e,14o) A space).
   - Exchange coupling is missed by ASS1ST. Cu2O2 has the same issue.
5. **Cheap pre-screens.** UNO or FOD could pick or check the large QICAS reference space at almost no
   cost. Keller 2015 and Grimme 2015 support them as reliable for organics; the transition-metal record
   is thinner.
6. **Starting orbitals.** UNOs and ASS1ST quasi-NOs both converge CASSCF in a few cycles. A comparison
   (QICAS orbitals vs UNO vs ASS1ST quasi-NOs, all as CASSCF starts) is the cleanest head-to-head we
   could add.

## What to write / what could be tested

Paper paragraph (2026-12-11, final for now: no new calculations; QICAS treated as a black box).
Citation keys are the Zotero ones; `autoCAS` has no Zotero entry yet (Stein 2016, 10.1021/acs.jctc.6b00156).

```latex
Several active space selection schemes extract correlation information from methods cheaper than DMRG.
The oldest and cheapest is the unrestricted natural orbital (UNO) criterion, in which the UHF charge
natural orbitals with fractional occupation (typically between 0.02 and 1.98) define the active
space~\cite{pulayUHFNaturalOrbitals1988,bofillUnrestrictedNaturalOrbital1989}; a comparison with DMRG
occupation numbers showed that it identifies the correct orbitals for a broad set of organic and
transition-metal molecules~\cite{kellerSelectionActiveSpaces2015}. The fractional occupation number
weighted density (FOD) from finite-temperature DFT provides similar information at DFT cost, together
with a real-space picture of where static correlation is located~\cite{grimmePracticableRealSpaceMeasure2015}.
ASS1ST extends the idea of MP2 natural orbitals to multiconfigurational references: quasi-natural orbitals
are obtained from the first-order SC-NEVPT2 density on top of a small CASSCF calculation, and the active
space is enlarged (or reduced) iteratively according to occupation-number
thresholds~\cite{khedkarActiveSpaceSelection2019,khedkarExtendingASS1STActive2020}. Projection schemes
such as AVAS, finally, build the active space from user-selected atomic valence orbitals without any
correlated calculation~\cite{sayfutyarovaAutomatedConstructionMolecular2017}.

These approaches have clear advantages over QICAS. UNO, FOD and AVAS come at almost no cost. ASS1ST works
bottom-up and therefore does not need an initial reference space that already contains all potentially
relevant orbitals, which is difficult to define for large systems~\cite{khedkarActiveSpaceSelection2019};
it judges the active space from the point of view of the dynamic correlation that is subsequently treated
by NEVPT2, and a state-averaged variant targets excited states~\cite{khedkarExtendingASS1STActive2020}.
AVAS, in turn, lets the user address the chemistry of interest directly. On the other hand, all of these
schemes select orbitals on the basis of one-particle occupation numbers, and their outcome depends on
thresholds, on the UHF solution, or on a chemically motivated starting space; the authors of ASS1ST state
explicitly that it is not meant to be a black-box procedure~\cite{khedkarActiveSpaceSelection2019}.
Occupation-based criteria also have known blind spots: an orbital whose occupation crosses the threshold
along a potential energy surface leaves the active space abruptly~\cite{kellerSelectionActiveSpaces2015},
ASS1ST does not select the second d shell of late transition metals~\cite{khedkarExtendingASS1STActive2020},
and it can miss the correlation responsible for weak magnetic exchange
coupling~\cite{khedkarActiveSpaceSelection2019}. QICAS, in contrast, works as a black box: once the
reference space and the target size are fixed, no thresholds or further user decisions are required.
Moreover, instead of selecting among a fixed set of orbitals, it optimizes the orbitals themselves by
minimizing the orbital entropy left outside the active space, a measure that contains the on-site pair
density in addition to the occupation number. In this respect QICAS is related to orbital optimization
within tensor network states~\cite{krumnowFermionicOrbitalOptimization2016}, but with an objective tied
directly to the active space approximation. The price is a low-bond-dimension DMRG calculation in the
larger reference space.
```

Open questions before claiming more than an outlook:
1. A first-order (MP2/NEVPT2) wavefunction gives a 1-RDM directly; the on-site pair density needed for
   the one-orbital RDM needs the 2-RDM (or an approximation, e.g. a cumulant or seniority-zero form).
   Check what `&QICAS` actually reads from the reference (see `Orbital_RDM.md`).
2. Unrelaxed PT densities can have occupations outside [0, 2] when the reference is poor: would that
   break the entropy cost function?
3. Cheapest test: MP2 natural orbitals or UNOs as the *starting* orbitals for the QICAS reference (no
   code change), compared with HF start on O2 and Cu2O2 (16e,14o).
4. ASS1ST and QICAS could be compared on the same system (Cu2O2 is a natural case), if HUMMR is available
   via Roemelt.
