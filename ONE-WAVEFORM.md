# A universal deterministic experiment at the minimax short-time scale

PC-3405, companion note, 20 December 2026 UTC. This strengthens [NO-RESET §2](PROOF.md). The finite-menu conclusion uses **one predetermined open-loop waveform** for every pair of models, every input pair and every sufficiently small time budget. There is no random schedule, external coin, physical reset, cooling assumption or separation assumption on the unknown initials. The constants remain uniform through coalescing models. The number of slots in the explicit construction can be very large.

## 1. Comparison theorem

Use (1) of NO-RESET with $m$ control modes and $p$ output coordinates. Consider any two models with dimensions $d_1,d_2$ and a common upper bound $K\ge1$ on the Hilbert–Schmidt operator norms of each real coefficient map. Let
\[
 D=d_1^2+d_2^2,\quad R=2D-3,\quad b=m(p+1).
\]
Each of the $b$ letters is one fixed mode and either its drift $L$ (cost two) or one of its diffusive maps $M_\nu$ (cost one). A word $w$ is listed in chronological order, and $|w|,r(w)$ are its length and cost. Denote the corresponding products acting on inputs by $W_1(w),W_2(w)$ in the two models. For two density inputs $x,y$ define
\[
 c_w=\operatorname{tr}W_1(w)x-\operatorname{tr}W_2(w)y,\qquad
 Q_h=\max_{\substack{r(w)\le R\\ w\ \text{ends in a diffusion}}}
                     h^{r(w)/2}|c_w|.                              \tag{1}
\]
Here notation means $\operatorname{tr}(W_1(w)[x])$ and similarly for $y$. The empty coefficient and coefficients ending with a drift vanish. We use total variation as supremum over events, in $[0,1]$, and relative entropy with natural logarithms.

**Theorem.** There exist positive $h_0,c,C$ depending only on $D,m,p,K$, a prescribed piecewise constant control on $[0,1]$ with rational switch times, and finitely many prescribed bounded scores of its record, depending only on $D,m,p$, with the following property. Run the compressed control on $[0,h]$ and use record increments divided by $\sqrt h$. For all $0<h\le h_0$ simultaneously,
\[
 \begin{split}
 c Q_h &\le \max_j|E_1 S_j-E_2 S_j|
       \le 2\,{\rm TV}(P_1^{\rm fixed},P_2^{\rm fixed})
       \le 2\sup_{\pi}{\rm TV}(P_1^\pi,P_2^\pi)\le C Q_h,\\
 c Q_h^2 &\le D_{\rm KL}(P_1^{\rm fixed}\|P_2^{\rm fixed})
       \le\sup_{\pi}D_{\rm KL}(P_1^\pi\|P_2^\pi)\le C Q_h^2.        \tag{2}
 \end{split}
\]
The suprema include arbitrary common predictable feedback with outputs up to time $h$. Interchanging hypotheses gives the same estimates. One can also use observable records with independent recorded classical coins, by conditioning. The scores $S_j$ are bounded in $[-1,1]$. If $Q_h=0$, equality of the laws holds for every common policy at every finite time.

The costs, the bound on the first distinguishing cost, and pair-specific short-time scaling have earlier precedents. In particular the official entry #1269 records the weighted bound $2D-3$ and an optimal short-time information exponent. This argument uses one deterministic waveform independent of the pair, compares the entire weighted contrast at the actual time, and gives **uniform** constants including the minimization over changing incoming states. No priority claim for these refinements is intended before checking that work in full.

## 2. A uniform bound on all long words

A position-dependent condition number from a rank-revealing matrix inversion could destroy the result near observational equivalence. The following estimate uses only bounded matrices. On a real Euclidean space of dimension $D$, take $b$ linear maps $A_i$ of norm at most one and start with a vector $v$. For any linear functional $l$,
\[
 \left|l(A_{i_k}\cdots A_{i_1}v)\right|
       \le (D+1)^{D+k}\max_{|w|\le D-1}|l(A_w v)| .                \tag{3}
\]
This holds without any irreducibility requirement.

