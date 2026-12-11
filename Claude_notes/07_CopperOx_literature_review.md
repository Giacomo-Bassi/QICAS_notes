# Bis(µ-oxo) / µ-η²:η² peroxo isomerization of bare Cu₂O₂²⁺: literature review

## Summary table: the most relevant calculations

Energies relative to the peroxo (F = 100 %), in kcal mol⁻¹. F = 0 is bis(µ-oxo). Positive means the peroxo is more stable. "–" means not reported or not extracted. Updated 2026-12-08.

| Method | Space (e,o) | Basis, relativity | F = 0 | 20 | 40 | 60 | 80 | Source |
|---|---|---|---|---|---|---|---|---|
| **Near-exact references** | | | | | | | | |
| fp-AFQMC | 32e correlated | BS1 (Cu ECP) | **24.1(6)** | 16.5(6) | 9.6(6) | 4.3(6) | −0.6(6) | [M21-fp], SI |
| **fp-AFQMC (closest to our setup)** | 32e correlated | ANO-RCC TZ, X2C | **29(1)** | – | – | – | – | [M21-fp] |
| ph-AFQMC/HCI | 52e correlated | ANO-RCC QZ, X2C | 27.1(9) | – | – | – | – | [L23-ipie] |
| ph-AFQMC/HCI | 32e / 52e correlated | CBS, X2C | 26.0(7) / 29(1) | – | – | – | – | [L23-ipie] |
| **Large active space + dynamical correlation** | | | | | | | | |
| RASPT2 | (24,28)//4 | BS1 | 28.6 | 21.2 | 15.1 | 7.1 | 0.8 | [M08-RAS] |
| DMRG-SC-CTSD | (28,32) | BS1 | 27.1 | 18.6 | 11.0 | 3.9 | ≈0 ᵃ | [Y10-CT] |
| DMRG-SC-CTSD | (28,32) | large ANO ᵇ | 37.4 | 29.0 | 22.0 | 14.4 | 6.1 | [Y10-CT] |
| SC-NEVPT2(s) | (28,32) | ANO-RCC QZ, non-rel. ᶜ | 41.3(8) | 33.5(9) | 26.3(9) | 19.9(8) | 9.3(9) | [B20-NEVPT2] |
| NEVPT2s | (28,32) | ANO-RCC QZ, sf-X2C | 40.9 | 35.4 | 30.5 | 23.9 | 13.1 | [L25-SDSPT2s] |
| **Active space only** | | | | | | | | |
| CASSCF | (16,14) | BS1 | 0.2 | −7.2 | −12.7 | −16.3 | −14.0 | [C06] |
| DMRG-CI, orbitals not optimised | (28,32) | large ANO ᵇ | −12.8 | −20.9 | −21.5 | −16.7 | −10.0 | [Y10-CT] |
| DMRG-SCF | (28,32) | large ANO ᵇ | 26.4 | 17.9 | 11.0 | 5.1 | 1.1 | [Y10-CT] |
| HCI-SCF | (28,32) | ANO-RCC QZ, non-rel. ᶜ | 22.4 | 14.3 | 8.2 | 3.7 | 1.0 | [B20-NEVPT2] |
| iCISCF | (28,32) | ANO-RCC QZ, sf-X2C | 18.5 | 11.1 | 5.6 | 1.1 | −1.3 | [L25-SDSPT2s] |
| DMRG-SCF, entropy-selected space | (32,28) | Cu ECP / O ANO-S | 21.8 ᵈ | – | – | – | – | [S16-autoCAS] |
| DMRG-CI, HF orbitals | (26,44) | as [M08-DMRG] (Cu ECP) | 26.7 | – | – | – | – | [B11-QI] |
| **Our runs (D2h, `03_findings.md` §32)** | | | | | | | | |
| Plain CASSCF | (16,14) | ANO-RCC-VTZP, DKH2 | 8.2 | 0.0 | −7.0 | −11.1 | −12.1 | this project |
| CASSCF on QICAS orbitals (42o reference, m = 64) | (16,14) | same | 9.0 | 0.8 | −6.2 | −11.1 | −11.3 | this project |
| Plain CASSCF | (20,18) | same | 10.2 | 1.7 | −5.5 | −10.9 | −11.6 | this project |
| QICAS CASCI (42o reference, m = 64) | (20,18) | same | −3.9 | −14.0 | −19.7 | −20.1 | −14.4 | this project |
| Reference DMRG-CI, m = 64 | (36,42) | same | 0.9 | −12.0 | −18.4 | −18.9 | −12.8 | this project |

ᵃ Printed as 0.2; the sign is lost in the PDF text.
ᵇ Cu 8s7p5d3f2g, O 5s4p3d2f. The paper mentions no scalar-relativistic treatment.
ᶜ Listed as non-relativistic in [M21-fp], which shares authors with [B20-NEVPT2].
ᵈ Extrapolated in m. The unextrapolated gap is 24.7; the intermediate points are only plotted.

**How to read it**

1. **Target for our basis:** 29(1) at F = 0.
2. **The spurious well needs both a large space and optimised orbitals to go away.** DMRG-SCF and HCI-SCF in (28,32) are monotonic, and iCISCF keeps only a shallow well (−1.3 at F = 80). The same (28,32) space without orbital optimisation still has a deep one.
3. **PT2 on a (28,32) reference is not a benchmark.** NEVPT2s with sf-X2C gives 40.9, about 14 above near-exact ph-AFQMC in the QZ basis (27.1(9)).

---

**Papers covered**

1. **[C06]** C. J. Cramer, M. Włoch, P. Piecuch, C. Puzzarini, L. Gagliardi, *J. Phys. Chem. A* **110**, 1991 (2006). DOI: 10.1021/jp056791e
2. **[M08-DMRG]** K. H. Marti, I. Malkin Ondík, G. Moritz, M. Reiher, *J. Chem. Phys.* **128**, 014104 (2008). DOI: 10.1063/1.2805383
3. **[M08-RAS]** P. Å. Malmqvist, K. Pierloot, A. R. Moughal Shahi, C. J. Cramer, L. Gagliardi, *J. Chem. Phys.* **128**, 204109 (2008). DOI: 10.1063/1.2920188

**Later work covered in §4 (benchmark update)**

4. **[Y10-CT]** T. Yanai, Y. Kurashige, E. Neuscamman, G. K.-L. Chan, *J. Chem. Phys.* **132**, 024105 (2010): DMRG-SCF + canonical transformation.
5. **[M21-fp]** A. Mahajan, S. Sharma, *J. Chem. Theory Comput.* **17**, 4786 (2021), DOI: 10.1021/acs.jctc.1c00371: free-projection AFQMC, the near-exact reference.
6. **[M22-HCI]** A. Mahajan, J. Lee, S. Sharma, *J. Chem. Phys.* **156**, 174111 (2022): ph-AFQMC with selected-CI trials.
7. **[L23-ipie]** F. D. Malone, A. Mahajan, J. S. Spencer, J. Lee, *J. Chem. Theory Comput.* **19**, 109 (2023), DOI: 10.1021/acs.jctc.2c00934 (arXiv:2209.04015): ph-AFQMC/HCI towards the CBS limit.
8. **[G18-T3NS]** Three-legged tree tensor network states (arXiv:1801.09998): compilation of DMRG values.
9. **[AFQMC-CISD]** "Beyond CCSD(T) accuracy at lower scaling with AFQMC" (arXiv:2410.02885) and **[AFQMC-ptCC]** "Size-extensive AFQMC with perturbative CC trial" (arXiv:2605.11257): independent confirmations.

**Added 2026-12-08, covered in §4.7**

10. **[S16-autoCAS]** C. J. Stein, M. Reiher, *J. Chem. Theory Comput.* **12**, 1760 (2016). DOI: 10.1021/acs.jctc.6b00156. Entropy-based active-space selection along the same path.
11. **[B11-QI]** G. Barcza, Ö. Legeza, K. H. Marti, M. Reiher, *Phys. Rev. A* **83**, 012508 (2011). DOI: 10.1103/PhysRevA.83.012508. Orbital entropies of both isomers.
12. **[B20-NEVPT2]** N. S. Blunt, A. Mahajan, S. Sharma, *J. Chem. Phys.* **153**, 164120 (2020). DOI: 10.1063/5.0023353. Stochastic SC-NEVPT2 in a (28,32) space.
13. **[L25-SDSPT2s]** Y. Lei, Y. Guo, B. Suo, W. Liu, *J. Chem. Theory Comput.* **21**, 1259 (2025). DOI: 10.1021/acs.jctc.4c01596. iCISCF, NEVPT2s and SDSPT2s in the same space.
14. **[LN11]** D. G. Liakos, F. Neese, *J. Chem. Theory Comput.* **7**, 1511 (2011). DOI: 10.1021/ct1006949. Scalar relativity, on a ligated complex.

> **Main update since the first version of this review:** CR-CC is **not** the right target. Near-exact fp-AFQMC gives ΔE(F = 0) = **24.1(6) kcal mol⁻¹** in BS1 (32 correlated electrons), about 10 kcal mol⁻¹ below CR-CCSD(TQ)L. The basis-set-limit value with scalar relativity is about **26–29 kcal mol⁻¹**. See §4.

**Focus.** The bare core Cu₂O₂²⁺, system **0** in [C06]. The ammonia-ligated systems appear only where they define active spaces or trends that carry over to the bare core.

---

## 0. Conventions used in this review

| Item | Convention |
|---|---|
| Energy difference | ΔE = E(bis-µ-oxo) − E(µ-η²:η² peroxo). **Positive means the peroxo is more stable.** All three papers use this sign. |
| Units | kcal mol⁻¹, unless marked otherwise. [M08-DMRG] reports kJ mol⁻¹; conversions use 1 kcal = 4.184 kJ. |
| Reaction coordinate | F = 0% is the bis(µ-oxo) structure and F = 100% the peroxo structure. Intermediate structures come from linear interpolation of Cartesian coordinates, qᵢ(F) = qᵢ(0) + (F/100)[qᵢ(100) − qᵢ(0)] ([C06] Eq. 2). |
| System labels | [C06] and [M08-RAS] call the bare core **0**. **[M08-DMRG] uses its own numbering:** **1** is bis(µ-oxo) Cu₂O₂²⁺, **2** is peroxo Cu₂O₂²⁺, and **3/4** are the bis/peroxo isomers of {(NH₃)₃Cu}₂O₂²⁺ (system 3 of [C06]). |
| Valence electron count of Cu₂O₂²⁺ | Cu 3d¹⁰4s¹ ×2 = 22, plus O 2s²2p⁴ ×2 = 12, minus 2 for the charge = **32 valence electrons** (16 doubly occupied valence orbitals at the RHF level). Correlating Cu 3p as well gives 32 + 12 = **44**; adding Cu 3s gives 48. |

