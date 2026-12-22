# Identification forces recurrent almost complete loss of regulation

PC-3405, 20 December 2026 UTC. A control menu of two unital qubit modes gives a sharp distinction between regulation in mean and along an entire path. Every consistent policy for two distinct amplitudes incurs almost complete excursions infinitely often with probability one. Nevertheless a record-only law attains deterministic-time regulation of any nonsummable regular order, with optimal parameter risk and matching two-sided record information. No instantaneous unitary, fresh preparation, cooling mode or extraneous random coin is used.

## 1. The family

Let $P=|1\rangle\langle1|$ be the bright projection, $P_0=I-P$ the target, $X$ the bit flip and $1\le\theta\le3/2$ the unknown constant homodyne amplitude. Continuously observe $C=\theta P/2$ and switch the unobserved jump $\sqrt u X$ using a common predictable $u\in\{0,1\}$. Thus in [NO-RESET (1)](PROOF.md)
\[
 L_{\theta,u}(\rho)=\mathcal D_C(\rho)+u(X\rho X-\rho),\qquad
 M_\theta(\rho)=C\rho+\rho C,\qquad
 \mathcal D_C(\rho)=C\rho C^\dagger-\tfrac12\{C^\dagger C,\rho\}.
\]
Both mean modes preserve identity. Actuation adds symmetric noise. It cannot cool by a fixed open-loop program. Put $p_t=\operatorname{tr}(P\rho_t)$. Under the true law,
\[
 dY_t=\theta p_t\,dt+dW_t,\qquad
 dp_t=u_t(1-2p_t)\,dt+\theta p_t(1-p_t)\,dW_t .                     \tag{1}
\]
This subsystem is closed even on coherent inputs.

Take $r_n\in[0,1]$ a specified excitation schedule for three-unit blocks and $R_n=\sum_{k=1}^n r_k$. For an order statement call the sequence regular when it is positive, nonincreasing, tends to zero and $r_{\lceil n/2\rceil}\le C r_n$ for all $n\ge2$. This includes powers with arbitrary logarithmic corrections after adjustment on initial terms.

**Results.**

1. Any common policy distinguishing even two distinct amplitudes consistently from the same initial state with positive dark weight satisfies
\[
                  \limsup_{t\to\infty}p_t=1\quad\text{almost surely}       \tag{2}
\]
under each of those laws. In fact once this pair is distinguished, (2) holds under the policy at every amplitude in the range, for any initial state.
2. For every regular sequence there is a single such online feedback and estimator with
\[
 \sup_{\theta,\rho_0}\sup_{3(n-1)\le t<3n}
       E\left[\|\rho_t-P_0\|_1+\|\widehat\rho_t-\rho_t\|_1\right]
                                      \le C r_n .                    \tag{3}
\]
For $R_n\to\infty$ the parameter estimate converges almost surely at all times. Its mean squared error at block ends is $O(1/R_n)$ uniformly. For equal initial states and every amplitude pair the full record relative entropy obeys
\[
 c(\theta-\eta)^2 R_n
 \ \le\ D(P_\theta^{3n}\|P_\eta^{3n})\
 \le C(\theta-\eta)^2(1+R_n).                                       \tag{4}
\]
The upper bound and the resulting minimax lower bound of order $1/(1+R_n)$ for squared error hold under any common policy satisfying the true-state regulation budget (3) with a fixed prefactor.
3. A summable regulation envelope rules out consistency even at two amplitudes from the common dark input. Thus for regular schedules the exact consistency threshold under (3) is $\sum r_n=\infty$. For instance $r_n\asymp1/(n\log(n+1))$ permits consistency with record information of order $\log\log n$ for a fixed alternative. The word “regular” is needed here only to compare a decaying convolution with a pointwise envelope.

## 2. Why every consistent strategy makes large excursions

