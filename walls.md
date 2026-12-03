# Exact wall loads in an active gas with identical bulk and contact density

Two planar walls in the same closed run-and-tumble gas can carry different normal loads while seeing identical incoming flux, contact density, residence-time distribution and isotropic bulk. An explicit steering law below gives a pressure ratio \(1/2-e^{-\pi/2}/\pi\). Another wall family changes the normal component of individual swimmers' thrust through a nonzero torque and preserves the bulk swim pressure exactly. Both results concern the force on a specified physical wall in a dry overdamped model.

## Gas, wall law and stationary normalization

Consider \(N\) independent point swimmers of speed \(v>0\) in a two-dimensional strip of width \(H\), periodic length \(W\). In the interior, they tumble at Poisson rate \(\alpha>0\) and choose a uniform angle on the full circle. Translational thermal noise is zero and \(\zeta\) is the translational friction coefficient. Each wall has a hard normal constraint. An arriving swimmer presses with force \(\zeta v\cos\theta\), where \(\theta\in[-\pi/2,\pi/2]\) is its angle relative to the outward normal. At contact the wall law replaces the bulk tumbling rule. The swimmer remains on the surface until a release clock of rate \(\kappa>0\) rings. The release points it into the domain at angle \(\phi\) relative to the inward normal with density

\[
 \nu(d\phi)=\tfrac12\cos\phi\,d\phi,\qquad |\phi|<\pi/2.
 \tag{1}
\]

During contact the wall can rotate the swimmer within its outward half-circle. Steering and release act on orientation, with zero net translational impulse. The only normal load is the hard-contact reaction. One implementation in this model pins the contact point by a rough surface; the tangential reaction of the pin has zero normal component. A homogeneous flat wall can also allow tangential sliding. The laws are a specified boundary dynamics for an overdamped active particle. An inertial rebound or an actuator with its own normal force requires those additional impulses to be counted.

Let \(\rho\) be the number of free swimmers per *area* and per all orientations. The constant interior angular density \(f=\rho/(2\pi)\) solves stationary streaming and tumbling. Its incoming flux per unit wall length is \(J=\rho v/\pi\), with conditional angle law \(\nu\). At steady state each incoming particle eventually leaves. The emitted angular flux \(J\nu(d\phi)\) is precisely \(v\cos\phi\,f\,d\phi\), so the constant solution also satisfies both boundary conditions. It applies even with different steering laws at the two walls. Each wall has mean contact population \(J/\kappa\) per unit length. Hence

\[
 N=W\rho\left(H+\frac{2v}{\pi\kappa}\right).
 \tag{2}
\]

This is a fixed-particle-number ensemble with surface populations included. At positive bulk tumbling and release rates the single-swimmer process mixes: there is positive probability to traverse to either wall after a tumble and to return with any interior interval of outgoing angles. More explicitly, on the state space reduced by tangential translation, release from one chosen wall regenerates the normal position and angle with law (1). From a free interior point a tumble before reaching that wall or a release from the opposite wall gives a uniformly positive chance of choosing a sufficiently normal direction and making an uninterrupted crossing in time at most \(2H/v\). The expected return time is finite in the finite strip. A uniform tangential coordinate gives the translationally invariant stationary experiment.

## A quantitative equivalence test for walls

During one stay let \(\theta_t\) be the direction before release and \(\tau\) its duration. The exact normal pressure, force per unit wall length, is the incoming flux times the mean time-integrated normal reaction:

\[
 P_w=J\zeta v\,I_w,\qquad
 I_w=\mathbb E_{\theta_0\sim\nu}\!\left[\int_0^\tau\cos\theta_t\,dt\right].
 \tag{3}
\]

Indeed, the stationary surface measure is \(J\) times the expected occupation measure of one contact excursion. Linearity of expectation suffices; independence between successive collisions is unnecessary. For the independent exponential release and angular Markov generator \(\mathcal L_w\),

\[
 I_w=\left\langle \nu,(\kappa-\mathcal L_w)^{-1}\cos\theta\right\rangle .
 \tag{4}
\]

