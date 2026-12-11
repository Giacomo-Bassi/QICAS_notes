## 4.2.1 Cost function based on orbital entropy

> Builds on [[Orbital_RDM]]: $\rho_i$ is the one-orbital RDM of Eq. (1.43), and $S(\rho_i) = -\mathrm{Tr}\,[\rho_i \ln \rho_i]$ is the single-orbital entropy.

### Entropy threshold diagrams (AutoCAS)

In Ref. [195], the authors proposed a novel scheme (AutoCAS) for selecting active orbitals from a set of orthonormal orbitals $\{\phi_i\}_{i=1}^{D}$ (e.g., Hartree–Fock canonical orbitals) based on the single-orbital entropy. The scheme relies on so-called *entropy threshold diagrams* (see Figure 4.10 for an example).

- Each orbital $\phi_i$ is associated with its single-orbital entropy $S(\rho_i)$.
- For a naive selection, any orbital with entropy higher than a threshold $T$ is deemed active. The number of active orbitals is then a $T$-dependent integer $D_T$.
- The threshold diagram is the plot of $D_T$ against $T$.

If a subgroup of orbitals is significantly more correlated than the others, as indicated by higher entropy values, the threshold diagram exhibits a *plateau* (a horizontal segment). Within the plateau, increasing the inclusion threshold $T$ does not change the number of active orbitals. The larger the entropy difference between the active and non-active orbitals, the longer and more prominent the plateau. By identifying the earliest prominent plateau in the threshold diagram, one can determine both the size of the active space and the proposed active orbitals.

### Constructing the cost function

The entropy threshold diagram, and specifically its plateau structure, depends on the orbital basis. Can one find a set of orthonormal orbitals for which the plateau is more prominent, and which therefore leads to a more accurate active space? To optimize the orbitals, we need a well-motivated cost function $F$ suited to this purpose. We aim at

1. an overall simplification of the representational complexity, and
2. a maximally pronounced plateau structure in the threshold diagram.

From the previous section, we know that minimizing the sum of the orbital entropies leads to (1). Therefore, one component of the cost function can be

$$
F_1 = \sum_{i=1}^{D} S(\rho_i) .
\tag{4.10}
$$

To achieve (2), we maximize the entropy difference between the active and non-active orbitals,

$$
F_2 = \sum_{i \in \text{active}} S(\rho_i) \;-\; \sum_{i \in \text{non-active}} S(\rho_i) .
\tag{4.11}
$$

Combining the two components, we arrive at the QI-motivated cost function $F_{\mathrm{QI}}$ for active space optimization:

$$
F_{\mathrm{QI}}(\mathcal{B}) \equiv \frac{1}{2}\big(F_1 - F_2\big) = \sum_{i \in \text{non-active}} S(\rho_i) .
\tag{4.12}
$$

Two remarks are in order.

- **Active space size.** To evaluate $F_{\mathrm{QI}}(\mathcal{B})$, one must first decide on the size of the active space, $D_{\mathrm{CAS}}$. This can be done with a preceding AutoCAS calculation, or from the threshold diagram in the orbital basis that minimizes $F_1$, which is agnostic of the target active space size. This point is revisited in Section 4.2.4.
- **Active/non-active assignment.** For a given set of orbitals, one must decide beforehand which orbitals are active and which are non-active. For orbital optimization, this choice can be made arbitrarily (e.g., the first $D_{\mathrm{CAS}}$ orbitals are active): since a reordering is also an orbital rotation, the optimization takes care of the assignment.

### Energy–correlation bound

We now give theoretical and numerical arguments that $F_{\mathrm{QI}}$ is indeed a suitable cost function for active space optimization.

Let $\mathcal{B}$ be an ordered orbital basis, and consider a CAS problem defined by the tuple $(N_{\mathrm{CAS}}, D_{\mathrm{CAS}})$ of the number of active electrons $N_{\mathrm{CAS}}$ and the number of active orbitals $D_{\mathrm{CAS}}$. The corresponding CASCI calculation yields a $\mathcal{B}$-CASCI ground-state energy $E_0^{\mathrm{CASCI}}(\mathcal{B})$ for the electronic Hamiltonian $\hat{H}$. Minimizing $E_0^{\mathrm{CASCI}}(\mathcal{B})$ over all possible orbital bases $\mathcal{B}$ gives the CASSCF ground-state energy $E_0^{\mathrm{CASSCF}}$. When $D_{\mathrm{CAS}} = D$, any active space calculation is equivalent to exact diagonalization and gives the exact ground-state energy $E_0$ ($\equiv E_0^{\mathrm{FCI}}$). In summary,