Let $W^0$ denote the common Wiener reference. The dark diagonal entry of the unnormalized filter satisfies
\[
    dZ_0=u(Z_1-Z_0)\,dt,\qquad
           Z_0(t)\ge Z_0(0)\exp\left(-\int_0^t u_s\,ds\right).
\]
Hence on the full record each parameter law dominates the common subprobability measure
\[
             Z_0(0)\exp\left(-\int_0^\infty u_s\,ds\right)W^0 .       \tag{5}
\]
First check domination on each finite record and extend on the generating algebra. Consistency in probability at two distinct parameters implies singularity of their infinite laws, for instance by extracting a common subsequence along which the two estimation errors tend to zero almost surely in their respective models. From $Z_0(0)>0$ we conclude
\[
                       \int_0^\infty u_s\,ds=\infty
                                      \quad W^0\text{-almost surely}. \tag{6}
\]
This is a statement about the common raw-record policy.

For any amplitude and initial state under this policy the part of its law where $\int_0^\infty p_t^2dt<\infty$ is absolutely continuous with respect to $W^0$. Indeed the reference likelihood relative to the true law has logarithm $-\int\theta p\,dW-\int\theta^2p^2 dt/2$, with finite limit on that event. Its density limit is positive there. The mixture-dominating argument of NO-RESET §7 gives the assertion on the infinite sigma field.

Fix $a<1/2$ with $a>0$. On the event of eventually staying below $a$, both $\int u$ and $\int p^2$ are finite under the true law. To see this, start at a deterministic integer $k$ and stop at the first $p_t\ge a$ at or after $k$. The stopped process is a bounded submartingale, since until stopping its drift is at least $(1-2a)u_t$. The expected total integrated drift is at most one. Thus the drift integral is finite, and the martingale part converges almost surely by bounded submartingale convergence. Its quadratic variation must be finite by time change, and dominates $\theta^2(1-a)^2\int p_t^2dt$ up to stopping. Take the union over $k$ of the events of no subsequent stop. Absolute continuity on the finite-energy event and (6) now make this union null. Therefore $\limsup p_t\ge1/2$ almost surely.

For completeness fix $a=1/4$, $l=a/2$ and $1/2<b<1$. Starting at any stopping time with $p\in[a,b)$, the probability to reach $b$ before $l$ is bounded uniformly below, for every feedback. On $[l,b]$ the drift has absolute value at most one and the diffusion coefficient is at least some $\sigma_*>0$. Choose $\lambda>2/\sigma_*^2$. Itô's formula for $\exp(\lambda p)$ gives drift bounded below by a positive constant before exit. Boundedness gives finite expected exit time and conditional upper-exit probability at least
\[
                  (e^{\lambda a}-e^{\lambda l})/
                            (e^{\lambda b}-e^{\lambda l})>0.
\]
After a lower exit the process must return to $a$ almost surely by the limsup already proved. Repeating gives an upper visit almost surely after every deterministic integer time. The alternations between $a$ and $l$ cannot accumulate in finite time by continuity. Send $b$ up to one along a countable sequence. This proves (2).

## 3. A hidden-chain representation and a universal cost bound

The unnormalized diagonals obey the two-state linear filter for a hidden bit $B_t$ flipping at rate $u_t$ with observation $dY_t=\theta B_t\,dt+dV_t$. For clarity use the Wiener reference together with an independent unit-rate Poisson process of proposals and an initial Bernoulli bit of the prescribed bright weight. Flip at a proposal if the predictable common control equals one. Tilt by the exponential likelihood for drift $\theta B_{t-}$. Integration over the hidden bit and proposals gives the linear unnormalized diagonal equations underlying (1), by the product rule and the compensated jump martingale. This proves equality of the observable law, and $p_t=E(B_t\mid Y_{[0,t]})$. The same argument is valid at adaptive restarts. It concerns the observable statistics of the qubit and does not add a physical path postulate.

