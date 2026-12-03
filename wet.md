# What a wall or an osmometer measures in a wet active fluid

## 1. Force and torque control volumes

Let \(z\) point from a lower wall into the suspension. Use positive momentum-flux convention. The total momentum density is \(g_i\), and \(T_{ij}\) is the flux of momentum component \(i\) in direction \(j\). Include solvent and particle convection, kinetic fluctuations, interaction stresses, solvent pressure/viscosity, hydrodynamic stresslets, and any momentum carrier retained by the model. In a one-velocity continuum \(T_{ij}=\rho u_i u_j-\sigma_{ij}\), with \(\sigma\) the Cauchy stress. Active propulsion and interphase drag transfer momentum internally if the solvent and particles close the reaction pair. A substrate, remote field source or pump can instead exchange momentum with the control volume. Count that exchange in the external body force \(b_i\) or as a boundary flux, once. From \(\partial_t g_i+\partial_jT_{ij}=b_i\), the normal load on an impermeable wall patch, reported as a positive compressive force, is
\[
 F_w=\frac{d}{dt}\int_V g_z+
       \int_{\rm cap}T_{zz}+\int_{\rm sides}T_{zj}n_j-\int_V b_z .
 \tag{1}
\]
The lower wall is the base of \(V\); its force on the material points in \(+z\) for compression. In (1), \(b\) excludes that wall. At stationarity the storage term vanishes after averaging. A homogeneous bulk cap, vanishing mean side/body correction and a specified bulk stress law give a bulk *normal traction*. The trace divided by dimension represents that traction only for isotropic stress or orientations for which the two coincide. For a finite transducer measure the side shear or integrate over an entire laterally periodic cell. For an exposed solvent basin also record the external reference pressure.

For intrinsic angular momentum \(s_i\), use a couple/angular-momentum flux \(M_{ij}\). Its balance reads \(\partial_t s_i+\partial_jM_{ij}=\tau_i+\epsilon_{ijk}T_{jk}\), where \(\tau\) is external couple density. Combining it with the first moment of linear momentum gives boundary torque flux \(\epsilon_{ikl}x_k T_{lj}n_j+M_{ij}n_j\). A torque transducer can resolve the independent surface couple. A force transducer measures (1); couple stresses affect that force through the constitutive stress, flow and boundary conditions. Adding a surface couple directly to a force would have incorrect units. If a probe converts torque into force by a lever, its geometry enters the calibration.

For a solvent-permeable, solute-excluding membrane use a control volume with two remote cuts, at \(z=b\) in suspension and \(z=r\) in reservoir. In steady planar zero-flow geometry the mechanical load per projected area is
\[
 \Pi_{\rm mem}=T_{zz}^{b}-T_{zz}^{r}
     + A^{-1}\left(\int_{\rm sides}T_{zj}n_j-\int_V b_z^{\rm other}\right).
 \tag{2}
\]
Here the membrane force includes all forces exerted by the selectively permeable structure. A pressure head at matched elevation or a stalled membrane load measures this difference after the corrections. A flowing reservoir measures a different protocol with possible viscous, inertial and hydraulic-resistance contributions. Resolve or calibrate hydrostatic and support loads. Mechanical balance supplies (1)–(2) for *each* experiment. A pressure equation of state further requires independence of the normal bulk stress and residual corrections from the chosen wall at the declared matched state. In particular a calibrated reservoir does not specify the bulk solvent pressure of an active suspension.

## 2. Solvent pressure at a semipermeable wall

