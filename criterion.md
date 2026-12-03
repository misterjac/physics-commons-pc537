# A microscopic pressure criterion at a specified bulk state

## What counts as a state function

Specify the mechanical surface of area $A$, which particles/solvent/fields act on the force transducer, the normal direction, the bulk phase and the far-field variables $b$ held fixed. Include a hydrostatic reference pressure or reservoir chemical potential for wet measurements when required. For anisotropic bulk states one specifies a normal traction or a stress tensor; the trace divided by dimension is the scalar pressure for an isotropic normal stress. Hold temperature, activity law, boundary orientation and driving protocol as indicated in the comparison. A pressure equation of state on a wall family means that at each admissible $b$ the stationary mean normal impulse per area and time takes a common value over that family. In an inhomogeneous state use the actual bulk reference section and side tractions. A local load on part of a curved surface and the spatially averaged normal force are distinct observables.

The following criterion uses microscopic return probabilities, residence times and impulses. It supplies an exact test of wall independence. For freely randomizable local responses it also gives the entire attainable interval. For a restricted or disconnected material family, the extrema bound the attainable set, which may have gaps. It does not stipulate conservation of particle momentum or a special form of active force.

Independence among a family of walls and equality to a separately defined bulk *stress* are two testable claims. For the latter, insert the proposed bulk stress $p_{\rm bulk}(b)$ for $p$ in (2), or compare the common value with one reference wall whose total traction is fixed by momentum balance. A family of sensors with the same constant offset could otherwise agree among themselves. Inferring an equation of state from density alone additionally requires independence of any other bulk variables not included in that density.

## Bulk excursions and force counts

Choose order-separated renewal sections (e.g. entrance into a wall layer, return to a remote section, then next entrance), or sample the complete microscopic state at fixed time increments. Keep enough state to propagate the conditional law, including wall, solvent and orientation memory where necessary. A coarse crossing sequence by itself may have memory. Use separated sections to avoid counting the infinitely many immediate recrossings of a diffusive path. For each admissible local boundary response $a$ at state $i$, obtain from the microscopic evolution:

- The conditional probability $P_{ia,j}$ of the next return state $j$.
- The expected cycle duration $t_{ia}>0$, normal impulse $I_{ia}$ on the specified transducer and integrated bulk observables $G_{ia,\ell}$ (counts or time integrals defining the fixed bulk state).

For soft interactions the impulse is the time integral of the microscopic wall force with the chosen sign. For a hard collision it is a momentum transfer or boundary-local-time integral. Solvent tractions must be counted if the transducer receives them. A stationary wall may randomize or switch between allowed local responses. This is the freely chosen wall class below. Its actions can themselves be whole continuous-time contact laws, with torques and memory. A material that links the response at different states is treated separately below.

Let $y_{ia}$ denote mean visits of type $(i,a)$ per unit physical time, before division by area. For fixed $b$ form the following linear constraints, using the same returns for all observables:

$$
 y\ge0,\quad
 \sum_a y_{ja}=\sum_{ia}y_{ia}P_{ia,j},\quad
 \sum_{ia}y_{ia}t_{ia}=1,\quad
 \sum_{ia}y_{ia}(G_{ia,\ell}-b_\ell t_{ia})=0\quad(\text{each }\ell).
 \tag{1}
$$

**Sharp test.** On a finite return space and finite action sets with finite mean times and an ergodic return chain under every randomized stationary wall kernel admitted by (1), the smallest and largest pressures are the minimum and maximum of $A^{-1}\sum y_{ia}I_{ia}$ over (1). The two are equal exactly when pressure is a function of the selected bulk data. A nonempty feasible set is required. The extremizers give wall responses. If corners are disallowed by material regularity use the admissible subset and infimum/supremum.

