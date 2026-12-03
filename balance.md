# From a force transducer to a bulk stress

## Exactly which force is measured?

Choose a control volume $V$ containing the wall contact layer. Its inner boundary is a bulk section and its lateral edges are identified or explicitly retained. Represent the reaction on the material inside $V$ from the target wall by $w$, as a force distribution that may include a surface measure. Let $g$ denote the momentum density of the material being tracked, $\Pi$ its momentum-flux tensor with positive equilibrium diagonal pressure, and $b$ all remaining forces on it. Adopt the flux convention $\Pi_{ij}$ for $i$-momentum crossing a surface with normal in direction $j$. For any realization, with martingale terms interpreted as time-integrated noise forces where necessary,

$$
 \partial_t g_i+\partial_j\Pi_{ij}=b_i+w_i .
$$

A balanced control-volume representation can pass through a thin wall potential and end where the particle flux is zero. Alternatively use a sharp interface and its traction. Count a given contact just once. The normal force on the transducer, projected on a fixed unit vector $n$, is the negative of the wall force on the material. The finite-time impulse is

$$
 I_W=\int_{t_0}^{t_1}\left[\int_V n\cdot b\,dV
       -\int_{\partial V}n\cdot\Pi\nu\,dA\right]dt
       -\left[\int_V n\cdot g\,dV\right]_{t_0}^{t_1}. \tag{1}
$$

Here $\nu$ is the outward normal of the control volume. At the inner bulk section of a flat wall, $\nu=-n$, giving a **positive** term $n\cdot\Pi n$. Projecting in (1) on an arbitrary fixed vector gives the corresponding shear force. Averaging over stationary excursions or long time drops the stored-momentum difference, provided its mean is stationary or sublinear in the averaging time. A fixed small load cell also receives the lateral-flux term. In particular isotropy in the far field does not make every patch of a structured boundary carry the far-field pressure.

If a local material quantity $a$ stores future propulsion impulse and has balance $\partial_t a_i+\partial_j B_{ij}=-b_i+s_i$, the same formula uses $g+a,\Pi+B,s$ in place of $g,\Pi,b$. In situations where active impulse cancels only one part of $b$, its other parts belong in $s$. For periodic lateral boundaries, a projected flat area $A$, and vanishing outer flux,

$$
 P_W=\langle n\cdot(\Pi+B)n\rangle_{\rm bulk}
       +\frac1A\int_V \langle n\cdot s\rangle\,dV . \tag{2}
$$

With through-flow or solvent on both sides use the corresponding far tractions with their signs, and keep tangential fluxes for open side walls. For wet suspensions the division of propulsion between particle body force and fluid stress depends on which subsystem is being observed. Internal forces disappear from the *total* translation balance when their counterforces are included. They may determine the hydrostatic solvent pressure difference across a semipermeable membrane. [Wet and osmotic balances](wet.md).

**Connection to the microscopic criterion.** Equation (1) gives each impulse reward in [the return-kernel test](criterion.md) by bulk traction, lateral transfer, storage and residual source measurements. Conditioned on the entering state the expected storage difference has the form $h_i-\sum_jP_{ia,j}h_j$. Stationary averaging removes it for every wall in the family. Zero residual momentum injection is one sufficient mechanism for (2) to equal the bulk stress. Wall-dependent source and flux changes can also compensate, or leave a common offset; the microscopic criterion tests exactly those possibilities. An integrated boundary source per wall area can stay finite for a macroscopically large chamber because the area of its source layer grows with the wall area. The choice of stress representation cannot change (1): transferring a tensor $K$ into $\Pi$ and its divergence into $b$ leaves the measured force invariant by the divergence theorem.

The bulk variables used in an equation of state must themselves determine the reference traction and the allowed residual. For an anisotropic ordered suspension a director or fabric tensor can affect the normal traction at fixed density. With two wet reservoirs one also needs the relevant externally fixed solvent reference. Changing the bulk state or switching from particle-only contact to total mixture load changes the comparison. The issue under study is independence at the same chosen state and for the same instrument.

## Finite curvature, with one controlled error bound

For a spherically symmetric, hard, standing boundary in $d\ge2$ dimensions let $\Pi_{rr}^*$ and $\Pi_{tt}^*$ denote the radial and any one tangential diagonal element of the effective stress $\Pi+B$ just inside the fluid. Suppose the hard-interface normal traction equals $\Pi_{rr}^*(R^-)$ with no separate surface impulse. Include any resolved body-force source in $s_r$. The stationary radial equation on $r_b\le r<R$ gives exactly

$$
 P_W-\Pi^*_{rr}(r_b)=\int_{r_b}^R s_r\,dr
     -(d-1)\int_{r_b}^R\frac{\Pi_{rr}^*-\Pi_{tt}^*}{r}\,dr. \tag{3}
$$

This is the divergence in spherical coordinates. The tangential term appears even if the total momentum is conserved. If the boundary layer has thickness $\ell=R-r_b$, $s_r=0$ and $|\Pi_{rr}^*-\Pi_{tt}^*|\le S$, the pressure departure is bounded by $(d-1)S\log[R/(R-\ell)]$. It is of order $\ell/R$ for a fixed bounded layer as the wall approaches a plane. If a separate surface force or tangential current is present it must be included in the shell or at its edge. Prior work derives wall-pressure variations for curved active-particle boundaries and the recovery of an equation of state under appropriate spatial averaging. [Nikola et al.](https://arxiv.org/abs/1512.05697).

## What one would measure

Record the normal force and area of a specified plate or membrane. At a parallel bulk section measure the normal flux of the same momentum (including pair or solvent stress as appropriate), the bulk density and any additional state variables in the comparison. For a finite sensor include side tractions or integrate them using a full period. In a dry model the mean torque, propulsion and orientation correlations inside the wall layer determine the residual in (2). In an osmotic apparatus also record the hydrostatic solvent pressure on both sides of the partition. Conditional impulses and residence times at two separated trajectory sections provide a second, independent way to compute the long-time force. These are theoretical measurement prescriptions. The calculations supplied here do not claim new experimental observations.