**Cartesian axis conventions differ between papers.** This matters when reading orbital labels such as "d_xy".

- **[C06]:** z along Cu–Cu, y along O–O, x perpendicular to the Cu₂O₂ plane. With this convention the in-plane Cu orbital is d_yz, and that is how the active-space text describes it. The orbital discussion around Fig. 3, however, calls the same in-plane orbital "Cu d_xy". The paper is not internally consistent here.
- **[M08-RAS]:** Cu atoms on x, O atoms on y, core in the xy plane. The in-plane bonding orbitals are Cu 3d_xy and O 2p_x, 2p_y; O 2p_z is out of plane (π-type).
- **[M08-DMRG]:** no axes are given; active spaces are listed by D₂h irreps and orbital index.

---

## 1. Cramer et al. 2006 [C06]: the benchmark paper

### 1.1 Structures

**Idealized D₂h cores, not optimized:**

| Structure | Cu–Cu (Å) | O–O (Å) |
|---|---|---|
| 0₀, bis(µ-oxo) | 2.8 | 2.3 |
| 0₁₀₀, µ-η²:η² peroxo | 3.6 | 1.4 |

Points are computed at F = 0, 20, 40, 60, 80 and 100%. Around F = 80% the O–O distance is about 1.6 Å, longer than in any known side-on peroxo. The authors therefore treat F = 80 minima below F = 100 as unphysical.

For comparison, system 1 places NH₃ along the Cu–Cu axis (Cu–N 2.0 Å, N–H 1.0 Å, ∠CuNH 110°, C₂h). System 2 uses ∠NCuCu 135° and D₂h. System 3 was B3LYP/BS3-optimized in C₂h (restricted for bis, unrestricted for peroxo).

### 1.2 Basis sets

| Label | Cu | O, N | H | Used for |
|---|---|---|---|---|
| BS1 | Stuttgart ECP + basis (ref. 44: Dolg, Wedig, Stoll, Preuss 1987) | ANO, [10s6p3d] → [4s3p2d] (attributed to Pierloot et al.) | ANO [8s4p] → [2s1p] | Most energies |
| BS2 | same | same primitives → [3s2p1d] | [1s] | CR-CCSD(T)L increment for 3 |
| BS3 | same | 6-31G(d) | 6-31G(d) | Geometry of 3 |
| BS4 | same | O 6-311G(d), N MIDI! | STO-3G | System 4 |

Two caveats on the basis:

- **Which ANO set.** [M08-DMRG] states that the Pierloot ANO set does not offer the quoted [10s6p3d|4s3p2d] contraction. It adds that a later publication (Cramer et al., *J. Phys. Chem. A* **111**, 4871 (2007)) clarified that the scheme was actually ANO-L [14s9p4d] → [4s3p2d]. [M08-RAS] uses ANO-L [4s3p2d] for O/N and [2s1p] for H and calls it the basis of the earlier studies. **For replication, ANO-L [4s3p2d]/[2s1p] is the best reading; check against the 2007 paper.**
- **Which Cu ECP.** The cited Dolg 1987 reference corresponds to the 10-electron Wood–Boring–adjusted Stuttgart ECP ("ECP10MWB"). [M08-DMRG] calls it ECP10MDF while citing the same reference. Either way it is a 10-core-electron ECP, leaving Cu 3s3p3d4s (19 electrons per Cu) explicit. Which variant was used remains unverified.

### 1.3 CASSCF / CASPT2 treatment

**General settings**

- Single-root, ground-state CASSCF: no state averaging, no multistate mixing.
- CASPT2 with a **real level shift of 0.1 au** plus the **IPEA shift** of Ghigo, Roos, Malmqvist (2004; ref. 94). The IPEA value is not stated; the standard value is 0.25 au.
- The authors found no significant intruder-state problems.

**Two frozen-core settings for CASPT2**

1. "O 1s and Cu 2s and 3s frozen", i.e. Cu 3p correlated: **44 correlated electrons**. These are the values in parentheses in Table 1. The "Cu 2s" is odd, because with a 10-electron ECP there is no explicit Cu 2s; it most likely means only Cu 3s is frozen.
2. Cu 3p also frozen: **32 correlated electrons**, valence only.

**Active spaces for system 0: CAS(8,8) and CAS(16,14)**

The orbital composition for system 0 is given only in the Supporting Information. The main text spells out the active spaces only for system 3, by building on Flock and Pierloot (1999). Because the core orbitals are the same, that description shows what the (16,14) space contains:

| Space | Origin | Composition (z = Cu–Cu, y = O–O, x ⊥ plane) |
|---|---|---|
| (8,10) | Flock & Pierloot | σ and σ* (O 2p_y combinations); bonding and antibonding Cu 3d_yz combinations; π and π* sets from O 2p_z (occupied) and O 3p_z (correlating virtuals); one extra σ_OO virtual (O 3p_y); one unspecified combination of Cu 4d_yz |
| (12,14) | Flock & Pierloot | (8,10) plus the π and π* sets from O 2p_x (occupied) and O 3p_x (correlating virtuals) |
| **(16,14)** | Cramer | (12,14) **minus** the Cu 4d_yz combination and the π* orbital from O 3p_z, **plus** the two occupied O 2s bonding and antibonding combinations |
| (14,15) | Cramer | Composition not given; 5,179,830 Slater determinants for the singlet; results similar to (16,14) |

Notes on these spaces:

- The (16,14) space contains **no Cu 4d correlating orbitals**. [M08-RAS] later identifies exactly this as the main defect: the Cu 3d "double-shell" correlation is missing from the reference.
- For system 3, the CASPT2(16,14) and (14,15) results with Cu 3p frozen agree with CASPT2(8,8) only when 3p is *not* frozen in the (8,8) run. The authors read this as the larger spaces implicitly carrying some Cu 3p correlation.
- The authors note possible improvements they could not test: swapping virtuals for Cu 4d functions, an all-electron relativistic treatment, CASPT2 geometry optimization, and MS-CASPT2. For system 0, MS-CASPT2 could not be assessed with TD-DFT because the restricted Kohn–Sham solutions are unstable.

### 1.4 Coupled-cluster treatment

- RHF reference throughout.
- Methods: MP2, CCSD, CCSD(T), CCSD(TQ) (variant b); CR-CCSD(T) and CR-CCSD(TQ) (variant b); CR-CCSD(T)L, also called CR-CC(2,3), which is rigorously size-extensive.
- Correlated orbitals: Cu 4s and 3d, O/N 2s and 2p, H 1s. This gives 32 electrons for 0.
- For system 0 only, CR-CCSD(T)L was also run with Cu 3p correlated (44 electrons).
- **Composite "CR-CCSD(TQ)L"** = CR-CCSD(T)L + [CR-CCSD(TQ) − CR-CCSD(T)]. In Table 1 the CR-CCSD(T)L term is the 44-electron value.

### 1.5 DFT treatment

- **Pure functionals:** BLYP, mPWPW91, TPSS.
- **Hybrids and their HF exchange:** TPSSh 10%, B3LYP 20%, mPW1PW91 25%, MPW1K 48.2%.
- **No stable restricted solutions for system 0.** With pure functionals they could not even be converged, and every converged restricted solution was unstable. ⟨S²⟩ of the broken-symmetry determinant ranges from 0.4 to 1.0.
- **Spin purification by the sum method:** E(singlet) = [2E(S_z=0) − ⟨S²⟩E(S_z=1)] / (2 − ⟨S²⟩), using the triplet (³B₂g for system 0) at the broken-symmetry geometry.

### 1.6 Results for system 0 (Table 1, BS1, kcal mol⁻¹)

| Method | 0% | 20% | 40% | 60% | 80% | 100% |
|---|---|---|---|---|---|---|
| RHF | 98.0 | 91.4 | 80.7 | 60.5 | 32.0 | 0 |
| MP2 | 29.0 | 9.0 | −5.5 | −12.9 | −11.8 | 0 |
| CCSD | 41.1 | 33.9 | 26.3 | 16.9 | 7.2 | 0 |
| CCSD(T) | 30.6 | 22.2 | 13.5 | 5.3 | 0.0 | 0 |
| CCSD(TQ) | 21.7 | 14.4 | 7.6 | 1.6 | −1.9 | 0 |
| CR-CCSD(T) | 36.9 | 28.6 | 20.7 | 11.9 | 3.7 | 0 |
| CR-CCSD(TQ) | 35.1 | 26.7 | 18.9 | 10.7 | 3.1 | 0 |
| CR-CCSD(T)L, 32 e⁻ | 35.5 | 26.1 | 17.6 | 9.4 | 2.4 | 0 |
| CR-CCSD(T)L, 44 e⁻ | 40.3 | 30.7 | 21.8 | 12.6 | 4.2 | 0 |
| **CR-CCSD(TQ)L composite (44 e⁻ base)** | **38.5** | **28.8** | **20.0** | **11.4** | **3.6** | 0 |
| CAS(8,8) | −3.6 | −11.1 | −16.5 | −19.5 | −16.7 | 0 |
| CAS(16,14) | 0.2 | −7.2 | −12.7 | −16.3 | −14.0 | 0 |
| CASPT2(8,8), 32 e⁻ | 6.5 | 0.4 | −3.1 | −5.8 | −6.1 | 0 |
| CASPT2(8,8), 44 e⁻ | 6.0 | 0.5 | −2.3 | −4.6 | −4.8 | 0 |
| CASPT2(16,14), 32 e⁻ | 1.4 | −2.7 | −5.4 | −7.6 | −8.7 | 0 |
| CASPT2(16,14), 44 e⁻ | 7.2 | 1.9 | −0.6 | −2.7 | −3.4 | 0 |
| sumBS-BLYP | 38.5 | 32.8 | 26.1 | 17.0 | 6.2 | 0 |
| sumBS-mPWPW91 | 42.3 | 36.4 | 29.3 | 19.4 | 7.6 | 0 |
| sumBS-TPSS | 42.4 | 35.8 | 28.3 | 18.3 | 6.8 | 0 |
| sumBS-TPSSh (10%) | 50.9 | 42.9 | 33.9 | 22.2 | 8.9 | 0 |
| sumBS-B3LYP (20%) | 56.7 | 47.6 | 37.6 | 25.1 | 10.6 | 0 |
| sumBS-mPW1PW91 (25%) | 66.3 | 55.6 | 43.8 | 29.3 | 13.0 | 0 |
| sumBS-MPW1K (48%) | 89.3 | 72.4 | 55.8 | 37.2 | 17.4 | 0 |