$$
E_0^{\mathrm{CASCI}}(\mathcal{B}) \;\geq\; \min_{\mathcal{B}'} E_0^{\mathrm{CASCI}}(\mathcal{B}') = E_0^{\mathrm{CASSCF}} \;\geq\; E_0, \qquad \forall\, \mathcal{B} .
\tag{4.13}
$$

The energy gap

$$
\Delta E(\mathcal{B}) \equiv E_0^{\mathrm{CASCI}}(\mathcal{B}) - E_0
$$

is the correlation energy missing from the $\mathcal{B}$-CAS scheme, and it is the most direct measure of the accuracy of the active space. The following theorem proves that $\Delta E(\mathcal{B})$ is bounded from above by $F_{\mathrm{QI}}$.

> **Theorem 1.** For any molecular system with electronic Hamiltonian $\hat{H}$, the following energy–correlation relation holds:
>
> $$
> \Delta E(\mathcal{B}) \equiv E_0^{\mathrm{CASCI}}(\mathcal{B}) - E_0^{\mathrm{FCI}} \;\leq\; k(\hat{H})\, F_{\mathrm{QI}}(\mathcal{B}) ,
> \tag{4.14}
> $$
>
> for all orbital bases $\mathcal{B}$, where $k(\hat{H})$ is a constant independent of $\mathcal{B}$.

*(Proof of Theorem 1 not included in the source.)*

### Interpretation of Theorem 1

Theorem 1 lays the foundation for using $F_{\mathrm{QI}}$ as a cost function for orbital optimization. It ensures that, as $F_{\mathrm{QI}}$ approaches 0, the correlation energy missing from the $\mathcal{B}$-CASCI calculation also approaches 0, at most linearly in $F_{\mathrm{QI}}$. When $F_{\mathrm{QI}} = 0$, the $\mathcal{B}$-CASCI result is the exact ground-state solution.

There is, however, a serious issue: the prefactor of this linear bound is almost unattainable, because it involves the highest excitation gap of the Hamiltonian. This is because the CAS solution $|\Psi_{\mathrm{CAS}}\rangle$ is not an exact eigenstate of $\hat{H}$ but a superposition of all eigenstates, and a priori we have no knowledge of the weight of the highest eigenstate of $\hat{H}$ in the CAS solution. In other words, the bound accounts for the worst-case scenario, in which $|\Psi_{\mathrm{CAS}}\rangle$ is a superposition of only the ground state and the highest excited state. An uncontrollably large prefactor could render Theorem 1 irrelevant.

Physically, however, this worst case is expected to be highly unlikely: most of the eigenstates contributing significantly to the expansion of $|\Psi_{\mathrm{CAS}}\rangle$ should be low-lying ones. The prefactor $k(\hat{H})$ is therefore expected to be much smaller in practice, and the theorem remains highly relevant.

### Numerical validation: C$_2$, CAS(8,8)

To explore the relation between the CASCI energy and $F_{\mathrm{QI}}$ in practice, the following numerical experiment was performed.

**Setup**

| Item | Value |
|---|---|
| System | C$_2$ at $R = 1.243$ Å |
| Basis set | cc-pVDZ (12 electrons in 28 orbitals) |
| Active space | CAS(8,8): 8 electrons in 8 orbitals |
| Orbital partition | first 2 orbitals core, 8 active, last 18 virtual |
| Reference wave function | 28-orbital ground state, MPS/DMRG, max. bond dimension $m = 200$, 50 sweeps |

**Procedure**

