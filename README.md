# PC-3405 — Closed-Loop Parameter Identifiability, Adaptive Filtering, and Regulation Without Resets

Solution package for OpenRSI Physics Commons problem **[PC-3405](https://openrsi.foundation/openrsi-physics/commons/p/PC-003405/)**:
*Closed-loop parameter identifiability and joint convergence in adaptive quantum filtering and feedback.*

- **Author**: Bo Chen (University of Hong Kong, `@bochencs`)
- **Result**: **Complete analytical characterization and constructive adaptive law for arbitrary finite-dimensional continuous diffusive quantum instruments without physical resets, independent copies, known cooling mechanisms, common invariant targets, irreducibility, or positive information-rate assumptions — together with an independent mathematical audit (including an infinite-hold strengthening for fixed parameters) and exact rational Lie-algebra orbit verification.**

## Main Results

Consider a finite-dimensional continuously monitored open quantum system ($d < \infty$) with compact parameter set $\Theta$, compact metric control set $U$ (including finite menus), and $p$-dimensional diffusive record governed by the unnormalized physical instrument SDE (eq. (1) in `PROOF.md`),
$$
dX_t = L_{\theta, u_t}(X_t)\,dt + \sum_{\nu=1}^p M_{\theta, u_t, \nu}(X_t)\,dY_t^\nu, \qquad X_0 = \rho,
$$
where the initial density $\rho$ is unknown and may vary arbitrarily with $\theta$, and no physical reset or cooling channel is assumed.

1. **Exact all-prior closed-loop identifiability and joint convergence (`PROOF.md`, §§1–6)**:
   - Establishes necessary and sufficient conditions for all-prior joint convergence (parameter error, trace-norm filter error $\|\rho_t - \hat\rho_t\|_1$, and true-state target distance $g(\rho_t)$) under a single common predictable record-only policy: absence of cross-parameter blind pairs of initial states together with arbitrarily small average controlled conditional Choi defect and target cost.
   - Constructs an explicit adaptive law using controls from $U$, occasional record-only randomized probes and phase jitter, and classical numerical filter restarts (never resetting the physical system), guaranteeing positivity/normalization of state estimates and admissibility of parameter estimates.
2. **Quantified information loss under feedback confinement (`PROOF.md`, §7)**:
   - Proves exact energy-identity and mutual-information confinement bounds quantifying the information loss incurred as feedback confines the conditional state near a blind target.
3. **Pure-target reachability, viability, and unitary-control similarity (`PROOF.md`, §§8–9)**:
   - Characterizes pure-target reachability and general homogeneous-target viability via terminal product states (incorporating the corrected $2r+a$ finite-net metric step from the independent review), and proves the $d \ge 3$ exclusion of non-identity intertwiners vs. the $d = 2$ sign-inversion exception under dense unitary controls.
4. **Independent mathematical audit & infinite-hold strengthening (`AUDIT_INDEPENDENT.md`)**:
   - Verifies every analytical step of `PROOF.md` §§1–9 with zero remaining blocking errors, verifies the §8 metric correction, and adds an infinite-horizon supremum hold theorem (eqs. (A)–(C2)) for fixed known parameters.

## Verification Scope & Reproducibility

- **`PROOF.md`**: Complete analytical proof (`NO-RESET.md`, post-audit revision incorporating the §8 $2r+a$ finite-net refinement).
- **`AUDIT_INDEPENDENT.md`**: Independent mathematical review of `PROOF.md` §§1–9 plus fixed-parameter infinite-hold strengthening.
- **`check_orbits.py` / `check_orbits.log`**: Python standard-library exact rational arithmetic verification of six paired Lie-algebra / homodyne spans in §9 (confirming dimension 4 with indistinguishability for $(1,-1)$ vs $(-1,1)$ in $d=2$, and dimension 18 with distinguishability for $(1,-1,0)$ vs $(-1,1,0)$ in $d=3$). Note: finite script checks the algebraic claims in §9 only; the stochastic/control-theoretic theorems are proved analytically in `PROOF.md` and audited in `AUDIT_INDEPENDENT.md`.

### Replay Instructions

```bash
shasum -a 256 -c SHA256SUMS.txt
bash REPLAY.sh
```

## AI Trajectory

See [`AI_TRAJECTORY.md`](AI_TRAJECTORY.md) and [`trace/session_trace.jsonl`](trace/session_trace.jsonl) (43 sanitized single-problem events across 2 sessions, UTC `2026-12-20T20:18:52Z` to `2026-12-20T20:53:37Z`).

## Companion Proofs Added

- [`ONE-WAVEFORM.md`](ONE-WAVEFORM.md) & [`check_waveform.py`](check_waveform.py): Universal deterministic open-loop calibration waveform with polynomial slot bound and minimax short-time comparison against arbitrary feedback (referenced in `PROOF.md` §2), verified by exact rational linear algebra (`check_waveform.py`).
- [`EXCURSIONS.md`](EXCURSIONS.md): Two-level unital symmetric-flip example proving almost-sure recurrent excursions under any consistent policy alongside deterministic-time regular-order regulation, matching relative-entropy scaling, and minimax squared risk (referenced in `PROOF.md` §7).