For nonzero $v$ start with $v_1=s_1u_1=v$ where $\|u_1\|=1$ and $s_1>0$. Given orthogonal vectors $v_j=s_j u_j$, $1\le j\le l_0$, maximize the norm of the residual of $A_i v_j$ outside their span over all $i,j$. Use the **actual residual**, without scaling it to unit norm, for $v_{l_0+1}$. Stop at zero. The lengths are nonincreasing. For old candidates this follows by projection onto a shrinking complement, and every new candidate has norm at most the length just added. In the resulting orthogonal basis each $A_i$ has coefficients bounded by one in absolute value. On a transition from column $j$ to row $r\le j$ use $s_j\le s_r$. If $r>j$, the residual just before $v_r$ was selected had norm at most $s_r$. This proves the coefficient bound in both directions. At termination the basis spans an invariant space.

Each $v_r$ is a linear combination of words of length at most $r-1$ applied to $v$, with coefficient first norm at most $(D+1)^{r-1}$. Indeed forming a new residual takes one generator image and subtracts at most $D$ previous vectors times coefficients of modulus at most one. Also every word of length $k$ has first norm at most $D^k$ in the constructed basis. This proves (3), including the trivial case $v=0$.

Apply (3) on the direct sum of the two Hermitian spaces, starting at $(I,I)$, with each paired adjoint divided by $K$, and with $l$ the difference pairing against $x,y$. The word order is reversed on passing to adjoints, which does not affect the length bound. Put $B=(D+1)K$. Then
\[
         |c_w|\le (D+1)^D B^{|w|}\max_{|v|\le D-1}|c_v|
             \le (D+1)^D B^{|w|} h^{-R/2}Q_h,\qquad 0<h\le1.      \tag{4}
\]
The last bound holds because a nonvanishing coefficient of length at most $D-1$ must end in a diffusion. Thus its cost is at most $2(D-1)-1$. This argument also proves that $Q_h=0$ implies universal record equivalence by the invariant-annihilator argument of NO-RESET §2.

## 3. Upper bound for every common policy

Work in scaled time on $[0,1]$ under the Wiener reference. The letters in (1) of NO-RESET receive factors $h$ or $\sqrt h$. Under the two models the raw record induces the same control functional. Iterating the integral equation, the difference between the two likelihoods is
\[
        z_1-z_2=\sum_w h^{r(w)/2} c_w I_w .
\]
Here the zero-length integral is one. To append a letter for mode $u$, integrate the previous process multiplied by the indicator that the common policy chooses $u$, with respect to scaled time or the specified scaled Wiener coordinate. All processes are adapted. There is no conditioning on future controls.

For a word of length $k$, $\sup_{t\le1}\|I_w(t)\|_{L^4}\le3^k$. Time integration is contractive in this estimate. For stochastic integration use Itô's formula on the fourth power of the integral and Cauchy–Schwarz, giving a squared norm bound by six times the integral of the squared $L^4$ norm of the integrand. Localization followed by the resulting bound justifies the estimate before moment finiteness is known. The Picard series converges by the same estimates for $3bK\sqrt h<1$ and solves the original linear equation by termwise substitution. For a fixed bound on $h$ below this radius, uniqueness gives the stated expansion.

The terms through cost $R$ give $O(Q_h)$ in $L^4$. The rest give $O(\sqrt h Q_h)$ by (4). Indeed for $k\le R$ each retained high-cost factor $h^{(r(w)-R)/2}$ is at most $\sqrt h$. For $k>R$ use $h^{(k-R)/2}$ and sum geometrically with ratio $3bB\sqrt h\le1/2$. In particular
\[
        \|z_1-z_2\|_{L^4(W)}\le C Q_h .
\]
The trace exponential with bounded drift gives uniformly bounded $E_W z_2^{-2}$ by completing the exponential martingale square. Consequently
\[
 D_{\rm KL}(P_1^\pi\|P_2^\pi)\le
      E_W[(z_1-z_2)^2/z_2]\le C Q_h^2 .
\]
The corresponding upper bound in total variation follows immediately by the first moment bound.

## 4. Constructing a single waveform

Consider the real formal vector space with basis **all** nonempty words of cost at most $R$ ending in a diffusion. Its dimension $n$ is determined by $D,m,p$. We identify a linear combination of words with the row of its coefficients. In products of chronological words use concatenation, with earlier letters written first. Temporarily allow the empty word and all words ending in drift as well. Truncate after cost $R$. Project back to the row space by deleting the empty word and all words ending in a drift. This deletion is made **after** any required products.