The inverse is defined by the convergent integral \(\int_0^\infty e^{-\kappa t}e^{t\mathcal L_w}dt\) on bounded functions. Thus equality of this one scalar is necessary and sufficient for equal pressure among the specified walls at a common \(\rho,v,\zeta\). It can be computed from contact trajectories without measuring the force on the entire container. For this bulk RTP the active impulse is \((\zeta v/\alpha)\mathbf e\), because the conditional orientation correlation decays as \(e^{-\alpha t}\). Its free bulk normal flux is \(\Pi^{\rm act}_{nn}=\rho\zeta v^2/(2\alpha)\). Equations (3) and (4) give \(P_w=\Pi^{\rm act}_{nn}\) exactly when \(I_w=\pi/(2\alpha)\); their difference is a measured boundary contribution even in a perfectly isotropic bulk.

## A pair with different pressure and the same contact population

For wall 0 hold \(\theta\) fixed until release. Since \(\mathbb E_\nu[\cos\theta]=\pi/4\), \(P_0=\rho\zeta v^2/(4\kappa)\). For wall 1 steer the orientation toward the nearer tangent at constant angular speed \(a>0\), holding it tangent after arrival. At exact normal incidence either steering sign may be chosen, an event of zero incoming probability. For \(s=|\theta_0|\) the normal thrust is proportional to \(\cos(s+at)\) up to \(t_g=(\pi/2-s)/a\) and vanishes thereafter. This law has finite angular speed, a continuous orientation trajectory, and the same release mechanism as wall 0. At an initially tangent angle the thrust is zero. Integration at fixed \(s\) gives

\[
 \int_0^{t_g}e^{-\kappa t}\cos(s+at)\,dt
 =\frac{\kappa\cos s-a\sin s+a e^{-\kappa t_g}}{\kappa^2+a^2}.
\]

Under (1), \(s\) has density \(\cos s\) on \([0,\pi/2]\). In particular \(\int_0^{\pi/2}\cos s\,e^{-b(\pi/2-s)}ds=(1-b e^{-\pi b/2})/(1+b^2)\). With \(b=\kappa/a\) the result is

\[
 P_a=\frac{\rho\zeta v^2}{\pi(\kappa^2+a^2)}
 \left[\frac{\pi\kappa}{4}-\frac a2+
        a\frac{1-b e^{-\pi b/2}}{1+b^2}\right],
 \qquad
 \frac{P_{\kappa}}{P_0}=\frac12-\frac{e^{-\pi/2}}{\pi}.
 \tag{5}
\]

The ratio is approximately \(0.43383\). Every individual stay has the same lifetime distribution at the two walls. The change comes from the time integral of the thrust projection during each stay. In this fixed-\(N\) strip the two densities immediately inside the walls, as well as the entire free-orientation distributions, are identical. The unbalanced normal force on the pair of walls is consistent with momentum exchange with the substrate.

## A family with nonzero torque and a common bulk equation of state

Any conservative angular contact process preserving the incidence law \(\nu\), with independent release at \(\kappa\), gives \(I_w=\pi/(4\kappa)\). Here “conservative” means the Markov process itself does not terminate inside the outward-angle interval. Individual normal orientations may change strongly. For example take