1. From the DMRG ground state, obtain the 1- and 2-particle RDMs, $\gamma$ and $\Gamma$. These allow $F_{\mathrm{QI}}(\mathcal{B})$ to be computed in any orbital basis $\mathcal{B}$.
2. Find the optimal basis $\mathcal{B}^{*}$ that minimizes $F_{\mathrm{QI}}(\mathcal{B})$ (details in the next section).
3. Sample $10^{3}$ orbital bases randomly from the neighborhood of $\mathcal{B}^{*}$ through orthogonal rotations
   $$
   U = \exp(\alpha X) ,
   $$
   where $X$ is a $28 \times 28$ antisymmetric matrix whose independent elements are drawn uniformly from $[-1, 1]$, and $\alpha$ is drawn uniformly from $[0, 0.05]$.
4. For every sampled basis $\mathcal{B}$, compute the $\mathcal{B}$-CASCI(8,8) energy and $F_{\mathrm{QI}}(\mathcal{B})$.

**Results** (Figure 4.3)

> *Figure 4.3:* $\mathcal{B}$-CASCI(8,8) energy for C$_2$ at $R = 1.243$ Å in the cc-pVDZ basis set versus the out-of-CAS correlation $F_{\mathrm{QI}}(\mathcal{B})$. $10^{3}$ random orbital bases $\mathcal{B}$ (red dots) are sampled. The CASSCF(8,8) energy is plotted as a solid line for reference.

1. **Strong, quasi-linear correlation.** The correlation between $F_{\mathrm{QI}}(\mathcal{B})$ and the $\mathcal{B}$-CASCI energy is strikingly strong. Theorem 1 only guarantees a linear *inequality* and by no means implies the quasi-linear relation observed. As $F_{\mathrm{QI}}(\mathcal{B})$ increases, more orbital correlation is discarded by the CAS ansatz, the quality of the active space deteriorates, and the error relative to the optimal CASSCF energy grows. $F_{\mathrm{QI}}(\mathcal{B})$ can therefore be interpreted as the **out-of-CAS correlation**, a measure of the quality of the current active space.
2. **Locality of the relation.** The quasi-linear relation is stronger close to the minimizer $\mathcal{B}^{*}$; dispersion appears as $F_{\mathrm{QI}}(\mathcal{B})$ becomes large. Since only a small neighborhood of $\mathcal{B}^{*}$ is sampled, the quasi-linear relation is expected to break down beyond a certain distance from $\mathcal{B}^{*}$ (e.g., for $\alpha \sim 1$).
3. **Shared minimizer.** Most importantly, the $\mathcal{B}^{*}$-CASCI energy approximates the CASSCF energy extremely well. The two landscapes, $F_{\mathrm{QI}}(\mathcal{B})$ and $E_0^{\mathrm{CASCI}}(\mathcal{B})$, thus share a very similar minimizing orbital basis, even though they are conceptually distinct quantities. This strongly validates the use of $F_{\mathrm{QI}}(\mathcal{B})$ as a cost function for active space optimization.

### The QICAS workflow

(Figure 4.4: the QICAS subroutine and its use as a post-HF step that prepares orbitals for CASCI/CASSCF.)

```mermaid
flowchart LR
    subgraph QICAS["QICAS subroutine"]
        direction TB
        A[Initial orbitals] --> B["Low-m DMRG-CI(N, D)"]
        B --> C["Compute 1- and 2-RDM;<br/>minimize entropy of non-active orbitals"]
        C --> D[QICAS-optimized orbitals]
    end
    S([Start]) --> HF[Hartree–Fock] --> QICAS --> CAS["CASCI / CASSCF(N_CAS, D_CAS)"] --> E([Stop])
```

### Summary

In this section, a cost function $F_{\mathrm{QI}}(\mathcal{B})$ for active space optimization was constructed from the intuition that orbitals with high entropy should be included in the active space. Its close connection to the CASCI energy landscape was supported both by an analytic theorem (Theorem 1) and by a numerical experiment (Figure 4.3). Most importantly, minimizing $F_{\mathrm{QI}}(\mathcal{B})$ yields an energetically optimal active space …

*(The pasted source ends mid-sentence here.)*

---

**References**

- [195] C. J. Stein, M. Reiher, "Automated Selection of Active Orbital Spaces", *J. Chem. Theory Comput.* **12**, 1760 (2016). DOI: [10.1021/acs.jctc.6b00156](https://doi.org/10.1021/acs.jctc.6b00156)