**A 32-electron-consistent composite.** Applying the quadruples correction to the 32-electron CR-CCSD(T)L gives 33.7 / 24.2 / 15.8 / 8.2 / 1.8. Rounded, these are exactly the "best estimate" values 34 / 24 / 16 / 8 / 2 that [M08-RAS] uses (see §3.5). Within the CR-CC picture, the value therefore depends on whether Cu 3p is correlated.

> **Superseded (see §4).** In the same BS1 basis and (32e) correlation space, fp-AFQMC gives 24.1(6) kcal mol⁻¹ at F = 0. CR-CCSD(TQ)L (33.8 as quoted in [M21-fp]) overestimates the gap by about 10 kcal mol⁻¹ and CCSD(T) by about 6.5. The convergence of CR-CC with respect to quadruples and size-extensivity, which [C06] relied on, did not imply convergence to the exact answer.

Observations:

- **The spread across methods exceeds 90 kcal mol⁻¹ at F = 0.**
- **CR-CC is converged** with respect to quadruples (small effect) and to size-extensivity (CR-CCSD(T) and CR-CCSD(T)L are close).
- **Standard CC misbehaves in the biradical region.** CCSD(T) and CCSD(TQ) do not converge as a series and artificially stabilize F ≈ 80%.
- **CAS and CASPT2 lie 30–40 kcal mol⁻¹ below CR-CC at F = 0.** Enlarging the space from (8,8) to (16,14) changes little.
- **Correlating Cu 3p raises the F = 0 point by about 5 kcal mol⁻¹** in both CR-CC and CASPT2(16,14).

### 1.7 Electronic-structure diagnostics for system 0

- **Frontier orbitals.** At the RB3LYP level the HOMO is 2b₁g and the LUMO 3b₃g (Fig. 3). Their ordering at 0₀ depends on the functional and is reversed for TPSSh.
- **CAS natural occupation numbers of the strongly correlated pairs:**

  | Pair | 0₀ | 0₁₀₀ |
  |---|---|---|
  | 2b₃g / 3b₃g | 1.79 / 0.55 | 1.98 / 0.69 |
  | 4b₂u / 5b₂u | 1.50 / 0.39 | 1.32 / 0.06 |

  From 0₀ to 0₁₀₀, about 0.5 electrons move out of the orbitals that combine Cu d with σ*(OO) and into those that combine Cu d with O p_z. The CAS orbitals are very similar in shape to the DFT orbitals.
- **Dominant coupled-cluster amplitudes (Table 6):**

  | Structure | Largest T₁ | Largest T₂ |
  |---|---|---|
  | 0₀ | 0.073 (HOMO−1 → LUMO+1) | 0.187 (HOMO−1 → LUMO) |
  | 0₁₀₀ | 0.203 (HOMO−4 → LUMO) | 0.165 (HOMO → LUMO, pair excitation) |

- **Character of the two ends.**
  - At F = 100 the two leading CAS configurations carry roughly 60:40 weights: a singlet Cu(II)/Cu(II) biradical, dominated by nondynamical correlation.
  - Toward F = 0 the biradical character drops. Many configurations of intermediate weight appear, and the CAS → CASPT2 stabilization is larger, i.e. the structure is dominated by dynamical correlation.
  - For 0 and 1 the drop in biradical character is smaller than for 2 and 3.

### 1.8 Conclusions of [C06] relevant here

- Pure DFT and CR-CC agree quantitatively. For system 3 they also agree with MRCI+Q (Rode & Werner 2005).
- **Each 10% of HF exchange in a hybrid functional destabilizes bis(µ-oxo) by 5–10 kcal mol⁻¹.**
- **Single-root CASPT2 overstabilizes bis(µ-oxo) by 20–30 kcal mol⁻¹,** even with apparently converged active spaces.

**In hindsight (§4):** the qualitative conclusions stand (CASPT2(16,14) fails; hybrids fail). The quantitative ones do not. CR-CC and pure DFT both overestimate ΔE(F = 0) by about 10–15 kcal mol⁻¹ relative to fp-AFQMC, so their agreement was partly coincidental. [M21-fp] also finds that the CCSD(T) error comes mainly from *undercorrelating the bis(µ-oxo) end* by about 8 mEₕ, with (T) doing well, even slightly overcorrelating, at the peroxo end. That partly contradicts the [C06] picture of the peroxo as the hard, biradical end for single-reference methods.

---

## 2. Marti, Malkin Ondík, Moritz, Reiher 2008 [M08-DMRG]: DMRG-CI

### 2.1 Scope and level of theory

- **Only the endpoints:** the bis and peroxo structures of Cu₂O₂²⁺ (their 1 and 2) and of {(NH₃)₃Cu}₂O₂²⁺ (their 3 and 4). No intermediate F points.
- **The DMRG is a CAS-CI** in a large active space, built on **CASSCF natural orbitals.** There is no orbital optimization (no DMRG-SCF) and **no dynamical correlation** (no DMRG-PT2).
- **The DMRG numbers are therefore comparable to CASSCF, not to CR-CC or CASPT2.**
- Geometries are stated to be "taken from the SI of Refs. 27 and 28, optimized with B3LYP". For the bare core, Cramer's 0₀ and 0₁₀₀ were idealized rather than optimized, so these are presumably the same idealized structures.
- Software: MOLPRO 2002.6 for integrals, CASSCF and CASPT2; the group's own DMRG code.

### 2.2 Basis sets

| Label | Cu | O | Used for |
|---|---|---|---|
| BS1 | Stuttgart ECP10MDF + basis | Pierloot ANO, **[10s6p3d] → [7s6p3d]** (almost uncontracted; the [4s3p2d] contraction "was not featured") | DMRG AS1, AS2; CAS(8,8), CAS(16,14), CASPT2(8,8) |
| BS2 | same | ANO-L [14s9p4d] → [4s3p2d] (the scheme clarified in Cramer 2007) | DMRG AS3, AS4; all CAS/CASPT2 in Table IX |
| BS3 | same | as BS2; N DZP, H DZ (Dunning) | DMRG AS5 for 3/4 (N/H reduced for feasibility) |

For CAS/CASPT2 on 3/4, BS2 includes N ANO-L [4s3p2d] and H [8s4p] → [2s1p].

### 2.3 CASSCF / CASPT2 settings

- Same active space in CASSCF and the subsequent CASPT2.
- **Level shift 0.1 au** (type not stated; presumably real). **No IPEA shift is mentioned.** MOLPRO's CASPT2 of that period used a zeroth-order Hamiltonian without the IPEA shift, unlike MOLCAS in [C06]. This is the most likely reason the CASPT2 numbers differ from [C06] even when CASSCF agrees.
- CASSCF canonical orbitals were used in CASPT2. No intruder-state problems were reported.
- The frozen core and number of correlated electrons in CASPT2 are **not stated.**

### 2.4 CASSCF active spaces (Table VI)

The bold marking of occupied orbitals was lost in the text. The occupations below are reconstructed from the CI occupation strings in Table XI, which group active orbitals by irrep.

**Cu₂O₂²⁺ cores (D₂h):**

| Space | Orbitals by irrep | Reference occupation |
|---|---|---|
| CAS(8,8) | ag: 7, 8 · b₂u: 4, 5 · b₁u: 5, 6 · b₃g: 2, 3 | One occupied and one virtual per irrep (string "20 20 20 20"): 7ag, 4b₂u, 5b₁u, 2b₃g occupied |
| CAS(16,14) | ag: 5–8 · b₂u: 4–6 · b₁u: 3–6 · b₃g: 2–4 | String "2220 200 2220 200": ag 5–7 occupied, 8 virtual · b₂u 4 occupied, 5–6 virtual · b₁u 3–5 occupied, 6 virtual · b₃g 2 occupied, 3–4 virtual |

**{(NH₃)₃Cu}₂O₂²⁺** (the table header says C₂v, but the irreps are C₂h):

| Space | Orbitals |
|---|---|
| CAS(8,8) | 18–19ag, 11–12au, 17–18bu, 10–11bg |
| CAS(16,14) | 17–19ag, 10–13au, 16–18bu, 9–12bg |

The (8,8) space pairs the two strongly correlated occupied/virtual pairs identified in [C06] (b₃g and b₂u in D₂h) with one ag and one b₁u pair. Mapping the (16,14) space onto the O 2s / O 2p / Cu 3d character of [C06]'s (16,14) is not possible from the paper alone, because [M08-DMRG] gives indices, not characters.

### 2.5 DMRG active spaces (Table VII)

The occupied/virtual split is inferred from how each irrep's range is broken in the listing (for example "5–7ag 8–10ag"), and checked against the stated electron counts.

| Set | (n_e, n_orb) | Basis | Occupied (inferred) | Virtual | Orbitals per irrep (ag, b₃u, b₂u, b₁g, b₁u, b₂g, b₃g, au) |
|---|---|---|---|---|---|
| **AS1** | (26,32) | BS1 | 5–7ag, 3b₃u, 3–4b₂u, 2b₁g, 3–5b₁u, 2b₂g, 2b₃g, 1au (13 orbitals) | 8–10ag, 4b₃u, 5–8b₂u, 3b₁g, 6–8b₁u, 3b₂g, 3–7b₃g, 2au (19) | 6, 2, 6, 2, 6, 2, 6, 2 |
| **AS2** | (26,32) | BS1 | Same 13 as AS1 | 8ag, 4–6b₃u, 5–6b₂u, 3–5b₁g, 6b₁u, 3–5b₂g, 3–5b₃g, 2–4au (19) | 4 in every irrep |
| **AS3** | (32,44) | BS2 | 3–7ag, 3b₃u, 2–4b₂u, 2b₁g, 2–5b₁u, 2b₂g, 2b₃g (16 orbitals = **all 32 valence electrons**) | 8–12ag, 4–5b₃u, 5–10b₂u, 3–5b₁g, 6–10b₁u, 3–4b₂g, 3–6b₃g, 2au (28) | 10, 3, 9, 4, 9, 3, 5, 1 |
| **AS4** | (26,44) | BS2 | Nominally 13 occupied, as in AS1 | Nominally 31 virtuals | As printed: 6, 5, 7, 5, 6, 5, 6, 5 = **45** |
| AS5 (for 3/4) | (26,44) | BS3 | 15–18ag, 9–11au, 15–17bu, 8–10bg (13) | 19–25ag, 12–19au, 18–25bu, 11–18bg (31) | C₂h; the last group is printed as "ag", evidently a typo for bg |

Notes:

- **AS1 vs AS2:** same 13 occupied orbitals (26 electrons). AS1 concentrates the virtuals in the in-plane irreps ag, b₂u, b₁u and b₃g (6 orbitals each, the irreps of the correlated pairs). AS2 spreads them evenly at 4 per irrep.
- **AS3** correlates **all 32 valence electrons,** the same electron set as the 32-electron CC and CASPT2 runs of [C06]. Compared with AS1 it adds 3ag, 4ag, 2b₂u and 2b₁u (deeper valence orbitals, presumably including the O 2s combinations; not stated) and drops 1au.
- **AS4 is internally inconsistent as printed.** It counts to 45 orbitals and 14 occupied orbitals (28 electrons). The stated (26,44) is recovered if the occupied b₂u range is 3–4 rather than 2–4, so the table probably contains a typo.
- **AS1, AS2 and AS4** keep the three lowest valence orbitals inactive (26 instead of 32 electrons). Their character is not specified.
- **Orbital ordering on the DMRG lattice:** for CoH the authors state that the listed sequence is the ordering. For the Cu clusters this is not stated explicitly. No ordering optimization (e.g. Fiedler ordering) was used.
- **Source orbitals:** natural orbitals from "CASSCF calculations". Their general protocol (Conclusions) recommends a cheap 10–12-orbital CASSCF; which CASSCF was used for each set is not specified.

### 2.6 DMRG technical treatment

- **Algorithm:** two-site DMRG (exactly represented subsystem of two orbitals), Davidson diagonalization, density-matrix-based decimation.
- **Renormalized states:** m = 32, 64, 100, 200, 400, 600, 800, 1200. Up to 600 microiterations to converge each run.
- **No spin adaptation.** Pure singlets are enforced with the penalty H_shift = H + λ S₋S₊ = H + λ(S² − S_z² − S_z), λ = 1, applied to all Cu-cluster calculations.
- **Local minima.** Outliers occur (see §2.7) and are handled by restarting with a different m for a few sweeps and then switching back.
- **Noise test.** Adding 10⁻⁹ to the density-matrix blocks (AS3, m = 400) lowers both total energies but changes ΔE only from 59.1 to 58.3 kJ mol⁻¹. Noise was therefore not used routinely.
- **Convergence judged from the m-series,** not from discarded weights or extrapolation.

### 2.7 Results for the bare core

**DMRG, ΔE in kJ mol⁻¹:**

| m | AS1 (26,32)/BS1 | AS2 (26,32)/BS1 | AS3 (32,44)/BS2 | AS4 (26,44)/BS2 |
|---|---|---|---|---|
| 32 | −700.4 | −41.5 | −485.8 | 902.6 |
| 64 | 61.5 | 80.3 | 73.3 | 61.9 |
| 100 | 67.5 | 56.4 | 60.1 | 80.8 |
| 200 | −343.1 (trapped) | 54.5 | 62.7 | 78.5 |
| 400 | 53.3 | 56.2 | 59.1 | 77.8 |
| 600 | **52.9** | **55.7** | 57.8 | 77.6 |
| 800 | | | 57.7 | **77.5** |
| 1200 | | | **57.0** | |
| **Final, kcal mol⁻¹** | **12.6** | **13.3** | **13.6** | **18.5** |

**CASSCF / CASPT2 references from the same paper:**

| Calculation | Basis | ΔE (kJ mol⁻¹) | ΔE (kcal mol⁻¹) |
|---|---|---|---|
| CASSCF(8,8) | BS1 | −120.3 | −28.8 |
| CASPT2(8,8) | BS1 | 96.5 | 23.1 |
| CASSCF(16,14) | BS1 | −8.1 | −1.9 |
| CASSCF(8,8) | BS2 | −15.0 | **−3.6** (matches [C06] exactly) |
| CASPT2(8,8) | BS2 | 11.9 | 2.8 ([C06]: 6.5) |
| CASSCF(16,14) | BS2 | 27.2 | 6.5 ([C06]: 0.2) |
| CASPT2(16,14) | BS2 | −6.2 | −1.5 ([C06]: 1.4) |

**Selected absolute energies (Eₕ):**

| Calculation | Bis | Peroxo |
|---|---|---|
| CASSCF(16,14)/BS2 | −541.46708 | −541.47745 |
| DMRG AS3, m = 1200 | −541.45443 | −541.47614 |
| DMRG AS4, m = 800 | −541.46779 | −541.49731 |
| CASSCF(16,14)/BS1 | −541.45667 | −541.45359 |
| DMRG AS1, m = 600 | −541.44190 | −541.46206 |

**Comments**

- **ΔE is stable in m to about 1 kJ mol⁻¹** for m ≥ 400, even though the total energies still drift (AS3 changes by about 0.8 mEₕ between m = 600 and 1200).
- **Some DMRG energies lie above a smaller CASSCF in the same basis.** AS1's bis energy lies above CASSCF(16,14)/BS1, and AS3's energies for both isomers lie above CASSCF(16,14)/BS2.
  - The authors attribute this to configurations not picked up during renormalization.
  - A second reason applies: DMRG-CI in fixed natural orbitals is *not* variationally bounded by a CASSCF whose orbitals are optimized. A larger CAS-CI in non-optimal orbitals can lie above a smaller, orbital-optimized CASSCF.
