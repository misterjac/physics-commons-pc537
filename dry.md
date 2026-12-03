# Dry particles, active impulse, and wall pressure

Consider a stationary half-space fluid with a planar wall on its right. The unit normal \(n\) points from the bulk to the wall. Average over tangential coordinates. Write \(x_b\) for a cross section in homogeneous bulk, \(\delta_i=\delta(r-r_i)\), and \(w=\langle\sum_i F_i^w\delta_i\rangle\) for the force of the wall on the particles. Thus the measured compressive load per area is \(P_w=-\int_{x_b}^\infty w_n\,dx\). Assume well-defined stationary expectations, sufficient local integrability for the following weak balances, no incoming normal flux, and vanishing fluxes past the wall. A common bulk state means the same law of all local variables and bonds entering the bulk traction. A scalar pressure independent of wall orientation additionally requires isotropic normal traction. Tangential currents are permitted.

## Transfer across a bulk cut

Let \(dr_i=v_i\,dt\) and
\[
 m_i\,dv_i=(-\zeta_i v_i+a_i+\textstyle\sum_{j\ne i}F_{ij}+F_i^w)\,dt+
       \sqrt{2\zeta_i k_BT_i}\,dW_i,\qquad F_{ij}=-F_{ji}.
\]
Internal directors, propulsion and particle positions may be coupled. Let \(\mathcal L\) be the actual backward generator, including orientation jumps and any wall response. Fix a single wall-independent vector observable \(\chi_i\) in its extended generator domain. Define
\[
 \begin{split}
 R_a&=\left\langle\sum_i(a_{i,a}+\mathcal L\chi_{i,a})\delta_i\right\rangle,\qquad
 G_{ab}=\left\langle\sum_i\chi_{i,a}v_{i,b}\delta_i\right\rangle,\\
 K_{ab}&=\left\langle\sum_i m_i v_{i,a}v_{i,b}\delta_i\right\rangle,\\
 B_{ab}[F]&=\left\langle\sum_{i<j}F_{ij,a}r_{ij,b}
       \int_0^1\delta(r-r_j-sr_{ij})\,ds\right\rangle,\quad r_{ij}=r_i-r_j .
 \end{split}                                                    \tag{1}
\]
The first tensor index labels transported momentum and the second labels the direction of transport. Testing against a smooth compactly supported function gives \(-\partial_b B_{ab}[F]=\langle\sum_{i,j\ne i}F_{ij,a}\delta_i\rangle\). The generator product rule, followed by addition of the mechanical momentum balance, gives the exact identity
\[
 \partial_t\left\langle\sum_i(m_iv_{i,a}+\chi_{i,a})\delta_i\right\rangle+
 \partial_b(K+B[F]+G)_{ab}=w_a+R_a-
 \left\langle\sum_i\zeta_i v_{i,a}\delta_i\right\rangle .          \tag{2}
\]
In particular, writing \(J^\zeta=\langle\sum_i\zeta_i v_i\delta_i\rangle\),
\[
 P_w=(K+B[F]+G)_{nn}(x_b)+\int_{x_b}^{\infty}(R_n-J^\zeta_n)\,dx . \tag{3}
\]
For constant drag within each impermeable, conserved species, \(J^\zeta_n=0\) by stationary number conservation. If part of the residual is \(\langle\sum_{ij}Q_{ij}\delta_i\rangle\), \(Q_{ij}=-Q_{ji}\), its bond flux \(B[Q]\) can be included in the bulk stress and the corresponding source removed. Direct and transfer bonds must have integrable crossing moments. The choice of \(\chi_i\) changes the split but leaves (3) invariant.

For clarity, the overdamped analogue with common \(\zeta\) and independent translational noise \(dr_i=u_i\,dt+\sqrt{2D_t}\,dW_i\), \(\zeta u_i=a_i+\sum_j F_{ij}+F_i^w\), has thermal flux \(\zeta D_t\rho I\) in place of \(K\), and \(J^\zeta=\zeta(\langle\sum_i u_i\delta_i\rangle-D_t\nabla\rho)\). Only \(\chi\) contributes in the time derivative. If there is no shared noise between directors and positions, the product rule now gives
\[
 G_{ab}=\left\langle\sum_i(\chi_{i,a}u_{i,b}
       +2D_t\partial_{r_{i,b}}\chi_{i,a})\delta_i\right\rangle
       -D_t\partial_b\left\langle\sum_i\chi_{i,a}\delta_i\right\rangle . \tag{4}
\]
Here \(\mathcal L\chi\) includes all particle position Laplacians. Equations (1)–(4) apply directly to regular wall force fields. The hard wall with a surface occupation below is solved with explicit boundary dynamics.

