# Simultaneous identification, filtering and regulation from a single diffusive record

PC-3405. Local research manuscript, 20 December 2026 UTC. The theorem concerns arbitrary finite-dimensional continuous diffusive instruments as specified in §1. The initial density is unknown and may be chosen separately at each parameter. No replacement channel, independent copies, known cooling mechanism, common invariant target, irreducibility or positive information rate is assumed. The design uses controls from the given menu, occasional excitation and classical restarts of numerical filters. The physical system and its true conditional state are never restarted.

## 1. Plant and theorem

Let $\Theta$ be a nonempty compact subset of a Euclidean space and $U$ a nonempty compact metric control set, including finite menus. The system has dimension $d<\infty$. The record has $p\ge1$ real coordinates with identity quadratic variation. Under a Wiener reference $W$ on the canonical record paths the unnormalized conditional map satisfies
\[
 dX_t=L_{\theta,u_t}(X_t)\,dt+\sum_{\nu=1}^p
                   M_{\theta,u_t,\nu}(X_t)\,dY_t^\nu,\qquad X_0=\rho.
                                                               \tag{1}
\]
The linear maps on Hermitian matrices are jointly continuous in $(\theta,u)$ and $L^*I=0$. Assume physical instruments, meaning that the solution map $\Phi_t:\rho\mapsto X_t$ is completely positive almost surely under each common predictable control policy. The usual finite-dimensional homodyne model has $M_\nu(X)=C_\nu X+XC_\nu^\dagger$ and a Hamiltonian plus Lindblad generator with the monitored and unmonitored terms. Unitary changes of recorded quadratures, variable measurement efficiencies and unobserved losses may be included in (1) if these hypotheses hold.

A common policy is a predictable functional of the raw record, with no access to the true initial state, parameter or innovations. The physical density relative to $W$ at time $t$ is $z_t=\operatorname{tr}X_t$, the true conditional state is $\rho_t=X_t/z_t$, and the physical output drift is
\[
       h_{\theta,u}(\rho)_\nu=\operatorname{tr}M_{\theta,u,\nu}(\rho).
\]
Positivity makes this uniformly bounded, say by $B$ in Euclidean norm. The trace solves $dz=z h\cdot dY$ up to its first zero. Boundedness and the stochastic exponential show strict positivity and a true martingale on every finite interval. Girsanov gives $dY=h\,dt+dW^{\rm phys}$. The same positivity holds for a numerical filter with a different initial density or frozen parameter, by finite-time equivalence to $W$. These assertions hold at restarts by conditioning, since (1) is linear with bounded predictable coefficients. The restarted true prior is the actual incoming conditional density. We compare target and estimation errors in trace norm, without the factor one half. Let $\mathcal T$ be a fixed nonempty closed set of densities, for instance a prescribed state or all densities supported on a specified subspace. Write $g(x)=\inf_{\sigma\in\mathcal T}\|x-\sigma\|_1$.

Two independent conditions enter the answer.