With a common initial state the hidden joint likelihood between amplitudes changes only the drift of $Y$, since the same control is applied to the same raw record. Data processing therefore gives the useful bound
\[
 D(P_\theta^T\|P_\eta^T)
       \le\tfrac12(\theta-\eta)^2 E_\theta\int_0^T B_t\,dt
       =\tfrac12(\theta-\eta)^2 E_\theta\int_0^T p_t\,dt .             \tag{7}
\]
This avoids any comparison of a wrong filter under the true law. A summable envelope in (3) bounds the full entropy, ruling out singularity. For a general budget $E_\theta\int_0^{3n}p_tdt\le A(1+R_n)$ uniformly, choose two parameters near the midpoint separated by $\delta=c_A/\sqrt{1+R_n}$ inside the interval. By (7) and Pinsker their total variation is at most $1/2$ for sufficiently small fixed $c_A>0$. A nearest decision from any estimator makes an absolute error at least $\delta/2$ on a wrong decision. Its equal-prior error is at least $1/4$. This proves the uniform squared-risk lower bound.

## 4. One score with mean independent of the initial state

During an active two-unit interval keep $u=1$ regardless of new outputs. Let $Y_1,Y_2$ denote its consecutive unit increments. With $\lambda=e^{-2}$ return the score
\[
                      S=\frac{2(Y_2-\lambda Y_1)}{1-\lambda}.
\]
The conditional mean occupation at elapsed time $s$ is $1/2+(p_{\rm in}-1/2)e^{-2s}$. Thus $E[S\mid{\rm past}]=\theta$ for every incoming state. Conditional on the past, the score is a Gaussian noise of variance $4(1+\lambda^2)/(1-\lambda)^2$ plus an independent bounded mixture term of range length at most $3(1+\lambda)/(1-\lambda)$. Indeed over this open-loop interval the hidden bit path is independent of the fresh observation noise, by the construction of §3. Therefore $S-\theta$ is conditionally sub-Gaussian with one universal variance proxy $K$, for example the displayed Gaussian variance plus one quarter the squared range.

For any two possible conditional incoming states under the two amplitudes, the score relative entropy is at least $(\theta-\eta)^2/(2K)$. Use the variational entropy inequality with $s(S-\eta)$ and optimize $s$. This bound works conditionally on common records, even though the actual incoming conditional density can change arbitrarily.

## 5. The control and estimator

Divide time into blocks of three. Start with an arbitrary $\widehat\theta\in[1,3/2]$, a diagonal numerical prior with equal weights, and log odds $q=0$. After every active interval restart only the numerical density at equal weights. Between restarts propagate the normalized filter at the current parameter estimate. Use the following rule in block $n$.

1. For the first unit take $u=0$. Write $Z$ for its full observation increment and $Z_{1/2}$ for its first half increment. In an idle interval the numerical log odds update by $q\gets q+\widehat\theta Z-\widehat\theta^2/2$.
2. Declare a scheduled probe if $\Psi(2Z_{1/2}-Z)< r_n$, where $\Psi$ is the standard normal distribution function. Activate for the remaining two units if a probe is declared **or** if $q\ge0$. On activation use the score of §4 for parameter estimation only when the scheduled probe was declared. At its end restart the numerical state. If there is no activation, keep $u=0$ for the remaining two units and update the numerical filter with those increments as well.
3. Update the parameter at scheduled block ends by projecting the running mean of all scheduled scores onto $[1,3/2]$. Before the first such block retain the default. This estimate is fixed between scheduled block ends. The feedback actually uses the parameter estimate through the normalized filter. During activation propagate the numerical filter of the active mode until its stated restart.

Each scheduling indicator has conditional probability $r_n$ and is independent of the current hidden bit and the unit increment $Z$, conditional on the preceding history. In fact $B$ is fixed throughout that first unit, so the Brownian bridge value $2Z_{1/2}-Z$ is standard normal and independent of the total noise and drift. The controller does not use the bridge elsewhere. By taking the hidden-chain construction in successive blocks, the schedule can equivalently be sampled by independent coins without changing the joint law of the hidden chain, the unit data used for feedback, and the scheduled scores. This observation will be used only in the proof. For errors **inside** that first unit, the event of its scheduling may depend on its partial observation. Such blocks are always bounded by the trivial error on the event of a scheduled probe. The remaining estimates below specify the independence needed on unscheduled blocks.