Fily et al. derived the active-impulse conservation law for autonomous apolar propulsion and analyzed its source in interacting quorum-sensing particles. Solon et al. established the generic failure with microscopic torques and the restricted spherical, reciprocal-force equation of state. These results supply the starting point for (1)–(3). [Fily et al.](https://arxiv.org/abs/1704.06499) [Solon et al., Nature Physics](https://doi.org/10.1038/nphys3377) [Solon et al., Physical Review Letters](https://doi.org/10.1103/PhysRevLett.114.198301)

## What chirality, inertia and quorum sensing contribute

In two dimensions let \(e=(\cos\theta,\sin\theta)\), \(U(x,y)=(-y,x)\), and
\[
 h(\theta)=(D I+\omega U)e/(D^2+\omega^2),\qquad D>0 .
\]
Then \((D\partial_\theta^2+\omega\partial_\theta)h=-e\). Take \(a_i=f_i e_i\), smooth position-only \(f_i\), and an extra angular drift \(t_i\) due, for example, to alignment or a wall. With reference impulse \(\chi_i=f_i h_i\), the residual per particle before spatial averaging is
\[
 a_i+\mathcal L\chi_i
     =h_i\sum_jv_j\cdot\nabla_j f_i+f_i t_i \partial_{\theta_i}h_i . \tag{5}
\]
In the overdamped case replace \(v_j\cdot\nabla_j\) by \(u_j\cdot\nabla_j+D_t\Delta_j\). For \(f_i=F(\sum_{j\ne i}k(r_i-r_j))\) the first derivative is \(F'\sum_{j\ne i}(v_i-v_j)\cdot\nabla k(r_i-r_j)\). Thus mean density or polarization alone need not determine the source. Reciprocal angular *rates* or opposite torques do not alone imply reciprocal \(f_i t_i\partial_{\theta_i}h_i\). When testing (3), a nonzero local residual can still have the same integrated value for two different walls.

For an ideal homogeneous isotropic gas at constant \(f,\zeta,m,T\) and autonomous angles, \(R=0\). Put \(\tau=m/\zeta\), \(A=D+1/\tau\), \(Q=A^2+\omega^2\). The stationary moment equations for \(s=\langle e_x v_x\rangle\), \(b=\langle e_y v_x\rangle\) give
\[
 s=f A/(2mQ),\qquad b=f\omega/(2mQ),\qquad
 m\langle v_x^2\rangle=k_BT+\tau f s.
\]
The active-impulse normal traction per particle is \(f(Ds-\omega b)/(D^2+\omega^2)\). Adding the kinetic part cancels \(m\), giving
\[
 P_w=\rho_b\left[k_BT+\frac{f^2}{2\zeta}\frac{D}{D^2+\omega^2}\right]. \tag{6}
\]
In each comparison \(f,D,\omega,\zeta,T,\rho_b\) are specified independently of the wall. Even the sign of the individual impulse term can change, while the sum stays positive. The normal pressure (6) is a flat-wall result. Jamali and Naji demonstrate chiral edge currents and curvature-dependent pressures on circular boundaries. [Jamali and Naji](https://doi.org/10.1039/C8SM00338F)

Caprini and colleagues studied the pressure, odd diffusion and edge currents of an inertial chiral gas and their relation to measured bulk properties. Their large-scale closure and geometry differ from the flat-wall exact moment balance used here. The relation between pressure and chirality has prior derivations. [Caprini et al.](https://arxiv.org/abs/2509.05053)

Rotational inertia can be included without closing a moment hierarchy. Let \(F=f e\) be an autonomous, stationary, zero-mean Markov force (potentially with hidden angular velocity), independent of the translational thermal noise. In a homogeneous ideal bulk assume \(\chi=\int_0^\infty\mathbb E[F(s)\mid Z(0)]ds\) exists for the autonomous state \(Z\), and the following correlation integrals and interchanges converge. For \(C(t)=\langle F_n(t)F_n(0)\rangle\), solve the linear velocity equation from the infinite past. The kinetic and impulse normal tractions per particle then equal, respectively,
\[
 k_BT+\zeta^{-1}\int_0^\infty e^{-t/\tau}C(t)\,dt,\qquad
 \zeta^{-1}\int_0^\infty(1-e^{-t/\tau})C(t)\,dt .
\]
Indeed the velocity-force moment involves the same exponential kernel. For the impulse, stationarity and the Markov property give
\(m^{-1}\int_0^\infty e^{-u/\tau}du\int_0^\infty C(s+u)ds\).
The sum is \(k_BT+\zeta^{-1}\int_0^\infty C(t)dt\). For \(d\theta=\Omega dt\) with stationary Ornstein–Uhlenbeck angular velocity of mean \(\omega\) and covariance \((D_r/\tau_r)e^{-|t|/\tau_r}\), the uniform initial angle and Gaussian integrated velocity yield
\[
 C(t)=\tfrac12f^2\cos(\omega t)\exp\{-D_r[t-\tau_r(1-e^{-t/\tau_r})]\}.
\]
This displays a possible rotational-inertia dependence at fixed \(D_r,\omega\), even though translational mass cancels. The conditional Gaussian angle has asymptotically linearly growing variance for \(D_r>0\), ensuring convergence also when the initial angular velocity is fixed.

## A class with interacting alignment and quorum feedback that retains an EOS

Allow a smooth bounded positive \(f_i=f_i(r_1,\ldots,r_N)\) representing quorum feedback and even a wall-dependent speed layer. Use angular generator \(f_i(d\partial_{\theta_i}^2+c\partial_{\theta_i})\) with the same \(d>0,c\) in every wall experiment. The local impulse
\[
 \chi_i=(dI+cU)e_i/(d^2+c^2)                                      \tag{7}
\]
is independent of the positions, wall, and \(f_i\). Its baseline generator is exactly \(-f_i e_i\), pointwise in the full system. Both rotational diffusion and intrinsic chiral rotation run on the same variable clock as propulsion.

Now let each ordered pair \(i\leftarrow j\) copy the other director at pre-jump rate \(\lambda_{ij}=\lambda_{ji}\). These rates may depend on the pair's environment. Assume finite-range or sufficiently integrable rates and finite local moments. Each copy event aligns the two directors. For each configuration
\[
 \mathcal L_{\mathrm{copy}}\chi_i=\sum_{j\ne i}Q_{ij},\qquad
 Q_{ij}=\lambda_{ij}(\chi_j-\chi_i)=-Q_{ji}.
\]
Individual jumps change total impulse. The two allowed directions balance their conditional mean, transporting impulse along the pair bond. Consequently (3) becomes
\[
 P_w=(K+B[F]+G+B[Q])_{nn}(x_b),                                    \tag{8}
\]
or its overdamped version (4). A homogeneous stationary bulk fixes all terms in (8) if local constitutive rules on the cut also agree. The class therefore permits genuine alignment, chirality, and density-sensitive speed, with wall changes that preserve (7) and the symmetric copy rule. Scalar pressure follows in an isotropic bulk. Equation (8) is an explicitly constructed sufficient class, without an assertion of uniqueness.

There is also a continuous reciprocal torque example in three dimensions. Take constant \(f,D_r>0\), angular diffusion \(D_r\Delta_{S^2}\), and add for each pair the tangent drifts \(\dot e_i=\lambda_{ij}e_i\times e_j,\ \dot e_j=-\lambda_{ij}e_i\times e_j\). Since \(\Delta_{S^2}e=-2e\), the impulse \(f e_i/(2D_r)\) has equal and opposite pairwise drift. The same \(B[Q]\) construction protects the pressure. These torques cause mutual precession. Director copying in the preceding construction causes alignment.

## An independently fixed bulk with exactly tunable wall pressure

A one-dimensional run-and-tumble ideal gas on \(x<0\) has velocity \(\sigma v(x)\), \(\sigma=\pm1\), and symmetric sign-flip rate \(\lambda(x)>0\). The bulk has speed \(v_b\), rate \(\lambda_b\) and total density \(\rho_b\). At the hard right wall a positive swimmer stalls, pushes with force \(\zeta v_w\), \(v_w=v(0^-)\), and leaves with negative orientation after an exponential time of rate \(\lambda_w>0\). Reorientation transfers no translational collision impulse in this overdamped model. Fix the incoming intensity through the far-bulk reservoir, \(j_b=\rho_b v_b/2\). A finite closed box can realize the same comparison by tuning particle number to match measured bulk density.

The stationary transport equations give \(v(p_+-p_-)=0\) and \((v p_+)'=-\lambda(p_+-p_-)=0\). Hence \(p_+=p_-=j_b/v(x)\). The wall population per area satisfies \(\lambda_w\Sigma=j_b\). The exact measured and bulk-reference pressures are
\[
 P_w=\zeta j_b\,v_w/\lambda_w,\qquad
 P_b=\zeta j_b\,v_b/\lambda_b .                                    \tag{9}
\]
Here \(\rho_b,v_b,\lambda_b,\zeta\), including the entire homogeneous bulk director and velocity law, can agree while the contact ratio varies. The source accounting is exact. Use \(\chi=\zeta v_b\sigma/(2\lambda_b)\). The interior residual \(\zeta(v-v_b\lambda/\lambda_b)\sigma\) has zero stationary mean at each position. The contact contributes the integrated residual \(\Sigma\zeta(v_w-v_b\lambda_w/\lambda_b)\), equal to \(P_w-P_b\).

Thus arbitrary profiles, even profiles for which interior impulse conservation fails pointwise on microscopic states, reproduce \(P_b\) exactly when \(v_w/\lambda_w=v_b/\lambda_b\). This includes a smoothly matched motility clock. Keeping the same speed profile and only changing the surface reorientation rate breaks that equality. Two walls with the same arbitrary contact ratio give the same reading, although its value can still contain that additional wall parameter. These conclusions concern this no-translational-noise reflecting run-and-tumble model.

Angelani previously analyzed one-dimensional run-and-tumble particles in confinement with modified wall tumbling rates. The fixed-speed wall-rate dependence in (9) is a known mechanism. Here its extension to spatially varying profiles also provides a direct check on the impulse residual. [Angelani, Confined run-and-tumble swimmers in one dimension](https://arxiv.org/abs/2206.03123)

The accompanying script solves a finite-state stationary kinetic model with several spatial layers and two pinned wall states using exact rational arithmetic. It also recomputes the inertial stationary moments, checks the local clock cancellation, and tests the alignment bond sign.