For dilute active Brownian particles in a stationary isothermal Newtonian solvent, let \(v,\zeta,D_r,k_BT\) be swim speed, translational friction, rotational diffusion and thermal energy. Put \(m_z=\int e_z\psi\,de\), \(\rho=\int\psi\,de\), with the bulk isotropic at \(+\infty\) and a pure-solvent reservoir at \(-\infty\). In the effective-propulsion, dilute two-phase model, the zero particle-current condition for a possibly orientation-dependent membrane force \(F_{m,z}\) and the stalled solvent force balance are
\[
 0=\zeta v m_z + f_{m,z}-k_BT\rho',\qquad
 p_s'=-\zeta v m_z,\qquad
 f_{m,z}=\int F_{m,z}\psi\,de .
\]
Thus the same membrane load can be obtained by integrating the microscopic normal membrane force or by measuring the remote normal-stress difference:
\[
 \Pi_{\rm mem}=\int f_{m,z}dz=\rho_b k_BT+
       \underbrace{p_s^b-p_s^r}_{\Delta p_s}.
 \tag{3}
\]
The orientational polarization near a repulsive lower membrane usually points in \(-z\), with the solvent reaction in \(+z\). In this model \(\rho_s\partial_z\mu_s^{\rm int}=\partial_z p_s\) in the dilute, isothermal solvent description. Consequently \(\Delta\mu_s^{\rm int}=\Delta p_s/\rho_s\) for constant solvent number density \(\rho_s\). Comparing different membranes at fixed reservoir \(\mu_s^r\) and fixed particle bulk state can leave \(p_s^b\) and \(\mu_s^{\rm int,b}\) different. Matching both bulk and reservoir pressures removes this mechanism. Local solvent chemical potential is an additional thermodynamic modeling assumption; manometric pressure differences and (2) also make sense in systems without it. [Rodenburg, Dijkstra & van Roij, Soft Matter (2017)](https://doi.org/10.1039/C7SM01432E)

The \(e_z\) moment of the steady one-particle equation in dimension \(d\ge2\) reads
\[
 \partial_z J_z^{(e)}=-(d-1)D_r m_z+
              \int \psi(\dot e_z)_{\rm wall}\,de .
\]
Its flux at the two cuts is \(v\rho_b/d\) and zero respectively. For constant \(v,D_r\),
\[
 \Delta p_s=\frac{\zeta v}{(d-1)D_r}
 \left[\frac{v\rho_b}{d}-\int dz\,de\,\psi(\dot e_z)_{\rm wall}\right].
 \tag{4}
\]
This reproduces the torque-free three-dimensional value \(\zeta v^2\rho_b/(6D_r)\) and locates the correction an orienting wall can produce. Equations (3)–(4) use the local effective-propulsion model without resolved near-field hydrodynamics. The body-force representation must be paired with the corresponding reaction on the solvent. Resolved force-free swimmers generally have a hydrodynamic dipole or higher multipoles in the stress. [Rodenburg et al.](https://arxiv.org/abs/1609.08163) [Yan & Brady (2015)](https://doi.org/10.1039/C5SM01318F) [Omar, Wang & Brady (2020)](https://doi.org/10.1103/PhysRevE.101.012604)

## 3. Exact membrane classification in a two-direction solvent model

Consider a dilute, longitudinal, athermal run-and-tumble species in the stalled local-reaction model. In units of velocity the lower membrane force is \(u(z)=F_m(z)/\zeta\). It vanishes in \(z>0\), with \(0<u<v\) in \(z<0\). The two laboratory velocities are \(u+v,u-v\). Each swimmer exerts the drag \(\zeta\dot z\) and the reaction to its effective propulsion \(-\zeta v e\) on the solvent (stalled solvent, \(e=\pm1\)). Their sum is \(F_m\). Bulk switching in each direction has rate \(\alpha>0\). In the boundary layer the rates \(+\to-\) and \(-\to+\) are \(a(u),b(u)\), respectively. Rates control orientation and apply no direct translational impulse. Pure solvent is approached as \(z\to-\infty\). This is an ideal soft membrane with arbitrarily deep penetration of exponentially small probability for a constant repulsive slope. It transmits solvent without a pressure drop of its own at zero flow.

With \(\rho=\rho_++\rho_-\) and \(m=\rho_+-\rho_-\), the zero current \(u\rho+vm=0\) gives \(\rho_\pm=(1\mp u/v)\rho/2\). The \(+\) current obeys \(\partial_z[(v+u)\rho_+]=-a\rho_++b\rho_-\). Hence
\[
 X=(v^2-u^2)\rho,\quad X'=\Lambda(u)\rho,\quad
 \Lambda(u)=(v+u)b(u)-(v-u)a(u),\qquad p_s'=\zeta u\rho .
 \tag{5}
\]
The two directional currents equal \(\pm X/(2v)\). Their continuity supplies the matching rule across steps of \(u\). In the homogeneous bulk \(X=v^2\rho_b\). For confining profiles with \(X(-\infty)=0\), positive rates and \(\Lambda(u)>0\) on admissible constant layers, the membrane pressure is \(\Pi_m=\zeta\int_{-\infty}^0u\rho\,dz=\Delta p_s\). The ideal athermal particle translational stress vanishes in this overdamped closure. This effective-solvent realization does not include finite-sized hydrodynamic stresslets.

For a constant \(u\) on \(z<0\), set \(\lambda=\Lambda/(v^2-u^2)>0\). The exact stationary solution is
\[
 \rho(z)=\frac{v^2\rho_b}{v^2-u^2}e^{\lambda z},\qquad
 p_s(z)=p_s^r+\frac{\zeta u}{\lambda}\rho(z),\qquad
 \Pi_m=\zeta v^2\rho_b\frac{u}{\Lambda(u)} .
 \tag{6}
\]
Consequently pressure is independent of every admissible confining profile for this specified class of local rate laws **if and only if** \(\Lambda(u)=cu\) with the same \(c>0\) at every allowed value of \(u\). Necessity follows by testing every constant half-space slope in (6). Sufficiency follows directly by integrating (5), which gives \(\Pi_m=\zeta v^2\rho_b/c\) even for piecewise profiles. If several membrane materials are admitted their common value of \(c\) must also agree. Equality with the intrinsic persistence-pressure prediction requires \(c=2\alpha\).

This condition permits strongly modified local orientation kinetics. For example \(a=\alpha+\eta(u)(v+u)\), \(b=\alpha+\eta(u)(v-u)\), with bounded \(\eta(u)\ge0\), gives \(\Lambda=2\alpha u\) for any such profile; one may take \(\eta(0)=0\). Conversely, a membrane that switches at \(a=b=\alpha_w\) in its layer gives \(\Pi_m=\zeta v^2\rho_b/(2\alpha_w)\). Varying \(\alpha_w\) over \(\alpha/2,\alpha,2\alpha\) scales the head by \(2,1,1/2\) relative to the bulk persistence value, at identical reservoir and particle bulk conditions. Even one smooth fixed rate law \(a=b=\alpha+\beta u\), \(\beta>0\), produces different heads at different slopes. In all these experiments the pressure in the suspension solvent changes by exactly the measured head.

## 4. A patterned wall with the same complete far bulk

Pressure compensation by the solvent need not protect a *patch* load even if the full homogeneous far-field solvent and particle states are matched. The following stationary, two-dimensional dilute model resolves a genuine active hydrodynamic stresslet. Consider spherical force-dipole particles (active shakers) at translational and rotational diffusivities \(D_t,D_r>0\). They exert the dipole stress \(S=\chi\int(pp-I/2)\psi\,d\theta\), with \(p=(\cos\theta,\sin\theta)\) in \((x,z)\) coordinates, without a swimming velocity of their centers. The incompressible Stokes fluid has stress \(\sigma=-(p_s+\Pi_B)I+2\eta_s D+S\), where \(D\) is the symmetrized velocity gradient and \(\Pi_B\) is the ideal scalar Brownian stress at constant particle density. An orientable spherical particle has no shape-induced Brownian anisotropic stress in this closure. Local orientation redraws are ideal boundary actions with no independent linear impulse. A microscope resolving near-wall lubrication or a specific orienting device could require additional wall stresses. The orientation-moment form of the active stress comes from the force-dipole kinetic theory. [Saintillan & Shelley (2008)](https://doi.org/10.1103/PhysRevLett.100.178103)

Use \(z>0\), period \(2\pi/k\) in \(x\), stationary no-slip \(U=0\) and
\[
 \psi=\frac{\rho_b}{2\pi}
 \left[1+e^{-\lambda z}\{c_1\cos(kx)\cos 2\theta+c_2\sin(kx)\sin 2\theta\}\right],
 \qquad \lambda^2=k^2+4D_r/D_t .
\]
It solves \(D_t\Delta\psi+D_r\partial_\theta^2\psi=0\); advection and flow-induced rotations vanish. Total density is constant. A local reflecting, orienting boundary of rate parameter \(h>0\) realizes it through
\[
 D_t\partial_z\psi(0)=h[\psi(0)-\rho_b g_x],\qquad
 2\pi g_x=1+(1+D_t\lambda/h)
   [c_1\cos(kx)\cos 2\theta+c_2\sin(kx)\sin 2\theta].
\]
The replacement distribution \(g_x\) integrates to one, so particles are conserved at each \(x\). Take \((1+D_t\lambda/h)\max(|c_1|,|c_2|)<1\) for positivity. More generally the incoming redraw rate is proportional to the actual angular integral of \(\psi(x,0,\theta)\), which here equals \(\rho_b\).

Put \(A=\chi\rho_b c_1/4,\ B=\chi\rho_b c_2/4\). Then \(S_{xx}=-S_{zz}=A\cos(kx)e^{-\lambda z}\) and \(S_{xz}=S_{zx}=B\sin(kx)e^{-\lambda z}\). Take \(c_2=-2k\lambda c_1/(k^2+\lambda^2)\),
\[
 B=-\frac{2Ak\lambda}{k^2+\lambda^2},\qquad
 p_s=p_s^b+C\cos(kx)e^{-\lambda z},\qquad
 C=\frac{A(k^2-\lambda^2)}{k^2+\lambda^2}.
\]
Direct differentiation gives \(kC=kA+\lambda B\) and \(-\lambda C=kB+\lambda A\). Thus \(\nabla p_s=\nabla\cdot S\), so the stationary solution also satisfies the full Stokes equation with zero flow for arbitrary viscosity. Its wall load is
\[
 -\sigma_{zz}(x,0)=p_0+\frac{2Ak^2}{k^2+\lambda^2}\cos(kx),\qquad
 p_0=p_s^b+\Pi_B .
\]
Changing the wall pattern \(c_1\) changes the patch load with either sign relative to \(p_0\), even at identical full isotropic far-field distribution, bath pressure, transport coefficients and zero flow. The full-period load remains \(p_0\). Indeed, for a patch \([x_1,x_2]\) the excess *integrated* wall load per unit out-of-plane length is \(-B[\sin(kx_2)-\sin(kx_1)]/\lambda\), exactly its lateral momentum flux in (1). Larger patches spanning many periods have a uniformly bounded integrated correction and a vanishing correction per area. This is an exact stationary kinetic/Stokes construction; dynamical stability for arbitrary stresslet strengths is a separate question.

## Reproduction

Run **python3 verify_wet.py** from the project root (Python standard library). The program integrates the original two-stream transport along piecewise and graded membranes, compares it with the classification, computes the dipole stress from angular quadrature, and checks the Stokes residual and force closure for a finite patch and cap. The recorded run is in **wet_output.txt**.