Proof: for a given wall its invariant crossing frequencies give flow conservation. Normalizing the mean duration converts per-visit statistics into per-time rates. Conversely for each feasible $y$ choose $a$ at $i$ with probability $y_{ia}/\sum_a y_{ia}$ where its denominator is nonzero. Its embedded chain has stationary measure proportional to $\sum_a y_{ia}$. With the prescribed conditional excursion laws, time normalization gives exactly the desired visit rates, bulk state and pressure. In a multichain problem one must specify the initial recurrent class or admit the indicated invariant mixtures. Applying the same argument to each specified ergodic class prevents mixing distinct bulk phases to manufacture spurious extrema. The ordinary occupation-measure LP is established in controlled Markov-process theory. The application here ties it to a measured mechanical impulse, a fixed bulk state and changes in wall response. [Altman, occupation measures](https://doi.org/10.1287/moor.19.1.169).

**Equivalent microscopic equation.** Remove each row $(i,a)$ that is zero for every feasible $y$ at the specified $b$. On the remaining rows pressure is wall independent if and only if there are one scalar $p$, state values $h_i$ and multipliers $\zeta_\ell$ such that

$$
 I_{ia}=p A\,t_{ia}+h_i-\sum_jP_{ia,j}h_j
              +\sum_\ell\zeta_\ell(G_{ia,\ell}-b_\ell t_{ia}).
 \tag{2}
$$

The equation involves only conditional single-excursion data, with no unknown stationary wall pressure curves. The $h$ difference telescopes on long histories. It represents impulse stored across excursions. A feasible positive average of finitely many feasible $y$ covers all remaining rows. Any vector in the null space of the equality matrix in (1) can then be added with either sign in small amount without violating positivity. Independence forces $I$ to annihilate this null space. The finite-dimensional row-space theorem gives exactly (2). Conversely multiplying (2) by any feasible $y$ and summing gives $p$. Inactive rows are irrelevant. A single residual $e_{ia}$ in (2) gives an explicit pressure error $A^{-1}\sum y_{ia}e_{ia}$; for example $|e_{ia}|\le\delta t_{ia}$ gives $|P-p|\le\delta/A$ for every admissible wall.

**Thermodynamic limit.** Repeat the fixed-bulk test for increasing vessels, with area, volume normalization and wall families specified for each size. A uniform equation of state with limiting value $p_\infty(b)$ holds exactly if the upper minus lower attainable pressures tend to zero and the pressure of one admissible reference sequence tends to $p_\infty(b)$. This asks for uniformity even if a different allowed coating is chosen at every size. For an equation of state asserted separately for every fixed coating it is enough that each sequence for that coating converges to the same pressure. A finite chamber can show wall effects that vanish for every fixed coating in a thermodynamic limit. The limit can also be taken with prescribed bulk data approaching a specified phase, provided the same bulk convergence condition is imposed on the competing wall sequences. A stronger, directly checkable sufficient condition is (2) at each size with $p\to p_\infty$ and a residual satisfying $\sup_{ia}|e_{ia}|/(A t_{ia})\to0$. A local conserved-stress proof can yield this condition or an integrated version without enumerating the walls. The finite closed-channel example in this submission exhibits distinct wall pressures at the same bulk density even as the walls are moved farther apart.

For standard Borel state and action spaces with a measurable admissible graph and measurable conditional kernels, replace the sums in (1) by integration and the flow equations by their weak form against all bounded test functions. Under a nonexplosive, positive recurrent realization with finite mean cycle time, finite stationary total crossing intensity and absolutely integrable impulse and bulk rewards, disintegration of the positive measure $y(di,da)$ constructs the stationary wall kernel. Thus the two linear measure extrema still give the necessary and sufficient test, with infima and suprema if unattained. Equation (2) with an integrable telescoping term remains sufficient. Finite-dimensional row-space duality cannot by itself guarantee an ordinary function $h$ solving (2) without additional closed-range or compactness assumptions. For fixed-step complete-state sampling the mean cycle duration and total crossing intensity conditions hold automatically. The stationary realization must belong to the allowed wall family. In particular allowing a wall to observe arbitrary global fluid variables changes the class. If each fixed wall must come from a restricted parameter family, enforce its kernel constraint or use the following test.

## Arbitrary linked changes to a wall

For any linked family with stationary occupation set $Y$, independence is equivalent to the impulse vector being orthogonal to the span of $Y-Y$. Equation (2) is still sufficient there, but it can be unnecessarily strong. For example take two equally frequent return states, independent of the action, with unit cycle times. In state one the two actions give impulses 1 and 3, in state two they give impulses 3 and 1. Each of the two coatings that must select the same action at both states gives pressure 2 (unit area). Permitting the actions to be chosen independently would instead give every pressure from 1 to 3. Thus the restriction is observable, and taking a convex hull of unrelated material families can invent intermediate pressures.

Consider a finite continuous-time microscopic Markov chain with irreducible generator $L_0$ acting on column observables and stationary row $\mu_0$. Let $f_0$ be its instantaneous expected normal impulse rate divided by area, including impulse rewards on jumps. At a new wall $(L,f)$ set $\Delta=L-L_0$, $\Pi_0=\mathbf1\mu_0$ and $R=(\Pi_0-L_0)^{-1}-\Pi_0$. Then $-L_0R=I-\Pi_0$ and $R\mathbf1=0$. The exact finite-change pressure identity is

$$
 p(L)-p(L_0)=\mu_0 (I-\Delta R)^{-1}\,[f-f_0+\Delta R f_0]. \tag{3}
$$

For any observable $v$, multiplying $-L_0Rv=v-\mu_0v$ by the new stationary law $\mu$ gives $\mu v-\mu_0 v=\mu\Delta Rv$. Thus $\mu=\mu_0(I-\Delta R)^{-1}$. Invertibility follows from $I-\Delta R=(\Pi_0-L)(\Pi_0-L_0)^{-1}$ and irreducibility of $L$. If $(\Pi_0-L)x=0$, multiplication by $\mu$ gives $\mu_0x=0$, so $Lx=0$ and $x=0$. Substituting $v=f_0$ proves the formula. Impose fixed bulk observables on the new stationary law by the same resolvent. For wall-independent pressure the right side must vanish at every admissible fixed-bulk parameter. This can be checked using one baseline inverse. Such perturbation identities derive from the fundamental matrix of the chain. [Schweitzer, perturbation theory and finite Markov chains](https://doi.org/10.2307/3212261).

In the particularly useful one-parameter family $L_x=L_0+xV,\ f_x=f_0+x d$ with the same bulk conditions throughout an interval containing zero, define $K=VR$ and $c=d+Kf_0$. For $n$ states the finite list

$$
 \mu_0 K^r c=0,\qquad r=0,\ldots,n-1 \tag{4}
$$

is necessary and sufficient for wall independence on that interval. Expand (3) near zero and use Cayley–Hamilton for sufficiency at every other admissible value by the rational resolvent identity. Necessity follows by vanishing of the Taylor coefficients. A zero first derivative alone does not suffice. For several jointly varying parameters the numerator obtained with the adjugate in (3) can be tested on their actual admissible set. This covers linked coatings where the independent local-choice test would allow too many walls.

For a continuous-space stationary Markov process let $h_0$ solve $-L_0h_0=f_0-p_0$. Under integrability and common-generator-domain assumptions the corresponding exact identity is $p_W-p_0=\mu_W[f_W-f_0+(L_W-L_0)h_0]$. For differentiable wall families with differentiable invariant averages this gives $\partial_x p=\mu_x[\partial_x f_x+(\partial_x L_x)h_x]$. Along any connected fixed-bulk path independence is equivalent to zero response at all points, and disconnected components require comparing one reference value each. These formulas require the specified domain or explicit hard-wall boundary terms. The return-cycle version instead counts impulses directly. They make no assumption that the local active force must be a momentum divergence. A mechanical stress balance supplies a physically interpretable $h$ or explains the surviving boundary contributions. [Dry systems](dry.md) · [Wet and osmotic systems](wet.md) · [Two explicit torque laws](walls.md).

## Two exact finite checks

For units of wall area one, take two incoming orientations $+$ and $-$ and local responses 0 and 1. In row order $(+,0),(+,1),(-,0),(-,1)$ take $P(\text{next }+)=(3/4,1/4,1/4,3/4)$ and $t=(1,1/2,1,3/2)$. Hold the remote incoming fluxes fixed at $1/2$ each by using the per-visit counters for $+$ and $-$ as bulk data. Let $h=(1,-1)$, $G_+=\mathbf1_{\{i=+\}}$ and $I=4t+(h-Ph)+2(G_+-t/2)$. All four conditional impulses are positive and individually variable. The two linear programs both return pressure 4. Increasing only the second impulse by $1/2$ changes the exact interval at the **same two fluxes** to $[4,17/4]$. The endpoints are realized by using response 0 everywhere or response 1 everywhere. This is a return-kernel example in impulse and time units. The continuum active gases elsewhere in the submission give independent mechanical realizations of the wall effect.

For the linked-law check take a two-state coating switching $1\to2$ at rate $1+x$ and back at rate 1, with conditional impulse rates $f=(1,3-x)$, $0\le x\le1$. The baseline pressure is 2. Formula (3) gives $p(x)=2-x^2/(2+x)$, whose first derivative at zero vanishes. The $r=1$ test detects the curvature. [Exact rational calculation](verify_criterion.py) · [Recorded output](criterion_output.txt).