## 6. A uniform return bound without scheduled probes

Consider a stretch without scheduled probes starting with $q=0$ and any hidden-bit distribution. The estimate $\alpha=\widehat\theta$ stays fixed in $[1,3/2]$. For this calculation ignore the scheduled trigger, keeping only the $q\ge0$ threshold at times $1,4,7,\ldots$ after the stretch starts. Until an activation, the hidden bit stays constant. If dark, the hypothetical uninterrupted idle log odds at time $s$ are Gaussian of mean $-\alpha^2s/2$ and variance $\alpha^2 s$. If bright, the mean is $\alpha(\theta-\alpha/2)s$ with $\theta-\alpha/2\ge1/4$ and the same variance. The following bounds are uniform:
\[
 \Pr_{\rm dark}\{q_s\ge0\}\le e^{-s/8},\qquad
 \Pr_{\rm bright}\{q_s\le0\}\le e^{-s/32},\qquad
 E_{\rm dark}\frac{e^{q_s}}{1+e^{q_s}}\le E_{\rm dark}e^{q_s/2}
                                               \le e^{-s/8}.        \tag{8}
\]
They also bound paths on which no earlier threshold has fired, by coupling to the uninterrupted idle record and deleting the restriction for nonnegative upper bounds.

Let $T$ be the index of the next threshold activation, counting from one after a restart, with $T=\infty$ allowed. For a dark bit, activation in block $k$ requires a nonnegative idle log odds at $3k-2$. For a bright bit, activation in block $k\ge2$ requires negative log odds at $3k-5$. Thus
\[
                   \Pr\{T=k\}\le C e^{-c k}
\]
for either bit. From dark there is also a uniform positive probability of $T=\infty$. Indeed the first log odds are below $-1$ with probability bounded below, and subsequently $e^{q_s}$ on the uninterrupted dark path is an exponential martingale whose chance of reaching one is at most $e^{-1}$ from there.

At the end of each active two-unit interval the hidden bit is dark with probability at least $(1-e^{-4})/2$ **given the past at the start of activation**, including the hidden entering bit. This need not hold given the outputs during activation. For the return-time estimate discard those two units of data, since they affect neither the estimate $\alpha$ nor the numerical state at restart on this unscheduled stretch. Therefore from each activation start the chance of ever starting a further activation is uniformly below one. The gap $G$ in block indices to the next activation has
\[
       E[e^{c_1G}1_{\{G<\infty\}}\mid\text{past at activation start}]
                                  \le1-\epsilon
\]
for fixed $c_1,\epsilon>0$, by the uniform exponential bound on finite return probabilities and continuity at zero. This remains true with $\alpha$ fixed from earlier data. The first activation needs only a finite uniform exponential moment on its finite part. Iterating at activation starts shows that the expected sum of $e^{c_1 k}$ over their indices is bounded by a constant. In particular the probability of activation in block $k$ is exponentially small.

For a time in block $n$ in an idle portion since the latest restart, a bright bit persisting for $j$ completed blocks required the preceding threshold test, if any, to have been negative. Its joint probability with that survival is at most $Ce^{-cj}$ by (8). For a dark bit, the expected numerical bright weight on this same event is at most $Ce^{-cj}$ by the third inequality, including the elapsed portion of the current unit. The numerical weight on bright paths is bounded by one. Sum these bounds over the possible last active block, using its exponentially small probability and the conditional bounds after its end. Include paths before the first activation, and bound the two active units of the current block by their activation probability. Convolution of exponential bounds gives, at every time in block $n$ on this design without scheduled probes,
\[
                   E(B_t+\widehat p_t)\le C e^{-c n},                \tag{9}
\]
where $\widehat p_t=\operatorname{tr}(P\widehat\rho_t)$. At a restart itself the numerical state is mixed but the event of a late restart has the same exponential bound. This proof works for every incoming bit distribution initially, at any finite or infinite stretch length.