On an interval of duration $a h$ with control $u$, the complex score $\exp(i v\cdot\Delta Y/\sqrt h)$ has expectation given by the characteristic-function formula of NO-RESET §2. Removing its Gaussian factor gives the truncated formal polynomial
\[
              \exp_{\le R}\left\{a\big(L_u+i\sum v_\nu M_{u,\nu}\big)\right\}.   \tag{5}
\]
Evaluate each word in this expression at $h^{r(w)/2}c_w$ for the difference between the models. Composition across slots corresponds exactly to multiplication in chronological order. A prefix not included in the score uses $v=0$ and therefore contributes a formal polynomial $P$ of drift words with constant coefficient one.

Each new fragment uses $R$ slots. Enumerate the finite set of candidates with arbitrary menu entries and
\[
        v\in\{0,e_1,\ldots,e_p\},\qquad
        a\in\{\delta,2\delta,\ldots,(R+1)\delta\},
                      \quad\delta=\frac1{n R(R+1)} .
\]
Use either the real or imaginary part of the product score on the new fragment alone. For **every fixed prefix**, the resulting rows, after multiplying its polynomial $P$ by the product of (5) and projecting, span the whole $n$-dimensional space.

To see this, each coordinate has degree at most $R$ in each duration separately. Interpolation on the displayed rational grid recovers derivatives at zero in any desired subset of slots with the remaining durations set to zero. To realize a prescribed word choose those slots in its order and differentiate once in each. For a drift set $v=0$. For a diffusion take the difference between $v=e_\nu$ and $v=0$ at that slot. Multilinearity leaves precisely the desired word times $i$ to the number of its diffusion letters, preceded by $P$. Taking the appropriate real or imaginary row removes this scalar up to sign. Prefix multiplication on these words preserves their final diffusion and is triangular by cost, with unit diagonal. Hence the prefixed words form a basis.

Starting with the empty prefix choose any row outside the span already selected, **append that fragment to the waveform**, and repeat. Prefixes are updated using only their controls and durations, not their scores. Exactly $n$ fragments suffice and their total time is at most $h$. Use any fixed control to pad the remaining time. The row matrix $T$ is real rational and invertible, determined only by $D,m,p$. All rank tests are finite rational arithmetic. Each actual score is one cosine or sine of the prescribed linear combination of scaled increments within its own fragment. Later intervals do not enter its expectation by trace preservation.

Let $q$ be the vector $h^{r(w)/2}c_w$ in the chosen word ordering. After multiplying each expectation difference by its known Gaussian correction, the result is
\[
                         Tq+e,\qquad \|e\|_\infty\le C\sqrt h\, Q_h. \tag{6}
\]
Indeed the deterministic expansion (5) has the same cost grading as the stochastic expansion. More explicitly under the Wiener reference the score times the iterated integrals has expectation given by replacing each scaled Brownian differential in that integral by $i v_\nu dt$, up to the common Gaussian factor, as follows from Itô multiplication by the exponential martingale with imaginary drift. This holds with zero frequencies on all intervals outside the scored fragment. Thus the discarded series is bounded by §3 times the Gaussian correction, at most $e^{1/2}$. For sufficiently small universal $h$ the right side dominates $Q_h/(2\|T^{-1}\|_\infty)$ in maximum norm. Undoing the bounded correction proves the first lower bound in (2). Pinsker's inequality gives the second. The estimates give a constructive small-budget range without requiring a lower bound on a model-specific nonzero determinant.

## 5. Unknown incoming states

For fixed parameter pair let $q_h=\min_{x,y}Q_h(x,y)$ on the density spaces. This is a semidefinite optimization with one scalar epigraph variable. By (2), the best worst-input total variation at time $h$ over **all** common control policies is between $c' q_h$ and $C' q_h$. The relative entropy version has $q_h^2$. The same single waveform works for all these comparisons.

If the feasible equations of (S) have no solution, $q_h>0$. The two sets of attainable vectors of actual score means for that waveform are compact convex with distance at least $c q_h$ in maximum norm. Hence one real combination of those scores of coefficient first norm one separates them by at least $c q_h$ (or any smaller gap), by duality of the maximum norm or the separating hyperplane theorem applied to their difference and an open cube. Every component of the vector is measured from the **same block**. Repeating that waveform conditionally on any past therefore permits the calibration of NO-RESET §2 without a randomized selection of probe. A fixed small $h$ works simultaneously at every precision level of the compact family. The later random shift in NO-RESET §5 serves a different purpose, achieving regulation in mean at all deterministic times.