\[
 \mathcal L_D g
 =D\big[\cos^2\theta\,g''-3\sin\theta\cos\theta\,g'\big]
 =\frac{D}{\cos\theta}\partial_\theta(\cos^3\theta\,\partial_\theta g),
 \qquad D>0 .
 \tag{6}
\]

Use the natural zero-flux boundaries. The Itô angular drift \(-3D\sin\theta\cos\theta\) is a systematic aligning drift, and the independent angular noise amplitude is \(\sqrt{2D}\cos\theta\). Equivalently, the Stratonovich deterministic torque divided by rotational drag is \(-2D\sin\theta\cos\theta\). Integration against (1) gives zero for \(\mathcal L_Dg\), proving invariance. Smooth drift and noise vanish at the endpoints and do not drive paths through them. Choosing \(\kappa=\alpha/2\) fixes \(P_D=\rho\zeta v^2/(2\alpha)\) for every \(D\), including the frozen \(D=0\) limit. The nonzero torque preserves the *mean normal impulse per incident swimmer*. Preserving the full angle law is a sufficient mechanism; the exact equality condition in this wall class is the weaker scalar (4). Keeping a fixed \(\kappa\) unrelated to \(\alpha\) instead produces a common pressure across the family with a parameter set by the wall.

## Curved or patterned walls with pinned contact points

The same calculation supplies a solvable inhomogeneous example. Take a bounded smooth connected two-dimensional cavity. Keep the swimmer at its impact point until it is emitted there, still with the cosine law relative to the *local* inward normal. The constant isotropic interior density satisfies the stationary transport boundary condition pointwise for any smooth shape. Each boundary element receives \(J=\rho v/\pi\) per unit length. A law \(\mathcal L_s,\kappa_s\) varying with boundary arclength \(s\) gives

\[
 P(s)=\frac{\rho\zeta v^2}{\pi}
  \big\langle\nu,(\kappa_s-\mathcal L_s)^{-1}\cos\theta\big\rangle,
 \qquad
 N=\rho |\mathcal D|+
       \frac{\rho v}{\pi}\int_{\partial\mathcal D}\frac{ds}{\kappa_s}.
 \tag{7}
\]

Assume positive release rates bounded away from zero and use the stationary solution just described. This gives a spatially nonconstant normal load on an exactly uniform bulk when (5) varies along the boundary. Curvature enters the normal and wall measure, but there is no further local curvature term for this pinned scattering model. Sliding contact on a curved boundary can move the swimmer to a different normal before emission and changes that boundary problem.

## Relation to the primary literature

Solon et al. define the pressure as the integral of force density on a specified wall and derive a bulk term plus a torque integral, Eqs. (3)–(4). The paper tests orienting particle–particle interactions and a density-sensitive propulsion speed in Fig. 2 and exhibits cases with different mechanical pressure at the same bulk conditions. Their formula already allows integrated torque effects to cancel. Fily et al. subsequently identify the active-impulse flux and boundary momentum sources in dry models. These results establish the general physical mechanism underlying (3). The wall law here is a mixed bulk/surface Markov process for which the full incoming distribution and the wall correction can be evaluated explicitly. [Solon et al., *Nature Physics* (2015)](https://www.lptmc.jussieu.fr/files/solon/papers/SolonNatPhys2015.pdf) · [Fily et al.](https://arxiv.org/abs/1704.06499)

Angelani derived exact wall pressures for confined 1D RTPs, including altered tumble rates on the wall; its finite-box density convention includes adsorbed particles. Ezhilan, Alonso-Matilla and Saintillan used coupled surface and bulk kinetic distributions for spherical RTPs and computed swim pressure in planar confinement. In their wall model an ordinary tumble may release or repopulate contacting orientations and a bulk boundary layer develops. The cosine-release law in (1) directly fixes the stationary incoming distribution. [Angelani, Eqs. (17)–(19) and §IV](https://arxiv.org/pdf/2206.03123) · [Ezhilan et al., *Journal of Fluid Mechanics* (2015)](https://doi.org/10.1017/jfm.2015.520)

Di Leonardo et al. obtain uniform bulk density for ideal Lambert scattering, and observed nearly Lambertian escape angles and nearly uniform densities in simple cavities for *Euglena*. Their observable was swimmer distribution. Equation (7) uses the time-resolved normal force during contact as additional information. The measured biological scattering law does not establish (5) or (6) for those organisms. The catalogue's 2025 *Pressure in active matter* is a review of the pressure definitions and open model classes. [Di Leonardo et al., *PNAS* (2025)](https://doi.org/10.1073/pnas.2426715122) · [2025 review](https://doi.org/10.1088/1674-1056/ae030c)

Run `python3 -IB verify_walls.py` from the repository directory. It checks (5) by angular and time quadrature, tests six moments of (6), and simulates a single swimmer in the full finite channel through 600,000 events. The seeded trajectory checks the stationary ensemble and its pressure normalization independently of the contact integral. [Recorded results](walls_output.txt)