- **The active-space choice shifts ΔE by about 5 kcal mol⁻¹** (AS3 13.6 vs AS4 18.5). The claimed insensitivity to the active space really holds only for AS1 vs AS2.
- **Trend.** Going from CAS(16,14) (about 0–6 kcal mol⁻¹) to large-CAS DMRG (13–18) shifts ΔE toward the peroxo by roughly 7–18 kcal mol⁻¹ without any dynamical correlation.
- **These DMRG numbers were under-converged (§4.3).** Later DMRG in the same (26,44) space reaches total energies about 70–85 mEₕ lower (−541.539 / −541.581 Eₕ vs Marti's −541.468 / −541.497 Eₕ) and gives ΔE ≈ 26–27 kcal mol⁻¹ instead of 18.5. The "converged in m" relative energies of [M08-DMRG] were therefore not converged with respect to the DMRG optimization itself (2008 algorithm, no spin adaptation, small m).
- **Same picture for 3/4** with AS5/BS3 (kJ mol⁻¹): DMRG converges to 154.0, about 36.8 kcal mol⁻¹. CASSCF(16,14) gives 108.4 and CASPT2(16,14) 95.9, against CR-CC/DFT/MRCI estimates of 6–10 kcal mol⁻¹ for the B3LYP-optimized system 3. CAS-CI-type methods badly overstabilize the biradical peroxo there, which is again a reminder that DMRG-CI energies are not benchmarks.

### 2.8 CI-coefficient diagnostics (Table XI, Cu₂O₂²⁺)

| Wave function | Leading coefficients |
|---|---|
| CASSCF(8,8)/BS2, bis | 0.740 (closed shell), −0.363 (pair excitation "20 00 20 22"), −0.204, ±0.175 / ±0.143 (open-shell couplings), −0.125, 0.115, … |
| CASSCF(8,8)/BS2, peroxo | 0.784, **−0.579** (pair excitation), −0.119 |
| CASSCF(16,14)/BS2, bis | 0.722, −0.390, −0.227, ±0.168, ±0.130, 0.114, 0.101 |
| CASSCF(16,14)/BS2, peroxo | 0.815, **−0.500**, −0.116 |

- **The peroxo is essentially two-configurational.** With (8,8) the weights are 0.61 and 0.34, consistent with the 60:40 biradical character in [C06].
- **The bis(µ-oxo) form has many intermediate-weight configurations,** i.e. it is dominated by dynamical correlation.

### 2.9 Conclusions of [M08-DMRG] relevant here

- **Recommended protocol:**
  1. Natural orbitals from a cheap CASSCF with 10–12 orbitals.
  2. DMRG in up to about 45 orbitals.
  3. Check orbital orderings and noise if needed.
  4. Run an increasing m-series and accept the result if it decreases monotonically.
- **The authors stress that dynamical correlation is missing** and call for a DMRG-based PT2 treatment.
- They also argue, from an extended-Hückel MO diagram (26 valence MOs: 16 Cu 3d/O 2p, 2 Cu 4s, 6 Cu 4p/O 2p, plus 2 O 2s), that the active space of a dinuclear cluster must be about twice that of a mononuclear one. They cite Pierloot's recommendation of a second d shell (5 extra orbitals per metal).

---

## 3. Malmqvist, Pierloot, Moughal Shahi, Cramer, Gagliardi 2008 [M08-RAS]: RASSCF/RASPT2

### 3.1 Method essentials

**RAS partitioning**

| Subspace | Rule |
|---|---|
| Inactive | Doubly occupied in every configuration |
| RAS1 | At most n holes |
| RAS2 | Full CI |
| RAS3 | At most n electrons |
| External | Empty in every configuration |

**RASPT2 zeroth-order Hamiltonian**

- The CASPT2 H⁰ is extended to a 5×5 block structure. The active–active block is split into RAS1, RAS2 and RAS3 sub-blocks.
- Rotations *between* RAS subspaces are not allowed, so the active Fock matrix is not fully diagonal.
- **Fully internal excitations are omitted.** These are the excitations with all four indices active (Ê_tuvx); including them would require four-body density matrices in H⁰. This is identified as a source of residual error and of size-extensivity error from the truncation of RAS1/RAS3 excitations.

**Settings**

- Standard **IPEA-shifted H⁰** (Ghigo et al. 2004; the standard 0.25 au is implied, not stated numerically).
- **Imaginary shift 0.1 au.**
- Two correlation settings:
  1. All core frozen, *including* Cu 3s and 3p (32 correlated electrons for 0).
  2. Cu 3s and 3p correlated.

### 3.2 Structures and basis sets

- **Structures:** taken from [C06] (ref. 49), with the full F path. RASPT2 numbers are therefore directly comparable to the [C06] CR-CC and DFT values. Orientation: Cu₂O₂ core in the xy plane, Cu on x, O on y.
- **BS1 (main):** Stuttgart pseudopotential and basis for Cu (Andrae et al. 1990), ANO-L [4s3p2d] for O and N, [2s1p] for H. **This is the same basis as [C06]** by the authors' statement.
- **BS2 (tests, n = 2 and 3 only):** ANO-RCC on all atoms. Cu [7s6p4d3f2g], N/O [4s3p2d1f], H [3s1p]. Scalar relativity via second-order Douglas–Kroll–Hess.

### 3.3 Active-space hierarchy for [Cu(NH₃)ₙ]₂O₂²⁺ (applies to n = 0)

The design principle is to include the Cu–O bonding correlation, the **Cu 3d double shell (3d → 4d)** and **O 2p → 3p** radial correlation in the zeroth-order wave function.

| Space | Composition | How it is obtained |
|---|---|---|
| **(28 in 32)** | All valence electrons from the occupied Cu 3d and O 2p; orbitals Cu 3d (10) + Cu 4d (10) + O 2p (6) + O 3p (6) | Largest |
| **(24 in 28)** | Cu 3d + 4d, O 2p_x,y + 3p_x,y | Remove O 2p_z and 3p_z (out-of-plane π; 2p_z doubly occupied) |
| **(24 in 24)** | Cu 3d + 4d, O 2p_x,y | Also remove O 3p_x,y. Keeps Cu–O bonding correlation and the Cu 3d double shell |
| **(8 in 6)** | Bonding and antibonding combinations of the two Cu 3d_xy with the four O 2p_x,y | Minimal. Equivalent to the CASPT2(8,6) reference used by Rode & Werner |

**Notation:** RASPT2(global space / RAS2 space / n), with n = 2–5 the maximum number of holes in RAS1 and electrons in RAS3.

- **"//n"**: empty RAS2. All occupied active orbitals are in RAS1 and all correlating ones in RAS3, so the reference is a truncated SD, SDT, SDTQ or SDTQ5 CI within the active space.
- **"/8 in 6/n"**: the minimal (8,6) bonding space is treated by full CI in RAS2, and the remaining orbitals are in RAS1/RAS3.

**Electron and orbital bookkeeping for system 0 (32 valence electrons, 16 occupied orbitals):**

- The (28 in 32) space keeps 2 occupied orbitals inactive (4 electrons). These are presumably the O 2s-dominated pair, consistent with "all electrons from occupied Cu 3d and O 2p".
- (24 in 28) and (24 in 24) additionally keep the O 2p_z (π) pair inactive.

### 3.4 Calibration on {[Cu(NH₃)ₙ]₂O₂}²⁺, n = 2 and 3 (Table II, ΔE in kcal mol⁻¹)

| Active space | n = 2, no 3s3p | n = 2, with 3s3p | n = 3, no 3s3p | n = 3, with 3s3p |
|---|---|---|---|---|
| **BS1** | | | | |
| CASPT2(8 in 6) | −18.0 | −20.9 | −8.8 | −13.6 |
| RASPT2(24 in 24//2) | −10.2 | −8.7 | −3.5 | −2.1 |
| RASPT2(24 in 24/8 in 6/2) | −8.8 | −6.5 | 3.6 | 3.9 |
| RASPT2(24 in 28/8 in 6/2) | −6.9 | −5.5 | 4.0 | 3.3 |
| RASPT2(28 in 32/8 in 6/2) | −4.8 | −4.3 | 5.4 | 4.2 |
| RASPT2(24 in 24//3) | −8.0 | −5.5 | 0.6 | 2.9 |
| RASPT2(24 in 24/8 in 6/3) | −5.2 | −3.6 | 6.8 | 7.1 |
| RASPT2(24 in 24//4) | −6.6 | −5.7 | 4.1 | 3.9 |
| **RASPT2(24 in 28//4)** | **−1.8** | −1.2 | **7.6** | 7.0 |
| RASPT2(28 in 32//4) | −0.7 | −0.4 | 8.0 | |
| RASPT2(24 in 24//5) | −6.6 | −4.1 | | |
| **BS2** | | | | |
| CASPT2(8 in 6) | | −26.2 | | −20.6 |
| RASPT2(24 in 24//4) | | −4.5 | | −1.0 |
| RASPT2(24 in 28//4) | | −2.6 | | 1.8 |
| RASPT2(28 in 32//4) | | −3.3 | | |

The CASPT2(8 in 6) entry for n = 2 without 3s3p is printed as +18.0. Given the −20.9 next to it and the discussion in the text, this is almost certainly a sign typo for −18.0, which is what the table above shows.

**Reference values** for these structures (CR-CC and non-hybrid DFT, BS1): about −2 kcal mol⁻¹ for n = 2 and about +8 for n = 3.

**Lessons, ranked by size:**

1. **Cu 3d double shell (adding Cu 4d to the reference): +14 kcal mol⁻¹ (n = 2) to +20 (n = 3).** Its absence is identified as the main reason all earlier CASPT2 studies ([C06], Flock & Pierloot, Rode & Werner, Marti et al.) overstabilized bis(µ-oxo) by more than 20 kcal mol⁻¹.
2. **O 2p → 3p correlation** (24 in 24 → 24 in 28): +3–5 kcal mol⁻¹. Adding O 2p_z/3p_z (→ 28 in 32) changes the result by ≤1 kcal mol⁻¹ (BS1) or slightly lowers it (BS2), so the global active space is converged.
3. **Excitation level.**
   - Treating the (8,6) bonding space by full CI in RAS2 raises ΔE by 2–3 (n = 2) or 5–7 (n = 3) kcal mol⁻¹ relative to the corresponding //n calculation.
   - Going from double to triple RAS1→RAS3 excitations adds about 3 kcal mol⁻¹, as expected from size-extensivity for two Cu centers.
   - The //4 results are probably still 3–5 kcal mol⁻¹ too low. RASPT2(24 in 24/8 in 6/4) would be needed but was not feasible.
4. **Cu 3s3p correlation:** −3 to −5 kcal mol⁻¹ with CASPT2(8 in 6). The effect shrinks, and sometimes reverses, with large active spaces, so **small-CAS CASPT2 overestimates semicore correlation.**
5. **Basis BS1 → BS2:** stabilizes bis(µ-oxo). The effect is largest for small-CAS CASPT2 and shrinks with large active spaces, but is not negligible: for n = 3 the best value falls from 7.0 to 1.8 kcal mol⁻¹.

### 3.5 Results for the bare core and the other systems (Table III)

RASPT2(24 in 28//4), BS1, Cu 3s3p frozen, kcal mol⁻¹. Best estimates (rounded) appear in the second line of each pair.

| Molecule | | 0% | 20% | 40% | 60% | 80% | 100% |
|---|---|---|---|---|---|---|---|
| **Cu₂O₂²⁺ (0)** | RASPT2 | **28.6** | **21.2** | **15.1** | **7.1** | **0.8** | 0 |
| | best estimate | 34 | 24 | 16 | 8 | 2 | 0 |
| {Cu(NH₃)}₂O₂²⁺ (1) | RASPT2 | 25.2 | 16.6 | 9.4 | 1.9 | −3.5 | 0 |
| | best estimate | 30 | 20 | 12 | 3 | −2 | 0 |
| {Cu(NH₃)₂}₂O₂²⁺ (2) | RASPT2 | −1.8 | −1.6 | 0.8 | −0.8 | −4.7 | 0 |
| | best estimate | −3 | −1 | 2 | 2 | −2 | 0 |
| {Cu(NH₃)₃}₂O₂²⁺ (3) | RASPT2 | 7.6 | 7.2 | 9.2 | 6.3 | 0.3 | 0 |
| | best estimate | 8 | 9 | 12 | 10 | 4 | 0 |

The table labels the last row "O₃", an obvious typo for O₂.

**Best estimates:**

- For 0 and 1: CR-CC, specifically the 32-electron CR-CCSD(TQ)L composite of [C06] (see §1.6).
- For 2 and 3: the average of CR-CC and the three pure functionals.

**For system 0:**

- The RASPT2 curve is smooth and monotonic. There is no spurious minimum before F = 100; F = 80 lies only 0.8 kcal mol⁻¹ above F = 100.
- It agrees with CR-CC to within 1 kcal mol⁻¹ for F ≥ 40%.
- **Relative to CR-CC** it is about 5 kcal mol⁻¹ low at F = 0 (28.6 vs 34). The authors read this as a residual bias toward bis(µ-oxo) from the //4 truncation and the missing internal excitations.
- **Relative to the near-exact fp-AFQMC value (24.1(6), same basis and core, §4)** the sign reverses: RASPT2 is about 4.5 kcal mol⁻¹ *too high*. RASPT2(24 in 28)//4 is in fact one of the closest pre-2010 results. The further 3–5 kcal mol⁻¹ increase the authors expected from higher excitation levels would move it *further* from the exact answer; the residual error is more likely in the PT2 treatment (IPEA-shifted H⁰, missing internal excitations) than in the reference.

### 3.6 Conclusions of [M08-RAS] relevant here

- RASPT2 with the Cu 3d double shell and O 3p in the reference fixes the qualitative CASPT2 failure for every Cu₂O₂ system studied.
- **A small systematic overstabilization of bis(µ-oxo) remains.**
- Planned improvements: perturbative treatment of the fully internal excitations, which requires new approximations for H⁰ because the exact form needs four-body RDMs.
- The general rule that falls out: RAS1/RAS3 should carry only dynamical correlation, and RAS2 all the nondynamical correlation. The split is not sharply defined, and limited RAS1/RAS3 excitation levels introduce size-extensivity errors.

---

## 4. Benchmark update: what later work established (2010–2026)

### 4.1 Near-exact reference: free-projection AFQMC [M21-fp]

**Method.** fp-AFQMC propagates in imaginary time *without* the phaseless or fixed-node constraint, so the result is exact within the basis up to statistical and (controlled) Trotter error. The sign problem is kept manageable by accurate trial states: a multi-Slater (HCI) wave function as the left trial and CCSD as the right trial.

**Setup, chosen to match the earlier literature**
- Geometries: the same linear interpolation between the bis(µ-oxo) (f = 0) and peroxo (f = 1) structures as [C06].
- BS1: Stuttgart pseudopotential and basis on Cu; ANO [10s6p3d] → [4s3p2d] on O, i.e. the contraction as stated in [C06]. The basis information was provided by T. Yanai.
- Frozen: Cu 3s3p and O 1s at the HF level, giving a **(32e, 108o)** correlation space, the same electron set as the 32-electron CC and RASPT2 values.

**Results (Table 6 of [M21-fp]), ΔE = E(f = 0) − E(f = 1) in kcal mol⁻¹**

| Basis | Relativity | Method | Correlation space | ΔE |
|---|---|---|---|---|
| BS1 (Stuttgart ECP / ANO [4s3p2d]) | in ECP | CCSD(T) | (32e, 108o) | 30.6 |
| | | CR-CCSD(TQ)L [C06] | (32e, 108o) | 33.8 |
| | | DMRG-CT [Y10-CT] | (32e, 108o)* | 27.1 |
| | | ph-AFQMC (NOCI trial) | (32e, 108o) | 32.1 |
| | | **fp-AFQMC** | (32e, 108o) | **24.1(6)** |
| | | CCSD(T) | (52e, 118o) | 34.5 |
| | | D₂h S-UHF (8 det) | (52e, 118o) | ≈50 |
| | | ph-AFQMC (NOCI trial) | (52e, 118o) | 41.9 |
| | | **fp-AFQMC** | (52e, 118o) | **31.0(6)** |
| BS2: ANO-RCC TZ (Cu [6s5p3d2f1g], O [4s3p2d1f]) | X2C | CCSD(T) | (32e, 158o) | 34.8 |
| | | CCSD(T) | (52e, 166o) | 33.6 |
| | | **fp-AFQMC** | (32e, 158o) | **29(1)** |
| BS3: ANO-RCC QZ | X2C | CCSD(T) | (52e, 290o) | 33.0 |
| | | **fp-AFQMC/CCSD(T)** (focal point) | (52e, 290o) | **27(1)** |
| BS3-NR: ANO QZ | none | CCSD(T) | (32e, 280o) | 37.3 |
| | | CCSD(T) | (52e, 290o) | 38.1 |
| | | SC-NEVPT2 | (48e, 288o) | 41.3(8) |

\* DMRG-CT froze the same number of orbitals, but at the DMRG-SCF level.

**Absolute energies in BS1 (32e, 108o), Eₕ** (from [AFQMC-CISD]):

| Method | f = 0 (bis) | f = 1 (peroxo) | ΔE |
|---|---|---|---|
| CCSD(T) | −542.0885 | −542.1373 | 30.6 |
| fp-AFQMC | −542.0964(7) | −542.1348(7) | 24.1(6) |

**Conclusions of [M21-fp]**
1. **CCSD(T) overestimates ΔE by 6.5(6) kcal mol⁻¹.** The error comes mainly from undercorrelating the **bis(µ-oxo)** isomer (about 8 mEₕ). At the peroxo end (T) is good, even slightly overcorrelating, which suggests that the peroxo does not have the strong biradical character that would break (T).
2. **CR-CCSD(TQ)L and ph-AFQMC/NOCI overestimate ΔE even more.**
3. **DMRG-CT is in relatively good agreement** with fp-AFQMC.
4. **Semicore correlation is large in BS1 (+7 kcal mol⁻¹) but small in proper bases.** CCSD(T) shows a much smaller semicore effect in BS2 than in BS1, attributed to an inadequate description of semicore electrons and scalar relativity by the BS1 ECP.
5. **Scalar relativity matters.** Non-relativistic QZ calculations give ΔE about 4–5 kcal mol⁻¹ larger than X2C ones (CCSD(T)), and SC-NEVPT2 without relativity gives 41.3(8).
6. **Best estimate:** fp-AFQMC/CCSD(T) in the QZ basis, (52e, 290o), X2C: **27(1) kcal mol⁻¹.**
7. **Full curve in BS1 (32e),** computed from the absolute energies in SI Table 4: 24.1(6) / 16.5(6) / 9.6(6) / 4.3(6) / −0.6(6) / 0 at F = 0 / 20 / 40 / 60 / 80 / 100. F = 80 and F = 100 are equal within the error.

### 4.2 ph-AFQMC with selected-CI trials towards the basis-set limit [M22-HCI], [L23-ipie]

**Trial construction (relevant for active-space choice)**
- A (32e, 108o) HCISCF trial converged slowly: even 10⁶ determinants left an error of ≥1 kcal mol⁻¹.
- The remedy was a **natural-orbital active space**: orbitals with occupation 0.01 ≤ n ≤ 1.99 from a loose (32e, 108o) HCI calculation. This gives **(32e, 28o) at f = 0 and (32e, 32o) at f = 1** in BS1, re-optimized by HCISCF (ε₁ = 5×10⁻⁵, PT2 correction within the active space only 3–4 mEₕ).
- For ANO-RCC bases (threshold 0.02 ≤ n ≤ 1.98) the spaces are **(32e, 31o) and (32e, 32o)**, obtained in ANO-RCC-VDZP and projected onto the larger bases.
- With these trials, ph-AFQMC reproduces fp-AFQMC within error bars for N_det ≥ 10⁵.
- These natural-orbital spaces are close in size to the (24 in 28)/(28 in 32) RAS spaces of [M08-RAS] and smaller than the (26,44) DMRG spaces of [M08-DMRG].
- **Caution:** the HCISCF trial wave functions alone (active-space only) give ΔE = 59.2 (BS2) and 55.7 (BS3) kcal mol⁻¹. Active-space-only energies are therefore not meaningful estimates of ΔE, and the f = 0 and f = 1 spaces even differ in size.

**Results, X2C, kcal mol⁻¹ ([L23-ipie] Tables II–IV)**

| Correlated electrons | N_det | ANO-RCC TZ | ANO-RCC QZ | CBS (1/Z³ correlation extrapolation) |
|---|---|---|---|---|
| 32 | 10⁴ | 30.4(2) | 27.0(2) | 28.1(3) |
| 32 | 10⁵ | 29.0(4) | 25.4(3) | 26.3(5) |
| 32 | 10⁶ | 29.1(6) | 25.2(4) | **26.0(7)** |
| 52 | 10⁴ | 31.6(4) | 29.6(3) | 31.8(5) |
| 52 | 10⁵ | 29.1(5) | 27.2(4) | 29.5(6) |
| 52 | 10⁶ | 29.0(7) | 27.1(9) | **29(1)** |

For comparison: fp-AFQMC TZ (32e) 29(1); CCSD(T) QZ (52e, 290o) 33.0.

The authors estimate their CBS correlation energies to be converged to better than 1 mEₕ at both geometries. **Best estimates: 26.0(7) kcal mol⁻¹ (32 electrons) and 29(1) kcal mol⁻¹ (52 electrons) at the CBS limit with X2C.**

### 4.3 DMRG values for the bare core (compiled in [G18-T3NS])

| Calculation | ΔE (kcal mol⁻¹) | Contains dynamical correlation? |
|---|---|---|
| DMRG(26,44), m = 800 [M08-DMRG] (−541.46779 / −541.49731 Eₕ) | 18.5 | No |
| DMRG(26,44), m = 128 (−541.47308 / −541.51470 Eₕ) | 26.1 | No |
| DMRG(26,44), m = 256/1024, truncation 10⁻⁵ [B11-QI] (−541.53853 / −541.58114 Eₕ) | 26.7 | No |
| DMRG(32,28), extrapolated from m = 2000–4000 [S16-autoCAS] | 21.8 | No |
| DMRG(32,62), m = 2400 (Kurashige & Yanai, *JCP* **130**, 234114 (2009)) | 35.6 | No |
| DMRG(24,24)-SCF, m = 1500 | 35.1 | No |
| DMRG(24,24)-CASPT2, m = 1500 | 23.2 | Yes |
| DMRG(28,32)-SCF/CT [Y10-CT] | 27.0 | Yes |

The [B11-QI] and [S16-autoCAS] rows were checked against those papers on 2026-12-08, and the Kurashige & Yanai attribution comes from [B11-QI]. The other rows are as cited in [G18-T3NS] and were not checked individually. The two (24,24) entries are marked there as using a different setup. They are probably from the DMRG-cu(4)-CASPT2 benchmark of Phung, Wouters & Pierloot (*JCTC* **12**, 4352 (2016)), but this is unverified.

Observations:
- **Marti's 18.5 kcal mol⁻¹ was under-converged.** In the same (26,44) space, later DMRG reaches total energies 70–85 mEₕ lower and ΔE ≈ 26–27.
- **Active-space-only DMRG values scatter between about 18 and 36 kcal mol⁻¹** depending on the active space. They are not benchmarks; dynamical correlation outside the space is essential.
- **The two DMRG + dynamical-correlation results (23.2, 27.0) bracket the fp-AFQMC value of 24.1(6).**

### 4.4 Independent confirmations of the AFQMC value

- **AFQMC with CISD trials** ([AFQMC-CISD]) gives 24.1(8) kcal mol⁻¹ in BS1 (32e). AFQMC with a single HF trial gives 34.8(8), showing how strongly a constrained AFQMC depends on the trial.
- **AFQMC with perturbative CCSD trials** ([AFQMC-ptCC], Zhang, Mahajan, Damour, Sharma, 2026 preprint) gives 24.2(7) with the pt2CCSD variant, in agreement with fp-AFQMC and AFQMC/CISD. The simpler ptCCSD variant gives 19.5(8), too low; CCSD(T) again overestimates by about 6 kcal mol⁻¹ and AFQMC/HF by about 10.

### 4.5 Other results worth knowing

- **Λ-CI and Mukherjee MRCC** (F. A. Evangelista, *J. Chem. Phys.* **140**, 124114 (2014)): with an all-electron basis different from BS1, Mk-MRCCSD gives 53.8 and Mk-MRCCSD(T) 40.2 kcal mol⁻¹ at F = 0; single-reference CCSD and CCSD(T) give 55.9 and 39.3. Basis and core differ from BS1, so these are not directly comparable, but they show the same CCSD(T)-like overestimation.
- **Relativistic effects [LN11]:** LPNO-CCSD on the ligated complex [Cu₂(en)₂O₂]²⁺, not the bare core. Scalar relativity (ZORA) stabilises bis(µ-oxo) by 8.4 kcal mol⁻¹ at the basis-set limit. ZORA and DKH agree closely, and a Cu ECP recovers a little less than half of the effect (both seen at the DFT level). This is independent support for treating BS1 energies with caution.
- **System 1** ({[Cu(NH₃)]₂O₂}²⁺): a 2025 FCIQMC-CASPT2 study (Safari, Anderson, Alavi, Li Manni, *JCTC* **21**, 1029) uses DMRG-CASSCF and DMRG-CASPT2 references with best estimates of 19.5 and 22.6 kcal mol⁻¹ in its own basis and active space.
- **System 3 and real complexes:** Stańczak, Chalupský, Rulíšek, Straka, *ChemPhysChem* **23**, e202200076 (2022) recalibrated CCSD(T), CASPT2, NEVPT2 and MRCI on [Cu₂O₂(NH₃)₆]²⁺, including relativistic effects, then applied calibrated functionals to ten experimentally characterized [Cu₂O₂] complexes (numbers not checked here).
- **Experiment:** still nothing for the bare core or the NH₃ models. Experimental comparisons are limited to which isomer is observed in ligated complexes and to spectroscopy.

### 4.6 Updated targets for Cu₂O₂²⁺ at F = 0

| Setting | Near-exact ΔE (kcal mol⁻¹) | Source |
|---|---|---|
| BS1 (Stuttgart ECP + ANO [4s3p2d]), Cu 3s3p frozen (32e) | **24.1(6)** | fp-AFQMC |
| BS1, Cu 3s3p + O 1s correlated (52e) | 31.0(6) | fp-AFQMC |
| ANO-RCC TZ, X2C, 32e | 29(1) | fp-AFQMC; ph-AFQMC 29.1(6) |
| ANO-RCC QZ, X2C, 32e / 52e | 25.2(4) / 27.1(9) | ph-AFQMC/HCI |
| CBS, X2C, 32e / 52e | **26.0(7) / 29(1)** | ph-AFQMC/HCI |
| QZ, X2C, 52e (focal point) | 27(1) | fp-AFQMC/CCSD(T) |

How the older results look against this:

| Method (BS1, 32e) | ΔE | Error vs fp-AFQMC |
|---|---|---|
| CASPT2(16,14) [C06] | 1.4 | −23 |
| DMRG(24,24)-CASPT2 (setup may differ, see §4.3) | 23.2 | −1 |
| **fp-AFQMC** | **24.1(6)** | 0 |
| DMRG-SCF/CT(28,32) | 27.0–27.1 | +3 |
| RASPT2(24 in 28)//4 [M08-RAS] | 28.6 | +4.5 |
| CCSD(T) | 30.6 | +6.5 |
| CR-CCSD(TQ)L | 33.8 | +10 |
| Pure DFT (sumBS, BS1) [C06] | 38.5–42.4 | +14 to +18 |
| sumBS-B3LYP [C06] | 56.7 | +33 |

### 4.7 Entropy-based and (28,32) studies (added 2026-12-08)

**[S16-autoCAS]: the closest precedent for QICAS on this molecule**
- Same six geometries. QCMaquis/Molcas, Stuttgart ECP on Cu and ANO-S on O.
- **Selection:** partially converged DMRG(48,36)[500]-SCF over the full valence space. No plateau appears in the entropy threshold diagrams, so orbitals below 1 % of the largest single-orbital entropy are dropped. That leaves 28 orbitals at every F, and the eight dropped orbitals are the same at every F.
- **Final space:** DMRG(32,28)-SCF. The authors call the curve qualitatively correct. ΔE(F = 0) = 24.7, or 21.8 extrapolated.
- **Difference from QICAS:** entropies only select orbitals. The orbitals are then optimised for the energy, not for the discarded correlation.

**[B11-QI]: entropies of the two isomers**
- DMRG(26,44) on Hartree–Fock orbitals, D2h, with orbitals in all eight irreps. Entropies are plotted per orbital and labelled by irrep (Figs. 2 and 11).
- Sum of single-orbital entropies: **3.49 (peroxo)** and **5.39 (bis)**. Most orbitals have 10–20 % larger entropy in bis; some have 2.5–3 times larger.
- Best ΔE = 112 kJ mol⁻¹ = 26.7 kcal mol⁻¹. The arXiv version gives 118 kJ mol⁻¹ from a smaller run; use the published value.
- **Use for us:** Figs. 2 and 11 show how much entropy sits in b3u, b1g, b2g and au, the irreps that most of our references leave empty (`04_strategy.md`). The values have not been read off the figures yet.

**The two entropy studies rank the isomers differently.** [B11-QI] finds bis more entangled in total. [S16-autoCAS] finds more highly entangled orbitals in the peroxo, at thresholds of 5–20 % of the maximum. The measures differ, and so do the orbitals (HF against DMRG-SCF). Entropy statements about this molecule should therefore always name the orbital basis.

**(28,32) curves: [Y10-CT], [B20-NEVPT2], [L25-SDSPT2s]**
- All use Cu 3d4d + O 2p3p and the [C06] geometries. The numbers are in the summary table.
- **Orbital optimisation.** In [Y10-CT], DMRG-CI without orbital optimisation has a well of −21.5 at F = 40 (large basis). DMRG-SCF in the same space is monotonic, at +11.0 there. Our (36e,42o) reference DMRG-CI has a similar well (−18.4 at F = 40). The well may therefore come partly from the unoptimised orbitals and not only from m. This is an inference; we have not tested it.
- **Spread of the SCF curves.** At F = 0 they give 26.4, 22.4 and 18.5. [B20-NEVPT2] and [L25-SDSPT2s] use the same basis, so scalar relativity is a likely reason for the 3.9 difference: it stabilises bis(µ-oxo). This was not tested separately.
- **Dynamical correlation.** [L25-SDSPT2s] gives 40.9 (NEVPT2s) and 40.6 (SDSPT2s) at F = 0 *with* sf-X2C. The error against ph-AFQMC therefore cannot be blamed on missing relativity.
- **Its AFQMC comparison is not like for like.** The 42.0 quoted there is the 52-electron ph-AFQMC value with a non-orthogonal trial. [M21-fp] lists that calculation as BS1 (41.9), where fp-AFQMC gives 31.0(6).

---

## 5. Cross-paper synthesis for Cu₂O₂²⁺

### 5.1 All active spaces used for the bare core

| Paper | Method | (n_e, n_orb) | What is inside | Cu 4d (double shell)? | O 3p? | O 2s? |
|---|---|---|---|---|---|---|
| [C06] | CASSCF/CASPT2 | (8,8) | Strongly correlated in-plane Cu d / O p pairs (SI) | No | No | No |
| [C06] | CASSCF/CASPT2 | (16,14) | System-0 composition in SI; by analogy with system 3: σ/σ* O–O, Cu d bonding/antibonding, O 2p_z/2p_x π sets with partial 3p correlation, O 2s pair | No (4d removed) | Partial | Yes |
| [M08-DMRG] | CASSCF/CASPT2 | (8,8) | One occupied/virtual pair in each of ag, b₂u, b₁u, b₃g | No | No | No |
| [M08-DMRG] | CASSCF/CASPT2 | (16,14) | ag 5–8, b₂u 4–6, b₁u 3–6, b₃g 2–4 | Not specified | Not specified | Not specified |
| [M08-DMRG] | DMRG-CI | AS1 (26,32) | 13 occupied + 19 virtuals weighted to in-plane irreps | Likely partially (character not given) | Likely | Not specified |
| [M08-DMRG] | DMRG-CI | AS2 (26,32) | 13 occupied + 19 virtuals, 4 per irrep | Likely partially | Likely | Not specified |
| [M08-DMRG] | DMRG-CI | AS3 (32,44) | All 16 valence occupied + 28 virtuals | Likely | Likely | Yes, by electron count |
| [M08-DMRG] | DMRG-CI | AS4 (26,44) | 13 occupied + 31 virtuals (table inconsistent) | Likely | Likely | Not specified |
| [M08-RAS] | RASPT2 | (8 in 6) | Cu 3d_xy ×2 + O 2p_x,y ×4, bonding and antibonding | No | No | No |
| [M08-RAS] | RASPT2 | (24 in 24) | Cu 3d + 4d, O 2p_x,y | **Yes** | No | No |
| [M08-RAS] | RASPT2 | **(24 in 28)** | Cu 3d + 4d, O 2p_x,y + 3p_x,y | **Yes** | **Yes (in-plane)** | No |
| [M08-RAS] | RASPT2 | (28 in 32) | Cu 3d + 4d, O 2p + 3p (all) | **Yes** | **Yes** | No |

### 5.2 Treatment comparison

| | [C06] CASPT2 | [M08-DMRG] CASPT2 | [M08-DMRG] DMRG | [M08-RAS] RASPT2 |
|---|---|---|---|---|
| Code | MOLCAS (per SI) | MOLPRO 2002.6 | In-house (Reiher group) | MOLCAS |
| Orbitals | Single-root CASSCF | Single-root CASSCF; canonical in PT2 | CASSCF natural orbitals, not reoptimized | Single-root RASSCF |
| H⁰ | IPEA-shifted (value not stated) | No IPEA mentioned | n/a (no PT2) | IPEA-shifted (standard) |
| Shift | Real, 0.1 au | 0.1 au (type not stated) | n/a | Imaginary, 0.1 au |
| Frozen core | Variant A: Cu 3s frozen, 3p correlated (44 e⁻); variant B: 3s and 3p frozen (32 e⁻) | Not stated | Inactive orbitals outside AS | Variant A: 3s3p frozen; variant B: 3s3p correlated |
| Spin | CSF-based singlet | CSF-based singlet | S₋S₊ penalty, λ = 1 | CSF-based singlet |
| Cu basis | Stuttgart 10-electron ECP | ECP10MDF | ECP10MDF | Stuttgart ECP (Andrae 1990) |
| O basis | "ANO [4s3p2d]" (clarified as ANO-L) | BS1 [7s6p3d] / BS2 ANO-L [4s3p2d] | Same | ANO-L [4s3p2d] |
| Geometries | Idealized, full F path | Endpoints | Endpoints | [C06] structures, full F path |

### 5.3 Endpoint comparison for Cu₂O₂²⁺ (ΔE at F = 0, kcal mol⁻¹)

| Method | Electrons correlated | ΔE |
|---|---|---|
| CASSCF(8,8) [C06] / [M08-DMRG] BS2 | active | −3.6 / −3.6 |
| CASSCF(16,14) [C06] / [M08-DMRG] BS2 | active | 0.2 / 6.5 |
| CASPT2(8,8) [C06] / [M08-DMRG] BS2 | 32 / not stated | 6.5 / 2.8 |
| CASPT2(16,14) [C06] / [M08-DMRG] BS2 | 32 / not stated | 1.4 / −1.5 |
| CASPT2(16,14) [C06] | 44 | 7.2 |
| DMRG-CI AS1 / AS2 / AS3 / AS4 [M08-DMRG] | active only | 12.6 / 13.3 / 13.6 / 18.5 |
| DMRG-CI (26,44), later well-converged runs [§4.3] | active only | 26.1–26.7 |
| DMRG(28,32)-SCF/CT [Y10-CT] | 32 | 27.0 |
| RASPT2(24 in 28//4) [M08-RAS] | 32 | 28.6 |
| CCSD(T) [M21-fp] | 32 | 30.6 |
| CR-CC composite, 32 e⁻ [C06] | 32 | 33.7 |
| **fp-AFQMC [M21-fp] (near-exact)** | **32** | **24.1(6)** |
| fp-AFQMC [M21-fp] | 52 | 31.0(6) |
| CR-CCSD(T)L [C06] | 32 / 44 | 35.5 / 40.3 |
| CR-CC composite, 44 e⁻ [C06] | 44 | 38.5 |
| Pure DFT, sumBS [C06] | all | 38.5–42.4 |

### 5.4 What the papers say together

1. **The physics.** Along F, the wave function changes from dynamically correlated (bis, closed-shell-like Cu(III)/O²⁻) to strongly nondynamically correlated (peroxo, Cu(II)/Cu(II) singlet biradical with a ~60:40 two-configuration character). Any method that treats the two ends unevenly fails by tens of kcal mol⁻¹.
2. **Why CASPT2 fails.** A (8,8) to (16,14) space captures the biradical character of the peroxo but not the Cu 3d double-shell correlation, which is larger at the bis end. Second-order perturbation theory cannot recover it from such a reference, so bis(µ-oxo) ends up overstabilized by about 20–25 kcal mol⁻¹ for 0 relative to the near-exact value (30–40 relative to CR-CC, as [C06] reported).
3. **What fixes it.** Cu 3d + 4d and O 2p + 3p in the reference, about 24–28 electrons in 28–32 orbitals. That is beyond CASSCF but routine for DMRG, and was approximated by RAS in [M08-RAS].
4. **Active-space-only results are not benchmarks.** Depending on the space and on how well the DMRG is converged, active-space-only ΔE values range from about 13 to 36 kcal mol⁻¹ (§4.3), and compact HCISCF spaces give about 56–59. Marti's 13–18 kcal mol⁻¹ was mostly a DMRG convergence problem; well-converged DMRG in the same (26,44) space gives about 26–27. Dynamical correlation outside the active space must still be added.
5. **The benchmark (revised).**
   - **Near-exact, BS1, 32 electrons: 24.1(6) kcal mol⁻¹ (fp-AFQMC).** CR-CC (≈34) overestimates by about 10 kcal mol⁻¹; its agreement with pure DFT was coincidental.
   - BS1, 52 electrons: 31.0(6). The large semicore effect is mostly a BS1/ECP artifact.
   - Basis-set limit with X2C: **26.0(7) (32e) and 29(1) (52e)**.
   - Methods closest to the near-exact value: DMRG-based PT2/CT (23–27) and RASPT2(24 in 28)//4 (28.6). Single-reference CC (30.6–34) and pure DFT (38–42) are too high. Hybrid DFT and small-CAS CASPT2 fail in opposite directions.
   - Full curves are in the summary table at the top. Only the fp-AFQMC curve in BS1 is near-exact. CR-CC is about 10 kcal mol⁻¹ too high at F = 0 in BS1, RASPT2 about 4.5, and NEVPT2 on (28,32) about 14 in the QZ basis.
   - There is no experiment for this model system.

---

## 6. Open issues and inconsistencies to check before replicating

| Issue | Where | Consequence / action |
|---|---|---|
| O/N basis: Pierloot ANO vs ANO-L [14s9p4d] → [4s3p2d] | [C06] vs [M08-DMRG], [M08-RAS] | Read Cramer et al., *J. Phys. Chem. A* **111**, 4871 (2007); use ANO-L [4s3p2d]/[2s1p] unless it says otherwise |
| Cu ECP: MWB (Dolg 1987) vs MDF | [C06] cites Dolg 1987; [M08-DMRG] says ECP10MDF citing the same reference | Check the SI / 2007 paper; expect only small effects on ΔE |
| IPEA shift value | [C06], [M08-RAS] (not stated); [M08-DMRG] (not mentioned) | Assume 0.25 au for MOLCAS-type CASPT2; MOLPRO results are not directly comparable |
| Real vs imaginary shift | [C06] real 0.1; [M08-RAS] imaginary 0.1 | State yours; a few tenths of a kcal mol⁻¹ |
| "Cu 2s frozen" with a 10-electron ECP | [C06] | Interpret as Cu 3s frozen |
| Axis convention (d_yz vs d_xy) | [C06] | Map orbitals by irrep and character, not by label |
| System-0 active-space composition | [C06] SI only | Get the SI if you want to reproduce CAS(16,14) exactly |
| Bold (occupied) markings lost; AS4 count = 45 / 28 e⁻ | [M08-DMRG] Table VII | Occupations reconstructed here; treat AS4 with caution |
| "Optimized B3LYP geometries" | [M08-DMRG] | For the bare core, the structures are presumably Cramer's idealized ones |
| DMRG energies above smaller CASSCF | [M08-DMRG] | Due to no orbital optimization plus the 2008 algorithm (no spin adaptation, crude noise); modern DMRG-SCF should not show this |
| Best estimate for 0 in [M08-RAS] | Table III | Equal to the 32-electron CR-CC composite, not the 44-electron one in [C06] Table 1 |
| CR-CC as benchmark | [C06], [M08-RAS] | **Superseded** by fp-AFQMC (24.1(6) in BS1, 32e); CR-CC is about 10 kcal mol⁻¹ too high |
| BS1 definition in the AFQMC work | [M21-fp] | Stuttgart ECP + ANO [10s6p3d] → [4s3p2d] on O, basis information from T. Yanai. Use this to compare with 24.1(6) |
| ECP vs scalar-relativistic all-electron | [M21-fp] | The BS1 ECP describes semicore and relativistic effects poorly; Cu 3s3p correlation adds 7 kcal mol⁻¹ in BS1 but little in ANO-RCC/X2C |
| Active-space size at f = 0 vs f = 1 | [L23-ipie] | Natural-orbital selection gives different spaces (28 vs 32 orbitals in BS1); for DMRG keep the same space at both geometries |
| Sign typo in Table II | [M08-RAS], CASPT2(8 in 6), n = 2 | Read as −18.0 |

---

## 7. Suggested protocol for a DMRG-based reinvestigation of Cu₂O₂²⁺

1. **Geometries.** [C06] idealized D₂h endpoints (Cu–Cu/O–O = 2.8/2.3 Å and 3.6/1.4 Å), linear Cartesian interpolation at F = 0, 20, …, 100%.
2. **Basis.**
   - For direct comparison with the near-exact value, use **exactly the BS1 of [M21-fp]**: Stuttgart ECP on Cu + ANO [4s3p2d] on O. Its inputs and outputs, including geometries and basis, are in the public repository github.com/ankit76/fp_afqmc. This avoids the Pierloot-ANO vs ANO-L ambiguity of §6.
   - For physically meaningful numbers, use **ANO-RCC (TZ, ideally QZ) with DKH2 or X2C**. Scalar relativity and the ECP quality change ΔE by several kcal mol⁻¹, and the reference values exist there (§4.2).
3. **Frozen core and targets.**
   - BS1, Cu 3s3p frozen (32e): **24.1(6)** kcal mol⁻¹ (fp-AFQMC).
   - BS1, 52e: 31.0(6).
   - ANO-RCC + X2C, 32e: TZ 29(1), QZ 25.2(4), CBS 26.0(7). 52e: QZ 27.1(9), CBS 29(1).
   - The old CR-CC values (34 / 24 / 16 / 8 / 2 for 32e; 38.5 / … for 44e) are useful only to compare curve *shapes*, not as targets.
4. **Active space.** At minimum (24,28): Cu 3d + 4d and O 2p_x,y + 3p_x,y. Preferably (28,32), which adds O 2p_z + 3p_z. With DMRG these can be full CAS rather than RAS-truncated, removing the //4 truncation that limits [M08-RAS]. A (32,34) variant with the O 2s pair correlated is a natural extension.
5. **Orbitals.** Fully orbital-optimized DMRG-SCF for each F point, with a consistent (ideally automated) orbital selection along the path. [M08-DMRG] shows that unoptimized natural orbitals can give CAS-CI energies above smaller CASSCF.
6. **DMRG settings.**
   - Spin-adapted SU(2) singlet.
   - Optimized orbital ordering (e.g. Fiedler).
   - Noise and warm-up to avoid the local-minimum outliers seen in [M08-DMRG].
   - An m-series with discarded weight monitored, and extrapolation of ΔE.
7. **Dynamical correlation.** DMRG-NEVPT2 and/or DMRG-CASPT2 with an IPEA shift of 0.25 au and a stated shift.
   - **Target:** ΔE(F = 0) ≈ 24 kcal mol⁻¹ in BS1 (32e), or 26–29 in the basis-set limit with scalar relativity, and a smooth curve with no significant minimum before F = 100. In BS1 the near-exact curve is flat from F = 80 to F = 100 (−0.6(6)).
   - **Expected deviations:** earlier DMRG-PT2/CT gave 23–27 and RASPT2 28.6, so a PT2 error of a few kcal mol⁻¹ is possible in BS1. It can be much larger in big bases: NEVPT2s on (28,32) in ANO-RCC QZ with sf-X2C gives 40.9, about 14 too high [L25-SDSPT2s]. Compare NEVPT2 and CASPT2, and the IPEA value, to gauge it.
   - **Do not tune toward 34.** A result near the old CR-CC value would now indicate an error of about 10 kcal mol⁻¹.
8. **Active-space selection.** The natural-orbital criterion of [L23-ipie] (0.01 ≤ n ≤ 1.99 from a large selected-CI or DMRG run) gives about (32e, 28–32o), consistent with the (24,28)/(28,32) spaces of §5.1. Use the *union* of the spaces selected at both endpoints, and the same space along the whole path.
9. **Sanity checks along the way.**
   - Reproduce CASSCF(8,8) = −3.6 kcal mol⁻¹ at F = 0 (it matches between [C06] and [M08-DMRG]/BS2).
   - Reproduce the CAS natural occupations of the 2b₃g/3b₃g and 4b₂u/5b₂u pairs (0₀: 1.79/0.55 and 1.50/0.39; 0₁₀₀: 1.98/0.69 and 1.32/0.06).
   - Check that the leading CI coefficients show the ~60:40 two-configuration character at F = 100.

---

## Sources for the benchmark update (§4)

- A. Mahajan, S. Sharma, Taming the sign problem in AFQMC using accurate trial wave functions, *JCTC* 17, 4786 (2021) and its SI: https://doi.org/10.1021/acs.jctc.1c00371 (Table 6 checked against the published version, 2026-12-08)
- F. D. Malone, A. Mahajan, J. S. Spencer, J. Lee, ipie: a Python-based AFQMC program: https://arxiv.org/pdf/2209.04015
- Beyond CCSD(T) accuracy at lower scaling with AFQMC: https://arxiv.org/pdf/2410.02885
- Size-extensive AFQMC with perturbative CC trial wave function (2026 preprint): https://arxiv.org/html/2605.11257
- T3NS: three-legged tree tensor network states: https://arxiv.org/pdf/1801.09998
- T. Yanai, Y. Kurashige, E. Neuscamman, G. K.-L. Chan, DMRG + canonical transformation, *JCP* 132, 024105 (2010): https://core.ac.uk/download/216256193.pdf
- F. A. Evangelista, Adaptive multiconfigurational wave functions, *JCP* 140, 124114 (2014): https://arxiv.org/pdf/1403.4117
- A. A. Safari et al., FCIQMC-CASPT2 with imaginary-time-averaged wave functions, *JCTC* 21, 1029 (2025): https://pubs.acs.org/jctcce/article/21/3/1029/3692934/FCIQMC-CASPT2-with-Imaginary-Time-Averaged-Wave
- A. Stańczak, J. Chalupský, L. Rulíšek, M. Straka, *ChemPhysChem* 23, e202200076 (2022): https://doi.org/10.1002/cphc.202200076
- Added 2026-12-08 and read from the Zotero PDFs (Cu₂O₂ sections): [S16-autoCAS], [B11-QI], [B20-NEVPT2], [L25-SDSPT2s], [LN11], [Y10-CT], [L23-ipie], [AFQMC-ptCC]. DOIs are in the paper list at the top.