For a fixed pair let $r_*$ be the least cost threshold at which the simultaneous equations $c_w=0$ become infeasible on the two density spaces. Lower thresholds are feasible, and the empty equations are feasible. A witnessing pair for the preceding threshold gives $q_h\le C_{\theta,\eta} h^{r_*/2}$. Compactness and infeasibility at $r_*$ bound the maximum unscaled coefficient through that cost away from zero, yielding the reverse inequality at a fixed pair. Accordingly the minimax information exponent is $r_*$, even when adversarial incoming densities can depend on $h$. For changing model pairs use (1) directly because a leading coefficient may approach zero.

## 6. Polynomially many slots suffice

The explicit free-word construction can be much larger than needed because the truncated coefficient vectors that arise from two physical systems occupy a low-dimensional subset. There also exists a waveform with at most
\[
            (bD^2+2D+1)mR
\]
slots and twice $bD^2+2D+1$ scores, with the same uniform assertions (2). Almost all duration and frequency choices in the open boxes below work. A successful rational choice exists, and in principle can be found by real quantifier elimination. This is a bound on experiment size. It provides no polynomial bound on certification time or on the inverse information constant.

Indeed consider all real representations
\[
        q_w=l A_{i_k}\cdots A_{i_1}v
\]
on dimension $D$ with $b$ free real matrices, a row $l$ and a column $v$, restricted to the $n$ coordinates of §4. This includes the actual $q$ by absorbing $\sqrt h$ and $h$ in the matrices. Let $\mathcal Q$ be the closure of the nonzero vectors divided by their maximum norm. This compact semialgebraic set has real dimension at most $bD^2+2D$ by projection and the dimension theorem for semialgebraic images and closures. All points of $\mathcal Q$ have maximum norm one.

Take $k_0=bD^2+2D+1$ consecutive fragments, each consisting of the list of all modes in fixed order repeated $R$ times. Each of the $mR$ slot durations independently ranges in $(0,1/(k_0 mR))$, and each scaled frequency coordinate in $(-1/(p+1),1/(p+1))$. Record both real and imaginary parts for every fragment using its own frequencies. Pad time to one by extending the last mode without using the extra increment in the score. Given a nonzero $q\in\mathcal Q$ and any fixed preceding durations and frequencies, the next fragment's corrected formal response is a nonzero polynomial in its current variables. Indeed the prescribed list contains every mode sequence of length at most $R$ as a subsequence. The derivative argument of §4 applies at duration zero and polynomial continuation permits all needed frequency choices. Multiplication by the previous drift prefix is again triangular. This proof applies to arbitrary nonzero vectors, including all closure points.

Consequently the simultaneous vanishing of that fragment's two real responses cuts the dimension of its parameter fiber by at least one. Successive application of the semialgebraic fiber dimension bound makes the incidence set of $\mathcal Q$ and all bad waveforms have dimension at most the dimension of the waveform box plus $\dim\mathcal Q-k_0$. Its projection onto waveform parameters therefore has Lebesgue measure zero. The bad set is relatively closed by compactness of $\mathcal Q$. Every good choice has a strictly positive minimum maximum-response on $\mathcal Q$. This replaces $\|T^{-1}\|_\infty^{-1}$ in (6) and proves the same uniform bounds, with constants from any one good choice fixed in advance. All defining polynomial data are rational in Hermitian real coordinates, and closure and normalization admit first-order formulas over the reals. Thus one may enumerate rational choices and test the absence of a zero by quantifier elimination. No randomization is required in the actual experiment.

## 7. Small exact tests

The local [standard-library checker](check_waveform.py) constructs two examples for one output coordinate. It uses seeded candidate selection and exact integer decisions. For a word of length $l$, scale its formal row entry by $l!/\delta^l$ and strip the fixed phase $i^{\#M}$. A slot contributing a suffix of length $j$ at duration $t\delta$ then multiplies the preceding entry by $\binom lj t^j$, or by zero if the suffix letters are unavailable. Reinstate the phase signs when selecting the sine or cosine row. Gaussian elimination uses integer cross multiplication with exact cancellation of common divisors. The [recorded run](../runs/20261220204206-46620.txt) gives rank 33 at $m=1,R=7$ and rank 18 at $m=2,R=3$. The first case covers a one-mode qubit versus a one-state model. The second is a test of the free-word construction at a smaller formal cutoff. These checks do not sample or certify physical record probabilities.