**Separation of unknown states.** For $\theta\ne\eta$ form the real span $\mathcal V_{\theta,\eta}$ of pairs by starting with $(I,I)$ and closing under
\[
  (A,B')\longmapsto
    (K_{\theta,u}^*A,K_{\eta,u}^*B'),\qquad
           K=L,M_1,\ldots,M_p,\quad u\in U .
\]
Require the following semidefinite feasibility problem to be infeasible for each pair:
\[
 x,y\ge0,\quad\operatorname{tr}x=\operatorname{tr}y=1,\qquad
        \operatorname{tr}(Ax)=\operatorname{tr}(B'y)
                   \quad ((A,B')\text{ in a basis of }\mathcal V_{\theta,\eta}).
                                                                 \tag{S}
\]
The two letters use the same control and index. Words of length at most $2d^2-1$ span. For a finite menu this is a finite linear-algebra calculation followed by a single feasibility test per pair. Section 2 gives a precise finite-record interpretation.

**Known-parameter control value.** This test is on one virtual diffusion of dimension independent of the parameter space. At a fixed known $\theta$, start a system and a mathematical reference in the normalized maximally entangled state $\Omega$. Evolve only the system under (1) with physical normalization. Denote the conditional joint state by $Z_t$, with marginals $Z_t^S,Z_t^E$. The reference is used to evaluate a cost and need never be prepared. Put
\[
 f(Z)=g(Z^S)+\|Z-Z^S\otimes Z^E\|_1,\qquad
 V_\theta(T)=\inf_\pi E_{\theta,\Omega}^\pi\int_0^T f(Z_t)\,dt .
\]
Require
\[
                   \inf_{T\ge1} V_\theta(T)/T=0
                           \quad\text{for every }\theta.            \tag{C}
\]
This condition is a sequence of fully observed finite-horizon control values. Section 3 gives an explicit recursion. No parameter inference, unknown prior optimization, infinite-time observer or joint convergence property is used in defining these values. In the important case of a fixed pure target $P$ it reduces to two simpler tests:
\[
 \begin{split}
 &0\in\operatorname{conv}\{L_{\theta,u}(P):u\in U\},\\
 &\inf_{T\ge0,\ \pi}
   E_{\theta,I/d}^\pi\!\left[1-\operatorname{tr}(P\rho_T)\right]=0
                            \quad\text{for every }\theta .         \tag{P}
 \end{split}
\]
The second is single-time approximate reachability. Arbitrarily long retention is derived. See §6.

**Theorem.** Conditions (S) and (C) together are necessary and sufficient for one common law producing admissible parameter estimates, positive normalized state estimates, and feedback such that, for every $\theta$ and every initial density,
\[
 \widehat\theta_t\to\theta\ {\rm almost\ surely},\qquad
 E_{\theta,\rho}\big[\|\widehat\rho_t-\rho_t\|_1+g(\rho_t)\big]\to0
                  \qquad(t\to\infty).                              \tag{2}
\]
The second limit is at all deterministic times. In the construction its convergence is uniform over parameters and initial densities. The parameter estimates converge also uniformly in probability. Necessity already follows if all three errors tend to zero merely in probability pointwise in $(\theta,\rho)$. The same separation condition (S) by itself characterizes consistent identification without regulation. All distinct parameter laws, even with different initial densities, are mutually singular on the resulting infinite record. Only elementary, locally finite record feedback is needed for sufficiency. No external random generator is necessary.

Here and below a criterion involving control values or all parameter pairs is an analytical condition. It does not assert a decision algorithm terminating on arbitrary continuous input data. For a specified compact semialgebraic parameter set and menu with polynomial coefficients the failure of (S) is an existential real algebraic condition, since a violating pair and priors must agree for every word up to the dimension bound. For continuous semialgebraic menus the word controls can instead be universally quantified. The notation (S) labels the required **infeasibility**.

## 2. Record separation with no knowledge of the incoming state

The following word equivalence is included for completeness. Observable subspaces and paired word tests have prior precedents listed in §10. We need the entire convex sets of incoming-state laws and a test stable under arbitrary earlier feedback.

For fixed $\theta,\eta,x,y$, feasibility of all equations in (S) means that the pair $(x,y)$ annihilates the indicated span in the difference pairing. That annihilator is invariant under each paired primal coefficient. Under a common record policy it remains invariant in (1), by uniqueness of the linear stochastic equation projected to the quotient. Thus the output traces coincide for every common policy. In the other direction use a sequence of constant controls and a characteristic function of the record increments with independently chosen frequency vectors $v$ on consecutive slots. Each slot of length $s$ acts on the unnormalized input by
\[
       \exp\{s(L_{\theta,u}+ i\sum v_\nu M_{\theta,u,\nu}
                                           - |v|^2 I_{\rm map}/2)\}.
\]
This follows from Itô multiplication by the exponential of the imaginary linear record increment and reference expectation. Remove the common Gaussian factor. Differentiate once in every length at zero and compare polynomial coefficients in the separate $v$'s. Equal laws imply every word equality, even when the sum of all lengths is constrained by an arbitrarily small positive upper bound. The span dimension increases at each step until invariant and starts at one. This proves the equivalence and the length bound. It also gives the exact finite-horizon test for any fixed common feedback policy through the drift-energy identity of §7.

Suppose now (S) holds for a fixed parameter pair. Consider the real and imaginary parts of all such slot characteristic functions. Each is the expectation of a bounded real record score under a prescribed finite open-loop experiment and is linear in the incoming density. No pair of incoming states gives equality for all the scores. By compactness of the two density spaces, some finite list already has this property. The vectors of score expectations as the incoming density varies are two disjoint compact convex sets. Strict hyperplane separation supplies coefficients $\alpha_i$ normalized by $\sum|\alpha_i|=1$. Independent random choice of experiment $i$ with probability $|\alpha_i|$, returning its score times $\operatorname{sgn}\alpha_i$, therefore gives a common bounded score with a positive gap **uniform in the two incoming densities**. Pad shorter experiments at the end to a common duration. Continuity gives the same strict separation on two parameter neighborhoods. The order of quantifiers matters. Earlier experiments can alter the incoming density, so measuring the components of that vector in a fixed succession would in general be invalid.

To implement this mixture from the record only, reserve a short initial interval of duration $s$ using any fixed control. Under the Wiener reference the normal cumulative distribution at $Y_s^1/\sqrt{s}$ is uniform. Divide it into the desired subintervals. For the physical expectation of the subsequent score, use the unnormalized density at $s$ and the selected experiment's score effect, which has operator norm at most one. Replacing that density by the incoming density under the reference changes the expectation by at most
\[
        E_W\|\Phi_s(x)-x\|_1\le C\sqrt{s},\qquad 0<s\le1.            \tag{4}
\]
Indeed on a slightly larger fixed time interval the second moments in Hilbert–Schmidt norm are bounded by Itô isometry and Gronwall, uniformly over all controls and parameters. Apply the same isometry to the integrated equation and use equivalence of norms. This argument controls back-action as well as bias in the random choice. With $s$ sufficiently small the gap persists. It holds conditionally on **any** past, since the incoming conditional density was arbitrary. All probes can still fit into any prescribed positive duration. No feedback in the randomization interval needs access to the Wiener innovations.

For an accuracy $\varepsilon>0$, cover the compact parameter pairs separated by at least $\varepsilon$ by finitely many of these neighborhood pairs. The resulting finitely many probes have score ranges
\[
       I_l(\theta)=[a_l(\theta),b_l(\theta)]
\]
of possible means over all incoming densities. The endpoints are continuous, being extreme eigenvalues of the score effects. At every separated pair one of the intervals is disjoint from its counterpart by at least a fixed $\gamma>0$. Repeat each probe $r$ times in a prescribed order. Its empirical mean differs from its average of conditional means by at most $\gamma/4$ for every probe except with probability at most
\[
             2L\exp(-r\gamma^2/32)                                 \tag{5}
\]
by the bounded-difference martingale inequality (each score lies in $[-1,1]$). Here $L$ is the number of probes. A conditional mean average lies inside the interval regardless of the intervening data. Keep the parameters for which each empirical mean has distance at most $\gamma/4$ from its corresponding interval. On the good event this set contains the truth and has diameter less than $\varepsilon$. Pick an admissible estimate, using a fixed default on the empty event. Equivalently use a sufficiently fine finite parameter net approximating all endpoints within $\gamma/16$ and take its first member with distances at most $3\gamma/8$. The true parameter may then lie off the net but the selected member is within $\varepsilon$. If there are no separated pairs choose any parameter. Thus a deterministic finite-length calibration block achieves any prescribed accuracy and failure probability, uniformly conditional on its incoming history.

For finite menus, [ONE-WAVEFORM](ONE-WAVEFORM.md) strengthens this argument to one deterministic open-loop calibration waveform, with a polynomial bound on its slot count and a uniform minimax short-time comparison against arbitrary feedback. No randomization is then needed for calibration.

By concatenation and summable failure probabilities, (S) alone suffices for strong consistency. If it fails, the two equal-laws inputs in (S) cannot be consistently distinguished under any common policy, even with independent coins. This proves the identification equivalence.

## 3. The virtual reference as a test for tracking

For a common record policy on a finite interval let $J_t=(\Phi_t\otimes{\rm id})\Omega$, $z_t^*= \operatorname{tr}J_t$ and $Z_t=J_t/z_t^*$. Here $\Omega=d^{-1}\sum_{ij}|i\rangle\langle j|\otimes |i\rangle\langle j|$ in fixed bases. Thus $z_t^*$ is the output density from $I/d$. For a state $x$ write $z_t(x)=\operatorname{tr}\Phi_t(x)$. Then
\[
 \Phi_t(x)=d\,\operatorname{tr}_E[(I\otimes x^{\mathsf T})J_t],
 \qquad 0<z_t(x)\le d z_t^* .
\]
For any record estimator $a_t$ valued in densities, the map
$R\mapsto\operatorname{tr}_E[(I\otimes x^{\mathsf T})R]$ contracts trace norm on Hermitian $R$ by duality. Consequently
\[
 z_t(x)\|\rho_t^x-a_t\|_1\le d z_t^*
                    \|Z_t-a_t\otimes Z_t^E\|_1.                    \tag{6}
\]
Taking $a_t=Z_t^S$ bounds the tracking error from every incoming density by the decoupling term. Also $g$ is one-Lipschitz, so the same estimate bounds target error by adding $d z_t^*g(Z_t^S)$.

In reverse choose any $d^2$ linearly independent densities $x_i$. There is a constant $C_d$ depending on this fixed basis such that
\[
  \|J_t-a_t\otimes\operatorname{tr}_S J_t\|_1
       \le C_d\sum_i \|\Phi_t(x_i)-z_t(x_i)a_t\|_1 .               \tag{7}
\]
This follows by linear inversion of the finite-dimensional map given by the preceding partial traces, which is injective since the transposed densities span the Hermitian matrices. Replacing $a_t$ on the left by $Z_t^S$ costs at most a factor two by taking the marginal. Integrating under $W$ proves necessity of (C) from (2) under a fixed $\theta$. Use (7) with the same estimator and control policy on every input, use $I/d$ for the target term, and average in time. Pointwise convergence in probability suffices by boundedness. This step explains why an unobserved spectator carrying a permanent memory of the unknown initial state can obstruct filtering even if the physical system is already in the target subspace.

**Finite-horizon computation of (C).** For known $\theta$, $Z_t$ obeys the ordinary normalized diffusion on joint densities. In physical innovations its drift is $(L_{\theta,u}\otimes{\rm id})Z$ and its diffusion coefficients are $(M_{\theta,u,\nu}\otimes{\rm id})Z-h_{\theta,u}(Z^S)_\nu Z$. Let $P_s^u$ be its constant-control transition kernel. On a grid of $k$ slots of length $\Delta=T/k$ initialize $v_0=0$ and iterate
\[
 v_{l+1}(z)=\inf_{u\in U}
       \left[\int_0^\Delta (P_s^u f)(z)\,ds
                                 +(P_\Delta^u v_l)(z)\right].       \tag{8}
\]
For the terminal test in (P) use the system diffusion with the terminal loss as $v_0$ and zero running cost. Bounded continuous coefficients, uniformly Lipschitz in the state on the compact state space, give continuous kernels on continuous functions, also jointly in $u$ by ordinary finite-time SDE dependence. The recursion gives continuous values and Borel nearly optimal controls using sufficiently fine finite nets. Conditioning at grid times proves that no other rule constant between those times improves the value. The virtual state, and hence its feedback law, can be computed from the raw record with a filter for the selected parameter.

Along dyadic refinements $v_k(\Omega)$ tends to $V_\theta(T)$. To justify the approximation for arbitrary predictable rules, work under $W$. Simple step controls, taking finitely many values on deterministic dyadic intervals with choices measurable at the left endpoints, approximate any predictable $U$-valued process in measure on $[0,T]\times W$. This follows from finite nets and the generating predictable rectangles by monotone classes, moving interval endpoints to the right. Coefficient differences are bounded and tend to zero in measure. Subtract (1) for the two processes. The inhomogeneous terms in the squared-norm estimate are integrals of coefficient-difference squares times the squared norm of the original solution, tending to zero by integrability. Itô isometry and Gronwall give uniform-in-time second-mean convergence on this finite horizon. The trace-weighted cost passes to the limit since $f$ is bounded Lipschitz and $z\|J/z-J'/z'\|_1\le2\|J-J'\|_1$ for positive matrices of traces $z,z'$. Thus (8) indeed needs only a finite-dimensional state. In (C) it suffices to take rational $T\ge1$, since extending a policy increases the integral by at most four times the length added and restriction discards nonnegative cost.

## 4. Robust blocks for a neighborhood of each parameter

Use (C) to choose, for each nominal parameter $\alpha$ and tolerance $e>0$, a finite duration $L_\alpha\ge1$ and a grid control from (8) with nominal average cost less than $e$. Start its nominal numerical filter at $\Omega$ and report its system marginal $a_t=Z_t^{S,\alpha}$. Use the fixed resulting functional of the raw record even at another parameter $\theta$. There is a nonnegative envelope $F_{\theta,\alpha}(s)$ on the block such that
\[
 \sup_x E_{\theta,x}\big[g(\rho_s^x)+\|\rho_s^x-a_s\|_1\big]
       \le F_{\theta,\alpha}(s),\qquad
 \frac1{L_\alpha}\int_0^{L_\alpha}F_{\theta,\alpha}(s)\,ds
                       \le C_d e                                   \tag{9}
\]
for every $\theta$ in some neighborhood of $\alpha$. The first inequality is pointwise in elapsed time. This distinction is needed if the incoming density depends on the phase of the block.

For example take
\[
 F_{\theta,\alpha}(s)=
  2d E_W[z_s^{*,\theta} f(Z_s^\theta)]
                  +2d E_W\|J_s^\theta-J_s^\alpha\|_1 .
\]
Use (6) with the true parameter's marginal for its tracking and target costs, and bound the extra tracking term by $d z_s^{*,\theta}\|Z_s^{S,\theta}-Z_s^{S,\alpha}\|_1$. The finite-time SDE comparison just used shows $E_W\|J_s^\theta-J_s^\alpha\|_1\to0$ uniformly on this block. Here both SDEs use the *same* raw-record feedback functional, including its nominal estimator. No continuity of that functional in the record is needed. The bounded Lipschitz cost then proves (9). We can cap the envelope at four.

For each accuracy level $j$ choose $e_j=2^{-j}$. Compactness gives a finite family of blocks with neighborhoods covering $\Theta$. A sufficiently accurate estimate $\widehat\theta$ permits selecting a member whose neighborhood contains the truth whenever $\|\widehat\theta-\theta\|\le a_j$, with $0<a_j\le e_j$. For instance shrink to a Lebesgue number of the cover and take the first neighborhood containing the closed ball of radius $2a_j$ about the estimate. Choose the selection on a finite estimate net, or use distance to the closed complement. Write $L_j^{\max}$ for the longest selected duration. The selection will be made **before** randomizing the phase and before the calibration for the following level.

## 5. From integrated error to regulation at every deterministic time

By §2 prepare a fixed calibration of length $B_j$ estimating the parameter to accuracy $a_{j+1}$ with conditional failure probability at most $e_j$. The eventual block for level $j$ uses the estimate from the previous calibration. Fix any admissible estimate for the first level. Let $W_j\ge 2^j(1+B_j+L_j^{\max})$. Take deterministic times $t_j$ with $t_{j+1}\ge t_j+1+W_j+B_j+L_j^{\max}$ and $t_1\ge1$. We next construct switch times
\[
        S_j=t_j+s_j+U_j,\qquad 0\le U_j\le W_j .
\]
During $[t_j,t_j+s_j]$ continue the old control and observer uninterrupted, with a fixed default before the first switch. Use $U_j=W_j\Psi((Y^1_{t_j+s_j}-Y^1_{t_j})/\sqrt{s_j})$ with $\Psi$ the standard normal distribution function. Choose $0<s_j\le1$ small enough that the conditional law of $U_j$ given the past at $t_j$ is within total variation $e_j$ of uniform on its interval. Indeed (4) and the trace bound give this for arbitrary continued controls, conditional on any incoming state. The chosen level-$j$ block is measurable before this short reading. There is no requirement that the density at the switch be independent of $U_j$. The rule deciding whether to switch uses only the past.

At $S_j$ perform the calibration for level $j+1$. Starting at $S_j+B_j$ repeat the level-$j$ block periodically until $S_{j+1}$, resetting the **numerical** joint filter to $\Omega$ at each block start. Discard incomplete blocks at switches. During a calibration the observer may propagate a filter from $I/d$ with the previous estimate, since only a bounded error there is needed. Take a current admissible parameter estimate from the latest completed calibration, retaining the previous selected nominal model separately for the control block. Alternatively report the nominal parameter of the running block by choosing the neighborhoods to have radius at most $e_j$. All these prescriptions use one continuous physical run and the observed increments. Countably many changes have no finite accumulation. At isolated switching times use the new estimates, and use left limits for the applied controls where necessary. The calibration errors are summable uniformly, so parameter convergence follows from Borel–Cantelli.

For a deterministic $t$ upper bound the expected loss from the event $S_j\le t<S_{j+1}$ by continuing regime $j$ indefinitely after its start. This is legitimate by nonnegativity and agreement before the next switch. Given the past at $t_j$, calibration at $t$ has probability at most $B_j/W_j+e_j$. For a successful previous estimate and a switch early enough for the periodic repetitions to have begun, condition at the start of the block containing $t$. The incoming state may depend arbitrarily on the phase. Its conditional error is still bounded by (9) at the remaining elapsed time. Formally the elapsed time is known at that block start, and the estimate follows by the conditional future kernel. Integrating over $U_j$ now costs at most
\[
        C_d e_j+4L_j^{\max}/W_j+4e_j
\]
because an interval of length at most $W_j$ contains whole periods with average bounded by (9) and at most one period of remainder. The previous estimate failed with probability at most $e_{j-1}$. These upper bounds require no conditioning on survival to the next switch.

For $t_j\le t<t_{j+1}$ only regimes $j-1,j$ are possible. Adding their estimates gives a uniform $O_d(e_{j-2})$ bound. This proves (2). The random shifts serve to control every deterministic observation time even when successful calibration requires large excursions. The theorem makes no claim of almost sure uninterrupted target tracking.

## 6. Pure targets and explicit boundaries

For the singleton parameter set the separation test is vacuous. By §§3–5, (C) gives (2) at this known parameter. Applied from $I/d$ this immediately gives the reachability part of (P). Moreover
\[
 \frac{E[\rho_T]-I/d}{T}=\frac1T\int_0^T E[L_{\theta,u_t}(\rho_t)]\,dt .
\]
The left side vanishes in the limit. In the right side replacing $\rho_t$ by $P$ costs a vanishing amount by (2) and boundedness. The closed convex hull in (P) is compact in finite dimension, proving necessity of the drift condition.

Conversely fix $\theta$ and choose an arbitrarily small $a>0$. A finite preparation block of length $T$ makes the expected infidelity from $I/d$ below $a$. Its length need not be bounded as $a$ decreases. Choose a finite convex combination $\sum_i\lambda_i L_{\theta,u_i}=\overline L$ annihilating $P$. Hold for a finite time $H$ so large that $T/(T+H)\le a$ and $H\ge1$. To hold, cycle deterministically through the controls in these proportions with period $\delta$. The mean channel of a cycle is $I+\delta\overline L+O(\delta^2)$ in trace operator norm on Hermitian matrices. Applied to $P$ its change is $O(\delta^2)$. Trace contraction at each step and the bounded within-cycle variation keep the mean trajectory started at $P$ within $C(H+1)\delta$ of $P$ at all times in this finite hold. Thus $\delta$ can be chosen so the deviation is at most $a$. The mean input after preparation has trace distance at most $2\sqrt a$ from $P$ by pure-state fidelity. In fact the expected infidelity throughout the hold is $O(a)$: the overall effect of failure at any hold time is $0\le E\le I$ with $\operatorname{tr}(EP)\le a$. For the mean preparation output $\sigma$,
\[
 \sqrt{\operatorname{tr}(E\sigma)}
 =\|E^{1/2}\sigma^{1/2}\|_2
 \le\|E^{1/2}P\sigma^{1/2}\|_2+
                  \|E^{1/2}(I-P)\sigma^{1/2}\|_2\le2\sqrt a .
\]
Here $\|\cdot\|_2$ is Hilbert–Schmidt norm. This estimate uses the linear mean under deterministic hold controls. It applies to the marginal of the virtual reference evolution.

If $b=1-\operatorname{tr}(P Z^S)$, projecting $Z$ onto the pure system state and normalizing gives a product $P\otimes\tau$ within $2\sqrt b$ of $Z$ by purification, with the trivial bound at $b=1$. Taking marginals and using the triangle inequality gives $f(Z)\le 8\sqrt b$. Jensen's inequality now bounds the average cost over the hold by $16\sqrt a$. The preparation part contributes at most $4a$. This proves (C) and hence the equivalence with (P).

**A known faithful starting density.** The same (S) and (P) characterize (2) for a prescribed full-rank initial density and pure target, even if arbitrary other priors are never required. In fact every density is dominated in positive order by a finite multiple of the prescribed density. Thus parameter failure probabilities and expected pure-target infidelity for any other prior are at most this multiple of those for the prescribed one, by linearity of the unnormalized filter. Pure-target convergence in mean then follows by fidelity. This proves necessity of (S) and (P), and sufficiency follows from the stronger all-prior result. The domination can be applied separately at each parameter if the prescribed priors depend on it. For a known rank-deficient prior necessity of (S) need not hold.

The conditions are distinct even in small dimensions.

* With no state information and only unitary controls, the maximally mixed input stays maximally mixed. A constant scalar observation map $M_\theta(X)=\theta X$ can still identify the parameter. With an idle control, drift viability holds but pure-target reachability fails.
* In a qubit take the generator with the single decay $|0\rangle\langle1|$ and a nonzero transverse Hamiltonian fixed in every mode. The drift at $|0\rangle$ cannot vanish by convex mixing, irrespective of parameter information. Thus regulation there is impossible under that menu.
* A permanently idle spectator qubit within a target subspace, invisible to all allowed observations and controls, can carry two different priors with identical records forever. There is no common observer that tracks both priors. Equations (6)–(7) detect this obstacle. In contrast a hidden decaying degree of freedom can lose all initial information without any observable record of its initial state. Full ordinary state observability is unnecessary.
* Identifiability for a single prior can coexist with failure of all-prior identification. Take an undriven QND diagonal homodyne coupling with output means $(0,\theta)$ on the two eigenstates, $\theta$ in a positive interval. From the bright state the constant drift identifies the parameter. From the dark state every parameter gives exactly the same law. Condition (S) correctly rejects the family, even though a short distinguishing word exists for every pair from the bright prior.

## 7. Information loss and what can be inferred from confinement

All logarithms are natural. Write $P_i^T$ for the record law under hypothesis $i$, which includes parameter and prior. For any common output-feedback policy, run each filter along the same raw record to obtain its predicted drift $h_i(t)$. The trace exponential in §1 gives
\[
 D(P_i^T\|P_l^T)=\tfrac12 E_i\int_0^T |h_i-h_l|^2\,dt.              \tag{10}
\]
In particular finite-time law distinction holds precisely when this is positive. Infinite-record distinction is stronger. For two fixed hypotheses, mutual singularity on the full record is equivalent to divergence of the pathwise integral $\int_0^\infty |h_i-h_l|^2dt$ almost surely under $P_i$. Indeed under $P_i$ the log likelihood of $l$ relative to $i$ is a continuous local martingale minus half its quadratic variation, which equals that integral. The likelihood converges to zero on divergence and to a strictly positive finite value otherwise, by the martingale time change. Its almost sure limit is the absolutely continuous part of $P_l$ relative to $P_i$ on the increasing record sigma fields. To see this last implication directly, dominate both laws by their half-sum. The two finite-record densities relative to that mixture are bounded martingales converging to the full-record densities. Their ratio gives the asserted limit $P_i$-almost surely. Thus the construction forces pathwise divergence for every fixed alternative.

For a quantitative penalty, suppose that at a common control $u$ all parameter drifts agree on the whole target set at one vector $b(u)$, independent of the parameter and target point. Define $K$ by $|h_{\theta,u}(x)-h_{\theta,u}(y)|\le K\|x-y\|_1$ uniformly. A useful version allows a predictable bound $a_t$ on the maximum departure at the target from a common predictable $b_t$ along the selected control. For example $a_t$ can vanish on regulation modes and be at most $2B$ on probing modes. For any finite random hypothesis $I$ and the output record $Y_{[0,T]}$,
\[
 \begin{split}
 \mathcal I(I;Y_{[0,T]})
   &=\tfrac12\int_0^T E\,|h_I(t)-E[h_I(t)\mid Y_{[0,t]}]|^2\,dt\\
   &\le \tfrac12\int_0^T E\,(a_t+K g(\rho_t))^2\,dt .                \tag{11}
 \end{split}
\]
The mixture record density is the sum of the trace likelihoods weighted by initial probabilities. Its stochastic logarithm uses the posterior average drift. Apply (10) against that mixture and then the least-squares property of conditional expectation. Crucially (11) uses the true conditional state under each hypothesis's **own** law. A pairwise use of (10) would instead require control of the alternative filter on records generated by the true model.

If $a=0$ and regulation holds, the information rate in (11) vanishes. More quantitatively, for $M\ge2$ parameters separated by more than $2r$, use a uniform prior and let $p$ be the average probability of parameter error exceeding $r$. Nearest decoding and the entropy of the error indicator give
\[
       (1-p)\log M-\log2
             \le \tfrac12\int_0^T E\,(a_t+K g(\rho_t))^2\,dt.        \tag{12}
\]
In particular on an infinite parameter set with a blind target, uniform boundedness over parameters of the total expected squared distance to the target is incompatible with consistency for every parameter. Even without uniformity, an uncountable family cannot have finite individual budgets at **every** parameter and consistency everywhere. Some subset of bounded budgets must be infinite by a countable union over integer bounds, and any finite subfamily has strictly positive minimum separation. For a pure target one may replace $g^2$ by four times its infidelity. This quantifies the price of unboundedly fine learning with no assumption on the behavior of any wrong filter.

The calibration proof provides a converse type of guarantee. Fix two distinct parameters and let $j_0$ be large enough that each later requested calibration accuracy is less than half their distance. The event that the calibrated estimate lies near the first parameter has conditional probability at least $1-e_j$ under the first and at most $e_j$ under the second, at every possible common incoming history. Data processing for that block and the entropy chain rule show a contribution to (10) of at least
\[
                  (1-e_j)\log(1/e_j)-\log2
\]
per completed calibration, for $j\ge j_0$. Use the deterministic time by which all these calibration blocks have ended. One may also see this by conditioning on the prefixes at the bounded switch times in the stochastic integral for (10). In this construction a nonzero limiting information rate per physical time is unnecessary.

A matching example with an unavoidable pathwise obstruction appears in [EXCURSIONS](EXCURSIONS.md). In a continuously monitored qubit having only symmetric unobserved flip control, every policy consistent at two amplitudes incurs almost surely repeated excursions arbitrarily close to the opposite target. Yet at each deterministic time a single estimator and feedback meet any regular nonsummable vanishing regulation budget, with relative entropy proportional to its cumulative cost for a fixed pair and minimax squared risk of reciprocal order.

## 8. Reduction to one-time reachability for arbitrary closed targets

There is a second formulation of (C) that separates the ability to **maintain** the target and the ability to **reach** it while losing initial uncertainty. Fix the parameter throughout this section. Define a subset of the physical state space by
\[
 w_H(x)=\inf_\pi E_x^\pi\int_0^H g(\rho_t)\,dt,\qquad
 \mathcal K=\{x:w_H(x)=0\text{ for every integer }H\ge1\}.
\]
The controls may use the known starting density. These values have the recursion (8) on the system alone. The functions $w_H$ are continuous. Indeed for any fixed record policy,
\[
        E_W\|\Phi_t(x)-\Phi_t(y)\|_1\le\|x-y\|_1
\]
by decomposing the difference into positive and negative parts and using expected trace preservation. For the same policy the two physical expectations of a bounded Lipschitz function $l$ of the normalized filter therefore differ by at most
\[
       (2\,{\rm Lip}(l)+\|l\|_\infty)\|x-y\|_1                       \tag{13}
\]
at **every** time, with no horizon factor. The policy may itself contain a filter started at a prespecified nominal state. The comparison keeps that functional fixed on the two records. The derivation uses the trace-weighted normalization estimate in §3. Taking infima after integrating proves continuity. Also $\mathcal K\subseteq\mathcal T$ by the uniform short-time continuity of the normalized diffusion with bounded drift and diffusion coefficients.

**Reachability form.** Condition (C) is equivalent to nonempty $\mathcal K$ and
\[
 \inf_{T\ge0,\pi} E_{\Omega}^\pi\operatorname{dist}_1
   (Z_T,\{x\otimes y:x\in\mathcal K,\ y\text{ a reference density}\})=0.       \tag{14}
\]
The reference in this single terminal cost records only unresolved information about the input.

For necessity apply the already proved theorem to the singleton family. At late deterministic times, the mean target error from $I/d$ tends to zero and (7) makes the mean product defect of the virtual state tend to zero too. For each fixed $H$, the conditional future cost of the ongoing law bounds $w_H(Z_t^S)$ from above because one can condition on the past and continue that control. Hence its expectation tends to zero. The system state space is compact. Every weak limit of the marginal-state laws is supported on all the zero sets of the countably many continuous $w_H$, thus on $\mathcal K$. This gives nonemptiness and convergence of the mean distance to $\mathcal K$. Together with the product defect it proves (14).

Conversely reach the set in (14) with mean distance below $a>0$ at some finite time $T$. Choose an integer $H$ with $T/(T+H)<a$. From a finite $a$-net of $\mathcal K$ select a point $x$ minimizing $\|Z_T-x\otimes Z_T^E\|_1$ and continue for time $H$ with a rule giving mean running cost below $a$ per unit time from $x$. This is a finite selection and the past identifies the starting nominal point. If $r$ is the distance in (14) for the realized state, then the incoming virtual state is within $2r+a$ of $x\otimes Z_T^E$. Indeed if $x_*\otimes y_*$ is a closest product in (14), then $\|Z_T^E-y_*\|_1\le r$. A net point within $a$ of $x_*$ gives that bound and the minimizer does at least as well. Starting with that product the reference stays independent and the cost is $g$ alone. Applying (13) on the enlarged space with $l=f$ bounds the actual mean continuation cost per unit time by $O(a)$ after averaging, uniformly in $H$. The initial portion contributes at most $4a$, proving (C).

For a singleton target $P$, possibly mixed, the set $\mathcal K$ is nonempty exactly when there is a probability measure on controls with
\[
 \int L_{\theta,u}(P)\,d\mu(u)=0,\qquad
    M_{\theta,u,\nu}(P)-h_{\theta,u}(P)_\nu P=0
                 \quad(\mu\text{-almost every }u,\ \text{all }\nu).           \tag{15}
\]
Necessity follows using near-zero running cost from $P$ over one time unit. Uniform boundedness of the diffusion coefficients gives $E\|\rho_t-\rho_s\|_1\le C\sqrt{|t-s|}$ there. Thus the endpoint mean distance tends to zero too. Take a subsequential weak limit of the expected control occupation laws on $U$. Integration of the state equation gives the drift identity. Itô's formula for $\|\rho-P\|_2^2$ shows that the expected integrated squared diffusion coefficients also tend to zero, since the drift cross term is bounded by the integrated distance times a constant. Uniform continuity allows replacement of $\rho$ by $P$. This proves (15).

For sufficiency replace the measure by a finite convex combination from the compact zero-diffusion set, preserving the mean drift by finite-dimensional convexity. Use deterministic cycles of period $\delta$ with these proportions. Over any fixed horizon $H$, the integral of the deterministic drift evaluated at $P$ is uniformly $O(\delta)$ because complete cycles cancel. The diffusion vanishes at $P$ throughout. Subtract $P$ in the integral stochastic equation and apply Lipschitz bounds, Itô isometry and Gronwall. This gives $\sup_{t\le H}E\|\rho_t-P\|_2^2\le C_H\delta^2$ from $P$, proving viability. When $P$ is pure, the drift condition alone suffices by the mean and fidelity argument of §6. For a mixed target, product reachability in (14) is essential even at a fixed point of the unconditioned dynamics.

## 9. An explicit classification with unitary controls

Here is a family with no control optimization left in the answer. Suppose $d\ge2$. The menu includes common known measurement-off controls whose evolutions generate a dense set of unitary conjugations, and a measurement-off idle mode. For instance a finite set of two-level rotation generators and phase generators suffices, by successive elimination of entries of a unitary matrix. The pulses may take finite positive times. The remaining physical modes can be unknown. Use the ordinary homodyne form
\[
 M_\nu(X)=C_\nu X+XC_\nu^\dagger .
\]
For each parameter at least one mode and coordinate must have nonscalar $M_\nu^*I$. In the identification statement this need not be a QND mode.

**Identification.** For $d\ge3$, (S) holds exactly when $\theta\mapsto(L_{\theta,u},M_{\theta,u,\nu})_{u,\nu}$ is injective. For $d=2$, one must in addition exclude different parameters whose complete tuples are simultaneously intertwined by
\[
                 \mathcal R(X)=2\operatorname{tr}(X)I/d-X .         \tag{16}
\]
Thus the test involves the actual generator and observation superoperators. Parameters labeling the same maps through different Kraus representations are not distinguishable.

To prove this, suppose two incoming densities produce the same records under every policy. After every common unitary preparation their word tests are still identical. Averaging over a finite depolarizing family (cyclic shifts and phases) yields identical tests starting from $I/d$ in both models. Dense reachability suffices by continuity. Allow unitary conjugations themselves as additional word letters, by inserting the corresponding known intervals. For each of the two models the real span of words applied to $I/d$ is the entire Hermitian space. Indeed $M_\nu(I)=M_\nu^*I$ is nonscalar for a suitable letter. The orbit under conjugations of its traceless part spans every traceless Hermitian matrix. This last statement follows by diagonalization, swapping two unequal entries and rotating a diagonal difference on a two-plane. The same argument on the adjoint side gives the full span of output functionals $\operatorname{tr}\circ W$.

It follows that there is an invertible real linear map $S$ on Hermitian matrices with
\[
 S(I)=I,\qquad \operatorname{tr} S(X)=\operatorname{tr}X,\qquad
                       SK_\theta=K_\eta S                            \tag{17}
\]
for every letter, including the common unitary conjugations. In detail, send each word applied to $I/d$ to the corresponding word in the second model applied there. Any vanishing linear combination transfers to zero by testing against all possible suffixes and using the full dual span of the second model. Reversing the argument gives invertibility. This is the usual minimal-realization similarity argument.

Commutation with all conjugations forces $S$ to act by one real nonzero scalar $s$ on traceless matrices. Indeed the image of $P-I/d$ for a rank-one projection $P$ is fixed by its entire unitary stabilizer, so it is proportional to $P-I/d$. Transitivity makes the factor independent of $P$, and these matrices span. Taking the identity column and trace row of (17) for a nonscalar observation gives the same traceless signal at the second parameter as both $s$ and $s^{-1}$ times the signal at the first. Hence $s=\pm1$.

For $s=-1$ the traceless-to-traceless blocks of an observation map agree, yet the traceless Hermitian part $A$ of $C_\nu$ changes sign. The symmetric part of that block in Hilbert–Schmidt inner product consists of a scalar plus
\[
             X\mapsto AX+XA-\frac{2}{d}\operatorname{tr}(AX)I .
\]
The scalar agrees by the identity-to-identity block, and the skew-Hermitian part of $C_\nu$ contributes only a skew-adjoint commutator. Thus the displayed map vanishes on traceless matrices. In an eigenbasis of $A$ each off-diagonal pair requires $a_i+a_j=0$. For $d\ge3$ this forces $A=0$, contradicting the nonscalar signal. For a qubit the residual alternative is precisely (16). Conversely either exact tuple equality or (17) with (16) gives coincident records from $I/d$, by (1), ruling out (S). A qubit measured along an unknown axis $C=\pm Z$ with the same dissipator, known unitary modes and idle exemplifies the ambiguity. Adding an independently known nonscalar readout common to both parameters removes the negative sign.

**Regulation.** Suppose additionally that, at each known parameter, one available mode measures a nonscalar Hermitian operator with some positive efficiency. Specifically its drift is $\mathcal D_A(X)=AXA-\{A^2,X\}/2$ and the nonzero observed coefficient is $\sqrt\eta(AX+XA)$ for some $0<\eta\le1$, with $A=A^\dagger$ nonscalar. The operator, eigenvectors, degeneracies and efficiency may depend on the parameter. No open-loop relaxation to a specified state is needed.

Every prescribed pure target satisfies (P). To see reachability, first idealize a long readout as the spectral projective instrument with recorded eigenvalue. In fact with $A=\sum a_i P_i$, let $r_i=2\sqrt\eta\,a_i$. The unnormalized diagonal blocks in (1) are
\[
         \Phi_t(X)_{ii}=\exp(r_iY_t-r_i^2 t/2)\, P_iXP_i .
\]
For an input density the resulting law of the scalar record endpoint is a mixture of $N(r_it,t)$, with the appropriate initial weights. The nearest-rate decoder errs on each diagonal block with probability tending to zero. For the integrated operation restricted to a given decoded symbol $k$, every off-diagonal block has trace norm bounded by the geometric mean of the corresponding two diagonal traces, by positivity. At least one of these traces tends to zero uniformly. Thus each decoded operation converges uniformly on densities to $X\mapsto P_k X P_k$, also with an untouched reference. This justifies the idealization for any fixed finite adaptive tree by composition. It does not require access to a quantum projective measurement as an extra control.

Starting from $I/d$, at each step of the ideal tree the known conditional density has a support of rank $r$. For $r>1$ rotate an orthonormal basis of that support onto $r$ eigenvectors of $A$ taken from at least two different eigenspaces. Every possible readout reduces the rank by at least one. After at most $d-1$ readings the conditional state is pure. Rotate it to the desired target. Pad branches to a common duration by idling. Approximate the required finitely many rotations by available finite sequences and the readings by finite homodyne intervals. The total expected infidelity tends to zero by the preceding instrument convergence and trace contraction. The idle control gives drift viability. Hence (2) holds for every pure target exactly under the explicit identification test above.

If an unobserved complete dephasing in a known basis can be approximated by an additional control, the conclusion extends to every fixed mixed target. First prepare a pure state with amplitudes the square roots of the desired eigenvalues. Dephase without reading its environment, and rotate to the target eigenbasis. Purification of the system marginal in the first stage forces near decoupling of the mathematical reference by §6. With deterministic final operations trace contraction carries this estimate to (14). For example a measurement-off generator $\mathcal D_B$ for a nondegenerate Hermitian $B$ produces the required dephasing in the long-time limit.

All these modes can be unital in mean, precluding any deterministic open-loop cooling of a maximally mixed state. A concrete compact family takes $d=3$, $P=|0\rangle\langle0|$, $A$ zero on $P$ and any positive Hermitian matrix with spectrum in $[1,2]$ on $P^\perp$, efficiency in $[1/4,1]$, and no other unknown modes. The generator identifies $A$ up to the already fixed scaling and sign since its action on $|x\rangle\langle0|$ is $-|A^2x\rangle\langle0|/2$. The observed coefficient then identifies the efficiency. Degeneracy is allowed. The target is blind in every mode. Thus (2) holds, (11) has vanishing information rate, and no uniform finite total squared-distance budget can support consistency over this family.

The standard-library script [check_orbits.py](check_orbits.py) verifies six paired spans over rational coordinates of Hermitian matrices. It uses all imaginary symmetric matrix units as skew-Hermitian generators of common unitary conjugations. Their commutators generate the real skew-symmetric directions as well. The measurement is real diagonal and the additional drift is its dephasing. The dimension and whether the maximally mixed states are distinguished are recorded in [the execution output](check_orbits.log). In particular the signal $(1,-1)$ versus its negative gives dimension four with no distinction. The signal $(1,-1,0)$ versus its negative gives dimension eighteen with distinction. These identities are finite checks of the algebraic claims only.

## 10. Inputs, previous results and scope

The question is PC-003405, expert assessment, in the [official problem page](https://openrsi.foundation/openrsi-physics/commons/p/PC-003405/). The motivation concerning constant parameters, feedback confinement and preservation of estimates is in Liang, Zhang, Guo and Dong, *Measurement-Based Feedback of Open Quantum Systems*, [arXiv:2609.06111, §7.3](https://arxiv.org/abs/2609.06111). Enami and Ohki, [arXiv:2110.00172](https://arxiv.org/abs/2110.00172), discuss adaptive gain estimation and local stabilization for angular momentum systems. Van Handel, [arXiv:0709.2216](https://arxiv.org/abs/0709.2216), Proposition 5.7 characterizes the homodyne observable space by invariance under drift and observation letters. Theorem 2.5 there gives a filter-stability result under observability and an absolute continuity hypothesis.

The local [official community contributions](https://openrsi.foundation/openrsi-physics/commons/p/PC-003405/) and question list four earlier entries. The public descriptions of [#345](https://github.com/OpenRSI-Foundation/physics-commons/issues/345) and [#385](https://github.com/OpenRSI-Foundation/physics-commons/issues/385) treat a damped qubit with decaying drive and a multilevel pointer with cyclic calibration. Entry #1269 already gives the paired-word comparison for fixed inputs, a sharper weighted short-time exponent and a consistency theorem for replacement or specified cooling designs according to the official abstract and verification summary. The [#1529 verifier](https://github.com/OpenRSI-Foundation/physics-commons/issues/1529) extends the computational treatment. I make no novelty claim for the word method, a short-time exponent, likelihood identities, sparse probing as a general strategy, or similarity of minimal realizations. The proposed answer uses the separation of the two entire sets of incoming-state laws, robust calibration using the physical record, a controlled conditional Choi diffusion and phase randomization to convert that control value into joint convergence without resets or a cooling hypothesis. The control problem can include unknown, noncommuting generators.

Priority review is incomplete. The public descriptions and comment threads were checked on 20 December 2026 UTC. The pinned #1269 repository, its report and issue body did not resolve through the public endpoints tried. Its two public comments and the official listing were available. I could not compare all four complete derivations or verify that no overlapping result exists. See the retrieval log in the parent directory. The general theorem is independent of those claims and is conditional on the physical diffusive model (1), compact parameter and control spaces, and freedom to use the given modes predictably with no minimum dwell time. It asserts no quantitative optimum over hardware, no almost sure uninterrupted regulation, no solution for arbitrary known rank-deficient initial states beyond the sufficient conditions, and no tracking law for time-varying unknowns.