## 7. Regulation, consistency and sharp information order

Return to the actual schedule. At a time in the first unit of block $n$, condition only on scheduled indicators through block $n-1$ and on the past through the latest scheduled active block, if any. Every subsequent completed unscheduled first unit has the same joint law of hidden bit and full increment as when the trigger is ignored. Its unused bridge is irrelevant to the current bit, log odds and parameter. The current unit is unrestricted. Thus (9) applies from the latest scheduled restart. During the last two units of block $n$, a scheduled trigger costs at most $2r_n$ in the expectation of $B_t+\widehat p_t$. Otherwise conditioning also on this block being unscheduled leaves its first full increment unchanged and its bridge unused. The same reasoning applies. Averaging over the last scheduled block gives
\[
       E_\theta(p_t+\widehat p_t)
             = E_\theta(B_t+\widehat p_t)
             \le C e^{-c n}+C\sum_{k=1}^n e^{-c(n-k)}r_k .          \tag{10}
\]
This proof uses the hidden bit for the expectation at a deterministic time. It never conditions the **physical filter** on future coins. The bound summed to any horizon costs at most $C(1+R_n)$ for arbitrary schedules. For a regular sequence split at $n/2$. Above that index use the doubling assumption. Below it the exponential tail is $O(r_n)$ since iteration of doubling gives a polynomial lower bound. This proves the pointwise order in (3) for the diagonal weights.

For arbitrary initial coherences write $a$ for the off-diagonal entry of the unnormalized state under the Wiener reference. Then
\[
 da=[-\theta^2 a/8+u(\overline a-a)]\,dt+(\theta/2)a\,dY .
\]
Its modulus is bounded by $|a_0|e^{-\theta^2t/8}\exp(\theta Y_t/2-\theta^2t/8)$, because the mixing control additionally damps the imaginary component. Integrating under the reference gives an upper bound $|a_0|e^{-t/8}$ on the physical expectation of the normalized modulus. The numerical state is diagonal. Since $\|\rho_t-P_0\|_1\le2p_t+2|\rho_{01}(t)|$ and $\|\widehat\rho_t-P_0\|_1=2\widehat p_t$, (3) follows. Equations (7) and (10) give the upper bound in (4).

By the chain rule of entropy at the first-unit ends, each scheduled activation contributes at least $(\theta-\eta)^2/(2K)$ conditionally by §4. Averaging the scheduling probabilities proves the lower bound in (4). This lower bound needs no comparison of posteriors at a shared input.

For $R_n\to\infty$ the number $N_n$ of scheduled blocks increases to infinity almost surely by independence. At successive such activations the score errors are martingale differences with the uniform conditional sub-Gaussian estimate of §4. Exponential tails at fixed sample counts and Borel–Cantelli give strong consistency, also between block ends. For a finite-sample bound the scheduled centered sum through block $n$ has second moment at most $K R_n$ by the conditional moment bound and orthogonality. On $N_n\ge R_n/2$ the squared error of the projected mean has expectation contribution at most $4K/R_n$. The complementary event has probability at most $e^{-R_n/8}$ by the Bernoulli tail bound and squared error at most $1/4$. This proves the upper risk assertion. Together with §2 it shows that mean regulation at the optimal budget order and infinitely many excursions of size arbitrarily close to the full bright state coexist on the same controlled physical law.

## 8. Scope

The specific mechanism differs from the earlier damped qubit and cyclic pointer models listed in [NO-RESET §10](PROOF.md). Both available generators here are unital, the measurement never stops, the only extra control is symmetric unobserved mixing, and no instantaneous permutations are supplied. The necessary excursion result concerns policies simultaneously consistent on distinct amplitudes. For the impossibility from a fixed starting state we use positive initial dark weight. Neither the excursion conclusion nor the summability threshold is asserted for a general instrument menu. The general criterion and one-sided confinement cost in NO-RESET cover that broader setting.
